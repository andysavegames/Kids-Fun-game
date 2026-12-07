package com.example.game.fillthecolor

import android.graphics.Bitmap
import android.graphics.Canvas
import android.graphics.Color
import android.graphics.Paint
import com.example.engine.BitmapSnapshot
import com.example.engine.FloodFillEngine
import com.example.engine.LineArtProcessor
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext

/**
 * Isolated per-player drawing bitmap and undo session.
 * Each of the 4 vertical smart-board lanes owns its own [LaneCanvasSession],
 * allowing 4 students to flood-fill, paint, erase, and undo at the exact same time
 * without blocking or interfering with neighboring lanes.
 */
class LaneCanvasSession(
    val width: Int = LineArtProcessor.CANVAS_WIDTH,
    val height: Int = LineArtProcessor.CANVAS_HEIGHT
) {
    private val lock = Any()
    private val undoStack = ArrayDeque<BitmapSnapshot>()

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

    private fun createBlankWhiteBitmap(): Bitmap {
        return Bitmap.createBitmap(width, height, Bitmap.Config.ARGB_8888).apply {
            eraseColor(Color.WHITE)
        }
    }

    fun getBitmapForDisplay(): Bitmap = colorBitmap

    fun hasUndo(): Boolean = synchronized(lock) { undoStack.isNotEmpty() }

    private fun pushUndoLocked() {
        val snap = BitmapSnapshot.capture(colorBitmap)
        if (undoStack.size >= MAX_UNDO_STEPS) {
            undoStack.removeFirst()
        }
        undoStack.addLast(snap)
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
        isEraser: Boolean
    ) {
        val x1 = (startNormX * width).coerceIn(0f, width.toFloat())
        val y1 = (startNormY * height).coerceIn(0f, height.toFloat())
        val x2 = (endNormX * width).coerceIn(0f, width.toFloat())
        val y2 = (endNormY * height).coerceIn(0f, height.toFloat())
        val paintColor = if (isEraser) Color.WHITE else colorArgb

        synchronized(lock) {
            val canvas = Canvas(colorBitmap)
            if (x1 == x2 && y1 == y2) {
                dotPaint.color = paintColor
                canvas.drawCircle(x1, y1, strokeWidthPx / 2f, dotPaint)
            } else {
                strokePaint.color = paintColor
                strokePaint.strokeWidth = strokeWidthPx
                canvas.drawLine(x1, y1, x2, y2, strokePaint)
            }
        }
    }

    suspend fun applyFloodFill(
        normX: Float,
        normY: Float,
        fillColorArgb: Int,
        barrierMask: BooleanArray
    ): Boolean = withContext(Dispatchers.Default) {
        val px = (normX * width).toInt().coerceIn(0, width - 1)
        val py = (normY * height).toInt().coerceIn(0, height - 1)

        synchronized(lock) {
            val beforeSnapshot = BitmapSnapshot.capture(colorBitmap)
            val changed = FloodFillEngine.floodFill(
                colorBitmap = colorBitmap,
                barrierMask = barrierMask,
                startX = px,
                startY = py,
                fillColor = fillColorArgb
            )
            if (changed) {
                if (undoStack.size >= MAX_UNDO_STEPS) {
                    undoStack.removeFirst()
                }
                undoStack.addLast(beforeSnapshot)
            }
            changed
        }
    }

    fun undo(): Boolean = synchronized(lock) {
        if (undoStack.isEmpty()) return false
        val snap = undoStack.removeLast()
        snap.restoreInto(colorBitmap)
        true
    }

    fun clearWithUndo(): Boolean = synchronized(lock) {
        pushUndoLocked()
        colorBitmap.eraseColor(Color.WHITE)
        true
    }

    fun resetFresh() = synchronized(lock) {
        undoStack.clear()
        colorBitmap.eraseColor(Color.WHITE)
    }

    fun copyForExport(): Bitmap = synchronized(lock) {
        colorBitmap.copy(Bitmap.Config.ARGB_8888, false)
    }

    /**
     * Computes percentage (0..100) of the drawing's interior fillable pixels that have been colored.
     * Uses a fast 2x2 stride sample so completion checks complete in ~1ms on Dispatchers.Default.
     */
    suspend fun computeCompletionPercent(
        interiorFillMask: BooleanArray
    ): Int = withContext(Dispatchers.Default) {
        val pixels = IntArray(width * height)
        synchronized(lock) {
            if (colorBitmap.isRecycled) return@withContext 0
            colorBitmap.getPixels(pixels, 0, width, 0, 0, width, height)
        }
        var totalInterior = 0
        var coloredInterior = 0
        var y = 0
        while (y < height) {
            val rowOff = y * width
            var x = 0
            while (x < width) {
                val idx = rowOff + x
                if (interiorFillMask[idx]) {
                    totalInterior++
                    if (pixels[idx] != Color.WHITE) {
                        coloredInterior++
                    }
                }
                x += 2
            }
            y += 2
        }
        if (totalInterior <= 0) 0 else ((coloredInterior * 100) / totalInterior).coerceIn(0, 100)
    }

    fun release() = synchronized(lock) {
        undoStack.clear()
        if (!colorBitmap.isRecycled) {
            colorBitmap.recycle()
        }
    }

    companion object {
        private const val MAX_UNDO_STEPS = 15
    }
}
