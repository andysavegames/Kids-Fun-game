package com.example.game.shared

import android.graphics.Bitmap
import android.graphics.Canvas as AndroidCanvas
import android.graphics.Paint as AndroidPaint
import android.graphics.Path as AndroidPath
import android.graphics.RectF
import android.graphics.Typeface
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.Path
import androidx.compose.ui.graphics.drawscope.DrawScope
import androidx.compose.ui.graphics.drawscope.Fill
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.graphics.drawscope.drawIntoCanvas
import androidx.compose.ui.graphics.nativeCanvas
import androidx.compose.ui.graphics.toArgb
import com.example.ui.theme.DefaultFivePresets
import kotlin.math.pow

sealed class RegionShape {
    data class Polygon(val points: List<Pair<Float, Float>>) : RegionShape()
    data class Circle(val cx: Float, val cy: Float, val r: Float) : RegionShape()
    data class Oval(val left: Float, val top: Float, val right: Float, val bottom: Float) : RegionShape()
    data class Rect(val left: Float, val top: Float, val right: Float, val bottom: Float) : RegionShape()
}

data class ArtRegion(
    val id: String,
    val targetColorIndex: Int, // 0..4 matching DefaultFivePresets (1..5)
    val mathClue: String,      // Evaluates to targetColorIndex + 1
    val labelCenter: Pair<Float, Float>,
    val shape: RegionShape
) {
    val targetNumber: Int get() = targetColorIndex + 1

    fun contains(nx: Float, ny: Float): Boolean = when (shape) {
        is RegionShape.Rect -> nx in shape.left..shape.right && ny in shape.top..shape.bottom
        is RegionShape.Circle -> {
            val dx = nx - shape.cx
            val dy = ny - shape.cy
            dx * dx + dy * dy <= shape.r * shape.r
        }
        is RegionShape.Oval -> {
            val rx = (shape.right - shape.left) / 2f
            val ry = (shape.bottom - shape.top) / 2f
            val cx = (shape.left + shape.right) / 2f
            val cy = (shape.top + shape.bottom) / 2f
            if (rx <= 0f || ry <= 0f) false
            else ((nx - cx) / rx).pow(2) + ((ny - cy) / ry).pow(2) <= 1f
        }
        is RegionShape.Polygon -> pointInPolygon(nx, ny, shape.points)
    }
}

data class VectorColorPuzzle(
    val id: String,
    val title: String,
    val regions: List<ArtRegion>
) {
    /**
     * Hit-tests front-to-back so foreground shapes (windows, sun, cabin) always win over backgrounds.
     */
    fun hitTest(nx: Float, ny: Float): ArtRegion? {
        for (i in regions.lastIndex downTo 0) {
            if (regions[i].contains(nx, ny)) return regions[i]
        }
        return null
    }
}

private fun pointInPolygon(x: Float, y: Float, poly: List<Pair<Float, Float>>): Boolean {
    var inside = false
    var j = poly.lastIndex
    for (i in poly.indices) {
        val (xi, yi) = poly[i]
        val (xj, yj) = poly[j]
        val intersect = ((yi > y) != (yj > y)) &&
            (x < (xj - xi) * (y - yi) / ((yj - yi).takeIf { it != 0f } ?: 0.0001f) + xi)
        if (intersect) inside = !inside
        j = i
    }
    return inside
}

/**
 * Classroom-friendly 5-color vector puzzles used by Color by Number / Math Color AND Speed Color Challenge.
 * Preset Legend:
 * 1 (idx 0) = Crimson Red
 * 2 (idx 1) = Cobalt Blue
 * 3 (idx 2) = Meadow Green
 * 4 (idx 3) = Sunflower Yellow
 * 5 (idx 4) = Tangerine Orange
 */
