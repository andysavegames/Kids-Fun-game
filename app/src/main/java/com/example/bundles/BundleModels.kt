package com.example.bundles

/**
 * Difficulty tiers shown as a top category bar in both Install and Downloaded Packages views.
 */
enum class BundleDifficulty(
    val key: String,
    val label: String
) {
    ALL("all", "All"),
    NORMAL("normal", "Normal"),
    MEDIUM("medium", "Medium"),
    HARD("hard", "Hard");

    companion object {
        val selectableTiers: List<BundleDifficulty> = listOf(ALL, NORMAL, MEDIUM, HARD)

        fun fromKey(raw: String?): BundleDifficulty = when (raw?.trim()?.lowercase()) {
            "medium" -> MEDIUM
            "hard" -> HARD
            else -> NORMAL
        }
    }
}

/**
 * Separates Color Fill line-art bundles from full-color Jigsaw Puzzle picture bundles.
 */
enum class BundleGameType(
    val key: String,
    val label: String
) {
    COLOR_FILL("color_fill", "Color Fill"),
    JIGSAW("jigsaw", "Jigsaw");

    companion object {
        fun fromKeyOrBundleId(rawGameType: String?, bundleId: String): BundleGameType {
            return when (rawGameType?.trim()?.lowercase()) {
                "jigsaw" -> JIGSAW
                "color_fill", "colorfill" -> COLOR_FILL
                else -> if (bundleId.startsWith("jigsaw-", ignoreCase = true)) JIGSAW else COLOR_FILL
            }
        }
    }
}

data class RemoteBundleInfo(
    val id: String,
    val title: String,
    val subtitle: String,
    val description: String,
    val itemCount: Int,
    val version: Int,
    val manifestUrl: String,
    val previewUrls: List<String>,
    val offlinePreviewIds: List<String> = emptyList(),
    val difficulty: BundleDifficulty = BundleDifficulty.NORMAL,
    val gameType: BundleGameType = BundleGameType.COLOR_FILL
)

data class RemoteBundleItem(
    val id: String,
    val title: String,
    val category: String,
    val imageUrl: String
)

data class BundleDownloadProgress(
    val bundleId: String,
    val completed: Int,
    val total: Int
)

data class BundleCatalogUiState(
    val isLoadingCatalog: Boolean = false,
    val bundles: List<RemoteBundleInfo> = emptyList(),
    val activeDownload: BundleDownloadProgress? = null,
    val removingBundleId: String? = null,
    val statusNote: String? = null,
    val fromOfflineFallback: Boolean = false
)
