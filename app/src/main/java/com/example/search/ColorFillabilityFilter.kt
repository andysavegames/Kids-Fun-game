package com.example.search

import android.graphics.Bitmap
import android.graphics.Canvas
import android.graphics.Color
import kotlin.math.max
import kotlin.math.min

/**
 * Evaluates whether a downloaded web image is a high-quality, sharp, color-fillable
 * black-and-white clip art / line-art drawing:
 * - Enforces HD resolution thresholds (skipping low-resolution thumbnails/icons)
 * - Rejects full-color photos and shaded artwork
 * - Rejects blurry/muddy mid-gray scans so only crisp outlines pass
 */
object ColorFillabilityFilter {

    const val MIN_DECLARED_LONG_SIDE_PX = 600
    const val MIN_DECLARED_SHORT_SIDE_PX = 450
    private const val MIN_PREVIEW_LONG_SIDE_PX = 260
    private const val MIN_PREVIEW_SHORT_SIDE_PX = 180

    fun isColorFillable(source: Bitmap): Boolean = isHighQualityColorFillable(source)

    fun isHighQualityColorFillable(
        source: Bitmap,
        declaredMaxSide: Int = 0,
        declaredMinSide: Int = 0,
        isVector: Boolean = false
    ): Boolean {
        // 1. Resolution quality gate: skip low-res rasters
        if (!isVector && declaredMaxSide > 0 && declaredMinSide > 0) {
            if (declaredMaxSide < MIN_DECLARED_LONG_SIDE_PX || declaredMinSide < MIN_DECLARED_SHORT_SIDE_PX) {
                return false
            }
        }
        val actualMax = max(source.width, source.height)
        val actualMin = min(source.width, source.height)
        if (actualMax < MIN_PREVIEW_LONG_SIDE_PX || actualMin < MIN_PREVIEW_SHORT_SIDE_PX) {
            return false
        }

        // 2. Flatten onto crisp white background (handles transparent PNG clip art cleanly)
        val maxSide = 140
        val scale = min(maxSide.toFloat() / source.width, maxSide.toFloat() / source.height)
            .coerceAtMost(1f)
        val w = (source.width * scale).toInt().coerceAtLeast(24)
        val h = (source.height * scale).toInt().coerceAtLeast(24)

        val flattened = Bitmap.createBitmap(w, h, Bitmap.Config.ARGB_8888)
        try {
            val canvas = Canvas(flattened)
            canvas.drawColor(Color.WHITE)
            canvas.drawBitmap(
                source,
                android.graphics.Rect(0, 0, source.width, source.height),
                android.graphics.Rect(0, 0, w, h),
                null
            )

            val total = w * h
            val pixels = IntArray(total)
            flattened.getPixels(pixels, 0, w, 0, 0, w, h)

            var brightWhiteCount = 0
            var darkLineCount = 0
            var midGrayCount = 0
            var colorfulCount = 0

            for (c in pixels) {
                val r = (c shr 16) and 0xFF
                val g = (c shr 8) and 0xFF
                val b = c and 0xFF
                val maxCh = max(r, max(g, b))
                val minCh = min(r, min(g, b))
                val chroma = maxCh - minCh
                val lum = (r * 299 + g * 587 + b * 114) / 1000

                when {
                    lum >= 210 && chroma <= 36 -> brightWhiteCount++
                    lum <= 135 && chroma <= 58 -> darkLineCount++
                    chroma >= 62 && lum in 25..235 -> colorfulCount++
                    lum in 140..205 && chroma <= 42 -> midGrayCount++
                }
            }

            val whiteRatio = brightWhiteCount.toFloat() / total
            val darkRatio = darkLineCount.toFloat() / total
            val colorfulRatio = colorfulCount.toFloat() / total
            val midGrayRatio = midGrayCount.toFloat() / total

            // Must be crisp blank white paper, distinct dark outlines, minimal color fill, and low gray blur haze
            return whiteRatio >= 0.54f &&
                darkRatio in 0.012f..0.42f &&
                colorfulRatio <= 0.075f &&
                midGrayRatio <= 0.22f
        } finally {
            if (!flattened.isRecycled) flattened.recycle()
        }
    }
}
