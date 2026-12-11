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
    const val JIGSAW_BUNDLE_1_ID = "jigsaw-bundle-1"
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
        "color-fill-bundle-11" to listOf("b11_001", "b11_021", "b11_061", "b11_091"),
        "color-fill-bundle-12" to listOf("b12_001", "b12_012", "b12_031", "b12_061"),
        "color-fill-bundle-13" to listOf("b13_001", "b13_011", "b13_032", "b13_061"),
        "color-fill-bundle-14" to listOf("b14_001", "b14_011", "b14_041", "b14_071"),
        "color-fill-bundle-15" to listOf("b15_002", "b15_012", "b15_044", "b15_071"),
        "color-fill-bundle-16" to listOf("b16_002", "b16_021", "b16_044", "b16_071"),
        "color-fill-bundle-17" to listOf("b17_001", "b17_011", "b17_031", "b17_071"),
        "color-fill-bundle-18" to listOf("b18_001", "b18_011", "b18_041", "b18_099"),
        "color-fill-bundle-19" to listOf("b19_001", "b19_011", "b19_041", "b19_071"),
        "color-fill-bundle-20" to listOf("b20_001", "b20_011", "b20_051", "b20_081"),
        "color-fill-bundle-21" to listOf("b21_001", "b21_021", "b21_031", "b21_061"),
        "color-fill-bundle-22" to listOf("b22_001", "b22_022", "b22_041", "b22_061"),
        "color-fill-bundle-23" to listOf("b23_001", "b23_007", "b23_045", "b23_061"),
        "jigsaw-bundle-1" to listOf("j1_001", "j1_011", "j1_021", "j1_041")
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
        "color-fill-bundle-11" to "bundle-11",
        "color-fill-bundle-12" to "bundle-12",
        "color-fill-bundle-13" to "bundle-13",
        "color-fill-bundle-14" to "bundle-14",
        "color-fill-bundle-15" to "bundle-15",
        "color-fill-bundle-16" to "bundle-16",
        "color-fill-bundle-17" to "bundle-17",
        "color-fill-bundle-18" to "bundle-18",
        "color-fill-bundle-19" to "bundle-19",
        "color-fill-bundle-20" to "bundle-20",
        "color-fill-bundle-21" to "bundle-21",
        "color-fill-bundle-22" to "bundle-22",
        "color-fill-bundle-23" to "bundle-23",
        "jigsaw-bundle-1" to "jigsaw-bundle-1"
    )

    private val knownDifficultyByBundleId = mapOf(
        "color-fill-bundle-12" to BundleDifficulty.MEDIUM,
        "color-fill-bundle-13" to BundleDifficulty.MEDIUM,
        "color-fill-bundle-14" to BundleDifficulty.MEDIUM,
        "color-fill-bundle-15" to BundleDifficulty.MEDIUM,
        "color-fill-bundle-16" to BundleDifficulty.HARD,
        "color-fill-bundle-17" to BundleDifficulty.MEDIUM,
        "color-fill-bundle-18" to BundleDifficulty.HARD,
        "color-fill-bundle-19" to BundleDifficulty.MEDIUM,
        "color-fill-bundle-20" to BundleDifficulty.HARD,
        "color-fill-bundle-22" to BundleDifficulty.MEDIUM,
        "color-fill-bundle-23" to BundleDifficulty.HARD
    )

    fun resolveDifficulty(
        bundleId: String,
        catalogBundles: List<RemoteBundleInfo>
    ): BundleDifficulty {
        catalogBundles.firstOrNull { it.id == bundleId }?.let { return it.difficulty }
        return knownDifficultyByBundleId[bundleId] ?: BundleDifficulty.NORMAL
    }

    fun resolveGameType(
        bundleId: String,
        catalogBundles: List<RemoteBundleInfo> = emptyList()
    ): BundleGameType {
        catalogBundles.firstOrNull { it.id == bundleId }?.let { return it.gameType }
        return BundleGameType.fromKeyOrBundleId(null, bundleId)
    }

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
            offlinePreviewIds = offlinePreviewIdsByBundle["color-fill-bundle-11"].orEmpty(),
            difficulty = BundleDifficulty.NORMAL
        ),
        RemoteBundleInfo(
            id = "color-fill-bundle-12",
            title = "Medium Bundle 12: Wild Habitats & Wildlife Scenes",
            subtitle = "100 Truly Unique Wild Habitats & Wildlife • 10 Biomes",
            description = "100 genuinely unique Medium-level wildlife-in-habitat coloring pages with zero repeats — African Savanna, Tropical Rainforest, Alpine Peaks, Polar Tundra, Woodland Forest, Desert Canyons, River Wetlands, Australian Outback, Bamboo Highlands, and Coastal Cliffs!",
            itemCount = 100,
            version = 3,
            manifestUrl = "$RAW_BUNDLES_BASE/bundle-12/manifest.json",
            previewUrls = listOf(
                "$RAW_BUNDLES_BASE/bundle-12/images/b12_001.png",
                "$RAW_BUNDLES_BASE/bundle-12/images/b12_012.png",
                "$RAW_BUNDLES_BASE/bundle-12/images/b12_031.png",
                "$RAW_BUNDLES_BASE/bundle-12/images/b12_061.png"
            ),
            offlinePreviewIds = offlinePreviewIdsByBundle["color-fill-bundle-12"].orEmpty(),
            difficulty = BundleDifficulty.MEDIUM
        ),
        RemoteBundleInfo(
            id = "color-fill-bundle-13",
            title = "Medium Bundle 13: World Landmarks & Architecture",
            subtitle = "100 Truly Unique World Landmarks & Architecture • 10 Themes",
            description = "100 genuinely unique Medium-level world landmarks & architectural coloring pages with zero repeats — European Icons, Asian Wonders, Ancient Civilizations, Americas & Modern, Castles & Fortresses, Bridges & Towers, Domes & Cathedrals, Cozy World Houses, Plazas & Gates, and Engineering Marvels!",
            itemCount = 100,
            version = 3,
            manifestUrl = "$RAW_BUNDLES_BASE/bundle-13/manifest.json",
            previewUrls = listOf(
                "$RAW_BUNDLES_BASE/bundle-13/images/b13_001.png",
                "$RAW_BUNDLES_BASE/bundle-13/images/b13_011.png",
                "$RAW_BUNDLES_BASE/bundle-13/images/b13_032.png",
                "$RAW_BUNDLES_BASE/bundle-13/images/b13_061.png"
            ),
            offlinePreviewIds = offlinePreviewIdsByBundle["color-fill-bundle-13"].orEmpty(),
            difficulty = BundleDifficulty.MEDIUM
        ),
        RemoteBundleInfo(
            id = "color-fill-bundle-14",
            title = "Medium Bundle 14: Botanical Gardens & Floral Art",
            subtitle = "100 Truly Unique Botanical Gardens & Floral Art • 10 Themes",
            description = "100 genuinely unique Medium-level botanical & floral coloring pages with zero duplicates — Roses & Peonies, Sunflowers & Meadows, Tropical & Exotic Blooms, Spring Bulbs & Blossoms, Succulents & Terrariums, Lush Leaves & Ferns, Fruit Orchard Branches, Zen Bonsai Trees, Woodland Mushrooms, and Floral Wreaths!",
            itemCount = 100,
            version = 3,
            manifestUrl = "$RAW_BUNDLES_BASE/bundle-14/manifest.json",
            previewUrls = listOf(
                "$RAW_BUNDLES_BASE/bundle-14/images/b14_001.png",
                "$RAW_BUNDLES_BASE/bundle-14/images/b14_011.png",
                "$RAW_BUNDLES_BASE/bundle-14/images/b14_041.png",
                "$RAW_BUNDLES_BASE/bundle-14/images/b14_071.png"
            ),
            offlinePreviewIds = offlinePreviewIdsByBundle["color-fill-bundle-14"].orEmpty(),
            difficulty = BundleDifficulty.MEDIUM
        ),
        RemoteBundleInfo(
            id = "color-fill-bundle-15",
            title = "Medium Bundle 15: World Cultures & Global Traditions",
            subtitle = "100 Truly Unique World Cultures & Traditions • 10 Global Regions",
            description = "100 genuinely unique Medium-level global heritage coloring pages with zero repeats — South Asian Heritage, East Asian Traditions, African Crafts, European Folk Art, Americas & Indigenous Traditions, Middle Eastern Crafts, Pacific Islands, World Instruments, Global Tea & Feasts, and Celebrations Around the World!",
            itemCount = 100,
            version = 3,
            manifestUrl = "$RAW_BUNDLES_BASE/bundle-15/manifest.json",
            previewUrls = listOf(
                "$RAW_BUNDLES_BASE/bundle-15/images/b15_002.png",
                "$RAW_BUNDLES_BASE/bundle-15/images/b15_012.png",
                "$RAW_BUNDLES_BASE/bundle-15/images/b15_044.png",
                "$RAW_BUNDLES_BASE/bundle-15/images/b15_071.png"
            ),
            offlinePreviewIds = offlinePreviewIdsByBundle["color-fill-bundle-15"].orEmpty(),
            difficulty = BundleDifficulty.MEDIUM
        ),
        RemoteBundleInfo(
            id = "color-fill-bundle-16",
            title = "Hard Bundle 16: Intricate Mandalas 2 — Master Collection",
            subtitle = "100 Truly Unique Bespoke Hard-Level Mandalas • 10 Sacred Art Themes",
            description = "100 genuinely unique, hand-crafted Hard-level mandala coloring pages — Cathedral Rose Windows, Sacred Lotuses & Yantras, Celestial Astrolabes, Celtic Knots & Shields, Moroccan Zellige & Royal Paisley, Botanical Wreaths, Peacock & Butterfly Symmetry, Ocean Wave Wheels, Architectural Domes & Kaleidoscope Crowns! Zero repeats.",
            itemCount = 100,
            version = 3,
            manifestUrl = "$RAW_BUNDLES_BASE/bundle-16/manifest.json",
            previewUrls = listOf(
                "$RAW_BUNDLES_BASE/bundle-16/images/b16_002.png",
                "$RAW_BUNDLES_BASE/bundle-16/images/b16_021.png",
                "$RAW_BUNDLES_BASE/bundle-16/images/b16_044.png",
                "$RAW_BUNDLES_BASE/bundle-16/images/b16_071.png"
            ),
            offlinePreviewIds = offlinePreviewIdsByBundle["color-fill-bundle-16"].orEmpty(),
            difficulty = BundleDifficulty.HARD
        ),
        RemoteBundleInfo(
            id = "color-fill-bundle-17",
            title = "Medium Bundle 17: Rainforest Life & Jungle Canopy",
            subtitle = "100 Truly Unique Rainforest & Jungle Drawings • 10 Jungle Themes",
            description = "100 genuinely unique Medium-level rainforest coloring pages with zero repeats — Toucans & Macaws, Tree Frogs & Amphibians, Jaguars & Jungle Cats, Sloths & Canopy Monkeys, Morpho Butterflies & Beetles, Waterfalls & Canopy Bridges, Amazon River Life, Chameleons & Reptiles, Jungle Orchids & Hummingbirds, and Forest Floor Friends!",
            itemCount = 100,
            version = 3,
            manifestUrl = "$RAW_BUNDLES_BASE/bundle-17/manifest.json",
            previewUrls = listOf(
                "$RAW_BUNDLES_BASE/bundle-17/images/b17_001.png",
                "$RAW_BUNDLES_BASE/bundle-17/images/b17_011.png",
                "$RAW_BUNDLES_BASE/bundle-17/images/b17_031.png",
                "$RAW_BUNDLES_BASE/bundle-17/images/b17_071.png"
            ),
            offlinePreviewIds = offlinePreviewIdsByBundle["color-fill-bundle-17"].orEmpty(),
            difficulty = BundleDifficulty.MEDIUM
        ),
        RemoteBundleInfo(
            id = "color-fill-bundle-18",
            title = "Hard Bundle 18: Mythical Creatures & Legends",
            subtitle = "100 Truly Unique Bespoke Mythical Drawings • 10 Mythic Realms",
            description = "100 genuinely unique, hand-crafted Hard-level mythical creature coloring pages — Dragons & Drakes, Phoenixes & Solar Birds, Griffins & Winged Guardians, Pegasus & Unicorns, Ocean Legends, Asian Folklore Spirits, Forest & Ancient Guardians, Celestial Beasts & Mythic Realms! Zero repeats.",
            itemCount = 100,
            version = 6,
            manifestUrl = "$RAW_BUNDLES_BASE/bundle-18/manifest.json",
            previewUrls = listOf(
                "$RAW_BUNDLES_BASE/bundle-18/images/b18_001.png",
                "$RAW_BUNDLES_BASE/bundle-18/images/b18_011.png",
                "$RAW_BUNDLES_BASE/bundle-18/images/b18_041.png",
                "$RAW_BUNDLES_BASE/bundle-18/images/b18_099.png"
            ),
            offlinePreviewIds = offlinePreviewIdsByBundle["color-fill-bundle-18"].orEmpty(),
            difficulty = BundleDifficulty.HARD
        ),
        RemoteBundleInfo(
            id = "color-fill-bundle-19",
            title = "Medium Bundle 19: Classic Vehicles & Vintage Rides",
            subtitle = "100 Truly Unique Classic Vehicles & Vintage Rides • 10 Themes",
            description = "100 genuinely unique Medium-level classic vehicle coloring pages with zero repeats — Vintage Roadsters, Retro Campers & Vans, Classic Beetles & City Cars, Double-Decker & City Buses, Vintage Biplanes, Retro Scooters, Farm Tractors & Pickups, Paddle Steamboats, Vintage Service Trucks, and Classic Grand Prix Racers!",
            itemCount = 100,
            version = 3,
            manifestUrl = "$RAW_BUNDLES_BASE/bundle-19/manifest.json",
            previewUrls = listOf(
                "$RAW_BUNDLES_BASE/bundle-19/images/b19_001.png",
                "$RAW_BUNDLES_BASE/bundle-19/images/b19_011.png",
                "$RAW_BUNDLES_BASE/bundle-19/images/b19_041.png",
                "$RAW_BUNDLES_BASE/bundle-19/images/b19_071.png"
            ),
            offlinePreviewIds = offlinePreviewIdsByBundle["color-fill-bundle-19"].orEmpty(),
            difficulty = BundleDifficulty.MEDIUM
        ),
        RemoteBundleInfo(
            id = "color-fill-bundle-20",
            title = "Hard Bundle 20: Detailed Vehicles & Trains — Engineering Edition",
            subtitle = "100 Truly Unique Bespoke Engineering Machines & Trains • 10 Themes",
            description = "100 genuinely unique, hand-crafted Hard-level mechanical coloring pages — Steam & High-Speed Trains, Heavy Freight, Heritage Trams, Emergency Rescue, Mega Construction, Ocean Liners, Heavy Aviation, Space Launchers & Iconic Bridges! Zero repeats.",
            itemCount = 100,
            version = 3,
            manifestUrl = "$RAW_BUNDLES_BASE/bundle-20/manifest.json",
            previewUrls = listOf(
                "$RAW_BUNDLES_BASE/bundle-20/images/b20_001.png",
                "$RAW_BUNDLES_BASE/bundle-20/images/b20_011.png",
                "$RAW_BUNDLES_BASE/bundle-20/images/b20_051.png",
                "$RAW_BUNDLES_BASE/bundle-20/images/b20_081.png"
            ),
            offlinePreviewIds = offlinePreviewIdsByBundle["color-fill-bundle-20"].orEmpty(),
            difficulty = BundleDifficulty.HARD
        ),
        RemoteBundleInfo(
            id = "color-fill-bundle-21",
            title = "Color Fill Bundle 21: Cute Computers & Tech Buddies",
            subtitle = "100 Adorable Kawaii Computer Parts & Tech Buddies • 10 Themes",
            description = "100 super-cute kawaii computer parts & tech buddy coloring pages with zero repeats — Cute Monitors & Screens, Laptops & Tablets, Mice & Keyboards, CPU & Computer Brains, Storage & Drives, Desktop Towers, Audio & Printers, Wi-Fi & Gadgets, Coding Friends, and Classroom Tech!",
            itemCount = 100,
            version = 2,
            manifestUrl = "$RAW_BUNDLES_BASE/bundle-21/manifest.json",
            previewUrls = listOf(
                "$RAW_BUNDLES_BASE/bundle-21/images/b21_001.png",
                "$RAW_BUNDLES_BASE/bundle-21/images/b21_021.png",
                "$RAW_BUNDLES_BASE/bundle-21/images/b21_031.png",
                "$RAW_BUNDLES_BASE/bundle-21/images/b21_061.png"
            ),
            offlinePreviewIds = offlinePreviewIdsByBundle["color-fill-bundle-21"].orEmpty(),
            difficulty = BundleDifficulty.NORMAL
        ),
        RemoteBundleInfo(
            id = "color-fill-bundle-22",
            title = "Color Fill Bundle 22: Computer Hardware & Digital Studio",
            subtitle = "100 Studio-Grade Computer Hardware & Tech Pages • 10 Themes",
            description = "100 detailed Medium-level computer hardware & digital studio coloring pages with zero repeats — Desktop Workstations, Custom PC Towers, CPUs & GPUs, Laptops & Tablets, Mechanical Keyboards & Mice, Audio & Streaming Gear, Networking & Servers, Printers & 3D Makers, Retro Computers, and Robotics & Coding Labs!",
            itemCount = 100,
            version = 2,
            manifestUrl = "$RAW_BUNDLES_BASE/bundle-22/manifest.json",
            previewUrls = listOf(
                "$RAW_BUNDLES_BASE/bundle-22/images/b22_001.png",
                "$RAW_BUNDLES_BASE/bundle-22/images/b22_022.png",
                "$RAW_BUNDLES_BASE/bundle-22/images/b22_041.png",
                "$RAW_BUNDLES_BASE/bundle-22/images/b22_061.png"
            ),
            offlinePreviewIds = offlinePreviewIdsByBundle["color-fill-bundle-22"].orEmpty(),
            difficulty = BundleDifficulty.MEDIUM
        ),
        RemoteBundleInfo(
            id = "color-fill-bundle-23",
            title = "Hard Bundle 23: Computer Architecture & Circuit Engineering",
            subtitle = "100 Intricate Engineering Blueprints & Cutaways • 10 Themes",
            description = "100 genuinely unique, intricate Hard-level computer architecture & circuit engineering coloring pages — Silicon Dies & Quantum Chandeliers, Multi-Layer PCBs, Watercooling Cutaways, Optical & Storage Mechanics, Hyperscale Data Centers, Historic Computing Machines, Robotics & Actuators, Network Engineering, Audio DSP, and Future Tech!",
            itemCount = 100,
            version = 2,
            manifestUrl = "$RAW_BUNDLES_BASE/bundle-23/manifest.json",
            previewUrls = listOf(
                "$RAW_BUNDLES_BASE/bundle-23/images/b23_001.png",
                "$RAW_BUNDLES_BASE/bundle-23/images/b23_007.png",
                "$RAW_BUNDLES_BASE/bundle-23/images/b23_045.png",
                "$RAW_BUNDLES_BASE/bundle-23/images/b23_061.png"
            ),
            offlinePreviewIds = offlinePreviewIdsByBundle["color-fill-bundle-23"].orEmpty(),
            difficulty = BundleDifficulty.HARD
        ),
        RemoteBundleInfo(
            id = JIGSAW_BUNDLE_1_ID,
            title = "Jigsaw Bundle 1: Mixed Kids Pack",
            subtitle = "50 Full-Color Jigsaw Scenes • 5 Themes",
            description = "50 vibrant full-color square Jigsaw Puzzle scenes across Animals, Space, Ocean, Vehicles & Castles (10 unique scenes per theme). Built specifically for 3×3 and 4×4 split-screen Jigsaw races!",
            itemCount = 50,
            version = 1,
            manifestUrl = "$RAW_BUNDLES_BASE/jigsaw-bundle-1/manifest.json",
            previewUrls = listOf(
                "$RAW_BUNDLES_BASE/jigsaw-bundle-1/images/j1_001.png",
                "$RAW_BUNDLES_BASE/jigsaw-bundle-1/images/j1_011.png",
                "$RAW_BUNDLES_BASE/jigsaw-bundle-1/images/j1_021.png",
                "$RAW_BUNDLES_BASE/jigsaw-bundle-1/images/j1_041.png"
            ),
            offlinePreviewIds = offlinePreviewIdsByBundle[JIGSAW_BUNDLE_1_ID].orEmpty(),
            difficulty = BundleDifficulty.NORMAL,
            gameType = BundleGameType.JIGSAW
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
                val rawDiff = obj.optString("difficulty", "").trim()
                val resolvedDiff = if (rawDiff.isNotEmpty()) {
                    BundleDifficulty.fromKey(rawDiff)
                } else {
                    knownDifficultyByBundleId[id] ?: BundleDifficulty.NORMAL
                }
                val resolvedGameType = BundleGameType.fromKeyOrBundleId(
                    rawGameType = obj.optString("gameType", ""),
                    bundleId = id
                )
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
                        offlinePreviewIds = offlinePreviewIdsByBundle[id].orEmpty(),
                        difficulty = resolvedDiff,
                        gameType = resolvedGameType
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
                    val bmp = BundleOneDrawingEngine.renderRecipeBitmap(recipe)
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
