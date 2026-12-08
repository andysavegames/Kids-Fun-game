package com.example.bundles

import android.content.Context
import android.graphics.Bitmap
import android.graphics.BitmapFactory
import com.example.data.ColoringTemplateEntity
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext
import okhttp3.OkHttpClient
import okhttp3.Request
import org.json.JSONArray
import org.json.JSONObject
import java.io.File
import java.io.FileOutputStream
import java.util.concurrent.TimeUnit

/**
 * Fetches prebuilt GitHub drawing bundle catalogs (`color-fill-bundle-1` .. `color-fill-bundle-6`
 * plus any future bundles pushed to `bundles/catalog.json`) from
 * `https://raw.githubusercontent.com/andysavegames/Kids-Fun-game/main/bundles/catalog.json`,
 * and downloads all bundle PNGs cleanly into local app storage.
 *
 * Includes built-in offline fallbacks for Bundles 1 through 6 (350 classroom drawings total)
 * so teachers can install and use every pack immediately even when offline or before
 * pushing the `bundles/` directory to GitHub.
 */
object GitHubBundleManager {

    const val BUNDLE_1_ID = "color-fill-bundle-1"
    const val GITHUB_OWNER = "andysavegames"
    const val GITHUB_REPO = "Kids-Fun-game"
    private const val RAW_BUNDLES_BASE =
        "https://raw.githubusercontent.com/$GITHUB_OWNER/$GITHUB_REPO/main/bundles"
    const val CATALOG_URL = "$RAW_BUNDLES_BASE/catalog.json"

    private val offlinePreviewIdsByBundle = mapOf(
        "color-fill-bundle-1" to listOf("b1_001", "b1_011", "b1_031", "b1_061"),
        "color-fill-bundle-2" to listOf("b2_001", "b2_011", "b2_021", "b2_031"),
        "color-fill-bundle-3" to listOf("b3_001", "b3_002", "b3_028", "b3_044"),
        "color-fill-bundle-4" to listOf("b4_001", "b4_011", "b4_021", "b4_032"),
        "color-fill-bundle-5" to listOf("b5_001", "b5_011", "b5_021", "b5_041"),
        "color-fill-bundle-6" to listOf("b6_001", "b6_011", "b6_021", "b6_031"),
        "color-fill-bundle-7" to listOf("b7_001", "b7_003", "b7_059", "b7_077"),
        "color-fill-bundle-8" to listOf("b8_001", "b8_011", "b8_031", "b8_041"),
        "color-fill-bundle-9" to listOf("b9_001", "b9_021", "b9_031", "b9_051"),
        "color-fill-bundle-10" to listOf("b10_001", "b10_031", "b10_061", "b10_081"),
        "color-fill-bundle-11" to listOf("b11_001", "b11_021", "b11_061", "b11_091")
    )

    private val folderByBundleId = mapOf(
        "color-fill-bundle-1" to "bundle-1",
        "color-fill-bundle-2" to "bundle-2",
        "color-fill-bundle-3" to "bundle-3",
        "color-fill-bundle-4" to "bundle-4",
        "color-fill-bundle-5" to "bundle-5",
        "color-fill-bundle-6" to "bundle-6",
        "color-fill-bundle-7" to "bundle-7",
        "color-fill-bundle-8" to "bundle-8",
        "color-fill-bundle-9" to "bundle-9",
        "color-fill-bundle-10" to "bundle-10",
        "color-fill-bundle-11" to "bundle-11"
    )

    private val client: OkHttpClient by lazy {
        OkHttpClient.Builder()
            .connectTimeout(10, TimeUnit.SECONDS)
            .readTimeout(15, TimeUnit.SECONDS)
            .followRedirects(true)
            .build()
    }

