package com.example.bundles

data class RemoteBundleInfo(
    val id: String,
    val title: String,
    val subtitle: String,
    val description: String,
    val itemCount: Int,
    val version: Int,
    val manifestUrl: String,
    val previewUrls: List<String>,
    val offlinePreviewIds: List<String> = emptyList()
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
