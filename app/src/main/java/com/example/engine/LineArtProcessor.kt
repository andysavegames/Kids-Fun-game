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

class LowQualityImageException(message: String) : IllegalArgumentException(message)

data class FillableRegion(
    val id: Int,
    val pixelCount: Int
)

/**
 * Processed line-art asset ready for crisp two-layer coloring:
 * - [outlineOverlay] is drawn ON TOP of the student's Color Layer so black lines stay razor sharp.
 * - [barrierMask] marks dark line pixels so Scanline Flood-Fill stops cleanly at drawing boundaries.
 * - [regionIds] & [fillableRegions] segment distinct enclosed fillable shapes so completion checks
 *   never trigger "Congratulations!" while noticeable regions (eyes, spots, fins, windows) remain blank.
 */
data class PreparedLineArt(
    val width: Int,
    val height: Int,
    val outlineOverlay: Bitmap,
    val barrierMask: BooleanArray,
    val interiorFillMask: BooleanArray,
    val exteriorMask: BooleanArray,
    val interiorPixelCount: Int,
    val regionIds: IntArray,
    val fillableRegions: List<FillableRegion>
)

object LineArtProcessor {
    // 3:4 portrait aspect ratio designed to fit each of the 4 vertical smart-board lanes cleanly
    const val CANVAS_WIDTH = 600
    const val CANVAS_HEIGHT = 800
    const val MIN_IMPORT_LONG_SIDE_PX = 420
    const val MIN_IMPORT_SHORT_SIDE_PX = 300
    private const val MIN_REGION_PIXELS = 120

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
     * Imports any high-quality blank drawing image picked via Android Photo Picker, skipping
     * blurry/low-resolution images, and normalizes it onto a crisp white 600x800 black-line PNG.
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
        val origW = boundsOpts.outWidth
        val origH = boundsOpts.outHeight
        val maxDim = maxOf(origW, origH)
        val minDim = minOf(origW, origH)
        if (maxDim < MIN_IMPORT_LONG_SIDE_PX || minDim < MIN_IMPORT_SHORT_SIDE_PX) {
            throw LowQualityImageException(
                "Skipped low-quality image (${origW}x${origH}). Please choose a crisp HD drawing (${MIN_IMPORT_LONG_SIDE_PX}px+)."
            )
        }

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
     * Normalizes any verified high-quality in-memory Bitmap (from HD Clip Art Search)
     * into a crisp white 600x800 black-line PNG saved to app internal storage.
     */
    suspend fun importBitmapToNormalizedTemplateFile(
        source: Bitmap,
        targetFile: File,
        allowSmallCropped: Boolean = false
    ): File = withContext(Dispatchers.IO) {
        val maxDim = maxOf(source.width, source.height)
        val minDim = minOf(source.width, source.height)
        val minLong = if (allowSmallCropped) 160 else MIN_IMPORT_LONG_SIDE_PX
        val minShort = if (allowSmallCropped) 120 else MIN_IMPORT_SHORT_SIDE_PX
        if (maxDim < minLong || minDim < minShort) {
            throw LowQualityImageException(
                "Skipped low-quality image (${source.width}x${source.height}). Please choose a sharper drawing."
            )
        }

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

        val (interiorMask, exteriorMask, interiorCount) = computeInteriorFillMask(
            barrierMask = barrierMask,
            width = CANVAS_WIDTH,
            height = CANVAS_HEIGHT
        )

        val (regionIds, fillableRegions) = segmentFillableRegions(
            interiorMask = interiorMask,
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
            exteriorMask = exteriorMask,
            interiorPixelCount = interiorCount,
            regionIds = regionIds,
            fillableRegions = fillableRegions
        )
    }

