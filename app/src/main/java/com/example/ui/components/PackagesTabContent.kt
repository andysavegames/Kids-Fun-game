package com.example.ui.components

import android.graphics.Bitmap
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.horizontalScroll
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.aspectRatio
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.grid.GridCells
import androidx.compose.foundation.lazy.grid.LazyVerticalGrid
import androidx.compose.foundation.lazy.grid.items
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.CheckCircle
import androidx.compose.material.icons.rounded.CloudDownload
import androidx.compose.material.icons.rounded.DeleteForever
import androidx.compose.material.icons.rounded.DownloadDone
import androidx.compose.material.icons.rounded.Inventory2
import androidx.compose.material.icons.rounded.Refresh
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.CircularProgressIndicator
import androidx.compose.material3.FilterChip
import androidx.compose.material3.FilterChipDefaults
import androidx.compose.material3.Icon
import androidx.compose.material3.LinearProgressIndicator
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedButton
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.material3.minimumInteractiveComponentSize
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.produceState
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.asImageBitmap
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import coil.compose.SubcomposeAsyncImage
import com.example.R
import com.example.bundles.BundleCatalogUiState
import com.example.bundles.BundleOneDrawingEngine
import com.example.bundles.RemoteBundleInfo
import com.example.data.ColoringTemplateEntity
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext
import java.io.File

/**
 * Packages Tab content with two clean sub-tabs:
 * - Sub-tab 0: Downloaded (all installed bundle drawings with category filter chips — tap to play!)
 * - Sub-tab 1: Install (Installed bundles with Remove button + Available GitHub bundles with previews & Download)
 */
