package com.example.engine

import android.content.Context
import android.graphics.Bitmap
import android.graphics.BitmapFactory
import android.graphics.Canvas
import android.graphics.Color
import android.graphics.Paint
import android.graphics.Rect
import android.net.Uri
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext
import java.io.File
import java.io.FileOutputStream
import kotlin.math.min
import kotlin.math.roundToInt

/**
 * Processed line-art asset ready for crisp two-layer coloring:
 * - [outlineOverlay] is drawn ON TOP of the student's Color Layer so black lines stay razor sharp.
 * - [barrierMask] marks dark line pixels so Scanline Flood-Fill stops cleanly at drawing boundaries.
 */
data class PreparedLineArt(
    val width: Int,
    val height: Int,
    val outlineOverlay: Bitmap,
    val barrierMask: BooleanArray,
    val interiorFillMask: BooleanArray,
    val interiorPixelCount: Int
)

object LineArtProcessor {
    // 3:4 portrait aspect ratio designed to fit each of the 4 vertical smart-board lanes cleanly
    const val CANVAS_WIDTH = 600
    const val CANVAS_HEIGHT = 800

    suspend fun loadFromDrawableRes(context: Context, resId: Int): PreparedLineArt =
        withContext(Dispatchers.Default) {
            val opts = BitmapFactory.Options().apply {
                inScaled = false
            }
            val raw = BitmapFactory.decodeResource(context.resources, resId, opts)
                ?: throw IllegalStateException("Unable to decode built-in coloring template")
            try {
                buildPreparedLineArt(raw)
            } finally {
                if (!raw.isRecycled) raw.recycle()
            }
        }

    suspend fun loadFromLocalFile(filePath: String): PreparedLineArt =
        withContext(Dispatchers.Default) {
            val raw = BitmapFactory.decodeFile(filePath)
                ?: throw IllegalStateException("Unable to decode template file: $filePath")
            try {
                buildPreparedLineArt(raw)
            } finally {
                if (!raw.isRecycled) raw.recycle()
            }
        }

    /**
     * Imports any blank drawing image picked via Android Photo Picker, normalizes it onto
     * a crisp white 600x800 black-line PNG inside app internal storage, and returns the saved file.
     */
    suspend fun importUriToNormalizedTemplateFile(
        context: Context,
        uri: Uri,
        targetFile: File
    ): File = withContext(Dispatchers.IO) {
        val boundsOpts = BitmapFactory.Options().apply { inJustDecodeBounds = true }
        context.contentResolver.openInputStream(uri)?.use { stream ->
            BitmapFactory.decodeStream(stream, null, boundsOpts)
        }
        val maxDim = maxOf(boundsOpts.outWidth, boundsOpts.outHeight)
        var sampleSize = 1
        while (maxDim / sampleSize > 1600) {
            sampleSize *= 2
        }

        val decodeOpts = BitmapFactory.Options().apply {
            inSampleSize = sampleSize
            inPreferredConfig = Bitmap.Config.ARGB_8888
        }
        val raw = context.contentResolver.openInputStream(uri)?.use { stream ->
            BitmapFactory.decodeStream(stream, null, decodeOpts)
        } ?: throw IllegalArgumentException("Could not decode image from URI")

        val normalizedWhiteSheet = Bitmap.createBitmap(
            CANVAS_WIDTH,
            CANVAS_HEIGHT,
            Bitmap.Config.ARGB_8888
        )
        try {
            val prepared = buildPreparedLineArt(raw)
            val canvas = Canvas(normalizedWhiteSheet)
            canvas.drawColor(Color.WHITE)
            canvas.drawBitmap(prepared.outlineOverlay, 0f, 0f, null)
            prepared.outlineOverlay.recycle()

            targetFile.parentFile?.mkdirs()
            FileOutputStream(targetFile).use { out ->
                normalizedWhiteSheet.compress(Bitmap.CompressFormat.PNG, 100, out)
            }
            targetFile
        } finally {
            if (!raw.isRecycled) raw.recycle()
            if (!normalizedWhiteSheet.isRecycled) normalizedWhiteSheet.recycle()
        }
    }

    /**
     * Normalizes any in-memory Bitmap (from Search Image)
     * into a crisp white 600x800 black-line PNG saved to app internal storage.
     */
    suspend fun importBitmapToNormalizedTemplateFile(
        source: Bitmap,
        targetFile: File
    ): File = withContext(Dispatchers.IO) {
        val normalizedWhiteSheet = Bitmap.createBitmap(
            CANVAS_WIDTH,
            CANVAS_HEIGHT,
            Bitmap.Config.ARGB_8888
        )
        try {
            val prepared = buildPreparedLineArt(source)
            val canvas = Canvas(normalizedWhiteSheet)
            canvas.drawColor(Color.WHITE)
            canvas.drawBitmap(prepared.outlineOverlay, 0f, 0f, null)
            prepared.outlineOverlay.recycle()

            targetFile.parentFile?.mkdirs()
            FileOutputStream(targetFile).use { out ->
                normalizedWhiteSheet.compress(Bitmap.CompressFormat.PNG, 100, out)
            }
            targetFile
        } finally {
            if (!normalizedWhiteSheet.isRecycled) normalizedWhiteSheet.recycle()
        }
    }

