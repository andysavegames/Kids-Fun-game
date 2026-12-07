package com.example.search

import android.graphics.Bitmap
import android.graphics.Canvas
import android.graphics.Color
import kotlin.math.max
import kotlin.math.min

/**
 * Evaluates whether a downloaded web image is truly a blank, color-fillable
 * line-art drawing (predominantly white/blank regions + dark outline contours +
 * very low colorful/shaded noise), filtering out full-color photos and shaded art.
 */
object ColorFillabilityFilter {

    fun isColorFillable(source: Bitmap): Boolean {
        if (source.width < 32 || source.height < 32) return false

        // Downscale onto white background (handling transparent PNG line art cleanly)
        val maxSide = 120
        val scale = min(maxSide.toFloat() / source.width, maxSide.toFloat() / source.height)
            .coerceAtMost(1f)
        val w = (source.width * scale).toInt().coerceAtLeast(16)
        val h = (source.height * scale).toInt().coerceAtLeast(16)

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
                }
            }

            val whiteRatio = brightWhiteCount.toFloat() / total
            val darkRatio = darkLineCount.toFloat() / total
            val colorfulRatio = colorfulCount.toFloat() / total

            // Must be mostly blank white paper, contain real black outlines, and almost zero color fill
            return whiteRatio >= 0.54f &&
                darkRatio in 0.012f..0.42f &&
                colorfulRatio <= 0.075f
        } finally {
            if (!flattened.isRecycled) flattened.recycle()
        }
    }
}