@Composable
fun PackagesTabContent(
    bundleTemplates: List<ColoringTemplateEntity>,
    selectedTemplateId: String?,
    catalogState: BundleCatalogUiState,
    onRefreshCatalog: () -> Unit,
    onInstallBundle: (RemoteBundleInfo) -> Unit,
    onRemoveBundle: (String) -> Unit,
    onSelectTemplateAndPlay: (ColoringTemplateEntity) -> Unit,
    initialSubTab: Int = if (bundleTemplates.isEmpty()) 1 else 0
) {
    // Default to Install sub-tab if no bundles are downloaded yet so teachers see available bundles right away!
    var subTab by remember { mutableIntStateOf(initialSubTab) }
    var selectedCategory by remember { mutableStateOf("All") }
    var confirmRemoveBundleId by remember { mutableStateOf<String?>(null) }

    LaunchedEffect(Unit) {
        if (catalogState.bundles.isEmpty() && !catalogState.isLoadingCatalog) {
            onRefreshCatalog()
        }
    }

    val installedByBundleId = remember(bundleTemplates) {
        bundleTemplates.groupBy { it.bundleId }
    }
    val categories = remember(bundleTemplates) {
        val cats = bundleTemplates.mapNotNull { it.category.takeIf(String::isNotBlank) }.distinct().sorted()
        listOf("All") + cats
    }
    val filteredDownloaded = remember(bundleTemplates, selectedCategory) {
        if (selectedCategory == "All") bundleTemplates
        else bundleTemplates.filter { it.category.equals(selectedCategory, ignoreCase = true) }
    }

    Column(
        modifier = Modifier.fillMaxSize(),
        verticalArrangement = Arrangement.spacedBy(10.dp)
    ) {
        // Sub-tab bar: Downloaded | Install + Refresh action
        Row(
            modifier = Modifier.fillMaxWidth(),
            verticalAlignment = Alignment.CenterVertically,
            horizontalArrangement = Arrangement.spacedBy(10.dp)
        ) {
            Surface(
                shape = RoundedCornerShape(14.dp),
                color = MaterialTheme.colorScheme.surface,
                border = BorderStroke(1.dp, MaterialTheme.colorScheme.outlineVariant)
            ) {
                Row(
                    modifier = Modifier.padding(4.dp),
                    horizontalArrangement = Arrangement.spacedBy(4.dp)
                ) {
                    SubTabChip(
                        title = "${stringResource(R.string.packages_downloaded)} (${bundleTemplates.size})",
                        icon = Icons.Rounded.DownloadDone,
                        selected = subTab == 0,
                        testTag = "packages_subtab_downloaded",
                        onClick = { subTab = 0 }
                    )
                    SubTabChip(
                        title = "${stringResource(R.string.packages_install)} (${catalogState.bundles.size.coerceAtLeast(1)})",
                        icon = Icons.Rounded.CloudDownload,
                        selected = subTab == 1,
                        testTag = "packages_subtab_install",
                        onClick = { subTab = 1 }
                    )
                }
            }

            Spacer(modifier = Modifier.weight(1f))

            if (subTab == 1) {
                OutlinedButton(
                    onClick = onRefreshCatalog,
                    enabled = !catalogState.isLoadingCatalog,
                    shape = RoundedCornerShape(12.dp),
                    modifier = Modifier
                        .minimumInteractiveComponentSize()
                        .testTag("packages_refresh_github_button")
                ) {
                    if (catalogState.isLoadingCatalog) {
                        CircularProgressIndicator(
                            modifier = Modifier.size(16.dp),
                            strokeWidth = 2.dp
                        )
                    } else {
                        Icon(
                            imageVector = Icons.Rounded.Refresh,
                            contentDescription = null,
                            modifier = Modifier.size(18.dp)
                        )
                    }
                    Spacer(modifier = Modifier.width(6.dp))
                    Text("Check GitHub Bundles")
                }
            } else if (bundleTemplates.isNotEmpty()) {
                Text(
                    text = "Tap any drawing to play • Also usable in Color by Number, Speed Color & Trace",
                    style = MaterialTheme.typography.labelMedium,
                    color = MaterialTheme.colorScheme.onSurfaceVariant,
                    maxLines = 1,
                    overflow = TextOverflow.Ellipsis
                )
            }
        }

        if (subTab == 0) {
            // SUB-TAB 1: DOWNLOADED DRAWINGS
            if (bundleTemplates.isEmpty()) {
                Box(
                    modifier = Modifier.fillMaxSize(),
                    contentAlignment = Alignment.Center
                ) {
                    Surface(
                        shape = RoundedCornerShape(24.dp),
                        color = MaterialTheme.colorScheme.surface,
                        border = BorderStroke(1.5.dp, MaterialTheme.colorScheme.outlineVariant),
                        modifier = Modifier.fillMaxWidth(0.65f)
                    ) {
                        Column(
                            modifier = Modifier.padding(28.dp),
                            horizontalAlignment = Alignment.CenterHorizontally,
                            verticalArrangement = Arrangement.spacedBy(12.dp)
                        ) {
                            Box(
                                modifier = Modifier
                                    .size(64.dp)
                                    .clip(CircleShape)
                                    .background(MaterialTheme.colorScheme.primaryContainer),
                                contentAlignment = Alignment.Center
                            ) {
                                Icon(
                                    imageVector = Icons.Rounded.Inventory2,
                                    contentDescription = null,
                                    tint = MaterialTheme.colorScheme.primary,
                                    modifier = Modifier.size(34.dp)
                                )
                            }
                            Text(
                                text = "No Drawing Bundles Downloaded Yet",
                                style = MaterialTheme.typography.titleLarge,
                                fontWeight = FontWeight.Bold,
                                textAlign = TextAlign.Center
                            )
                            Text(
                                text = "Install Color Fill Bundle 1 (100 kid-friendly drawings) or future GitHub bundles from the Install tab!",
                                style = MaterialTheme.typography.bodyMedium,
                                color = MaterialTheme.colorScheme.onSurfaceVariant,
                                textAlign = TextAlign.Center
                            )
                            Button(
                                onClick = { subTab = 1 },
                                shape = RoundedCornerShape(14.dp),
                                modifier = Modifier
                                    .height(48.dp)
                                    .testTag("packages_go_to_install_button")
                            ) {
                                Icon(Icons.Rounded.CloudDownload, contentDescription = null)
                                Spacer(modifier = Modifier.width(8.dp))
                                Text("Browse & Install Bundles")
                            }
                        }
                    }
                }
            } else {
                // Category filter row
                Row(
                    modifier = Modifier
                        .fillMaxWidth()
                        .horizontalScroll(rememberScrollState()),
                    horizontalArrangement = Arrangement.spacedBy(8.dp)
                ) {
                    categories.forEach { cat ->
                        FilterChip(
                            selected = selectedCategory == cat,
                            onClick = { selectedCategory = cat },
                            label = {
                                val count = if (cat == "All") bundleTemplates.size
                                else bundleTemplates.count { it.category.equals(cat, ignoreCase = true) }
                                Text("$cat ($count)")
                            },
                            colors = FilterChipDefaults.filterChipColors(
                                selectedContainerColor = MaterialTheme.colorScheme.primaryContainer,
                                selectedLabelColor = MaterialTheme.colorScheme.onPrimaryContainer
                            ),
                            modifier = Modifier.testTag("bundle_cat_chip_${cat.lowercase().replace(" ", "_")}")
                        )
                    }
                }

                LazyVerticalGrid(
                    columns = GridCells.Adaptive(minSize = 155.dp),
                    horizontalArrangement = Arrangement.spacedBy(12.dp),
                    verticalArrangement = Arrangement.spacedBy(12.dp),
                    contentPadding = PaddingValues(bottom = 14.dp),
                    modifier = Modifier.fillMaxSize()
                ) {
                    items(filteredDownloaded, key = { it.id }) { template ->
                        TemplateThumbnailCard(
                            template = template,
                            isSelected = template.id == selectedTemplateId,
                            onClick = { onSelectTemplateAndPlay(template) },
                            onDelete = null
                        )
                    }
                }
            }
        } else {
            // SUB-TAB 2: INSTALL (Installed Bundles + Available GitHub Bundles)
            LazyColumn(
                modifier = Modifier.fillMaxSize(),
                verticalArrangement = Arrangement.spacedBy(14.dp),
                contentPadding = PaddingValues(bottom = 16.dp)
            ) {
                // Section 1: Installed Bundles (with Remove button)
                if (installedByBundleId.isNotEmpty()) {
                    item(key = "installed_header") {
                        Text(
                            text = "Installed Bundles (${installedByBundleId.size})",
                            style = MaterialTheme.typography.titleMedium,
                            fontWeight = FontWeight.Bold,
                            color = MaterialTheme.colorScheme.onBackground
                        )
                    }

                    items(installedByBundleId.entries.toList(), key = { "inst_${it.key}" }) { (bundleId, items) ->
                        val remoteMatch = catalogState.bundles.firstOrNull { it.id == bundleId }
                        val bundleTitle = remoteMatch?.title
                            ?: bundleId.replace('-', ' ').replaceFirstChar { it.uppercase() }
                        val isRemoving = catalogState.removingBundleId == bundleId

                        InstalledBundleCard(
                            bundleId = bundleId,
                            title = bundleTitle,
                            items = items,
                            isRemoving = isRemoving,
                            onOpenDownloaded = { subTab = 0 },
                            onRequestRemove = { confirmRemoveBundleId = bundleId }
                        )
                    }
                }

                // Section 2: Available GitHub Bundles
                item(key = "available_header") {
                    Row(
                        modifier = Modifier.fillMaxWidth(),
                        verticalAlignment = Alignment.CenterVertically,
                        horizontalArrangement = Arrangement.SpaceBetween
                    ) {
                        Text(
                            text = "Available Bundles (GitHub)",
                            style = MaterialTheme.typography.titleMedium,
                            fontWeight = FontWeight.Bold,
                            color = MaterialTheme.colorScheme.onBackground
                        )
                        if (catalogState.fromOfflineFallback) {
                            Surface(
                                shape = RoundedCornerShape(50),
                                color = MaterialTheme.colorScheme.secondaryContainer
                            ) {
                                Text(
                                    text = "Offline Pack Ready",
                                    style = MaterialTheme.typography.labelSmall,
                                    color = MaterialTheme.colorScheme.onSecondaryContainer,
                                    modifier = Modifier.padding(horizontal = 10.dp, vertical = 4.dp)
                                )
                            }
                        }
                    }
                }

                items(catalogState.bundles, key = { "avail_${it.id}" }) { bundle ->
                    val installedCount = installedByBundleId[bundle.id]?.size ?: 0
                    val isInstalled = installedCount > 0
                    val activeProgress = catalogState.activeDownload?.takeIf { it.bundleId == bundle.id }
                    val anyDownloadRunning = catalogState.activeDownload != null

                    AvailableBundleCard(
                        bundle = bundle,
                        isInstalled = isInstalled,
                        installedCount = installedCount,
                        downloadProgress = activeProgress,
                        anyDownloadRunning = anyDownloadRunning,
                        onInstall = { onInstallBundle(bundle) },
                        onViewDownloaded = { subTab = 0 }
                    )
                }
            }
        }
    }

    // Confirm Remove Bundle dialog
    val removeId = confirmRemoveBundleId
    if (removeId != null) {
        val count = installedByBundleId[removeId]?.size ?: 0
        val title = catalogState.bundles.firstOrNull { it.id == removeId }?.title ?: removeId
        AlertDialog(
            onDismissRequest = { confirmRemoveBundleId = null },
            title = { Text("Remove $title?") },
            text = {
                Text("This will delete all $count drawings from $title off this device. You can always download it again later.")
            },
            confirmButton = {
                Button(
                    onClick = {
                        confirmRemoveBundleId = null
                        onRemoveBundle(removeId)
                    },
                    colors = ButtonDefaults.buttonColors(
                        containerColor = MaterialTheme.colorScheme.error,
                        contentColor = Color.White
                    ),
                    modifier = Modifier.testTag("confirm_remove_bundle_button")
                ) {
                    Text("Remove Bundle")
                }
            },
            dismissButton = {
                TextButton(onClick = { confirmRemoveBundleId = null }) {
                    Text("Cancel")
                }
            }
        )
    }
}