object VectorArtPuzzleCatalog {
    val sunnyHouse = VectorColorPuzzle(
        id = "sunny_house",
        title = "Sunny House",
        regions = listOf(
            ArtRegion("sky", 1, "1 + 1", 0.18f to 0.16f, RegionShape.Rect(0.04f, 0.04f, 0.96f, 0.66f)),
            ArtRegion("grass", 2, "1 + 2", 0.16f to 0.84f, RegionShape.Rect(0.04f, 0.66f, 0.96f, 0.96f)),
            ArtRegion("sun", 3, "2 + 2", 0.80f to 0.18f, RegionShape.Circle(0.80f, 0.18f, 0.10f)),
            ArtRegion("tree_top", 2, "5 - 2", 0.16f to 0.50f, RegionShape.Circle(0.16f, 0.50f, 0.11f)),
            ArtRegion("wall", 3, "6 - 2", 0.55f to 0.65f, RegionShape.Rect(0.32f, 0.44f, 0.80f, 0.84f)),
            ArtRegion(
                "roof", 0, "4 - 3", 0.56f to 0.34f,
                RegionShape.Polygon(listOf(0.27f to 0.44f, 0.56f to 0.20f, 0.85f to 0.44f))
            ),
            ArtRegion("door", 4, "2 + 3", 0.56f to 0.72f, RegionShape.Rect(0.49f, 0.60f, 0.63f, 0.84f)),
            ArtRegion("window_l", 1, "4 - 2", 0.40f to 0.54f, RegionShape.Rect(0.35f, 0.49f, 0.45f, 0.59f)),
            ArtRegion("window_r", 1, "5 - 3", 0.72f to 0.54f, RegionShape.Rect(0.67f, 0.49f, 0.77f, 0.59f))
        )
    )

    val oceanFish = VectorColorPuzzle(
        id = "ocean_fish",
        title = "Happy Fish",
        regions = listOf(
            ArtRegion("water", 1, "5 - 3", 0.18f to 0.16f, RegionShape.Rect(0.04f, 0.04f, 0.96f, 0.78f)),
            ArtRegion("sand", 3, "2 + 2", 0.50f to 0.87f, RegionShape.Rect(0.04f, 0.78f, 0.96f, 0.96f)),
            ArtRegion(
                "seaweed_l", 2, "6 - 3", 0.14f to 0.68f,
                RegionShape.Polygon(listOf(0.09f to 0.78f, 0.14f to 0.52f, 0.20f to 0.78f))
            ),
            ArtRegion(
                "seaweed_r", 2, "1 + 2", 0.85f to 0.68f,
                RegionShape.Polygon(listOf(0.79f to 0.78f, 0.85f to 0.50f, 0.91f to 0.78f))
            ),
            ArtRegion(
                "tail", 0, "3 - 2", 0.78f to 0.46f,
                RegionShape.Polygon(listOf(0.66f to 0.46f, 0.88f to 0.28f, 0.88f to 0.64f))
            ),
            ArtRegion(
                "top_fin", 3, "8 - 4", 0.45f to 0.25f,
                RegionShape.Polygon(listOf(0.34f to 0.34f, 0.48f to 0.16f, 0.58f to 0.34f))
            ),
            ArtRegion("body", 4, "3 + 2", 0.44f to 0.47f, RegionShape.Oval(0.20f, 0.30f, 0.70f, 0.64f)),
            ArtRegion("stripe", 0, "5 - 4", 0.50f to 0.47f, RegionShape.Rect(0.44f, 0.32f, 0.55f, 0.62f)),
            ArtRegion("bubble", 3, "1 + 3", 0.16f to 0.32f, RegionShape.Circle(0.16f, 0.32f, 0.06f))
        )
    )

    val sailboat = VectorColorPuzzle(
        id = "sailboat",
        title = "Sunny Sailboat",
        regions = listOf(
            ArtRegion("sky", 3, "2 + 2", 0.18f to 0.18f, RegionShape.Rect(0.04f, 0.04f, 0.96f, 0.66f)),
            ArtRegion("sea", 1, "1 + 1", 0.22f to 0.82f, RegionShape.Rect(0.04f, 0.66f, 0.96f, 0.96f)),
            ArtRegion("sun", 4, "4 + 1", 0.82f to 0.18f, RegionShape.Circle(0.82f, 0.18f, 0.09f)),
            ArtRegion(
                "sail_left", 0, "2 - 1", 0.38f to 0.43f,
                RegionShape.Polygon(listOf(0.49f to 0.16f, 0.22f to 0.56f, 0.49f to 0.56f))
            ),
            ArtRegion(
                "sail_right", 2, "2 + 1", 0.63f to 0.44f,
                RegionShape.Polygon(listOf(0.53f to 0.22f, 0.78f to 0.56f, 0.53f to 0.56f))
            ),
            ArtRegion(
                "hull", 4, "2 + 3", 0.50f to 0.68f,
                RegionShape.Polygon(listOf(0.18f to 0.59f, 0.82f to 0.59f, 0.72f to 0.77f, 0.28f to 0.77f))
            ),
            ArtRegion("porthole", 1, "6 - 4", 0.50f to 0.68f, RegionShape.Circle(0.50f, 0.68f, 0.055f))
        )
    )

