package com.example.engine

import android.graphics.Bitmap
import kotlin.math.abs

/**
 * Compact Run-Length Encoded snapshot of a coloring bitmap for fast, low-memory
 * per-player undo stacks across 4 simultaneous lanes.
 */
class BitmapSnapshot private constructor(
    private val runs: IntArray
) {
    fun restoreInto(bitmap: Bitmap) {
        val total = bitmap.width * bitmap.height
        val pixels = IntArray(total)
        var outIdx = 0
        var i = 0
        while (i + 1 < runs.size && outIdx < total) {
            val color = runs[i]
            val count = runs[i + 1]
            val end = (outIdx + count).coerceAtMost(total)
            pixels.fill(color, outIdx, end)
            outIdx = end
            i += 2
        }
        bitmap.setPixels(pixels, 0, bitmap.width, 0, 0, bitmap.width, bitmap.height)
    }

    companion object {
        fun capture(bitmap: Bitmap): BitmapSnapshot {
            val total = bitmap.width * bitmap.height
            val pixels = IntArray(total)
            bitmap.getPixels(pixels, 0, bitmap.width, 0, 0, bitmap.width, bitmap.height)

            val temp = IntArray(total * 2)
            var outLen = 0
            var currentColor = pixels[0]
            var runCount = 1
            for (idx in 1 until total) {
                val c = pixels[idx]
                if (c == currentColor) {
                    runCount++
                } else {
                    temp[outLen++] = currentColor
                    temp[outLen++] = runCount
                    currentColor = c
                    runCount = 1
                }
            }
            temp[outLen++] = currentColor
            temp[outLen++] = runCount
            return BitmapSnapshot(temp.copyOf(outLen))
        }
    }
}

/**
 * Fast non-recursive Scanline Flood-Fill engine.
 * Respects the black line-art barrier mask AND student-painted regions,
 * then performs a 1px edge bleed underneath the black line overlay so zero white halos remain.
 */
object FloodFillEngine {

    private const val COLOR_TOLERANCE = 32

    fun floodFill(
        colorBitmap: Bitmap,
        barrierMask: BooleanArray,
        startX: Int,
        startY: Int,
        fillColor: Int
    ): Boolean {
        val width = colorBitmap.width
        val height = colorBitmap.height
        if (startX !in 0 until width || startY !in 0 until height) return false

        val startIdx = startY * width + startX
        if (barrierMask[startIdx]) return false

        val total = width * height
        val pixels = IntArray(total)
        colorBitmap.getPixels(pixels, 0, width, 0, 0, width, height)

        val targetColor = pixels[startIdx]
        if (colorsMatch(targetColor, fillColor, 6)) return false

        val visited = BooleanArray(total)
        val stackX = IntArray(total)
        val stackY = IntArray(total)
        var stackSize = 0

        fun push(x: Int, y: Int) {
            if (stackSize < total) {
                stackX[stackSize] = x
                stackY[stackSize] = y
                stackSize++
            }
        }

        fun canFill(idx: Int): Boolean {
            return !visited[idx] && !barrierMask[idx] && colorsMatch(pixels[idx], targetColor, COLOR_TOLERANCE)
        }

        push(startX, startY)
        var filledCount = 0

        while (stackSize > 0) {
            stackSize--
            val x = stackX[stackSize]
            val y = stackY[stackSize]
            val rowOffset = y * width
            if (!canFill(rowOffset + x)) continue

            var left = x
            while (left > 0 && canFill(rowOffset + left - 1)) {
                left--
            }
            var right = x
            while (right < width - 1 && canFill(rowOffset + right + 1)) {
                right++
            }

            var spanAbove = false
            var spanBelow = false

            for (cx in left..right) {
                val idx = rowOffset + cx
                visited[idx] = true
                pixels[idx] = fillColor
                filledCount++

                if (y > 0) {
                    val aboveOk = canFill(idx - width)
                    if (!spanAbove && aboveOk) {
                        push(cx, y - 1)
                        spanAbove = true
                    } else if (spanAbove && !aboveOk) {
                        spanAbove = false
                    }
                }
                if (y < height - 1) {
                    val belowOk = canFill(idx + width)
                    if (!spanBelow && belowOk) {
                        push(cx, y + 1)
                        spanBelow = true
                    } else if (spanBelow && !belowOk) {
                        spanBelow = false
                    }
                }
            }
        }

        if (filledCount == 0) return false

        // 1px expansion into adjacent black-outline barrier pixels so anti-aliased edges show zero white halo
        for (y in 1 until height - 1) {
            val row = y * width
            for (x in 1 until width - 1) {
                val idx = row + x
                if (visited[idx]) {
                    if (barrierMask[idx - 1]) pixels[idx - 1] = fillColor
                    if (barrierMask[idx + 1]) pixels[idx + 1] = fillColor
                    if (barrierMask[idx - width]) pixels[idx - width] = fillColor
                    if (barrierMask[idx + width]) pixels[idx + width] = fillColor
                }
            }
        }

        colorBitmap.setPixels(pixels, 0, width, 0, 0, width, height)
        return true
    }

    private fun colorsMatch(c1: Int, c2: Int, tolerance: Int): Boolean {
        if (c1 == c2) return true
        val dr = abs(((c1 shr 16) and 0xFF) - ((c2 shr 16) and 0xFF))
        val dg = abs(((c1 shr 8) and 0xFF) - ((c2 shr 8) and 0xFF))
        val db = abs((c1 and 0xFF) - (c2 and 0xFF))
        return dr <= tolerance && dg <= tolerance && db <= tolerance
    }
}