@Composable
private fun SubTabChip(
    title: String,
    icon: androidx.compose.ui.graphics.vector.ImageVector,
    selected: Boolean,
    testTag: String,
    onClick: () -> Unit
) {
    Surface(
        shape = RoundedCornerShape(10.dp),
        color = if (selected) MaterialTheme.colorScheme.secondary else Color.Transparent,
        modifier = Modifier
            .clip(RoundedCornerShape(10.dp))
            .clickable(onClick = onClick)
            .minimumInteractiveComponentSize()
            .testTag(testTag)
    ) {
        Row(
            modifier = Modifier.padding(horizontal = 14.dp, vertical = 9.dp),
            verticalAlignment = Alignment.CenterVertically,
            horizontalArrangement = Arrangement.spacedBy(6.dp)
        ) {
            Icon(
                imageVector = icon,
                contentDescription = null,
                tint = if (selected) Color.White else MaterialTheme.colorScheme.onSurfaceVariant,
                modifier = Modifier.size(18.dp)
            )
            Text(
                text = title,
                style = MaterialTheme.typography.titleSmall,
                color = if (selected) Color.White else MaterialTheme.colorScheme.onSurfaceVariant
            )
        }
    }
}

@Composable
private fun InstalledBundleCard(
    bundleId: String,
    title: String,
    items: List<ColoringTemplateEntity>,
    isRemoving: Boolean,
    onOpenDownloaded: () -> Unit,
    onRequestRemove: () -> Unit
) {
    Surface(
        shape = RoundedCornerShape(18.dp),
        color = MaterialTheme.colorScheme.surface,
        border = BorderStroke(1.5.dp, Color(0xFF22C55E).copy(alpha = 0.55f)),
        shadowElevation = 2.dp,
        modifier = Modifier
            .fillMaxWidth()
            .testTag("installed_bundle_card_$bundleId")
    ) {
        Row(
            modifier = Modifier
                .fillMaxWidth()
                .padding(14.dp),
            verticalAlignment = Alignment.CenterVertically,
            horizontalArrangement = Arrangement.spacedBy(14.dp)
        ) {
            // 4 local preview thumbnails
            Row(horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                items.take(4).forEach { entity ->
                    Surface(
                        shape = RoundedCornerShape(10.dp),
                        color = Color.White,
                        border = BorderStroke(1.dp, MaterialTheme.colorScheme.outlineVariant),
                        modifier = Modifier.size(width = 58.dp, height = 74.dp)
                    ) {
                        SubcomposeAsyncImage(
                            model = File(entity.localFilePath),
                            contentDescription = entity.title,
                            contentScale = ContentScale.Fit,
                            modifier = Modifier
                                .fillMaxSize()
                                .padding(3.dp)
                        )
                    }
                }
            }

            Column(
                modifier = Modifier.weight(1f),
                verticalArrangement = Arrangement.spacedBy(4.dp)
            ) {
                Row(
                    verticalAlignment = Alignment.CenterVertically,
                    horizontalArrangement = Arrangement.spacedBy(6.dp)
                ) {
                    Icon(
                        imageVector = Icons.Rounded.CheckCircle,
                        contentDescription = null,
                        tint = Color(0xFF16A34A),
                        modifier = Modifier.size(20.dp)
                    )
                    Text(
                        text = title,
                        style = MaterialTheme.typography.titleMedium,
                        fontWeight = FontWeight.Bold
                    )
                }
                Text(
                    text = "${items.size} drawings installed on device • Ready for all games",
                    style = MaterialTheme.typography.bodySmall,
                    color = MaterialTheme.colorScheme.onSurfaceVariant
                )
            }

            Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                OutlinedButton(
                    onClick = onOpenDownloaded,
                    shape = RoundedCornerShape(12.dp),
                    modifier = Modifier.minimumInteractiveComponentSize()
                ) {
                    Text("Open")
                }
                Button(
                    onClick = onRequestRemove,
                    enabled = !isRemoving,
                    colors = ButtonDefaults.buttonColors(
                        containerColor = MaterialTheme.colorScheme.errorContainer,
                        contentColor = MaterialTheme.colorScheme.onErrorContainer
                    ),
                    shape = RoundedCornerShape(12.dp),
                    modifier = Modifier
                        .minimumInteractiveComponentSize()
                        .testTag("remove_bundle_button_$bundleId")
                ) {
                    if (isRemoving) {
                        CircularProgressIndicator(
                            modifier = Modifier.size(16.dp),
                            strokeWidth = 2.dp
                        )
                    } else {
                        Icon(
                            imageVector = Icons.Rounded.DeleteForever,
                            contentDescription = null,
                            modifier = Modifier.size(18.dp)
                        )
                    }
                    Spacer(modifier = Modifier.width(6.dp))
                    Text("Remove")
                }
            }
        }
    }
}

