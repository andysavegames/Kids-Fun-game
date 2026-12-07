package com.example.search

import android.graphics.Bitmap
import android.graphics.BitmapFactory
import android.util.Log
import com.example.BuildConfig
import kotlinx.coroutines.CancellationException
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.async
import kotlinx.coroutines.awaitAll
import kotlinx.coroutines.coroutineScope
import kotlinx.coroutines.withContext
import okhttp3.OkHttpClient
import okhttp3.Request
import org.json.JSONObject
import java.net.URLEncoder
import java.util.concurrent.TimeUnit

private const val TAG = "ColoringSearchRepo"

enum class SearchImageSource(val badgeLabel: String) {
    WIKIMEDIA("Wikimedia HD Clip Art"),
    OPENVERSE("Openverse HD Clip Art"),
    PIXABAY("Pixabay HD Search")
}

data class SearchableDrawingResult(
    val id: String,
    val title: String,
    val thumbnailUrl: String,
    val fullImageUrl: String,
    val source: SearchImageSource,
    val resolutionLabel: String = "HD",
    val originalWidth: Int = 0,
    val originalHeight: Int = 0,
    val isVector: Boolean = false,
    val previewBitmap: Bitmap? = null
)

data class WebSearchOutcome(
    val results: List<SearchableDrawingResult>,
    val activeSourceSummary: String,
    val errorMessage: String? = null
)

/**
 * Multi-Source Free HD Clip Art Search Engine (Zero API Key Required):
 * - Source 1: Wikimedia Commons HD & SVG Clip Art (SVGs rendered at 1200px HD; rasters strictly >= 600px)
 * - Source 2: Openverse Creative Commons Illustrations (openly licensed HD clip art outlines >= 600px)
 * - Optional Source 3: Pixabay Safe Search Illustrations (if PIXABAY_API_KEY is configured)
 *
 * Every candidate is verified for HD resolution, clean white paper background, dark outlines,
 * and low mid-gray blur via [ColorFillabilityFilter]. Low-quality images are skipped automatically.
 */
class ColoringSearchRepository {

    private val client = OkHttpClient.Builder()
        .connectTimeout(15, TimeUnit.SECONDS)
        .readTimeout(25, TimeUnit.SECONDS)
        .followRedirects(true)
        .build()

    fun isPixabayConfigured(): Boolean {
        val key = BuildConfig.PIXABAY_API_KEY.trim()
        return key.isNotEmpty() && key != "MY_PIXABAY_API_KEY"
    }

    suspend fun searchColorFillableDrawings(rawQuery: String): WebSearchOutcome =
        withContext(Dispatchers.IO) {
            val query = rawQuery.trim()
            if (query.isEmpty()) {
                return@withContext WebSearchOutcome(emptyList(), "")
            }

            val collected = mutableListOf<SearchableDrawingResult>()
            val usedSources = mutableListOf<String>()
            var lastError: String? = null

            // Fetch Wikimedia HD/SVG and Openverse Free HD Clip Art concurrently (zero API key)
            val (wikiCandidates, openverseCandidates) = coroutineScope {
                val wikiDeferred = async {
                    try {
                        fetchWikimediaCandidates(query)
                    } catch (e: CancellationException) {
                        throw e
                    } catch (e: Exception) {
                        Log.w(TAG, "Wikimedia HD search failed", e)
                        lastError = "Search error: ${e.localizedMessage ?: "network issue"}"
                        emptyList()
                    }
                }
                val openverseDeferred = async {
                    try {
                        fetchOpenverseCandidates(query)
                    } catch (e: CancellationException) {
                        throw e
                    } catch (e: Exception) {
                        Log.w(TAG, "Openverse HD search failed", e)
                        emptyList()
                    }
                }
                wikiDeferred.await() to openverseDeferred.await()
            }

            val combinedPrimary = (wikiCandidates + openverseCandidates)
                .distinctBy { it.fullImageUrl }
                .sortedWith(
                    compareByDescending<SearchableDrawingResult> { it.isVector }
                        .thenByDescending { maxOf(it.originalWidth, it.originalHeight) }
                )

            val verifiedPrimary = filterColorFillableCandidates(combinedPrimary, maxWanted = 18)
            if (verifiedPrimary.isNotEmpty()) {
                collected += verifiedPrimary
                if (verifiedPrimary.any { it.source == SearchImageSource.WIKIMEDIA }) {
                    usedSources += SearchImageSource.WIKIMEDIA.badgeLabel
                }
                if (verifiedPrimary.any { it.source == SearchImageSource.OPENVERSE }) {
                    usedSources += SearchImageSource.OPENVERSE.badgeLabel
                }
            }

            // Optional Pixabay HD fallback if fewer than 10 results and key is configured
            if (collected.size < 10 && isPixabayConfigured()) {
                try {
                    val pixabayCandidates = fetchPixabayCandidates(query)
                    val verifiedPixabay = filterColorFillableCandidates(
                        pixabayCandidates,
                        maxWanted = 18 - collected.size
                    )
                    if (verifiedPixabay.isNotEmpty()) {
                        collected += verifiedPixabay
                        usedSources += SearchImageSource.PIXABAY.badgeLabel
                    }
                } catch (e: CancellationException) {
                    throw e
                } catch (e: Exception) {
                    Log.w(TAG, "Pixabay search failed", e)
                    if (collected.isEmpty()) {
                        lastError = "Pixabay search error: ${e.localizedMessage ?: "network error"}"
                    }
                }
            }

            val summary = when {
                usedSources.isNotEmpty() -> usedSources.joinToString(" + ")
                else -> "No HD color-fillable clip art matched — try another topic"
            }

            WebSearchOutcome(
                results = collected.distinctBy { it.fullImageUrl },
                activeSourceSummary = summary,
                errorMessage = if (collected.isEmpty()) lastError else null
            )
        }

