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
    WIKIMEDIA("Wikimedia Line Art"),
    PIXABAY("Pixabay Safe Search")
}

data class SearchableDrawingResult(
    val id: String,
    val title: String,
    val thumbnailUrl: String,
    val fullImageUrl: String,
    val source: SearchImageSource
)

data class WebSearchOutcome(
    val results: List<SearchableDrawingResult>,
    val activeSourceSummary: String,
    val errorMessage: String? = null
)

/**
 * 2-Tier Search Engine for Color-Fillable Drawings:
 * - Tier 1: Wikimedia Commons Line-Art Search (free, zero API key) + ColorFillabilityFilter
 * - Tier 2: Pixabay Safe Search Illustrations (optional free PIXABAY_API_KEY) + ColorFillabilityFilter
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

            // Tier 1: Wikimedia Commons Line-Art Search (always free, zero API key)
            try {
                val wikiCandidates = fetchWikimediaCandidates(query)
                val verifiedWiki = filterColorFillableCandidates(wikiCandidates, maxWanted = 12)
                if (verifiedWiki.isNotEmpty()) {
                    collected += verifiedWiki
                    usedSources += SearchImageSource.WIKIMEDIA.badgeLabel
                }
            } catch (e: CancellationException) {
                throw e
            } catch (e: Exception) {
                Log.w(TAG, "Wikimedia search failed", e)
                lastError = "Wikimedia search error: ${e.localizedMessage ?: "network error"}"
            }

            // Tier 2: Pixabay Safe Search Fallback (runs if Tier 1 returned < 6 results and key is configured)
            if (collected.size < 6 && isPixabayConfigured()) {
                try {
                    val pixabayCandidates = fetchPixabayCandidates(query)
                    val verifiedPixabay = filterColorFillableCandidates(
                        pixabayCandidates,
                        maxWanted = 12 - collected.size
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
                isPixabayConfigured() -> "No matching line art found — try another topic"
                else -> "No Wikimedia line art matched — try another topic"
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
        val queries = listOf("$query coloring page", "$query line art drawing")
        val candidates = mutableListOf<SearchableDrawingResult>()

        for (searchTerm in queries) {
            val encoded = URLEncoder.encode(searchTerm, "UTF-8")
            val url =
                "https://commons.wikimedia.org/w/api.php?action=query&generator=search&gsrnamespace=6" +
                    "&gsrsearch=$encoded&gsrlimit=18&prop=imageinfo&iiprop=url|mime|size" +
                    "&iiurlwidth=480&format=json"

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

                    val thumbUrl = info.optString("thumburl", "").trim()
                    // For SVG files, Wikimedia's thumburl is a clean rendered PNG suitable for BitmapFactory
                    val fullUrl = if (mime == "image/svg+xml") {
                        thumbUrl.replace("/480px-", "/960px-")
                    } else {
                        info.optString("url", thumbUrl).trim()
                    }
                    if (thumbUrl.isBlank() || fullUrl.isBlank()) continue

                    candidates += SearchableDrawingResult(
                        id = "wiki_${page.optInt("pageid")}",
                        title = rawTitle.ifEmpty { query.replaceFirstChar { it.uppercase() } },
                        thumbnailUrl = thumbUrl,
                        fullImageUrl = fullUrl,
                        source = SearchImageSource.WIKIMEDIA
                    )
                }
            }
            if (candidates.size >= 18) break
        }
        return candidates.distinctBy { it.id }
    }

    private fun fetchPixabayCandidates(query: String): List<SearchableDrawingResult> {
        val key = BuildConfig.PIXABAY_API_KEY.trim()
        val encoded = URLEncoder.encode("$query coloring outline", "UTF-8")
        val url =
            "https://pixabay.com/api/?key=$key&q=$encoded&image_type=illustration" +
                "&colors=white&safesearch=true&per_page=18"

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
                    source = SearchImageSource.PIXABAY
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
        val limited = candidates.take(20)
        val evaluated = limited.map { item ->
            async(Dispatchers.IO) {
                val thumb = downloadBitmapFromUrl(item.thumbnailUrl)
                if (thumb != null) {
                    val ok = ColorFillabilityFilter.isColorFillable(thumb)
                    if (!thumb.isRecycled) thumb.recycle()
                    if (ok) item else null
                } else {
                    null
                }
            }
        }.awaitAll()
        evaluated.filterNotNull().take(maxWanted)
    }
}
