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
import androidx.compose.material.icons.rounded.Apps
import androidx.compose.material.icons.rounded.AutoAwesome
import androidx.compose.material.icons.rounded.CheckCircle
import androidx.compose.material.icons.rounded.CloudDownload
import androidx.compose.material.icons.rounded.DeleteForever
import androidx.compose.material.icons.rounded.DownloadDone
import androidx.compose.material.icons.rounded.Eco
import androidx.compose.material.icons.rounded.Extension
import androidx.compose.material.icons.rounded.Inventory2
import androidx.compose.material.icons.rounded.LocalFireDepartment
import androidx.compose.material.icons.rounded.Palette
import androidx.compose.material.icons.rounded.Refresh
import androidx.compose.material.icons.rounded.WorkspacePremium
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
import com.example.bundles.BundleDifficulty
import com.example.bundles.BundleGameType
import com.example.bundles.BundleOneDrawingEngine
import com.example.bundles.GitHubBundleManager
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
    initialSubTab: Int = if (bundleTemplates.isEmpty()) 1 else 0,
    initialGameType: BundleGameType = BundleGameType.COLOR_FILL,
    lockedGameType: BundleGameType? = null
) {
    var selectedGameType by remember(lockedGameType, initialGameType) {
        mutableStateOf(lockedGameType ?: initialGameType)
    }
    val activeGameType = lockedGameType ?: selectedGameType

    val gameTypeForBundleId: (String) -> BundleGameType = remember(catalogState.bundles) {
        { bundleId -> GitHubBundleManager.resolveGameType(bundleId, catalogState.bundles) }
    }

    val colorFillBundleCount = remember(catalogState.bundles) {
        catalogState.bundles.count { it.gameType == BundleGameType.COLOR_FILL }
    }
    val jigsawBundleCount = remember(catalogState.bundles) {
        catalogState.bundles.count { it.gameType == BundleGameType.JIGSAW }
    }

    val scopedTemplates = remember(bundleTemplates, activeGameType, catalogState.bundles) {
        bundleTemplates.filter { gameTypeForBundleId(it.bundleId) == activeGameType }
    }
    val scopedCatalogBundles = remember(catalogState.bundles, activeGameType) {
        catalogState.bundles.filter { it.gameType == activeGameType }
    }

    // Default to Install sub-tab if no bundles are downloaded yet in the active game tab!
    var subTab by remember(activeGameType) {
        mutableIntStateOf(if (scopedTemplates.isEmpty()) 1 else initialSubTab)
    }
    var selectedDifficulty by remember(activeGameType) { mutableStateOf(BundleDifficulty.ALL) }
    var selectedCategory by remember(activeGameType) { mutableStateOf("All") }
    var confirmRemoveBundleId by remember { mutableStateOf<String?>(null) }

    LaunchedEffect(Unit) {
        if (catalogState.bundles.isEmpty() && !catalogState.isLoadingCatalog) {
            onRefreshCatalog()
        }
    }

    val difficultyForBundleId: (String) -> BundleDifficulty = remember(catalogState.bundles) {
        { bundleId -> GitHubBundleManager.resolveDifficulty(bundleId, catalogState.bundles) }
    }

    val installedByBundleId = remember(scopedTemplates) {
        scopedTemplates.groupBy { it.bundleId }
    }

    // Counts for Downloaded sub-tab difficulty pills (drawing counts)
    val downloadedCountByDifficulty = remember(scopedTemplates, catalogState.bundles) {
        mapOf(
            BundleDifficulty.ALL to scopedTemplates.size,
            BundleDifficulty.NORMAL to scopedTemplates.count { difficultyForBundleId(it.bundleId) == BundleDifficulty.NORMAL },
            BundleDifficulty.MEDIUM to scopedTemplates.count { difficultyForBundleId(it.bundleId) == BundleDifficulty.MEDIUM },
            BundleDifficulty.HARD to scopedTemplates.count { difficultyForBundleId(it.bundleId) == BundleDifficulty.HARD }
        )
    }

    // Counts for Install sub-tab difficulty pills (available bundle counts)
    val catalogCountByDifficulty = remember(scopedCatalogBundles) {
        mapOf(
            BundleDifficulty.ALL to scopedCatalogBundles.size,
            BundleDifficulty.NORMAL to scopedCatalogBundles.count { it.difficulty == BundleDifficulty.NORMAL },
            BundleDifficulty.MEDIUM to scopedCatalogBundles.count { it.difficulty == BundleDifficulty.MEDIUM },
            BundleDifficulty.HARD to scopedCatalogBundles.count { it.difficulty == BundleDifficulty.HARD }
        )
    }

    val difficultyFilteredTemplates = remember(scopedTemplates, selectedDifficulty, activeGameType, catalogState.bundles) {
        if (activeGameType == BundleGameType.JIGSAW || selectedDifficulty == BundleDifficulty.ALL) scopedTemplates
        else scopedTemplates.filter { difficultyForBundleId(it.bundleId) == selectedDifficulty }
    }

    val categories = remember(difficultyFilteredTemplates) {
        val cats = difficultyFilteredTemplates.mapNotNull { it.category.takeIf(String::isNotBlank) }.distinct().sorted()
        listOf("All") + cats
    }

    val effectiveSelectedCategory = if (selectedCategory in categories) selectedCategory else "All"

    val filteredDownloaded = remember(difficultyFilteredTemplates, effectiveSelectedCategory) {
        if (effectiveSelectedCategory == "All") difficultyFilteredTemplates
        else difficultyFilteredTemplates.filter { it.category.equals(effectiveSelectedCategory, ignoreCase = true) }
    }

    val filteredInstalledBundles = remember(installedByBundleId, selectedDifficulty, activeGameType, catalogState.bundles) {
        if (activeGameType == BundleGameType.JIGSAW || selectedDifficulty == BundleDifficulty.ALL) {
            installedByBundleId.entries.toList()
        } else {
            installedByBundleId.entries.filter { (bundleId, _) ->
                difficultyForBundleId(bundleId) == selectedDifficulty
            }
        }
    }

    val filteredAvailableBundles = remember(scopedCatalogBundles, selectedDifficulty, activeGameType) {
        if (activeGameType == BundleGameType.JIGSAW || selectedDifficulty == BundleDifficulty.ALL) {
            scopedCatalogBundles
        } else {
            scopedCatalogBundles.filter { it.difficulty == selectedDifficulty }
        }
    }

    Column(
        modifier = Modifier.fillMaxSize(),
        verticalArrangement = Arrangement.spacedBy(10.dp)
    ) {
        // Top row: Game-Type Switcher (Color Fill | Jigsaw) + Downloaded/Install sub-tabs + Refresh action
        Row(
            modifier = Modifier
                .fillMaxWidth()
                .horizontalScroll(rememberScrollState()),
            verticalAlignment = Alignment.CenterVertically,
            horizontalArrangement = Arrangement.spacedBy(10.dp)
        ) {
            if (lockedGameType == null) {
                Surface(
                    shape = RoundedCornerShape(14.dp),
                    color = MaterialTheme.colorScheme.surface,
                    border = BorderStroke(1.5.dp, MaterialTheme.colorScheme.primary.copy(alpha = 0.35f))
                ) {
                    Row(
                        modifier = Modifier.padding(4.dp),
                        horizontalArrangement = Arrangement.spacedBy(4.dp)
                    ) {
                        SubTabChip(
                            title = "Color Fill ($colorFillBundleCount)",
                            icon = Icons.Rounded.Palette,
                            selected = activeGameType == BundleGameType.COLOR_FILL,
                            testTag = "packages_gametype_color_fill",
                            onClick = { selectedGameType = BundleGameType.COLOR_FILL }
                        )
                        SubTabChip(
                            title = "Jigsaw ($jigsawBundleCount)",
                            icon = Icons.Rounded.Extension,
                            selected = activeGameType == BundleGameType.JIGSAW,
                            testTag = "packages_gametype_jigsaw",
                            onClick = { selectedGameType = BundleGameType.JIGSAW }
                        )
                    }
                }
            }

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
                        title = "${stringResource(R.string.packages_downloaded)} (${scopedTemplates.size})",
                        icon = Icons.Rounded.DownloadDone,
                        selected = subTab == 0,
                        testTag = "packages_subtab_downloaded",
                        onClick = { subTab = 0 }
                    )
                    SubTabChip(
                        title = "${stringResource(R.string.packages_install)} (${scopedCatalogBundles.size.coerceAtLeast(1)})",
                        icon = Icons.Rounded.CloudDownload,
                        selected = subTab == 1,
                        testTag = "packages_subtab_install",
                        onClick = { subTab = 1 }
                    )
                }
            }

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
            } else if (scopedTemplates.isNotEmpty()) {
                Text(
                    text = if (activeGameType == BundleGameType.JIGSAW) {
                        "Tap any picture to launch Jigsaw Puzzle directly!"
                    } else {
                        "Tap any drawing to play • Also usable in Color by Number, Speed Color & Trace"
                    },
                    style = MaterialTheme.typography.labelMedium,
                    color = MaterialTheme.colorScheme.onSurfaceVariant,
                    maxLines = 1,
                    overflow = TextOverflow.Ellipsis
                )
            }
        }

        // Difficulty Category Top Bar (All | Normal | Medium | Hard) — shown for Color Fill bundles
        if (activeGameType == BundleGameType.COLOR_FILL) {
            DifficultyCategoryTopBar(
                selectedDifficulty = selectedDifficulty,
                countsByDifficulty = if (subTab == 0) downloadedCountByDifficulty else catalogCountByDifficulty,
                onSelectDifficulty = { tier ->
                    selectedDifficulty = tier
                    selectedCategory = "All"
                }
            )
        }

        if (subTab == 0) {
            // SUB-TAB 1: DOWNLOADED DRAWINGS / JIGSAW PICTURES
            if (scopedTemplates.isEmpty()) {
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
                                    imageVector = if (activeGameType == BundleGameType.JIGSAW) {
                                        Icons.Rounded.Extension
                                    } else {
                                        Icons.Rounded.Inventory2
                                    },
                                    contentDescription = null,
                                    tint = MaterialTheme.colorScheme.primary,
                                    modifier = Modifier.size(34.dp)
                                )
                            }
                            Text(
                                text = if (activeGameType == BundleGameType.JIGSAW) {
                                    "No Jigsaw Bundles Downloaded Yet"
                                } else {
                                    "No Drawing Bundles Downloaded Yet"
                                },
                                style = MaterialTheme.typography.titleLarge,
                                fontWeight = FontWeight.Bold,
                                textAlign = TextAlign.Center
                            )
                            Text(
                                text = if (activeGameType == BundleGameType.JIGSAW) {
                                    "Install Jigsaw Bundle 1 (50 vibrant full-color scenes across Animals, Space, Ocean, Vehicles & Castles) from the Install tab!"
                                } else {
                                    "Install Color Fill Bundle 1 (100 kid-friendly drawings) or future GitHub bundles from the Install tab!"
                                },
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
                                Text(
                                    if (activeGameType == BundleGameType.JIGSAW) {
                                        "Browse & Install Jigsaw Bundles"
                                    } else {
                                        "Browse & Install Bundles"
                                    }
                                )
                            }
                        }
                    }
                }
            } else if (difficultyFilteredTemplates.isEmpty()) {
                Box(
                    modifier = Modifier.fillMaxSize(),
                    contentAlignment = Alignment.Center
                ) {
                    Surface(
                        shape = RoundedCornerShape(22.dp),
                        color = MaterialTheme.colorScheme.surface,
                        border = BorderStroke(1.5.dp, MaterialTheme.colorScheme.outlineVariant),
                        modifier = Modifier.fillMaxWidth(0.62f)
                    ) {
                        Column(
                            modifier = Modifier.padding(24.dp),
                            horizontalAlignment = Alignment.CenterHorizontally,
                            verticalArrangement = Arrangement.spacedBy(10.dp)
                        ) {
                            DifficultyBadgePill(difficulty = selectedDifficulty)
                            Text(
                                text = "No ${selectedDifficulty.label} Bundles Installed Yet",
                                style = MaterialTheme.typography.titleLarge,
                                fontWeight = FontWeight.Bold,
                                textAlign = TextAlign.Center
                            )
                            Text(
                                text = "Browse the Install tab under ${selectedDifficulty.label} to download bundles for this level.",
                                style = MaterialTheme.typography.bodyMedium,
                                color = MaterialTheme.colorScheme.onSurfaceVariant,
                                textAlign = TextAlign.Center
                            )
                            Button(
                                onClick = { subTab = 1 },
                                shape = RoundedCornerShape(14.dp),
                                modifier = Modifier
                                    .height(48.dp)
                                    .testTag("packages_browse_tier_install_button")
                            ) {
                                Icon(Icons.Rounded.CloudDownload, contentDescription = null)
                                Spacer(modifier = Modifier.width(8.dp))
                                Text("Browse ${selectedDifficulty.label} Bundles")
                            }
                        }
                    }
                }
            } else {
                // Theme category filter row scoped to the selected difficulty tier
                Row(
                    modifier = Modifier
                        .fillMaxWidth()
                        .horizontalScroll(rememberScrollState()),
                    horizontalArrangement = Arrangement.spacedBy(8.dp)
                ) {
                    categories.forEach { cat ->
                        FilterChip(
                            selected = effectiveSelectedCategory == cat,
                            onClick = { selectedCategory = cat },
                            label = {
                                val count = if (cat == "All") difficultyFilteredTemplates.size
                                else difficultyFilteredTemplates.count { it.category.equals(cat, ignoreCase = true) }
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
                        if (activeGameType == BundleGameType.JIGSAW) {
                            JigsawDownloadedTemplateCard(
                                template = template,
                                isSelected = template.id == selectedTemplateId,
                                onClick = { onSelectTemplateAndPlay(template) }
                            )
                        } else {
                            TemplateThumbnailCard(
                                template = template,
                                isSelected = template.id == selectedTemplateId,
                                onClick = { onSelectTemplateAndPlay(template) },
                                onDelete = null
                            )
                        }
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
                // Section 1: Installed Bundles (filtered by difficulty, with Remove button)
                if (filteredInstalledBundles.isNotEmpty()) {
                    item(key = "installed_header") {
                        Text(
                            text = if (selectedDifficulty == BundleDifficulty.ALL) {
                                "Installed Bundles (${filteredInstalledBundles.size})"
                            } else {
                                "Installed ${selectedDifficulty.label} Bundles (${filteredInstalledBundles.size})"
                            },
                            style = MaterialTheme.typography.titleMedium,
                            fontWeight = FontWeight.Bold,
                            color = MaterialTheme.colorScheme.onBackground
                        )
                    }

                    items(filteredInstalledBundles, key = { "inst_${it.key}" }) { (bundleId, items) ->
                        val remoteMatch = catalogState.bundles.firstOrNull { it.id == bundleId }
                        val bundleTitle = remoteMatch?.title
                            ?: bundleId.replace('-', ' ').replaceFirstChar { it.uppercase() }
                        val isRemoving = catalogState.removingBundleId == bundleId
                        val bundleDiff = difficultyForBundleId(bundleId)

                        InstalledBundleCard(
                            bundleId = bundleId,
                            title = bundleTitle,
                            difficulty = bundleDiff,
                            isJigsaw = activeGameType == BundleGameType.JIGSAW,
                            items = items,
                            isRemoving = isRemoving,
                            onOpenDownloaded = {
                                selectedDifficulty = bundleDiff
                                selectedCategory = "All"
                                subTab = 0
                            },
                            onRequestRemove = { confirmRemoveBundleId = bundleId }
                        )
                    }
                }

                // Section 2: Available GitHub Bundles (filtered by difficulty)
                item(key = "available_header") {
                    Row(
                        modifier = Modifier.fillMaxWidth(),
                        verticalAlignment = Alignment.CenterVertically,
                        horizontalArrangement = Arrangement.SpaceBetween
                    ) {
                        Text(
                            text = if (selectedDifficulty == BundleDifficulty.ALL) {
                                "Available Bundles (${filteredAvailableBundles.size})"
                            } else {
                                "${selectedDifficulty.label} Level Bundles (${filteredAvailableBundles.size})"
                            },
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

                if (filteredAvailableBundles.isEmpty()) {
                    item(key = "empty_tier_card") {
                        Surface(
                            shape = RoundedCornerShape(20.dp),
                            color = MaterialTheme.colorScheme.surface,
                            border = BorderStroke(1.2.dp, MaterialTheme.colorScheme.outlineVariant),
                            modifier = Modifier.fillMaxWidth()
                        ) {
                            Column(
                                modifier = Modifier
                                    .fillMaxWidth()
                                    .padding(24.dp),
                                horizontalAlignment = Alignment.CenterHorizontally,
                                verticalArrangement = Arrangement.spacedBy(8.dp)
                            ) {
                                DifficultyBadgePill(difficulty = selectedDifficulty)
                                Text(
                                    text = "${selectedDifficulty.label} Level Bundles Coming Soon!",
                                    style = MaterialTheme.typography.titleMedium,
                                    fontWeight = FontWeight.Bold
                                )
                                Text(
                                    text = "New ${selectedDifficulty.label.lowercase()}-level intricate coloring bundles will appear right here as soon as they are published.",
                                    style = MaterialTheme.typography.bodySmall,
                                    color = MaterialTheme.colorScheme.onSurfaceVariant,
                                    textAlign = TextAlign.Center
                                )
                            }
                        }
                    }
                } else {
                    items(filteredAvailableBundles, key = { "avail_${it.id}" }) { bundle ->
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
                            onViewDownloaded = {
                                selectedDifficulty = bundle.difficulty
                                selectedCategory = "All"
                                subTab = 0
                            }
                        )
                    }
                }
            }
        }
    }

    // Confirm Remove Bundle dialog
    val removeId = confirmRemoveBundleId
    if (removeId != null) {
        val count = installedByBundleId[removeId]?.size ?: 0
        val title = catalogState.bundles.firstOrNull { it.id == removeId }?.title ?: removeId
        val itemNoun = if (gameTypeForBundleId(removeId) == BundleGameType.JIGSAW) "scenes" else "drawings"
        AlertDialog(
            onDismissRequest = { confirmRemoveBundleId = null },
            title = { Text("Remove $title?") },
            text = {
                Text("This will delete all $count $itemNoun from $title off this device. You can always download it again later.")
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
private fun DifficultyCategoryTopBar(
    selectedDifficulty: BundleDifficulty,
    countsByDifficulty: Map<BundleDifficulty, Int>,
    onSelectDifficulty: (BundleDifficulty) -> Unit
) {
    Row(
        modifier = Modifier
            .fillMaxWidth()
            .horizontalScroll(rememberScrollState()),
        horizontalArrangement = Arrangement.spacedBy(8.dp),
        verticalAlignment = Alignment.CenterVertically
    ) {
        BundleDifficulty.selectableTiers.forEach { tier ->
            val isSelected = selectedDifficulty == tier
            val accent = difficultyAccentColor(tier)
            val icon = when (tier) {
                BundleDifficulty.ALL -> Icons.Rounded.Apps
                BundleDifficulty.NORMAL -> Icons.Rounded.Eco
                BundleDifficulty.MEDIUM -> Icons.Rounded.LocalFireDepartment
                BundleDifficulty.HARD -> Icons.Rounded.WorkspacePremium
            }
            val count = countsByDifficulty[tier] ?: 0
            Surface(
                shape = RoundedCornerShape(50),
                color = if (isSelected) accent else MaterialTheme.colorScheme.surface,
                border = BorderStroke(
                    width = if (isSelected) 0.dp else 1.2.dp,
                    color = if (isSelected) Color.Transparent else accent.copy(alpha = 0.45f)
                ),
                shadowElevation = if (isSelected) 3.dp else 0.dp,
                modifier = Modifier
                    .clip(RoundedCornerShape(50))
                    .clickable { onSelectDifficulty(tier) }
                    .minimumInteractiveComponentSize()
                    .testTag("packages_difficulty_tab_${tier.key}")
            ) {
                Row(
                    modifier = Modifier.padding(horizontal = 14.dp, vertical = 8.dp),
                    verticalAlignment = Alignment.CenterVertically,
                    horizontalArrangement = Arrangement.spacedBy(6.dp)
                ) {
                    Icon(
                        imageVector = icon,
                        contentDescription = null,
                        tint = if (isSelected) Color.White else accent,
                        modifier = Modifier.size(18.dp)
                    )
                    Text(
                        text = tier.label,
                        style = MaterialTheme.typography.labelLarge,
                        fontWeight = FontWeight.Bold,
                        color = if (isSelected) Color.White else MaterialTheme.colorScheme.onSurface
                    )
                    Surface(
                        shape = RoundedCornerShape(50),
                        color = if (isSelected) Color.White.copy(alpha = 0.24f) else accent.copy(alpha = 0.14f)
                    ) {
                        Text(
                            text = count.toString(),
                            style = MaterialTheme.typography.labelSmall,
                            fontWeight = FontWeight.Bold,
                            color = if (isSelected) Color.White else accent,
                            modifier = Modifier.padding(horizontal = 7.dp, vertical = 2.dp)
                        )
                    }
                }
            }
        }
    }
}

private fun difficultyAccentColor(difficulty: BundleDifficulty): Color = when (difficulty) {
    BundleDifficulty.ALL -> Color(0xFF2563EB)
    BundleDifficulty.NORMAL -> Color(0xFF10B981)
    BundleDifficulty.MEDIUM -> Color(0xFFF59E0B)
    BundleDifficulty.HARD -> Color(0xFFE11D48)
}

@Composable
private fun DifficultyBadgePill(difficulty: BundleDifficulty) {
    val accent = difficultyAccentColor(difficulty)
    val icon = when (difficulty) {
        BundleDifficulty.NORMAL -> Icons.Rounded.Eco
        BundleDifficulty.MEDIUM -> Icons.Rounded.LocalFireDepartment
        BundleDifficulty.HARD -> Icons.Rounded.WorkspacePremium
        BundleDifficulty.ALL -> Icons.Rounded.AutoAwesome
    }
    Surface(
        shape = RoundedCornerShape(50),
        color = accent.copy(alpha = 0.14f),
        border = BorderStroke(1.dp, accent.copy(alpha = 0.45f))
    ) {
        Row(
            modifier = Modifier.padding(horizontal = 8.dp, vertical = 3.dp),
            verticalAlignment = Alignment.CenterVertically,
            horizontalArrangement = Arrangement.spacedBy(4.dp)
        ) {
            Icon(
                imageVector = icon,
                contentDescription = null,
                tint = accent,
                modifier = Modifier.size(13.dp)
            )
            Text(
                text = difficulty.label,
                style = MaterialTheme.typography.labelSmall,
                fontWeight = FontWeight.Bold,
                color = accent
            )
        }
    }
}

@Composable
private fun JigsawDownloadedTemplateCard(
    template: ColoringTemplateEntity,
    isSelected: Boolean,
    onClick: () -> Unit
) {
    Surface(
        onClick = onClick,
        shape = RoundedCornerShape(18.dp),
        color = if (isSelected) MaterialTheme.colorScheme.primaryContainer else MaterialTheme.colorScheme.surface,
        border = BorderStroke(
            width = if (isSelected) 2.5.dp else 1.dp,
            color = if (isSelected) MaterialTheme.colorScheme.primary else MaterialTheme.colorScheme.outlineVariant
        ),
        shadowElevation = if (isSelected) 4.dp else 1.dp,
        modifier = Modifier
            .fillMaxWidth()
            .testTag("jigsaw_downloaded_card_${template.id}")
    ) {
        Column(
            modifier = Modifier.padding(8.dp),
            verticalArrangement = Arrangement.spacedBy(6.dp)
        ) {
            Box(
                modifier = Modifier
                    .fillMaxWidth()
                    .aspectRatio(1f)
                    .clip(RoundedCornerShape(12.dp))
                    .background(Color.White)
            ) {
                SubcomposeAsyncImage(
                    model = File(template.localFilePath),
                    contentDescription = template.title,
                    contentScale = ContentScale.Crop,
                    modifier = Modifier.fillMaxSize()
                )
                if (template.category.isNotBlank()) {
                    Surface(
                        shape = RoundedCornerShape(8.dp),
                        color = MaterialTheme.colorScheme.secondaryContainer.copy(alpha = 0.94f),
                        modifier = Modifier
                            .align(Alignment.TopStart)
                            .padding(6.dp)
                    ) {
                        Text(
                            text = template.category,
                            style = MaterialTheme.typography.labelSmall,
                            fontWeight = FontWeight.Bold,
                            color = MaterialTheme.colorScheme.onSecondaryContainer,
                            modifier = Modifier.padding(horizontal = 6.dp, vertical = 2.dp)
                        )
                    }
                }
                if (isSelected) {
                    Icon(
                        imageVector = Icons.Rounded.CheckCircle,
                        contentDescription = "Selected",
                        tint = MaterialTheme.colorScheme.primary,
                        modifier = Modifier
                            .align(Alignment.TopEnd)
                            .padding(6.dp)
                            .size(22.dp)
                            .background(Color.White, CircleShape)
                    )
                }
            }
            Text(
                text = template.title,
                style = MaterialTheme.typography.labelLarge,
                fontWeight = FontWeight.Bold,
                color = MaterialTheme.colorScheme.onSurface,
                maxLines = 1,
                overflow = TextOverflow.Ellipsis,
                modifier = Modifier.padding(horizontal = 2.dp)
            )
        }
    }
}

@Composable
private fun InstalledBundleCard(
    bundleId: String,
    title: String,
    difficulty: BundleDifficulty,
    isJigsaw: Boolean,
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
                        modifier = if (isJigsaw) Modifier.size(64.dp) else Modifier.size(width = 58.dp, height = 74.dp)
                    ) {
                        SubcomposeAsyncImage(
                            model = File(entity.localFilePath),
                            contentDescription = entity.title,
                            contentScale = if (isJigsaw) ContentScale.Crop else ContentScale.Fit,
                            modifier = Modifier
                                .fillMaxSize()
                                .padding(if (isJigsaw) 0.dp else 3.dp)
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
                        fontWeight = FontWeight.Bold,
                        maxLines = 1,
                        overflow = TextOverflow.Ellipsis,
                        modifier = Modifier.weight(1f, fill = false)
                    )
                    if (isJigsaw) {
                        Surface(
                            shape = RoundedCornerShape(50),
                            color = MaterialTheme.colorScheme.secondaryContainer
                        ) {
                            Text(
                                text = "Jigsaw",
                                style = MaterialTheme.typography.labelSmall,
                                fontWeight = FontWeight.Bold,
                                color = MaterialTheme.colorScheme.onSecondaryContainer,
                                modifier = Modifier.padding(horizontal = 8.dp, vertical = 3.dp)
                            )
                        }
                    } else {
                        DifficultyBadgePill(difficulty = difficulty)
                    }
                }
                Text(
                    text = if (isJigsaw) {
                        "${items.size} scenes installed on device • Ready for Jigsaw Puzzle"
                    } else {
                        "${items.size} drawings installed on device • Ready for all games"
                    },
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
                val isJigsaw = bundle.gameType == BundleGameType.JIGSAW
                Row(horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                    for (i in 0 until previewCount) {
                        BundlePreviewThumb(
                            imageUrl = bundle.previewUrls.getOrNull(i),
                            offlineRecipeId = bundle.offlinePreviewIds.getOrNull(i),
                            isSquare = isJigsaw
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
                            fontWeight = FontWeight.Bold,
                            maxLines = 1,
                            overflow = TextOverflow.Ellipsis,
                            modifier = Modifier.weight(1f, fill = false)
                        )
                        if (isJigsaw) {
                            Surface(
                                shape = RoundedCornerShape(50),
                                color = MaterialTheme.colorScheme.secondaryContainer
                            ) {
                                Text(
                                    text = "Jigsaw",
                                    style = MaterialTheme.typography.labelSmall,
                                    fontWeight = FontWeight.Bold,
                                    color = MaterialTheme.colorScheme.onSecondaryContainer,
                                    modifier = Modifier.padding(horizontal = 8.dp, vertical = 3.dp)
                                )
                            }
                        } else {
                            DifficultyBadgePill(difficulty = bundle.difficulty)
                        }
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
                        text = "Installing ${bundle.title}: ${downloadProgress.completed} of ${downloadProgress.total} ${if (bundle.gameType == BundleGameType.JIGSAW) "scenes" else "drawings"}...",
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
    offlineRecipeId: String?,
    isSquare: Boolean = false
) {
    val context = LocalContext.current
    val offlineBitmap by produceState<Bitmap?>(initialValue = null, offlineRecipeId, isSquare) {
        value = if (!offlineRecipeId.isNullOrBlank()) {
            withContext(Dispatchers.IO) {
                if (isSquare) {
                    BundleOneDrawingEngine.renderRecipeToBitmap(context, offlineRecipeId, 200, 200)
                } else {
                    BundleOneDrawingEngine.renderRecipeToBitmap(context, offlineRecipeId, 180, 240)
                }
            }
        } else {
            null
        }
    }

    val thumbModifier = if (isSquare) {
        Modifier.size(72.dp)
    } else {
        Modifier.size(width = 64.dp, height = 82.dp)
    }
    val scaleMode = if (isSquare) ContentScale.Crop else ContentScale.Fit

    Surface(
        shape = RoundedCornerShape(10.dp),
        color = Color.White,
        border = BorderStroke(1.dp, MaterialTheme.colorScheme.outlineVariant),
        modifier = thumbModifier
    ) {
        if (!imageUrl.isNullOrBlank()) {
            SubcomposeAsyncImage(
                model = imageUrl,
                contentDescription = "Bundle preview",
                contentScale = scaleMode,
                modifier = Modifier
                    .fillMaxSize()
                    .padding(if (isSquare) 0.dp else 3.dp),
                error = {
                    val fallback = offlineBitmap
                    if (fallback != null && !fallback.isRecycled) {
                        Image(
                            bitmap = fallback.asImageBitmap(),
                            contentDescription = "Bundle preview",
                            contentScale = scaleMode,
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
                            contentScale = scaleMode,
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
                    contentScale = scaleMode,
                    modifier = Modifier
                        .fillMaxSize()
                        .padding(if (isSquare) 0.dp else 3.dp)
                )
            }
        }
    }
}
