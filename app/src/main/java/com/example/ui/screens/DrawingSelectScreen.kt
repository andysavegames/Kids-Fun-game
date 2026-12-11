package com.example.ui.screens

import android.graphics.Bitmap
import androidx.activity.compose.BackHandler
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.horizontalScroll
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.WindowInsets
import androidx.compose.foundation.layout.aspectRatio
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.safeDrawing
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.layout.windowInsetsPadding
import androidx.compose.foundation.lazy.grid.GridCells
import androidx.compose.foundation.lazy.grid.LazyVerticalGrid
import androidx.compose.foundation.lazy.grid.items
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.rounded.ArrowBack
import androidx.compose.material.icons.rounded.AddPhotoAlternate
import androidx.compose.material.icons.rounded.Collections
import androidx.compose.material.icons.rounded.Groups
import androidx.compose.material.icons.rounded.ImageSearch
import androidx.compose.material.icons.rounded.Inventory2
import androidx.compose.material.icons.rounded.Person
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.material3.minimumInteractiveComponentSize
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import com.example.R
import com.example.bundles.BundleCatalogUiState
import com.example.bundles.RemoteBundleInfo
import com.example.data.ColoringTemplateEntity
import com.example.multiplayer.DrawableGameDescriptor
import com.example.ui.components.PackagesTabContent
import com.example.ui.components.SearchImageTabContent
import com.example.ui.components.TemplateThumbnailCard

/**
 * Step 3: Select Drawing to Color with four clear tabs:
 * - Tab 0: Templates (built-in starter coloring pages)
 * - Tab 1: Search Image (Google Images & Pinterest B&W Clip Art WebView with click-and-hold Import & Crop)
 * - Tab 2: Packages (Downloaded bundle drawings & Install GitHub bundles like Color Fill Bundle 1)
 * - Tab 3: Import Drawing (pick blank drawing from device + reuse previously imported sheets)
 */
