package com.example.game.jigsawpuzzle

import android.graphics.Bitmap
import android.graphics.BitmapFactory
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.horizontalScroll
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.aspectRatio
import androidx.compose.foundation.layout.fillMaxHeight
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.grid.GridCells
import androidx.compose.foundation.lazy.grid.LazyVerticalGrid
import androidx.compose.foundation.lazy.grid.items
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.CheckCircle
import androidx.compose.material.icons.rounded.Close
import androidx.compose.material.icons.rounded.CloudDownload
import androidx.compose.material.icons.rounded.Collections
import androidx.compose.material.icons.rounded.Extension
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.FilterChip
import androidx.compose.material3.FilterChipDefaults
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.material3.minimumInteractiveComponentSize
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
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
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.compose.ui.window.Dialog
import androidx.compose.ui.window.DialogProperties
import coil.compose.AsyncImage
import com.example.bundles.BundleOneDrawingEngine
import com.example.data.ColoringTemplateEntity
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext
import java.io.File

internal sealed class JigsawPictureOption {
    abstract val id: String
    abstract val title: String
    abstract val category: String

    data class BuiltIn(
        val themeIndex: Int,
        override val title: String
    ) : JigsawPictureOption() {
        override val id: String = "builtin_$themeIndex"
        override val category: String = "Built-In"
    }

    data class BundleItem(
        val template: ColoringTemplateEntity
    ) : JigsawPictureOption() {
        override val id: String = template.id
        override val title: String = template.title
        override val category: String = template.category.ifBlank { "Bundle" }
    }
}

internal fun loadJigsawPictureBitmap(
    context: android.content.Context,
    option: JigsawPictureOption,
    sizePx: Int = 540
): Bitmap {
    return when (option) {
        is JigsawPictureOption.BuiltIn -> renderBuiltInJigsawBitmap(option.themeIndex, sizePx)
        is JigsawPictureOption.BundleItem -> {
            val filePath = option.template.localFilePath
            val decoded = if (filePath.isNotBlank() && File(filePath).exists()) {
                runCatching { BitmapFactory.decodeFile(filePath) }.getOrNull()
            } else {
                null
            }
            val raw = decoded ?: run {
                val recipeId = option.template.id.substringAfter("${option.template.bundleId}_", "")
                if (recipeId.isNotBlank()) {
                    BundleOneDrawingEngine.renderRecipeToBitmap(context, recipeId, sizePx, sizePx)
                } else {
                    null
                }
            } ?: renderBuiltInJigsawBitmap(0, sizePx)

            if (raw.width == sizePx && raw.height == sizePx) {
                raw
            } else {
                val squareSide = minOf(raw.width, raw.height)
                val xOff = (raw.width - squareSide) / 2
                val yOff = (raw.height - squareSide) / 2
                val cropped = Bitmap.createBitmap(raw, xOff, yOff, squareSide, squareSide)
                val scaled = Bitmap.createScaledBitmap(cropped, sizePx, sizePx, true)
                if (cropped !== raw && cropped !== scaled && !cropped.isRecycled) cropped.recycle()
                if (raw !== scaled && !raw.isRecycled) raw.recycle()
                scaled
            }
        }
    }
}