    fun builtInFallbackCatalog(): List<RemoteBundleInfo> = listOf(
        RemoteBundleInfo(
            id = "color-fill-bundle-1",
            title = "Color Fill Bundle 1",
            subtitle = "100 Classroom Drawings • 10 Themes",
            description = "Animals, Dinosaurs, Vehicles, Space, Ocean, Nature, Castles, Food, Robots & Toys, Sports & Music. Works in Fill the Color, Color by Number, Speed Color & Trace!",
            itemCount = 100,
            version = 1,
            manifestUrl = "$RAW_BUNDLES_BASE/bundle-1/manifest.json",
            previewUrls = listOf(
                "$RAW_BUNDLES_BASE/bundle-1/images/b1_001.png",
                "$RAW_BUNDLES_BASE/bundle-1/images/b1_011.png",
                "$RAW_BUNDLES_BASE/bundle-1/images/b1_031.png",
                "$RAW_BUNDLES_BASE/bundle-1/images/b1_061.png"
            ),
            offlinePreviewIds = offlinePreviewIdsByBundle["color-fill-bundle-1"].orEmpty()
        ),
        RemoteBundleInfo(
            id = "color-fill-bundle-2",
            title = "Color Fill Bundle 2: Festivals & Holidays",
            subtitle = "50 Festive Drawings • 5 Themes",
            description = "Diwali & Lights, Christmas & Winter, Birthday & Party, Spring & Easter, and Halloween Costumes! Usable across Fill the Color, Color by Number, Speed Color & Trace.",
            itemCount = 50,
            version = 1,
            manifestUrl = "$RAW_BUNDLES_BASE/bundle-2/manifest.json",
            previewUrls = listOf(
                "$RAW_BUNDLES_BASE/bundle-2/images/b2_001.png",
                "$RAW_BUNDLES_BASE/bundle-2/images/b2_011.png",
                "$RAW_BUNDLES_BASE/bundle-2/images/b2_021.png",
                "$RAW_BUNDLES_BASE/bundle-2/images/b2_031.png"
            ),
            offlinePreviewIds = offlinePreviewIdsByBundle["color-fill-bundle-2"].orEmpty()
        ),
        RemoteBundleInfo(
            id = "color-fill-bundle-3",
            title = "Color Fill Bundle 3: ABC & 123 Learning",
            subtitle = "50 Classroom Drawings • A–Z, 0–9, Shapes & School",
            description = "Complete Alphabet A–Z, Numbers 0–9 with counting dots, Geometric Shape Buddies, and School Classroom objects for Classes 1–5!",
            itemCount = 50,
            version = 1,
            manifestUrl = "$RAW_BUNDLES_BASE/bundle-3/manifest.json",
            previewUrls = listOf(
                "$RAW_BUNDLES_BASE/bundle-3/images/b3_001.png",
                "$RAW_BUNDLES_BASE/bundle-3/images/b3_002.png",
                "$RAW_BUNDLES_BASE/bundle-3/images/b3_028.png",
                "$RAW_BUNDLES_BASE/bundle-3/images/b3_044.png"
            ),
            offlinePreviewIds = offlinePreviewIdsByBundle["color-fill-bundle-3"].orEmpty()
        ),
        RemoteBundleInfo(
            id = "color-fill-bundle-4",
            title = "Color Fill Bundle 4: Fairy Tales & Fantasy",
            subtitle = "50 Magical Drawings • 5 Themes",
            description = "Unicorns & Ponies, Dragons & Knights, Mermaids & Sea Magic, Fairies & Magic, and Royal Castles! Ready for all split-screen art games.",
            itemCount = 50,
            version = 1,
            manifestUrl = "$RAW_BUNDLES_BASE/bundle-4/manifest.json",
            previewUrls = listOf(
                "$RAW_BUNDLES_BASE/bundle-4/images/b4_001.png",
                "$RAW_BUNDLES_BASE/bundle-4/images/b4_011.png",
                "$RAW_BUNDLES_BASE/bundle-4/images/b4_021.png",
                "$RAW_BUNDLES_BASE/bundle-4/images/b4_032.png"
            ),
            offlinePreviewIds = offlinePreviewIdsByBundle["color-fill-bundle-4"].orEmpty()
        ),
        RemoteBundleInfo(
            id = "color-fill-bundle-5",
            title = "Color Fill Bundle 5: Animals & Farm Friends",
            subtitle = "50 Cute Animal Drawings • 5 Themes",
            description = "Farmyard Animals, Pets & Babies, Jungle & Safari, Arctic & Forest, and Garden Bugs! Bold outlines made for classroom smart-boards.",
            itemCount = 50,
            version = 1,
            manifestUrl = "$RAW_BUNDLES_BASE/bundle-5/manifest.json",
            previewUrls = listOf(
                "$RAW_BUNDLES_BASE/bundle-5/images/b5_001.png",
                "$RAW_BUNDLES_BASE/bundle-5/images/b5_011.png",
                "$RAW_BUNDLES_BASE/bundle-5/images/b5_021.png",
                "$RAW_BUNDLES_BASE/bundle-5/images/b5_041.png"
            ),
            offlinePreviewIds = offlinePreviewIdsByBundle["color-fill-bundle-5"].orEmpty()
        ),
        RemoteBundleInfo(
            id = "color-fill-bundle-6",
            title = "Color Fill Bundle 6: World, Vehicles & Jobs",
            subtitle = "50 Explorer Drawings • 5 Themes",
            description = "World Landmarks, Rescue & City Vehicles, Air & Sea Travel, Community Helpers, and Houses Around the World!",
            itemCount = 50,
            version = 1,
            manifestUrl = "$RAW_BUNDLES_BASE/bundle-6/manifest.json",
            previewUrls = listOf(
                "$RAW_BUNDLES_BASE/bundle-6/images/b6_001.png",
                "$RAW_BUNDLES_BASE/bundle-6/images/b6_011.png",
                "$RAW_BUNDLES_BASE/bundle-6/images/b6_021.png",
                "$RAW_BUNDLES_BASE/bundle-6/images/b6_031.png"
            ),
            offlinePreviewIds = offlinePreviewIdsByBundle["color-fill-bundle-6"].orEmpty()
        ),
        RemoteBundleInfo(
            id = "color-fill-bundle-7",
            title = "Color Fill Bundle 7: Sea Creatures (100 Species)",
            subtitle = "100 Truly Unique Marine Species • Complete Ocean Collection",
            description = "Complete 100-species ocean encyclopedia — Clownfish, Blue Whale, Hammerhead Shark, Octopus, Sea Turtle, Seahorse, Manta Ray, Narwhal, Jellyfish, Lobster, Pufferfish, Anglerfish, Humpback & Sperm Whales, Whale Shark, Thresher & Goblin Sharks, Dumbo Octopus, Cuttlefish, Sailfish, Electric Eel, Fiddler & Yeti Crabs, Mantis Shrimp, Albatross & 75 more!",
            itemCount = 100,
            version = 3,
            manifestUrl = "$RAW_BUNDLES_BASE/bundle-7/manifest.json",
            previewUrls = listOf(
                "$RAW_BUNDLES_BASE/bundle-7/images/b7_001.png",
                "$RAW_BUNDLES_BASE/bundle-7/images/b7_003.png",
                "$RAW_BUNDLES_BASE/bundle-7/images/b7_059.png",
                "$RAW_BUNDLES_BASE/bundle-7/images/b7_077.png"
            ),
            offlinePreviewIds = offlinePreviewIdsByBundle["color-fill-bundle-7"].orEmpty()
        ),
        RemoteBundleInfo(
            id = "color-fill-bundle-8",
            title = "Color Fill Bundle 8: Outer Space & Sci-Fi Explorers",
            subtitle = "100 Truly Unique Cosmic Drawings • 10 Space Themes",
            description = "100 completely unique cosmic & sci-fi coloring pages — Apollo Rockets, Space Shuttle, Mars Rover, Ringed Saturn, Earth, Astronauts, Space Pets, Friendly Aliens, UFOs, Space Stations, Robots & Mechs, Galaxies, Black Holes, Moon Biodomes, and Sci-Fi Gadgets! Zero repeats.",
            itemCount = 100,
            version = 2,
            manifestUrl = "$RAW_BUNDLES_BASE/bundle-8/manifest.json",
            previewUrls = listOf(
                "$RAW_BUNDLES_BASE/bundle-8/images/b8_001.png",
                "$RAW_BUNDLES_BASE/bundle-8/images/b8_011.png",
                "$RAW_BUNDLES_BASE/bundle-8/images/b8_031.png",
                "$RAW_BUNDLES_BASE/bundle-8/images/b8_041.png"
            ),
            offlinePreviewIds = offlinePreviewIdsByBundle["color-fill-bundle-8"].orEmpty()
        ),
        RemoteBundleInfo(
            id = "color-fill-bundle-9",
            title = "Color Fill Bundle 9: Yummy Food, Baking & Kitchen",
            subtitle = "100 Truly Unique Tasty Drawings • 10 Food Themes",
            description = "100 completely unique food, baking & kitchen coloring pages — Crisp Apples, Pineapples, Garden Vegetables, Cupcakes & Birthday Cakes, Ice Cream & Sweets, Pancakes & Breakfast, Pepperoni Pizza & Pasta, Burgers, Ramen & Tacos, Boba & Smoothies, Baking Mixers, and Picnic Treats! Zero repeats.",
            itemCount = 100,
            version = 2,
            manifestUrl = "$RAW_BUNDLES_BASE/bundle-9/manifest.json",
            previewUrls = listOf(
                "$RAW_BUNDLES_BASE/bundle-9/images/b9_001.png",
                "$RAW_BUNDLES_BASE/bundle-9/images/b9_021.png",
                "$RAW_BUNDLES_BASE/bundle-9/images/b9_031.png",
                "$RAW_BUNDLES_BASE/bundle-9/images/b9_051.png"
            ),
            offlinePreviewIds = offlinePreviewIdsByBundle["color-fill-bundle-9"].orEmpty()
        ),
        RemoteBundleInfo(
            id = "color-fill-bundle-10",
            title = "Color Fill Bundle 10: Mandalas, Patterns & Nature Art",
            subtitle = "100 Truly Unique Pattern Drawings • 10 Art Themes",
            description = "100 completely unique mandalas, geometric tiles & nature art coloring pages — Lotus & Rose Mandalas, Sun & Moon Wheels, Moroccan & Honeycomb Tiles, Butterfly Symmetry, Botanical Leaves, Great Ocean Waves, Diwali Rangoli, Stained Glass Windows, Patterned Animal Portraits, and Zen Doodles! Zero repeats.",
            itemCount = 100,
            version = 2,
            manifestUrl = "$RAW_BUNDLES_BASE/bundle-10/manifest.json",
            previewUrls = listOf(
                "$RAW_BUNDLES_BASE/bundle-10/images/b10_001.png",
                "$RAW_BUNDLES_BASE/bundle-10/images/b10_031.png",
                "$RAW_BUNDLES_BASE/bundle-10/images/b10_061.png",
                "$RAW_BUNDLES_BASE/bundle-10/images/b10_081.png"
            ),
            offlinePreviewIds = offlinePreviewIdsByBundle["color-fill-bundle-10"].orEmpty()
        ),
        RemoteBundleInfo(
            id = "color-fill-bundle-11",
            title = "Color Fill Bundle 11: Superheroes, Sports & Music Stars",
            subtitle = "100 Truly Unique Action Drawings • 10 Active Themes",
            description = "100 completely unique superhero, sports & music star coloring pages — Flying Kid Heroes, Captain Star Shield, Cricket Bats & Soccer Goals, Basketball & Tennis, Bicycles & Skates, Swimming & Gymnastics, Electric Guitars, Drum Kits, Disco & DJ Gear, and Champion Trophies! Zero repeats.",
            itemCount = 100,
            version = 2,
            manifestUrl = "$RAW_BUNDLES_BASE/bundle-11/manifest.json",
            previewUrls = listOf(
                "$RAW_BUNDLES_BASE/bundle-11/images/b11_001.png",
                "$RAW_BUNDLES_BASE/bundle-11/images/b11_021.png",
                "$RAW_BUNDLES_BASE/bundle-11/images/b11_061.png",
                "$RAW_BUNDLES_BASE/bundle-11/images/b11_091.png"
            ),
            offlinePreviewIds = offlinePreviewIdsByBundle["color-fill-bundle-11"].orEmpty()
        )
    )