    private fun buildPreparedLineArt(source: Bitmap): PreparedLineArt {
        val fitted = Bitmap.createBitmap(CANVAS_WIDTH, CANVAS_HEIGHT, Bitmap.Config.ARGB_8888)
        val canvas = Canvas(fitted)
        canvas.drawColor(Color.WHITE)

        // Fit with clean inner margin so outer borders never clip
        val margin = 16
        val availW = (CANVAS_WIDTH - margin * 2).toFloat()
        val availH = (CANVAS_HEIGHT - margin * 2).toFloat()
        val scale = min(availW / source.width.toFloat(), availH / source.height.toFloat())
        val dstW = (source.width * scale).roundToInt()
        val dstH = (source.height * scale).roundToInt()
        val left = (CANVAS_WIDTH - dstW) / 2
        val top = (CANVAS_HEIGHT - dstH) / 2

        val paint = Paint(Paint.ANTI_ALIAS_FLAG or Paint.FILTER_BITMAP_FLAG)
        canvas.drawBitmap(
            source,
            Rect(0, 0, source.width, source.height),
            Rect(left, top, left + dstW, top + dstH),
            paint
        )

        val total = CANVAS_WIDTH * CANVAS_HEIGHT
        val srcPixels = IntArray(total)
        fitted.getPixels(srcPixels, 0, CANVAS_WIDTH, 0, 0, CANVAS_WIDTH, CANVAS_HEIGHT)
        fitted.recycle()

        val overlayPixels = IntArray(total)
        val barrierMask = BooleanArray(total)

        // Adaptive threshold cleanup: handles downloaded coloring sheets with light gray noise or JPEG artifacts
        for (i in 0 until total) {
            val c = srcPixels[i]
            val r = (c shr 16) and 0xFF
            val g = (c shr 8) and 0xFF
            val b = c and 0xFF
            val lum = (r * 299 + g * 587 + b * 114) / 1000

            if (lum < 175) {
                barrierMask[i] = true
            }

            // Crisp dark charcoal-black ink overlay with smooth alpha edge, pure transparent on white areas
            val alpha = when {
                lum <= 95 -> 255
                lum >= 215 -> 0
                else -> ((215 - lum) * 255) / (215 - 95)
            }
            overlayPixels[i] = if (alpha > 0) {
                (alpha shl 24) or 0x0018181B
            } else {
                0x00000000
            }
        }

        val overlayBitmap = Bitmap.createBitmap(
            overlayPixels,
            CANVAS_WIDTH,
            CANVAS_HEIGHT,
            Bitmap.Config.ARGB_8888
        ).copy(Bitmap.Config.ARGB_8888, false)

        val (interiorMask, interiorCount) = computeInteriorFillMask(
            barrierMask = barrierMask,
            width = CANVAS_WIDTH,
            height = CANVAS_HEIGHT
        )

        return PreparedLineArt(
            width = CANVAS_WIDTH,
            height = CANVAS_HEIGHT,
            outlineOverlay = overlayBitmap,
            barrierMask = barrierMask,
            interiorFillMask = interiorMask,
            interiorPixelCount = interiorCount
        )
    }

    /**
     * Identifies the interior fillable pixels of a coloring page by flood-marking
     * the exterior white margin touching the 4 canvas borders.
     * Falls back to non-barrier pixels inside the ink bounding box if outlines are open.
     */
    private fun computeInteriorFillMask(
        barrierMask: BooleanArray,
        width: Int,
        height: Int
    ): Pair<BooleanArray, Int> {
        val total = width * height
        val exterior = BooleanArray(total)
        val queue = IntArray(total)
        var head = 0
        var tail = 0

        fun enqueueIfOpen(idx: Int) {
            if (!barrierMask[idx] && !exterior[idx]) {
                exterior[idx] = true
                queue[tail++] = idx
            }
        }

        // Seed BFS from all 4 canvas edges
        for (x in 0 until width) {
            enqueueIfOpen(x)
            enqueueIfOpen((height - 1) * width + x)
        }
        for (y in 0 until height) {
            enqueueIfOpen(y * width)
            enqueueIfOpen(y * width + (width - 1))
        }

        while (head < tail) {
            val cur = queue[head++]
            val x = cur % width
            val y = cur / width
            if (x > 0) enqueueIfOpen(cur - 1)
            if (x + 1 < width) enqueueIfOpen(cur + 1)
            if (y > 0) enqueueIfOpen(cur - width)
            if (y + 1 < height) enqueueIfOpen(cur + width)
        }

        val interiorMask = BooleanArray(total)
        var interiorCount = 0
        var nonBarrierTotal = 0
        var minX = width
        var maxX = 0
        var minY = height
        var maxY = 0

        for (i in 0 until total) {
            if (barrierMask[i]) {
                val x = i % width
                val y = i / width
                if (x < minX) minX = x
                if (x > maxX) maxX = x
                if (y < minY) minY = y
                if (y > maxY) maxY = y
            } else {
                nonBarrierTotal++
                if (!exterior[i]) {
                    interiorMask[i] = true
                    interiorCount++
                }
            }
        }

        // If outlines have a small gap so interior is tiny (<10% of open area), fallback to ink bounding box
        if (nonBarrierTotal > 0 && interiorCount < (nonBarrierTotal * 0.10f).toInt() && maxX > minX && maxY > minY) {
            interiorCount = 0
            for (y in minY..maxY) {
                val rowOff = y * width
                for (x in minX..maxX) {
                    val idx = rowOff + x
                    if (!barrierMask[idx]) {
                        interiorMask[idx] = true
                        interiorCount++
                    }
                }
            }
        }

        return interiorMask to interiorCount.coerceAtLeast(1)
    }
}