@Composable
internal fun JigsawPicturePickerDialog(
    pictures: List<JigsawPictureOption>,
    selectedPictureId: String,
    hasInstalledJigsawBundle: Boolean,
    onSelectPicture: (JigsawPictureOption) -> Unit,
    onOpenJigsawPackages: () -> Unit,
    onDismiss: () -> Unit
) {
    val categories = remember(pictures) {
        val cats = pictures.map { it.category }.distinct()
        listOf("All") + cats
    }
    var selectedCategory by remember { mutableStateOf("All") }
    val effectiveCategory = if (selectedCategory in categories) selectedCategory else "All"

    val filteredPictures = remember(pictures, effectiveCategory) {
        if (effectiveCategory == "All") pictures
        else pictures.filter { it.category.equals(effectiveCategory, ignoreCase = true) }
    }

    Dialog(
        onDismissRequest = onDismiss,
        properties = DialogProperties(usePlatformDefaultWidth = false)
    ) {
        Surface(
            shape = RoundedCornerShape(26.dp),
            color = MaterialTheme.colorScheme.surface,
            shadowElevation = 10.dp,
            border = BorderStroke(1.5.dp, MaterialTheme.colorScheme.outlineVariant),
            modifier = Modifier
                .fillMaxWidth(0.92f)
                .fillMaxHeight(0.88f)
                .testTag("jigsaw_picture_picker_dialog")
        ) {
            Column(
                modifier = Modifier
                    .fillMaxSize()
                    .padding(horizontal = 20.dp, vertical = 16.dp),
                verticalArrangement = Arrangement.spacedBy(12.dp)
            ) {
                // Header
                Row(
                    modifier = Modifier.fillMaxWidth(),
                    verticalAlignment = Alignment.CenterVertically,
                    horizontalArrangement = Arrangement.spacedBy(12.dp)
                ) {
                    Box(
                        modifier = Modifier
                            .size(44.dp)
                            .clip(RoundedCornerShape(14.dp))
                            .background(MaterialTheme.colorScheme.primaryContainer),
                        contentAlignment = Alignment.Center
                    ) {
                        Icon(
                            imageVector = Icons.Rounded.Collections,
                            contentDescription = null,
                            tint = MaterialTheme.colorScheme.primary,
                            modifier = Modifier.size(24.dp)
                        )
                    }
                    Column(modifier = Modifier.weight(1f)) {
                        Text(
                            text = "Choose Jigsaw Picture",
                            style = MaterialTheme.typography.titleLarge,
                            fontWeight = FontWeight.Bold,
                            color = MaterialTheme.colorScheme.onSurface
                        )
                        Text(
                            text = "${pictures.size} pictures available • Tap any scene to start a puzzle",
                            style = MaterialTheme.typography.bodySmall,
                            color = MaterialTheme.colorScheme.onSurfaceVariant
                        )
                    }

                    Button(
                        onClick = {
                            onDismiss()
                            onOpenJigsawPackages()
                        },
                        shape = RoundedCornerShape(14.dp),
                        colors = ButtonDefaults.buttonColors(
                            containerColor = if (hasInstalledJigsawBundle) {
                                MaterialTheme.colorScheme.secondaryContainer
                            } else {
                                MaterialTheme.colorScheme.secondary
                            },
                            contentColor = if (hasInstalledJigsawBundle) {
                                MaterialTheme.colorScheme.onSecondaryContainer
                            } else {
                                Color.White
                            }
                        ),
                        contentPadding = PaddingValues(horizontal = 14.dp, vertical = 8.dp),
                        modifier = Modifier
                            .height(48.dp)
                            .testTag("jigsaw_picker_open_packages_button")
                    ) {
                        Icon(
                            imageVector = if (hasInstalledJigsawBundle) Icons.Rounded.Extension else Icons.Rounded.CloudDownload,
                            contentDescription = null,
                            modifier = Modifier.size(18.dp)
                        )
                        Spacer(modifier = Modifier.width(6.dp))
                        Text(
                            text = if (hasInstalledJigsawBundle) "Jigsaw Bundles" else "Get 50-Scene Bundle",
                            style = MaterialTheme.typography.labelLarge,
                            fontWeight = FontWeight.Bold,
                            maxLines = 1,
                            softWrap = false
                        )
                    }

                    IconButton(
                        onClick = onDismiss,
                        modifier = Modifier
                            .minimumInteractiveComponentSize()
                            .testTag("jigsaw_picker_close_button")
                    ) {
                        Icon(
                            imageVector = Icons.Rounded.Close,
                            contentDescription = "Close picture picker"
                        )
                    }
                }

                // Category filter chips
                Row(
                    modifier = Modifier
                        .fillMaxWidth()
                        .horizontalScroll(rememberScrollState()),
                    horizontalArrangement = Arrangement.spacedBy(8.dp)
                ) {
                    categories.forEach { cat ->
                        val count = if (cat == "All") pictures.size else pictures.count { it.category == cat }
                        FilterChip(
                            selected = effectiveCategory == cat,
                            onClick = { selectedCategory = cat },
                            label = {
                                Text(
                                    text = "$cat ($count)",
                                    maxLines = 1,
                                    softWrap = false
                                )
                            },
                            colors = FilterChipDefaults.filterChipColors(
                                selectedContainerColor = MaterialTheme.colorScheme.primaryContainer,
                                selectedLabelColor = MaterialTheme.colorScheme.onPrimaryContainer
                            ),
                            modifier = Modifier.testTag("jigsaw_cat_${cat.lowercase().replace(" ", "_")}")
                        )
                    }
                }

                // Picture Grid
                LazyVerticalGrid(
                    columns = GridCells.Adaptive(minSize = 142.dp),
                    horizontalArrangement = Arrangement.spacedBy(12.dp),
                    verticalArrangement = Arrangement.spacedBy(12.dp),
                    contentPadding = PaddingValues(bottom = 8.dp),
                    modifier = Modifier
                        .fillMaxWidth()
                        .weight(1f)
                ) {
                    items(filteredPictures, key = { it.id }) { option ->
                        JigsawPictureThumbCard(
                            option = option,
                            isSelected = option.id == selectedPictureId,
                            onClick = {
                                onSelectPicture(option)
                                onDismiss()
                            }
                        )
                    }
                }
            }
        }
    }
}