    data class CatalogFetchResult(
        val bundles: List<RemoteBundleInfo>,
        val fromOfflineFallback: Boolean
    )

    suspend fun fetchCatalog(): CatalogFetchResult = withContext(Dispatchers.IO) {
        val remoteBundles = runCatching {
            val request = Request.Builder()
                .url("$CATALOG_URL?t=${System.currentTimeMillis()}")
                .header("Accept", "application/json")
                .header("Cache-Control", "no-cache")
                .build()
            client.newCall(request).execute().use { response ->
                if (!response.isSuccessful) return@use emptyList()
                val body = response.body?.string().orEmpty()
                parseCatalogJson(body)
            }
        }.getOrDefault(emptyList())

        val fallbackList = builtInFallbackCatalog()
        if (remoteBundles.isNotEmpty()) {
            // Enrich remote bundles with offline preview IDs where known, and merge any built-in packs
            // not yet pushed to GitHub so all 6 bundles + any future GitHub bundles appear seamlessly.
            val merged = LinkedHashMap<String, RemoteBundleInfo>()
            remoteBundles.forEach { bundle ->
                val offlineIds = offlinePreviewIdsByBundle[bundle.id].orEmpty()
                merged[bundle.id] = if (bundle.offlinePreviewIds.isEmpty() && offlineIds.isNotEmpty()) {
                    bundle.copy(offlinePreviewIds = offlineIds)
                } else {
                    bundle
                }
            }
            fallbackList.forEach { localBundle ->
                if (!merged.containsKey(localBundle.id)) {
                    merged[localBundle.id] = localBundle
                }
            }
            CatalogFetchResult(bundles = merged.values.toList(), fromOfflineFallback = false)
        } else {
            CatalogFetchResult(
                bundles = fallbackList,
                fromOfflineFallback = true
            )
        }
    }