@Composable
fun DrawingSelectScreen(
    game: DrawableGameDescriptor,
    playerCount: Int,
    templates: List<ColoringTemplateEntity>,
    selectedTemplateId: String?,
    bundleCatalogState: BundleCatalogUiState,
    isImportingWebImage: Boolean,
    onRefreshBundleCatalog: () -> Unit,
    onInstallBundle: (RemoteBundleInfo) -> Unit,
    onRemoveBundle: (String) -> Unit,
    onImportWebImageUrl: (urlOrDataUri: String, title: String) -> Unit,
    onImportCroppedBitmap: (bitmap: Bitmap, title: String) -> Unit,
    onSelectTemplateAndPlay: (ColoringTemplateEntity) -> Unit,
    onDeleteImportedTemplate: (ColoringTemplateEntity) -> Unit,
    onImportDrawingClick: () -> Unit,
    onNavigateBack: () -> Unit
) {
    BackHandler(onBack = onNavigateBack)

    // 0 = Templates, 1 = Search Image, 2 = Packages, 3 = Import Drawing
    var selectedTab by remember { mutableIntStateOf(0) }

    val builtInTemplates = remember(templates) { templates.filter { it.isBuiltIn } }
    val bundleTemplates = remember(templates) {
        templates.filter {
            !it.isBuiltIn &&
                it.bundleId.isNotBlank() &&
                com.example.bundles.GitHubBundleManager.resolveGameType(it.bundleId) == com.example.bundles.BundleGameType.COLOR_FILL
        }
    }
    val importedTemplates = remember(templates) { templates.filter { !it.isBuiltIn && it.bundleId.isBlank() } }
    val isSinglePlayer = playerCount == 1

    Column(
        modifier = Modifier
            .fillMaxSize()
            .background(
                Brush.linearGradient(
                    colors = listOf(
                        MaterialTheme.colorScheme.background,
                        MaterialTheme.colorScheme.surfaceContainer
                    )
                )
            )
            .windowInsetsPadding(WindowInsets.safeDrawing)
            .padding(horizontal = 20.dp, vertical = 12.dp)
    ) {
        // Header Row with Back, Title, 4-Tab Switcher (Templates | Search Image | Packages | Import Drawing) & Mode Badge
        Row(
            modifier = Modifier.fillMaxWidth(),
            verticalAlignment = Alignment.CenterVertically,
            horizontalArrangement = Arrangement.spacedBy(10.dp)
        ) {
            IconButton(
                onClick = onNavigateBack,
                modifier = Modifier
                    .minimumInteractiveComponentSize()
                    .testTag("drawing_select_back_button")
            ) {
                Icon(
                    imageVector = Icons.AutoMirrored.Rounded.ArrowBack,
                    contentDescription = stringResource(R.string.action_back)
                )
            }

            Column(modifier = Modifier.weight(1f)) {
                Text(
                    text = stringResource(R.string.drawing_select_title),
                    style = MaterialTheme.typography.titleLarge,
                    color = MaterialTheme.colorScheme.onBackground,
                    maxLines = 1
                )
                Text(
                    text = "${stringResource(game.titleRes)} • ${if (isSinglePlayer) "Single Player" else "$playerCount Players"}",
                    style = MaterialTheme.typography.bodySmall,
                    color = MaterialTheme.colorScheme.onSurfaceVariant,
                    maxLines = 1
                )
            }

            // 4-Tab Switcher: Templates | Search Image | Packages | Import Drawing
            Surface(
                shape = RoundedCornerShape(16.dp),
                color = MaterialTheme.colorScheme.surface,
                shadowElevation = 2.dp,
                border = BorderStroke(1.dp, MaterialTheme.colorScheme.outlineVariant)
            ) {
                Row(
                    modifier = Modifier
                        .horizontalScroll(rememberScrollState())
                        .padding(4.dp),
                    horizontalArrangement = Arrangement.spacedBy(4.dp)
                ) {
                    TabPillButton(
                        title = stringResource(R.string.tab_templates),
                        icon = Icons.Rounded.Collections,
                        isSelected = selectedTab == 0,
                        testTag = "tab_templates_button",
                        onClick = { selectedTab = 0 }
                    )
                    TabPillButton(
                        title = stringResource(R.string.tab_search_image),
                        icon = Icons.Rounded.ImageSearch,
                        isSelected = selectedTab == 1,
                        testTag = "tab_search_image_button",
                        onClick = { selectedTab = 1 }
                    )
                    TabPillButton(
                        title = if (bundleTemplates.isNotEmpty()) {
                            "${stringResource(R.string.tab_packages)} (${bundleTemplates.size})"
                        } else {
                            stringResource(R.string.tab_packages)
                        },
                        icon = Icons.Rounded.Inventory2,
                        isSelected = selectedTab == 2,
                        testTag = "tab_packages_button",
                        onClick = { selectedTab = 2 }
                    )
                    TabPillButton(
                        title = if (importedTemplates.isNotEmpty()) {
                            "${stringResource(R.string.tab_import_drawing)} (${importedTemplates.size})"
                        } else {
                            stringResource(R.string.tab_import_drawing)
                        },
                        icon = Icons.Rounded.AddPhotoAlternate,
                        isSelected = selectedTab == 3,
                        testTag = "tab_import_drawing_button",
                        onClick = { selectedTab = 3 }
                    )
                }
            }

            // Compact Mode Pill
            Surface(
                shape = RoundedCornerShape(50),
                color = if (isSinglePlayer) MaterialTheme.colorScheme.primaryContainer
                else MaterialTheme.colorScheme.secondaryContainer
            ) {
                Row(
                    modifier = Modifier.padding(horizontal = 10.dp, vertical = 7.dp),
                    verticalAlignment = Alignment.CenterVertically,
                    horizontalArrangement = Arrangement.spacedBy(4.dp)
                ) {
                    Icon(
                        imageVector = if (isSinglePlayer) Icons.Rounded.Person else Icons.Rounded.Groups,
                        contentDescription = null,
                        tint = if (isSinglePlayer) MaterialTheme.colorScheme.onPrimaryContainer
                        else MaterialTheme.colorScheme.onSecondaryContainer,
                        modifier = Modifier.size(17.dp)
                    )
                    Text(
                        text = if (isSinglePlayer) "1P" else "${playerCount}P",
                        style = MaterialTheme.typography.labelLarge,
                        color = if (isSinglePlayer) MaterialTheme.colorScheme.onPrimaryContainer
                        else MaterialTheme.colorScheme.onSecondaryContainer
                    )
                }
            }
        }

        Spacer(modifier = Modifier.height(10.dp))

        when (selectedTab) {
            0 -> {
                // TAB 1: Built-in Starter Templates
                LazyVerticalGrid(
                    columns = GridCells.Adaptive(minSize = 180.dp),
                    horizontalArrangement = Arrangement.spacedBy(16.dp),
                    verticalArrangement = Arrangement.spacedBy(16.dp),
                    contentPadding = PaddingValues(bottom = 12.dp),
                    modifier = Modifier.fillMaxSize()
                ) {
                    items(builtInTemplates, key = { it.id }) { template ->
                        TemplateThumbnailCard(
                            template = template,
                            isSelected = template.id == selectedTemplateId,
                            onClick = { onSelectTemplateAndPlay(template) },
                            onDelete = null
                        )
                    }
                }
            }

            1 -> {
                // TAB 2: Google Images & Pinterest B&W Clip Art Search with Long-Press Import & Crop
                SearchImageTabContent(
                    isImporting = isImportingWebImage,
                    onDirectImportUrl = onImportWebImageUrl,
                    onImportCroppedBitmap = onImportCroppedBitmap
                )
            }

            2 -> {
                // TAB 3: Packages (Color Fill line-art bundles only — Jigsaw bundles live in Jigsaw/Packages)
                PackagesTabContent(
                    bundleTemplates = bundleTemplates,
                    selectedTemplateId = selectedTemplateId,
                    catalogState = bundleCatalogState,
                    onRefreshCatalog = onRefreshBundleCatalog,
                    onInstallBundle = onInstallBundle,
                    onRemoveBundle = onRemoveBundle,
                    onSelectTemplateAndPlay = onSelectTemplateAndPlay,
                    lockedGameType = com.example.bundles.BundleGameType.COLOR_FILL
                )
            }

            else -> {
                // TAB 4: Import Drawing (Device Picker + Saved Imported Drawings)
                if (importedTemplates.isEmpty()) {
                    Box(
                        modifier = Modifier
                            .fillMaxSize()
                            .padding(24.dp),
                        contentAlignment = Alignment.Center
                    ) {
                        Surface(
                            shape = RoundedCornerShape(26.dp),
                            color = MaterialTheme.colorScheme.surface,
                            shadowElevation = 2.dp,
                            border = BorderStroke(2.dp, MaterialTheme.colorScheme.secondary.copy(alpha = 0.5f)),
                            modifier = Modifier.fillMaxWidth(0.65f)
                        ) {
                            Column(
                                modifier = Modifier.padding(32.dp),
                                horizontalAlignment = Alignment.CenterHorizontally,
                                verticalArrangement = Arrangement.spacedBy(14.dp)
                            ) {
                                Box(
                                    modifier = Modifier
                                        .size(72.dp)
                                        .clip(CircleShape)
                                        .background(MaterialTheme.colorScheme.secondaryContainer),
                                    contentAlignment = Alignment.Center
                                ) {
                                    Icon(
                                        imageVector = Icons.Rounded.AddPhotoAlternate,
                                        contentDescription = null,
                                        tint = MaterialTheme.colorScheme.secondary,
                                        modifier = Modifier.size(38.dp)
                                    )
                                }
                                Text(
                                    text = stringResource(R.string.import_empty_title),
                                    style = MaterialTheme.typography.headlineSmall,
                                    color = MaterialTheme.colorScheme.onSurface
                                )
                                Text(
                                    text = stringResource(R.string.import_empty_subtitle),
                                    style = MaterialTheme.typography.bodyLarge,
                                    color = MaterialTheme.colorScheme.onSurfaceVariant,
                                    textAlign = TextAlign.Center
                                )
                                Spacer(modifier = Modifier.height(4.dp))
                                Button(
                                    onClick = onImportDrawingClick,
                                    colors = ButtonDefaults.buttonColors(
                                        containerColor = MaterialTheme.colorScheme.secondary,
                                        contentColor = Color.White
                                    ),
                                    shape = RoundedCornerShape(14.dp),
                                    modifier = Modifier
                                        .height(54.dp)
                                        .testTag("import_tab_empty_pick_button")
                                ) {
                                    Icon(
                                        imageVector = Icons.Rounded.AddPhotoAlternate,
                                        contentDescription = null,
                                        modifier = Modifier.size(22.dp)
                                    )
                                    Spacer(modifier = Modifier.width(8.dp))
                                    Text(
                                        text = stringResource(R.string.hub_import_drawing),
                                        style = MaterialTheme.typography.titleMedium
                                    )
                                }
                            }
                        }
                    }
                } else {
                    LazyVerticalGrid(
                        columns = GridCells.Adaptive(minSize = 180.dp),
                        horizontalArrangement = Arrangement.spacedBy(16.dp),
                        verticalArrangement = Arrangement.spacedBy(16.dp),
                        contentPadding = PaddingValues(bottom = 12.dp),
                        modifier = Modifier.fillMaxSize()
                    ) {
                        item(key = "import_new_blank_card") {
                            Surface(
                                shape = RoundedCornerShape(18.dp),
                                color = MaterialTheme.colorScheme.secondaryContainer.copy(alpha = 0.55f),
                                border = BorderStroke(2.dp, MaterialTheme.colorScheme.secondary),
                                modifier = Modifier
                                    .clip(RoundedCornerShape(18.dp))
                                    .clickable(onClick = onImportDrawingClick)
                                    .testTag("import_tab_add_new_card")
                            ) {
                                Column(
                                    modifier = Modifier
                                        .fillMaxWidth()
                                        .padding(10.dp),
                                    horizontalAlignment = Alignment.CenterHorizontally
                                ) {
                                    Box(
                                        modifier = Modifier
                                            .fillMaxWidth()
                                            .aspectRatio(3f / 4f)
                                            .clip(RoundedCornerShape(12.dp))
                                            .background(Color.White.copy(alpha = 0.78f)),
                                        contentAlignment = Alignment.Center
                                    ) {
                                        Column(
                                            horizontalAlignment = Alignment.CenterHorizontally,
                                            verticalArrangement = Arrangement.spacedBy(10.dp),
                                            modifier = Modifier.padding(12.dp)
                                        ) {
                                            Box(
                                                modifier = Modifier
                                                    .size(56.dp)
                                                    .clip(CircleShape)
                                                    .background(MaterialTheme.colorScheme.secondary),
                                                contentAlignment = Alignment.Center
                                            ) {
                                                Icon(
                                                    imageVector = Icons.Rounded.AddPhotoAlternate,
                                                    contentDescription = null,
                                                    tint = Color.White,
                                                    modifier = Modifier.size(30.dp)
                                                )
                                            }
                                            Text(
                                                text = "Pick New Blank Drawing",
                                                style = MaterialTheme.typography.titleSmall,
                                                color = MaterialTheme.colorScheme.onSecondaryContainer,
                                                textAlign = TextAlign.Center
                                            )
                                        }
                                    }
                                    Spacer(modifier = Modifier.height(6.dp))
                                    Text(
                                        text = stringResource(R.string.hub_import_drawing),
                                        style = MaterialTheme.typography.titleSmall,
                                        color = MaterialTheme.colorScheme.onSecondaryContainer
                                    )
                                }
                            }
                        }

                        items(importedTemplates, key = { it.id }) { template ->
                            TemplateThumbnailCard(
                                template = template,
                                isSelected = template.id == selectedTemplateId,
                                onClick = { onSelectTemplateAndPlay(template) },
                                onDelete = { onDeleteImportedTemplate(template) }
                            )
                        }
                    }
                }
            }
        }
    }
}

@Composable
private fun TabPillButton(
    title: String,
    icon: androidx.compose.ui.graphics.vector.ImageVector,
    isSelected: Boolean,
    testTag: String,
    onClick: () -> Unit
) {
    Surface(
        shape = RoundedCornerShape(12.dp),
        color = if (isSelected) MaterialTheme.colorScheme.primary else Color.Transparent,
        modifier = Modifier
            .clip(RoundedCornerShape(12.dp))
            .clickable(onClick = onClick)
            .minimumInteractiveComponentSize()
            .testTag(testTag)
    ) {
        Row(
            modifier = Modifier.padding(horizontal = 12.dp, vertical = 9.dp),
            verticalAlignment = Alignment.CenterVertically,
            horizontalArrangement = Arrangement.spacedBy(6.dp)
        ) {
            Icon(
                imageVector = icon,
                contentDescription = null,
                tint = if (isSelected) Color.White else MaterialTheme.colorScheme.onSurfaceVariant,
                modifier = Modifier.size(18.dp)
            )
            Text(
                text = title,
                style = MaterialTheme.typography.titleSmall,
                color = if (isSelected) Color.White else MaterialTheme.colorScheme.onSurfaceVariant
            )
        }
    }
}