@Composable
private fun AvailableBundleCard(
    bundle: RemoteBundleInfo,
    isInstalled: Boolean,
    installedCount: Int,
    downloadProgress: com.example.bundles.BundleDownloadProgress?,
    anyDownloadRunning: Boolean,
    onInstall: () -> Unit,
    onViewDownloaded: () -> Unit
) {
    Surface(
        shape = RoundedCornerShape(20.dp),
        color = MaterialTheme.colorScheme.surface,
        border = BorderStroke(1.dp, MaterialTheme.colorScheme.outlineVariant),
        shadowElevation = 2.dp,
        modifier = Modifier
            .fillMaxWidth()
            .testTag("available_bundle_card_${bundle.id}")
    ) {
        Column(
            modifier = Modifier
                .fillMaxWidth()
                .padding(16.dp),
            verticalArrangement = Arrangement.spacedBy(12.dp)
        ) {
            Row(
                modifier = Modifier.fillMaxWidth(),
                verticalAlignment = Alignment.CenterVertically,
                horizontalArrangement = Arrangement.spacedBy(14.dp)
            ) {
                // Preview strip (up to 4 thumbnails, with offline vector fallback!)
                val previewCount = maxOf(bundle.previewUrls.size, bundle.offlinePreviewIds.size).coerceIn(1, 4)
                Row(horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                    for (i in 0 until previewCount) {
                        BundlePreviewThumb(
                            imageUrl = bundle.previewUrls.getOrNull(i),
                            offlineRecipeId = bundle.offlinePreviewIds.getOrNull(i)
                        )
                    }
                }

                Column(
                    modifier = Modifier.weight(1f),
                    verticalArrangement = Arrangement.spacedBy(4.dp)
                ) {
                    Row(
                        verticalAlignment = Alignment.CenterVertically,
                        horizontalArrangement = Arrangement.spacedBy(8.dp)
                    ) {
                        Text(
                            text = bundle.title,
                            style = MaterialTheme.typography.titleLarge,
                            fontWeight = FontWeight.Bold
                        )
                        Surface(
                            shape = RoundedCornerShape(50),
                            color = MaterialTheme.colorScheme.primaryContainer
                        ) {
                            Text(
                                text = "${bundle.itemCount} images",
                                style = MaterialTheme.typography.labelSmall,
                                fontWeight = FontWeight.Bold,
                                color = MaterialTheme.colorScheme.onPrimaryContainer,
                                modifier = Modifier.padding(horizontal = 8.dp, vertical = 3.dp)
                            )
                        }
                    }
                    Text(
                        text = bundle.subtitle,
                        style = MaterialTheme.typography.labelLarge,
                        color = MaterialTheme.colorScheme.primary
                    )
                    if (bundle.description.isNotBlank()) {
                        Text(
                            text = bundle.description,
                            style = MaterialTheme.typography.bodySmall,
                            color = MaterialTheme.colorScheme.onSurfaceVariant,
                            maxLines = 2,
                            overflow = TextOverflow.Ellipsis
                        )
                    }
                }

                // Action button
                if (downloadProgress != null) {
                    Surface(
                        shape = RoundedCornerShape(14.dp),
                        color = MaterialTheme.colorScheme.primaryContainer
                    ) {
                        Row(
                            modifier = Modifier.padding(horizontal = 14.dp, vertical = 10.dp),
                            verticalAlignment = Alignment.CenterVertically,
                            horizontalArrangement = Arrangement.spacedBy(8.dp)
                        ) {
                            CircularProgressIndicator(
                                modifier = Modifier.size(18.dp),
                                strokeWidth = 2.5.dp
                            )
                            Text(
                                text = "${downloadProgress.completed}/${downloadProgress.total}",
                                style = MaterialTheme.typography.labelLarge,
                                fontWeight = FontWeight.Bold
                            )
                        }
                    }
                } else if (isInstalled) {
                    OutlinedButton(
                        onClick = onViewDownloaded,
                        shape = RoundedCornerShape(14.dp),
                        modifier = Modifier
                            .height(48.dp)
                            .testTag("bundle_view_installed_${bundle.id}")
                    ) {
                        Icon(
                            imageVector = Icons.Rounded.CheckCircle,
                            contentDescription = null,
                            tint = Color(0xFF16A34A),
                            modifier = Modifier.size(18.dp)
                        )
                        Spacer(modifier = Modifier.width(6.dp))
                        Text("Installed ($installedCount)")
                    }
                } else {
                    Button(
                        onClick = onInstall,
                        enabled = !anyDownloadRunning,
                        shape = RoundedCornerShape(14.dp),
                        modifier = Modifier
                            .height(48.dp)
                            .testTag("download_bundle_button_${bundle.id}")
                    ) {
                        Icon(
                            imageVector = Icons.Rounded.CloudDownload,
                            contentDescription = null,
                            modifier = Modifier.size(20.dp)
                        )
                        Spacer(modifier = Modifier.width(8.dp))
                        Text("Download")
                    }
                }
            }

            if (downloadProgress != null && downloadProgress.total > 0) {
                val fraction = (downloadProgress.completed.toFloat() / downloadProgress.total.toFloat())
                    .coerceIn(0f, 1f)
                Column(verticalArrangement = Arrangement.spacedBy(4.dp)) {
                    LinearProgressIndicator(
                        progress = { fraction },
                        modifier = Modifier
                            .fillMaxWidth()
                            .height(8.dp)
                            .clip(RoundedCornerShape(50))
                    )
                    Text(
                        text = "Installing ${bundle.title}: ${downloadProgress.completed} of ${downloadProgress.total} drawings...",
                        style = MaterialTheme.typography.labelSmall,
                        color = MaterialTheme.colorScheme.onSurfaceVariant
                    )
                }
            }
        }
    }
}