    suspend fun downloadBitmapFromUrl(url: String): Bitmap? = withContext(Dispatchers.IO) {
        try {
            val request = Request.Builder()
                .url(url)
                .header("User-Agent", "DrawableKidsArtApp/1.0 (https://github.com/andysavegames/Kids-Fun-game)")
                .build()

            client.newCall(request).execute().use { response ->
                if (!response.isSuccessful) return@withContext null
                val bytes = response.body?.bytes() ?: return@withContext null
                val bounds = BitmapFactory.Options().apply { inJustDecodeBounds = true }
                BitmapFactory.decodeByteArray(bytes, 0, bytes.size, bounds)
                val maxDim = maxOf(bounds.outWidth, bounds.outHeight)
                if (maxDim <= 0) return@withContext null
                var sample = 1
                while (maxDim / sample > 1400) sample *= 2
                val opts = BitmapFactory.Options().apply {
                    inSampleSize = sample
                    inPreferredConfig = Bitmap.Config.ARGB_8888
                }
                BitmapFactory.decodeByteArray(bytes, 0, bytes.size, opts)
            }
        } catch (e: CancellationException) {
            throw e
        } catch (e: Exception) {
            Log.w(TAG, "Failed downloading bitmap from $url", e)
            null
        }
    }

    private fun fetchWikimediaCandidates(query: String): List<SearchableDrawingResult> {
        val queries = listOf(
            "$query clipart filetype:svg",
            "$query coloring page",
            "$query line art drawing"
        )
        val candidates = mutableListOf<SearchableDrawingResult>()

        for (searchTerm in queries) {
            val encoded = URLEncoder.encode(searchTerm, "UTF-8")
            val url =
                "https://commons.wikimedia.org/w/api.php?action=query&generator=search&gsrnamespace=6" +
                    "&gsrsearch=$encoded&gsrlimit=18&prop=imageinfo&iiprop=url|mime|size" +
                    "&iiurlwidth=520&format=json"

            val request = Request.Builder()
                .url(url)
                .header("User-Agent", "DrawableKidsArtApp/1.0 (https://github.com/andysavegames/Kids-Fun-game)")
                .build()

            client.newCall(request).execute().use { response ->
                if (!response.isSuccessful) return@use
                val body = response.body?.string().orEmpty()
                if (body.isBlank()) return@use
                val root = JSONObject(body)
                val pages = root.optJSONObject("query")?.optJSONObject("pages") ?: return@use
                val keys = pages.keys()
                while (keys.hasNext()) {
                    val page = pages.optJSONObject(keys.next()) ?: continue
                    val rawTitle = page.optString("title", "Drawing")
                        .removePrefix("File:")
                        .substringBeforeLast(".")
                        .replace("_", " ")
                        .trim()
                    val info = page.optJSONArray("imageinfo")?.optJSONObject(0) ?: continue
                    val mime = info.optString("mime", "").lowercase()
                    if (mime !in setOf("image/png", "image/jpeg", "image/svg+xml")) continue

                    val origW = info.optInt("width", 0)
                    val origH = info.optInt("height", 0)
                    val isSvg = mime == "image/svg+xml"

                    // Strictly skip low-resolution raster images (< 600px long side or < 450px short side)
                    if (!isSvg) {
                        val longSide = maxOf(origW, origH)
                        val shortSide = minOf(origW, origH)
                        if (longSide < ColorFillabilityFilter.MIN_DECLARED_LONG_SIDE_PX ||
                            shortSide < ColorFillabilityFilter.MIN_DECLARED_SHORT_SIDE_PX
                        ) {
                            continue
                        }
                    }

                    val thumbUrl = info.optString("thumburl", "").trim()
                    // For SVG files, request Wikimedia's crisp 1200px HD rasterization
                    val fullUrl = if (isSvg) {
                        thumbUrl.replace("/520px-", "/1200px-")
                    } else {
                        info.optString("url", thumbUrl).trim()
                    }
                    if (thumbUrl.isBlank() || fullUrl.isBlank()) continue

                    val resLabel = if (isSvg) "HD Vector" else "HD"

                    candidates += SearchableDrawingResult(
                        id = "wiki_${page.optInt("pageid")}",
                        title = rawTitle.ifEmpty { query.replaceFirstChar { it.uppercase() } },
                        thumbnailUrl = thumbUrl,
                        fullImageUrl = fullUrl,
                        source = SearchImageSource.WIKIMEDIA,
                        resolutionLabel = resLabel,
                        originalWidth = if (isSvg) 1200 else origW,
                        originalHeight = if (isSvg) 1200 else origH,
                        isVector = isSvg
                    )
                }
            }
            if (candidates.size >= 22) break
        }
        return candidates.distinctBy { it.id }
    }