    private fun parseCatalogJson(raw: String): List<RemoteBundleInfo> {
        if (raw.isBlank()) return emptyList()
        val root = JSONObject(raw)
        val arr = root.optJSONArray("bundles") ?: return emptyList()
        return buildList {
            for (i in 0 until arr.length()) {
                val obj = arr.optJSONObject(i) ?: continue
                val id = obj.optString("id").trim()
                val title = obj.optString("title").trim()
                if (id.isEmpty() || title.isEmpty()) continue
                val previews = mutableListOf<String>()
                val previewArr = obj.optJSONArray("previewUrls") ?: JSONArray()
                for (p in 0 until previewArr.length()) {
                    val u = previewArr.optString(p).trim()
                    if (u.isNotEmpty()) previews.add(u)
                }
                add(
                    RemoteBundleInfo(
                        id = id,
                        title = title,
                        subtitle = obj.optString("subtitle", "${obj.optInt("itemCount", 0)} Drawings"),
                        description = obj.optString("description", ""),
                        itemCount = obj.optInt("itemCount", 0),
                        version = obj.optInt("version", 1),
                        manifestUrl = obj.optString("manifestUrl", ""),
                        previewUrls = previews,
                        offlinePreviewIds = offlinePreviewIdsByBundle[id].orEmpty()
                    )
                )
            }
        }
    }