@Composable
private fun JigsawPictureThumbCard(
    option: JigsawPictureOption,
    isSelected: Boolean,
    onClick: () -> Unit
) {
    val context = LocalContext.current
    Surface(
        onClick = onClick,
        shape = RoundedCornerShape(18.dp),
        color = if (isSelected) MaterialTheme.colorScheme.primaryContainer else MaterialTheme.colorScheme.surfaceContainerLow,
        border = BorderStroke(
            width = if (isSelected) 2.5.dp else 1.dp,
            color = if (isSelected) MaterialTheme.colorScheme.primary else MaterialTheme.colorScheme.outlineVariant
        ),
        shadowElevation = if (isSelected) 3.dp else 1.dp,
        modifier = Modifier
            .fillMaxWidth()
            .testTag("jigsaw_picture_item_${option.id}")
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
                when (option) {
                    is JigsawPictureOption.BuiltIn -> {
                        val bmp by produceState<Bitmap?>(initialValue = null, option.themeIndex) {
                            value = withContext(Dispatchers.IO) {
                                renderBuiltInJigsawBitmap(option.themeIndex, 240)
                            }
                        }
                        if (bmp != null && !bmp!!.isRecycled) {
                            Image(
                                bitmap = bmp!!.asImageBitmap(),
                                contentDescription = option.title,
                                contentScale = ContentScale.Crop,
                                modifier = Modifier.fillMaxSize()
                            )
                        }
                    }

                    is JigsawPictureOption.BundleItem -> {
                        val file = remember(option.template.localFilePath) {
                            File(option.template.localFilePath)
                        }
                        if (file.exists()) {
                            AsyncImage(
                                model = file,
                                contentDescription = option.title,
                                contentScale = ContentScale.Crop,
                                modifier = Modifier.fillMaxSize()
                            )
                        } else {
                            val bmp by produceState<Bitmap?>(initialValue = null, option.id) {
                                value = withContext(Dispatchers.IO) {
                                    loadJigsawPictureBitmap(context, option, 240)
                                }
                            }
                            if (bmp != null && !bmp!!.isRecycled) {
                                Image(
                                    bitmap = bmp!!.asImageBitmap(),
                                    contentDescription = option.title,
                                    contentScale = ContentScale.Crop,
                                    modifier = Modifier.fillMaxSize()
                                )
                            }
                        }
                    }
                }

                if (isSelected) {
                    Box(
                        modifier = Modifier
                            .align(Alignment.TopEnd)
                            .padding(6.dp)
                            .size(24.dp)
                            .clip(CircleShape)
                            .background(Color.White),
                        contentAlignment = Alignment.Center
                    ) {
                        Icon(
                            imageVector = Icons.Rounded.CheckCircle,
                            contentDescription = "Selected",
                            tint = MaterialTheme.colorScheme.primary,
                            modifier = Modifier.size(22.dp)
                        )
                    }
                }
            }

            Column(modifier = Modifier.padding(horizontal = 2.dp)) {
                Text(
                    text = option.title,
                    style = MaterialTheme.typography.labelLarge,
                    fontWeight = FontWeight.Bold,
                    color = MaterialTheme.colorScheme.onSurface,
                    maxLines = 1,
                    overflow = TextOverflow.Ellipsis
                )
                Text(
                    text = option.category,
                    style = MaterialTheme.typography.labelSmall,
                    color = MaterialTheme.colorScheme.onSurfaceVariant,
                    maxLines = 1,
                    overflow = TextOverflow.Ellipsis
                )
            }
        }
    }
}
