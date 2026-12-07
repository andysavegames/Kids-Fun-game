package com.example.game.fillthecolor

import android.graphics.Bitmap
import android.graphics.Canvas
import android.graphics.Color
import android.graphics.Paint
import com.example.engine.BitmapSnapshot
import com.example.engine.FloodFillEngine
import com.example.engine.LineArtProcessor
import com.example.engine.PreparedLineArt
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext

enum class FloodFillResult {
    CHANGED,
    NO_CHANGE,
    BACKGROUND_LOCKED,
    ALREADY_COLORED
}

data class CompletionEvaluation(
    val progressPercent: Int,
    val isFullyComplete: Boolean,
    val coloredRegions: Int,
    val totalRegions: Int
)

/**
 * Isolated per-player drawing bitmap, undo/redo stacks, and region-aware progress session.
 * Each of the 4 vertical smart-board lanes owns its own [LaneCanvasSession].
 */
class LaneCanvasSession(
    val width: Int = LineArtProcessor.CANVAS_WIDTH,
    val height: Int = LineArtProcessor.CANVAS_HEIGHT
) {
    private val lock = Any()
    private val undoStack = ArrayDeque<BitmapSnapshot>()
    private val redoStack = ArrayDeque<BitmapSnapshot>()

    @Volatile
    private var colorBitmap: Bitmap = createBlankWhiteBitmap()

    private val strokePaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.STROKE
        strokeCap = Paint.Cap.ROUND
        strokeJoin = Paint.Join.ROUND
    }

    private val dotPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.FILL
    }

    private var rainbowHue: Float = 0f

    private val sparklePaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.FILL
        color = Color.WHITE
    }

    private fun createBlankWhiteBitmap(): Bitmap {
        return Bitmap.createBitmap(width, height, Bitmap.Config.ARGB_8888).apply {
            eraseColor(Color.WHITE)
        }
    }

    fun getBitmapForDisplay(): Bitmap = colorBitmap

    fun hasUndo(): Boolean = synchronized(lock) { undoStack.isNotEmpty() }

    fun hasRedo(): Boolean = synchronized(lock) { redoStack.isNotEmpty() }

    private fun pushUndoLocked() {
        val snap = BitmapSnapshot.capture(colorBitmap)
        if (undoStack.size >= MAX_HISTORY_STEPS) {
            undoStack.removeFirst()
        }
        undoStack.addLast(snap)
        redoStack.clear()
    }

    fun beginBrushOrEraserStroke(): Boolean = synchronized(lock) {
        pushUndoLocked()
        undoStack.isNotEmpty()
    }

    fun drawStrokeSegment(
        startNormX: Float,
        startNormY: Float,
        endNormX: Float,
        endNormY: Float,
        colorArgb: Int,
        strokeWidthPx: Float,
        isEraser: Boolean,
        isRainbow: Boolean = false
    ) {
        val x1 = (startNormX * width).coerceIn(0f, width.toFloat())
        val y1 = (startNormY * height).coerceIn(0f, height.toFloat())
        val x2 = (endNormX * width).coerceIn(0f, width.toFloat())
        val y2 = (endNormY * height).coerceIn(0f, height.toFloat())

        synchronized(lock) {
            val paintColor = when {
                isEraser -> Color.WHITE
                isRainbow -> {
                    rainbowHue = (rainbowHue + 9f) % 360f
                    Color.HSVToColor(floatArrayOf(rainbowHue, 0.88f, 0.98f))
                }
                else -> colorArgb
            }
            val canvas = Canvas(colorBitmap)
            if (x1 == x2 && y1 == y2) {
                dotPaint.color = paintColor
                canvas.drawCircle(x1, y1, strokeWidthPx / 2f, dotPaint)
            } else {
                strokePaint.color = paintColor
                strokePaint.strokeWidth = strokeWidthPx
                canvas.drawLine(x1, y1, x2, y2, strokePaint)
            }
            if (isRainbow && !isEraser) {
                val glintR = (strokeWidthPx * 0.16f).coerceIn(2f, 6f)
                canvas.drawCircle(x2 - strokeWidthPx * 0.18f, y2 - strokeWidthPx * 0.18f, glintR, sparklePaint)
            }
        }
    }

    private fun isNearWhite(argb: Int): Boolean {
        val r = (argb shr 16) and 0xFF
        val g = (argb shr 8) and 0xFF
        val b = argb and 0xFF
        return r >= 235 && g >= 235 && b >= 235
    }

    suspend fun applyFloodFill(
        normX: Float,
        normY: Float,
        fillColorArgb: Int,
        barrierMask: BooleanArray,
        exteriorMask: BooleanArray,
        allowBackgroundFill: Boolean,
        isEraseObject: Boolean = false,
        lockColoredRegions: Boolean = true
    ): FloodFillResult = withContext(Dispatchers.Default) {
        val px = (normX * width).toInt().coerceIn(0, width - 1)
        val py = (normY * height).toInt().coerceIn(0, height - 1)
        val seedIdx = py * width + px

        if (seedIdx !in barrierMask.indices || barrierMask[seedIdx]) {
            return@withContext FloodFillResult.NO_CHANGE
        }

        if (!isEraseObject && seedIdx in exteriorMask.indices && exteriorMask[seedIdx] && !allowBackgroundFill) {
            return@withContext FloodFillResult.BACKGROUND_LOCKED
        }

        synchronized(lock) {
            val tappedPixel = colorBitmap.getPixel(px, py)
            val tappedIsWhite = isNearWhite(tappedPixel)

            if (isEraseObject) {
                if (tappedIsWhite) {
                    return@withContext FloodFillResult.NO_CHANGE
                }
            } else if (lockColoredRegions && !tappedIsWhite) {
                // Once a part is colored, tapping it with another color will not overwrite it.
                return@withContext FloodFillResult.ALREADY_COLORED
            }

            val beforeSnapshot = BitmapSnapshot.capture(colorBitmap)
            val targetFillColor = if (isEraseObject) Color.WHITE else fillColorArgb
            val changed = FloodFillEngine.floodFill(
                colorBitmap = colorBitmap,
                barrierMask = barrierMask,
                startX = px,
                startY = py,
                fillColor = targetFillColor
            )
            if (changed) {
                if (undoStack.size >= MAX_HISTORY_STEPS) {
                    undoStack.removeFirst()
                }
                undoStack.addLast(beforeSnapshot)
                redoStack.clear()
                FloodFillResult.CHANGED
            } else {
                FloodFillResult.NO_CHANGE
            }
        }
    }

    fun undo(): Boolean = synchronized(lock) {
        if (undoStack.isEmpty()) return false
        val currentSnap = BitmapSnapshot.capture(colorBitmap)
        if (redoStack.size >= MAX_HISTORY_STEPS) {
            redoStack.removeFirst()
        }
        redoStack.addLast(currentSnap)
        val previousSnap = undoStack.removeLast()
        previousSnap.restoreInto(colorBitmap)
        true
    }

    fun redo(): Boolean = synchronized(lock) {
        if (redoStack.isEmpty()) return false
        val currentSnap = BitmapSnapshot.capture(colorBitmap)
        if (undoStack.size >= MAX_HISTORY_STEPS) {
            undoStack.removeFirst()
        }
        undoStack.addLast(currentSnap)
        val nextSnap = redoStack.removeLast()
        nextSnap.restoreInto(colorBitmap)
        true
    }

    fun clearWithUndo(): Boolean = synchronized(lock) {
        pushUndoLocked()
        colorBitmap.eraseColor(Color.WHITE)
        true
    }

    fun resetFresh() = synchronized(lock) {
        undoStack.clear()
        redoStack.clear()
        colorBitmap.eraseColor(Color.WHITE)
    }

    fun copyForExport(): Bitmap = synchronized(lock) {
        colorBitmap.copy(Bitmap.Config.ARGB_8888, false)
    }

    /**
     * Region-aware completion evaluator:
     * Measures BOTH pixel coverage AND how many distinct enclosed shapes are actually filled.
     * Prevents premature "Congratulations!" on starter drawings when large sections are filled
     * but smaller parts (eyes, spots, spikes, windows, fins) are still uncolored.
     */
    suspend fun evaluateCompletion(art: PreparedLineArt): CompletionEvaluation =
        withContext(Dispatchers.Default) {
            val pixels = IntArray(width * height)
            synchronized(lock) {
                if (colorBitmap.isRecycled) {
                    return@withContext CompletionEvaluation(0, false, 0, art.fillableRegions.size)
                }
                colorBitmap.getPixels(pixels, 0, width, 0, 0, width, height)
            }

            val totalRegions = art.fillableRegions.size
            val regionSampleTotal = IntArray(totalRegions)
            val regionSampleColored = IntArray(totalRegions)

            var totalInterior = 0
            var coloredInterior = 0
            val interiorMask = art.interiorFillMask
            val regionIds = art.regionIds

            var y = 0
            while (y < height) {
                val rowOff = y * width
                var x = 0
                while (x < width) {
                    val idx = rowOff + x
                    if (interiorMask[idx]) {
                        totalInterior++
                        val isColored = pixels[idx] != Color.WHITE
                        if (isColored) coloredInterior++

                        val rId = regionIds[idx]
                        if (rId in 0 until totalRegions) {
                            regionSampleTotal[rId]++
                            if (isColored) regionSampleColored[rId]++
                        }
                    }
                    x += 2
                }
                y += 2
            }

            val pixelPercent = if (totalInterior <= 0) 0 else ((coloredInterior * 100) / totalInterior).coerceIn(0, 100)

            var coloredRegions = 0
            for (r in 0 until totalRegions) {
                val rTotal = regionSampleTotal[r]
                if (rTotal > 0 && (regionSampleColored[r] * 100 / rTotal) >= 75) {
                    coloredRegions++
                }
            }

            val regionPercent = if (totalRegions <= 0) {
                pixelPercent
            } else {
                ((coloredRegions * 100) / totalRegions).coerceIn(0, 100)
            }

            // Balanced progress score for fair timer ranking & live progress indicator
            val blendedPercent = if (totalRegions > 0) {
                ((regionPercent * 55 + pixelPercent * 45) / 100).coerceIn(0, 100)
            } else {
                pixelPercent
            }

            // Require genuinely complete coloring before auto-congratulations fires
            val allRegionsReady = when {
                totalRegions <= 0 -> pixelPercent >= 96
                totalRegions <= 18 -> coloredRegions >= totalRegions
                else -> regionPercent >= 96
            }
            val isFullyComplete = allRegionsReady && pixelPercent >= 96

            CompletionEvaluation(
                progressPercent = if (isFullyComplete) 100 else blendedPercent.coerceAtMost(99),
                isFullyComplete = isFullyComplete,
                coloredRegions = coloredRegions,
                totalRegions = totalRegions
            )
        }

    fun release() = synchronized(lock) {
        undoStack.clear()
        redoStack.clear()
        if (!colorBitmap.isRecycled) {
            colorBitmap.recycle()
        }
    }

    companion object {
        private const val MAX_HISTORY_STEPS = 15
    }
}