    val spaceRocket = VectorColorPuzzle(
        id = "space_rocket",
        title = "Space Rocket",
        regions = listOf(
            ArtRegion("space", 1, "4 - 2", 0.18f to 0.20f, RegionShape.Rect(0.04f, 0.04f, 0.96f, 0.96f)),
            ArtRegion("planet", 2, "9 - 6", 0.82f to 0.22f, RegionShape.Circle(0.82f, 0.22f, 0.09f)),
            ArtRegion("star", 3, "2 + 2", 0.18f to 0.78f, RegionShape.Circle(0.18f, 0.78f, 0.075f)),
            ArtRegion(
                "nose", 0, "5 - 4", 0.50f to 0.22f,
                RegionShape.Polygon(listOf(0.50f to 0.08f, 0.36f to 0.30f, 0.64f to 0.30f))
            ),
            ArtRegion("body", 3, "1 + 3", 0.50f to 0.50f, RegionShape.Rect(0.36f, 0.30f, 0.64f, 0.70f)),
            ArtRegion("window", 1, "3 - 1", 0.50f to 0.47f, RegionShape.Circle(0.50f, 0.47f, 0.085f)),
            ArtRegion(
                "fin_l", 0, "3 - 2", 0.28f to 0.64f,
                RegionShape.Polygon(listOf(0.36f to 0.54f, 0.21f to 0.74f, 0.36f to 0.70f))
            ),
            ArtRegion(
                "fin_r", 0, "6 - 5", 0.72f to 0.64f,
                RegionShape.Polygon(listOf(0.64f to 0.54f, 0.79f to 0.74f, 0.64f to 0.70f))
            ),
            ArtRegion(
                "flame", 4, "3 + 2", 0.50f to 0.82f,
                RegionShape.Polygon(listOf(0.40f to 0.70f, 0.60f to 0.70f, 0.50f to 0.92f))
            )
        )
    )

    val allPuzzles: List<VectorColorPuzzle> = listOf(sunnyHouse, oceanFish, sailboat, spaceRocket)
}

/**
 * Draws a [VectorColorPuzzle] onto a Jetpack Compose [DrawScope].
 */
fun DrawScope.drawVectorColorPuzzle(
    puzzle: VectorColorPuzzle,
    filledRegionColorIndices: Map<String, Int>,
    presets: List<Color> = DefaultFivePresets,
    showClues: Boolean = true,
    isMathMode: Boolean = false,
    showReferenceColors: Boolean = false
) {
    val w = size.width
    val h = size.height
    val borderStroke = Stroke(width = (w * 0.008f).coerceIn(2.5f, 5f))

    val labelPaint = AndroidPaint(AndroidPaint.ANTI_ALIAS_FLAG).apply {
        textAlign = AndroidPaint.Align.CENTER
        typeface = Typeface.create(Typeface.DEFAULT, Typeface.BOLD)
    }

    puzzle.regions.forEach { region ->
        val colorIdx = if (showReferenceColors) region.targetColorIndex else filledRegionColorIndices[region.id]
        val fillColor = if (colorIdx != null) {
            presets[colorIdx % presets.size]
        } else {
            Color(0xFFFAFAFA)
        }

        drawRegionShape(region.shape, w, h, fillColor, borderStroke)

        if (showClues && !showReferenceColors && colorIdx == null) {
            val clueText = if (isMathMode) region.mathClue else "${region.targetNumber}"
            val cx = region.labelCenter.first * w
            val cy = region.labelCenter.second * h
            val fontSize = (w * if (isMathMode) 0.044f else 0.056f).coerceIn(18f, 36f)
            labelPaint.textSize = fontSize

            drawIntoCanvas { canvas ->
                val pillBg = AndroidPaint(AndroidPaint.ANTI_ALIAS_FLAG).apply {
                    color = android.graphics.Color.argb(232, 255, 255, 255)
                }
                val textWidth = labelPaint.measureText(clueText)
                val padX = fontSize * 0.42f
                val padY = fontSize * 0.56f
                canvas.nativeCanvas.drawRoundRect(
                    RectF(cx - textWidth / 2f - padX, cy - padY, cx + textWidth / 2f + padX, cy + padY * 0.72f),
                    padY,
                    padY,
                    pillBg
                )
                labelPaint.color = android.graphics.Color.rgb(30, 41, 59)
                canvas.nativeCanvas.drawText(clueText, cx, cy + fontSize * 0.34f, labelPaint)
            }
        }
    }
}