    private fun fetchOpenverseCandidates(query: String): List<SearchableDrawingResult> {
        val searchTerms = listOf(
            "$query clipart outline",
            "$query coloring page"
        )
        val candidates = mutableListOf<SearchableDrawingResult>()

        for (term in searchTerms) {
            val encoded = URLEncoder.encode(term, "UTF-8")
            val url =
                "https://api.openverse.org/v1/images/?q=$encoded&category=illustration" +
                    "&mature=false&size=medium,large&page_size=20"

            val request = Request.Builder()
                .url(url)
                .header("User-Agent", "DrawableKidsArtApp/1.0 (https://github.com/andysavegames/Kids-Fun-game)")
                .header("Accept", "application/json")
                .build()

            client.newCall(request).execute().use { response ->
                if (!response.isSuccessful) return@use
                val body = response.body?.string().orEmpty()
                if (body.isBlank()) return@use
                val results = JSONObject(body).optJSONArray("results") ?: return@use
                for (i in 0 until results.length()) {
                    val item = results.optJSONObject(i) ?: continue
                    val id = item.optString("id", "").trim()
                    val fullUrl = item.optString("url", "").trim()
                    val thumbUrl = item.optString("thumbnail", fullUrl).trim().ifBlank { fullUrl }
                    if (id.isBlank() || fullUrl.isBlank() || thumbUrl.isBlank()) continue

                    // BitmapFactory cannot decode raw SVG XML directly — skip raw .svg full URLs from Openverse
                    if (fullUrl.substringBefore("?").lowercase().endsWith(".svg")) continue

                    val origW = item.optInt("width", 0)
                    val origH = item.optInt("height", 0)
                    if (origW > 0 && origH > 0) {
                        val longSide = maxOf(origW, origH)
                        val shortSide = minOf(origW, origH)
                        if (longSide < ColorFillabilityFilter.MIN_DECLARED_LONG_SIDE_PX ||
                            shortSide < ColorFillabilityFilter.MIN_DECLARED_SHORT_SIDE_PX
                        ) {
                            continue
                        }
                    }

                    val rawTitle = item.optString("title", "")
                        .substringBeforeLast(".")
                        .replace("_", " ")
                        .trim()
                        .ifBlank { query.replaceFirstChar { it.uppercase() } }

                    candidates += SearchableDrawingResult(
                        id = "openverse_$id",
                        title = rawTitle,
                        thumbnailUrl = thumbUrl,
                        fullImageUrl = fullUrl,
                        source = SearchImageSource.OPENVERSE,
                        resolutionLabel = "HD",
                        originalWidth = origW,
                        originalHeight = origH,
                        isVector = false
                    )
                }
            }
            if (candidates.size >= 18) break
        }
        return candidates.distinctBy { it.id }
    }