    private fun fetchManifestItems(bundle: RemoteBundleInfo): List<RemoteBundleItem> {
        if (bundle.manifestUrl.isBlank()) return emptyList()
        return runCatching {
            val request = Request.Builder()
                .url("${bundle.manifestUrl}?t=${System.currentTimeMillis()}")
                .header("Accept", "application/json")
                .build()
            client.newCall(request).execute().use { response ->
                if (!response.isSuccessful) return@use emptyList()
                val root = JSONObject(response.body?.string().orEmpty())
                val arr = root.optJSONArray("items") ?: return@use emptyList()
                buildList {
                    for (i in 0 until arr.length()) {
                        val obj = arr.optJSONObject(i) ?: continue
                        val id = obj.optString("id").trim()
                        val title = obj.optString("title").trim()
                        val imageUrl = obj.optString("imageUrl").trim()
                        if (id.isNotEmpty() && title.isNotEmpty()) {
                            add(
                                RemoteBundleItem(
                                    id = id,
                                    title = title,
                                    category = obj.optString("category", "General"),
                                    imageUrl = imageUrl
                                )
                            )
                        }
                    }
                }
            }
        }.getOrDefault(emptyList())
    }

    /**
     * Downloads (or renders from offline bundle recipes when offline/unpushed) every drawing in [bundle]
     * into [targetDir] and returns Room [ColoringTemplateEntity] records ready to insert.
     */
    suspend fun downloadAndPrepareBundle(
        context: Context,
        bundle: RemoteBundleInfo,
        targetDir: File,
        onProgress: (completed: Int, total: Int) -> Unit
    ): List<ColoringTemplateEntity> = withContext(Dispatchers.IO) {
        targetDir.mkdirs()

        val remoteItems = fetchManifestItems(bundle)
        val offlineRecipes = BundleOneDrawingEngine.loadRecipesForBundle(context, bundle.id)
        val offlineById = offlineRecipes.associateBy { it.id }
        val bundleFolder = folderByBundleId[bundle.id] ?: bundle.id

        val itemsToInstall: List<RemoteBundleItem> = when {
            remoteItems.isNotEmpty() -> remoteItems
            offlineRecipes.isNotEmpty() -> offlineRecipes.map { r ->
                RemoteBundleItem(
                    id = r.id,
                    title = r.title,
                    category = r.category,
                    imageUrl = "$RAW_BUNDLES_BASE/$bundleFolder/images/${r.id}.png"
                )
            }
            else -> emptyList()
        }

        if (itemsToInstall.isEmpty()) {
            throw IllegalStateException("Could not download bundle manifest. Please check your internet connection.")
        }

        val total = itemsToInstall.size
        onProgress(0, total)

        val baseTimestamp = System.currentTimeMillis()
        val entities = mutableListOf<ColoringTemplateEntity>()
        var remoteFailuresInRow = 0

        itemsToInstall.forEachIndexed { index, item ->
            val safeFileName = "${bundle.id}_${item.id}.png"
            val destFile = File(targetDir, safeFileName)
            var saved = false

            val canUseOffline = offlineById.containsKey(item.id)
            if (item.imageUrl.isNotBlank() && (!canUseOffline || remoteFailuresInRow < 3)) {
                saved = downloadPngToFile(item.imageUrl, destFile)
                if (saved) {
                    remoteFailuresInRow = 0
                } else {
                    remoteFailuresInRow++
                }
            }

            if (!saved && canUseOffline) {
                val recipe = offlineById[item.id]
                if (recipe != null) {
                    val bmp = BundleOneDrawingEngine.renderShapesToBitmap(recipe.shapesJson)
                    try {
                        FileOutputStream(destFile).use { out ->
                            bmp.compress(Bitmap.CompressFormat.PNG, 95, out)
                        }
                        saved = destFile.exists() && destFile.length() > 0L
                    } finally {
                        if (!bmp.isRecycled) bmp.recycle()
                    }
                }
            }

            if (saved) {
                entities.add(
                    ColoringTemplateEntity(
                        id = "bundle_${bundle.id}_${item.id}",
                        title = item.title,
                        isBuiltIn = false,
                        drawableResId = 0,
                        localFilePath = destFile.absolutePath,
                        createdAt = baseTimestamp + (total - index),
                        bundleId = bundle.id,
                        category = item.category
                    )
                )
            }

            onProgress(index + 1, total)
        }

        if (entities.isEmpty()) {
            throw IllegalStateException("No drawings could be installed from ${bundle.title}.")
        }
        entities
    }

    private fun downloadPngToFile(url: String, destFile: File): Boolean {
        return runCatching {
            val request = Request.Builder()
                .url(url)
                .header("User-Agent", "DrawableClassroomApp/1.0")
                .build()
            client.newCall(request).execute().use { response ->
                if (!response.isSuccessful) return@use false
                val bytes = response.body?.bytes() ?: return@use false
                if (bytes.size < 256) return@use false
                val opts = BitmapFactory.Options().apply { inJustDecodeBounds = true }
                BitmapFactory.decodeByteArray(bytes, 0, bytes.size, opts)
                if (opts.outWidth < 120 || opts.outHeight < 120) return@use false
                FileOutputStream(destFile).use { it.write(bytes) }
                true
            }
        }.getOrDefault(false)
    }
}