private fun DrawScope.drawRegionShape(
    shape: RegionShape,
    w: Float,
    h: Float,
    fillColor: Color,
    borderStroke: Stroke
) {
    val outlineColor = Color(0xFF1E293B)
    when (shape) {
        is RegionShape.Rect -> {
            val topLeft = Offset(shape.left * w, shape.top * h)
            val rectSize = Size((shape.right - shape.left) * w, (shape.bottom - shape.top) * h)
            drawRect(color = fillColor, topLeft = topLeft, size = rectSize, style = Fill)
            drawRect(color = outlineColor, topLeft = topLeft, size = rectSize, style = borderStroke)
        }
        is RegionShape.Circle -> {
            val center = Offset(shape.cx * w, shape.cy * h)
            val radius = shape.r * minOf(w, h)
            drawCircle(color = fillColor, radius = radius, center = center, style = Fill)
            drawCircle(color = outlineColor, radius = radius, center = center, style = borderStroke)
        }
        is RegionShape.Oval -> {
            val topLeft = Offset(shape.left * w, shape.top * h)
            val ovalSize = Size((shape.right - shape.left) * w, (shape.bottom - shape.top) * h)
            drawOval(color = fillColor, topLeft = topLeft, size = ovalSize, style = Fill)
            drawOval(color = outlineColor, topLeft = topLeft, size = ovalSize, style = borderStroke)
        }
        is RegionShape.Polygon -> {
            if (shape.points.size >= 3) {
                val path = Path().apply {
                    moveTo(shape.points[0].first * w, shape.points[0].second * h)
                    for (i in 1 until shape.points.size) {
                        lineTo(shape.points[i].first * w, shape.points[i].second * h)
                    }
                    close()
                }
                drawPath(path = path, color = fillColor, style = Fill)
                drawPath(path = path, color = outlineColor, style = borderStroke)
            }
        }
    }
}

/**
 * Renders any [VectorColorPuzzle] cleanly into a high-resolution [Bitmap]
 * for Gallery Save, Confetti Timer Showcase, and Reference Color Preview.
 */
fun renderVectorPuzzleToBitmap(
    puzzle: VectorColorPuzzle,
    filledRegionColorIndices: Map<String, Int>,
    presets: List<Color> = DefaultFivePresets,
    showReferenceColors: Boolean = false,
    sizePx: Int = 768
): Bitmap {
    val bmp = Bitmap.createBitmap(sizePx, sizePx, Bitmap.Config.ARGB_8888)
    val canvas = AndroidCanvas(bmp)
    canvas.drawColor(android.graphics.Color.WHITE)

    val fillPaint = AndroidPaint(AndroidPaint.ANTI_ALIAS_FLAG).apply {
        style = AndroidPaint.Style.FILL
    }
    val strokePaint = AndroidPaint(AndroidPaint.ANTI_ALIAS_FLAG).apply {
        style = AndroidPaint.Style.STROKE
        strokeWidth = sizePx * 0.008f
        color = android.graphics.Color.rgb(30, 41, 59)
        strokeJoin = AndroidPaint.Join.ROUND
    }
    val w = sizePx.toFloat()
    val h = sizePx.toFloat()

    puzzle.regions.forEach { region ->
        val idx = if (showReferenceColors) region.targetColorIndex else filledRegionColorIndices[region.id]
        fillPaint.color = if (idx != null) presets[idx % presets.size].toArgb() else android.graphics.Color.rgb(250, 250, 250)

        when (val shape = region.shape) {
            is RegionShape.Rect -> {
                val r = RectF(shape.left * w, shape.top * h, shape.right * w, shape.bottom * h)
                canvas.drawRect(r, fillPaint)
                canvas.drawRect(r, strokePaint)
            }
            is RegionShape.Circle -> {
                canvas.drawCircle(shape.cx * w, shape.cy * h, shape.r * w, fillPaint)
                canvas.drawCircle(shape.cx * w, shape.cy * h, shape.r * w, strokePaint)
            }
            is RegionShape.Oval -> {
                val r = RectF(shape.left * w, shape.top * h, shape.right * w, shape.bottom * h)
                canvas.drawOval(r, fillPaint)
                canvas.drawOval(r, strokePaint)
            }
            is RegionShape.Polygon -> {
                if (shape.points.size >= 3) {
                    val path = AndroidPath().apply {
                        moveTo(shape.points[0].first * w, shape.points[0].second * h)
                        for (i in 1 until shape.points.size) {
                            lineTo(shape.points[i].first * w, shape.points[i].second * h)
                        }
                        close()
                    }
                    canvas.drawPath(path, fillPaint)
                    canvas.drawPath(path, strokePaint)
                }
            }
        }
    }
    return bmp
}