    private fun fetchPixabayCandidates(query: String): List<SearchableDrawingResult> {
        val key = BuildConfig.PIXABAY_API_KEY.trim()
        val encoded = URLEncoder.encode("$query clipart coloring outline", "UTF-8")
        val url =
            "https://pixabay.com/api/?key=$key&q=$encoded&image_type=illustration" +
                "&colors=white&safesearch=true&min_width=600&min_height=450&per_page=18"

        val request = Request.Builder()
            .url(url)
            .header("User-Agent", "DrawableKidsArtApp/1.0")
            .build()

        val candidates = mutableListOf<SearchableDrawingResult>()
        client.newCall(request).execute().use { response ->
            if (!response.isSuccessful) return emptyList()
            val body = response.body?.string().orEmpty()
            if (body.isBlank()) return emptyList()
            val hits = JSONObject(body).optJSONArray("hits") ?: return emptyList()
            for (i in 0 until hits.length()) {
                val hit = hits.optJSONObject(i) ?: continue
                val id = hit.optLong("id")
                val origW = hit.optInt("imageWidth", 0)
                val origH = hit.optInt("imageHeight", 0)
                if (origW > 0 && origH > 0 &&
                    (maxOf(origW, origH) < ColorFillabilityFilter.MIN_DECLARED_LONG_SIDE_PX ||
                        minOf(origW, origH) < ColorFillabilityFilter.MIN_DECLARED_SHORT_SIDE_PX)
                ) {
                    continue
                }
                val tags = hit.optString("tags", query)
                    .split(",")
                    .firstOrNull()
                    ?.trim()
                    ?.replaceFirstChar { it.uppercase() }
                    ?: query
                val preview = hit.optString("webformatURL", "").trim()
                val full = hit.optString("largeImageURL", preview).trim()
                if (preview.isBlank() || full.isBlank()) continue

                candidates += SearchableDrawingResult(
                    id = "pixabay_$id",
                    title = tags,
                    thumbnailUrl = preview,
                    fullImageUrl = full,
                    source = SearchImageSource.PIXABAY,
                    resolutionLabel = "HD",
                    originalWidth = origW,
                    originalHeight = origH
                )
            }
        }
        return candidates
    }

    private suspend fun filterColorFillableCandidates(
        candidates: List<SearchableDrawingResult>,
        maxWanted: Int
    ): List<SearchableDrawingResult> = coroutineScope {
        if (candidates.isEmpty() || maxWanted <= 0) return@coroutineScope emptyList()
        val limited = candidates.take(28)
        val evaluated = limited.map { item ->
            async(Dispatchers.IO) {
                val thumb = downloadBitmapFromUrl(item.thumbnailUrl)
                if (thumb != null) {
                    val ok = ColorFillabilityFilter.isHighQualityColorFillable(
                        source = thumb,
                        declaredMaxSide = maxOf(item.originalWidth, item.originalHeight),
                        declaredMinSide = minOf(item.originalWidth, item.originalHeight),
                        isVector = item.isVector
                    )
                    if (ok) {
                        val preview = scaleDownPreview(thumb, maxSide = 320)
                        if (preview !== thumb && !thumb.isRecycled) thumb.recycle()
                        item.copy(previewBitmap = preview)
                    } else {
                        if (!thumb.isRecycled) thumb.recycle()
                        null
                    }
                } else {
                    null
                }
            }
        }.awaitAll()
        val passing = evaluated.filterNotNull()
        val kept = passing.take(maxWanted)
        passing.drop(maxWanted).forEach { extra ->
            extra.previewBitmap?.let { if (!it.isRecycled) it.recycle() }
        }
        kept
    }

    private fun scaleDownPreview(source: Bitmap, maxSide: Int): Bitmap {
        val w = source.width
        val h = source.height
        if (w <= maxSide && h <= maxSide) return source
        val scale = maxSide.toFloat() / maxOf(w, h).toFloat()
        val nw = (w * scale).toInt().coerceAtLeast(1)
        val nh = (h * scale).toInt().coerceAtLeast(1)
        return Bitmap.createScaledBitmap(source, nw, nh, true)
    }
}