@Composable
private fun BundlePreviewThumb(
    imageUrl: String?,
    offlineRecipeId: String?
) {
    val context = LocalContext.current
    val offlineBitmap by produceState<Bitmap?>(initialValue = null, offlineRecipeId) {
        value = if (!offlineRecipeId.isNullOrBlank()) {
            withContext(Dispatchers.IO) {
                BundleOneDrawingEngine.renderRecipeToBitmap(context, offlineRecipeId, 180, 240)
            }
        } else {
            null
        }
    }

    Surface(
        shape = RoundedCornerShape(10.dp),
        color = Color.White,
        border = BorderStroke(1.dp, MaterialTheme.colorScheme.outlineVariant),
        modifier = Modifier.size(width = 64.dp, height = 82.dp)
    ) {
        if (!imageUrl.isNullOrBlank()) {
            SubcomposeAsyncImage(
                model = imageUrl,
                contentDescription = "Bundle preview",
                contentScale = ContentScale.Fit,
                modifier = Modifier
                    .fillMaxSize()
                    .padding(3.dp),
                error = {
                    val fallback = offlineBitmap
                    if (fallback != null && !fallback.isRecycled) {
                        Image(
                            bitmap = fallback.asImageBitmap(),
                            contentDescription = "Bundle preview",
                            contentScale = ContentScale.Fit,
                            modifier = Modifier.fillMaxSize()
                        )
                    }
                },
                loading = {
                    val fallback = offlineBitmap
                    if (fallback != null && !fallback.isRecycled) {
                        Image(
                            bitmap = fallback.asImageBitmap(),
                            contentDescription = "Bundle preview",
                            contentScale = ContentScale.Fit,
                            modifier = Modifier.fillMaxSize()
                        )
                    }
                }
            )
        } else {
            val fallback = offlineBitmap
            if (fallback != null && !fallback.isRecycled) {
                Image(
                    bitmap = fallback.asImageBitmap(),
                    contentDescription = "Bundle preview",
                    contentScale = ContentScale.Fit,
                    modifier = Modifier
                        .fillMaxSize()
                        .padding(3.dp)
                )
            }
        }
    }
}