    /**
     * Segments all distinct connected enclosed regions inside [interiorMask] so every visible shape
     * (eyes, spots, spikes, windows, fins) is tracked independently for accurate completion checks.
     */
    private fun segmentFillableRegions(
        interiorMask: BooleanArray,
        barrierMask: BooleanArray,
        width: Int,
        height: Int
    ): Pair<IntArray, List<FillableRegion>> {
        val total = width * height
        val regionIds = IntArray(total) { -1 }
        val visited = BooleanArray(total)
        val queue = IntArray(total)
        val regions = mutableListOf<FillableRegion>()

        for (seed in 0 until total) {
            if (!interiorMask[seed] || barrierMask[seed] || visited[seed]) continue
            var head = 0
            var tail = 0
            visited[seed] = true
            queue[tail++] = seed

            while (head < tail) {
                val cur = queue[head++]
                val x = cur % width
                val y = cur / width
                if (x > 0) {
                    val n = cur - 1
                    if (interiorMask[n] && !barrierMask[n] && !visited[n]) {
                        visited[n] = true
                        queue[tail++] = n
                    }
                }
                if (x + 1 < width) {
                    val n = cur + 1
                    if (interiorMask[n] && !barrierMask[n] && !visited[n]) {
                        visited[n] = true
                        queue[tail++] = n
                    }
                }
                if (y > 0) {
                    val n = cur - width
                    if (interiorMask[n] && !barrierMask[n] && !visited[n]) {
                        visited[n] = true
                        queue[tail++] = n
                    }
                }
                if (y + 1 < height) {
                    val n = cur + width
                    if (interiorMask[n] && !barrierMask[n] && !visited[n]) {
                        visited[n] = true
                        queue[tail++] = n
                    }
                }
            }

            if (tail >= MIN_REGION_PIXELS) {
                val regionId = regions.size
                for (i in 0 until tail) {
                    regionIds[queue[i]] = regionId
                }
                regions.add(FillableRegion(id = regionId, pixelCount = tail))
            }
        }
        return regionIds to regions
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
    ): Triple<BooleanArray, BooleanArray, Int> {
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

        return Triple(interiorMask, exterior, interiorCount.coerceAtLeast(1))
    }

    /**
     * Generates a cheerfully colored Reference Color Preview bitmap for any PreparedLineArt
     * by flooding each distinct enclosed interior region with a kid-friendly palette color.
     */
    suspend fun buildColoredReferencePreview(art: PreparedLineArt): Bitmap =
        withContext(Dispatchers.Default) {
            val w = art.width
            val h = art.height
            val total = w * h
            val visited = BooleanArray(total)
            val pixels = IntArray(total) { Color.WHITE }
            val palette = intArrayOf(
                0xFFEF4444.toInt(),
                0xFF38BDF8.toInt(),
                0xFF22C55E.toInt(),
                0xFFFACC15.toInt(),
                0xFFF97316.toInt(),
                0xFFA855F7.toInt(),
                0xFFEC4899.toInt(),
                0xFF14B8A6.toInt()
            )
            val queue = IntArray(total)
            var colorIdx = 0

            for (seed in 0 until total) {
                if (!art.interiorFillMask[seed] || art.barrierMask[seed] || visited[seed]) continue
                var head = 0
                var tail = 0
                visited[seed] = true
                queue[tail++] = seed
                val fillCol = palette[colorIdx % palette.size]

                while (head < tail) {
                    val cur = queue[head++]
                    pixels[cur] = fillCol
                    val x = cur % w
                    val y = cur / w
                    if (x > 0) {
                        val n = cur - 1
                        if (art.interiorFillMask[n] && !art.barrierMask[n] && !visited[n]) {
                            visited[n] = true
                            queue[tail++] = n
                        }
                    }
                    if (x + 1 < w) {
                        val n = cur + 1
                        if (art.interiorFillMask[n] && !art.barrierMask[n] && !visited[n]) {
                            visited[n] = true
                            queue[tail++] = n
                        }
                    }
                    if (y > 0) {
                        val n = cur - w
                        if (art.interiorFillMask[n] && !art.barrierMask[n] && !visited[n]) {
                            visited[n] = true
                            queue[tail++] = n
                        }
                    }
                    if (y + 1 < h) {
                        val n = cur + w
                        if (art.interiorFillMask[n] && !art.barrierMask[n] && !visited[n]) {
                            visited[n] = true
                            queue[tail++] = n
                        }
                    }
                }
                if (tail > 80) colorIdx++
            }

            val base = Bitmap.createBitmap(w, h, Bitmap.Config.ARGB_8888)
            base.setPixels(pixels, 0, w, 0, 0, w, h)
            val canvas = Canvas(base)
            if (!art.outlineOverlay.isRecycled) {
                canvas.drawBitmap(art.outlineOverlay, 0f, 0f, null)
            }
            val scaled = Bitmap.createScaledBitmap(base, w / 2, h / 2, true)
            base.recycle()
            scaled
        }
}
