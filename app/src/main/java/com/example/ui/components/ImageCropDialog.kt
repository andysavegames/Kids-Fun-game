package com.example.ui.components

import android.graphics.Bitmap
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.background
import androidx.compose.foundation.gestures.detectDragGestures
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxHeight
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.Check
import androidx.compose.material.icons.rounded.Close
import androidx.compose.material.icons.rounded.Crop
import androidx.compose.material.icons.rounded.RestartAlt
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedButton
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableFloatStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.asImageBitmap
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.input.pointer.pointerInput
import androidx.compose.ui.layout.onSizeChanged
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.IntOffset
import androidx.compose.ui.unit.IntSize
import androidx.compose.ui.unit.dp
import androidx.compose.ui.window.Dialog
import androidx.compose.ui.window.DialogProperties
import kotlin.math.hypot
import kotlin.math.roundToInt

private enum class CropDragHandle {
    NONE,
    TOP_LEFT,
    TOP_RIGHT,
    BOTTOM_LEFT,
    BOTTOM_RIGHT,
    MOVE_BOX
}

private data class FittedImageRect(
    val left: Float,
    val top: Float,
    val width: Float,
    val height: Float
)

private fun computeFittedImageRect(
    containerWidth: Float,
    containerHeight: Float,
    bitmapWidth: Int,
    bitmapHeight: Int
): FittedImageRect {
    val safeContainerW = containerWidth.coerceAtLeast(1f)
    val safeContainerH = containerHeight.coerceAtLeast(1f)
    val bmpAspect = bitmapWidth.coerceAtLeast(1).toFloat() / bitmapHeight.coerceAtLeast(1).toFloat()
    val containerAspect = safeContainerW / safeContainerH

    val fittedW: Float
    val fittedH: Float
    if (bmpAspect > containerAspect) {
        fittedW = safeContainerW
        fittedH = safeContainerW / bmpAspect
    } else {
        fittedH = safeContainerH
        fittedW = safeContainerH * bmpAspect
    }
    return FittedImageRect(
        left = (safeContainerW - fittedW) / 2f,
        top = (safeContainerH - fittedH) / 2f,
        width = fittedW.coerceAtLeast(1f),
        height = fittedH.coerceAtLeast(1f)
    )
}

/**
 * Interactive classroom smart-board image cropper.
 * Renders a solid white paper sheet strictly under the fitted image bounds over a dark backdrop
 * so transparent black-line-art PNGs remain crisp and legible, with pixel-exact 1:1 crop handle alignment.
 */
@Composable
fun ImageCropDialog(
    sourceBitmap: Bitmap,
    title: String,
    onConfirmCrop: (Bitmap) -> Unit,
    onDismiss: () -> Unit
) {
    // Normalized crop coordinates [0f..1f] relative to the fitted image rectangle
    var cropLeft by remember(sourceBitmap) { mutableFloatStateOf(0.04f) }
    var cropTop by remember(sourceBitmap) { mutableFloatStateOf(0.04f) }
    var cropRight by remember(sourceBitmap) { mutableFloatStateOf(0.96f) }
    var cropBottom by remember(sourceBitmap) { mutableFloatStateOf(0.96f) }

    val imageBitmap = remember(sourceBitmap) { sourceBitmap.asImageBitmap() }
    var stageSizePx by remember { mutableStateOf(IntSize.Zero) }
    var activeHandle by remember { mutableStateOf(CropDragHandle.NONE) }

    val minSpan = 0.12f
    val density = LocalDensity.current

    Dialog(
        onDismissRequest = onDismiss,
        properties = DialogProperties(usePlatformDefaultWidth = false)
    ) {
        Surface(
            shape = RoundedCornerShape(24.dp),
            color = MaterialTheme.colorScheme.surface,
            tonalElevation = 8.dp,
            modifier = Modifier
                .fillMaxWidth(0.92f)
                .fillMaxHeight(0.92f)
                .testTag("image_crop_dialog")
        ) {
            Column(
                modifier = Modifier
                    .fillMaxSize()
                    .padding(16.dp),
                verticalArrangement = Arrangement.spacedBy(12.dp)
            ) {
                // Header Row
                Row(
                    modifier = Modifier.fillMaxWidth(),
                    verticalAlignment = Alignment.CenterVertically,
                    horizontalArrangement = Arrangement.spacedBy(12.dp)
                ) {
                    Row(
                        modifier = Modifier.weight(1f),
                        verticalAlignment = Alignment.CenterVertically,
                        horizontalArrangement = Arrangement.spacedBy(8.dp)
                    ) {
                        Icon(
                            imageVector = Icons.Rounded.Crop,
                            contentDescription = null,
                            tint = MaterialTheme.colorScheme.primary
                        )
                        Column(modifier = Modifier.weight(1f)) {
                            Text(
                                text = "Crop Drawing",
                                style = MaterialTheme.typography.titleLarge,
                                fontWeight = FontWeight.Bold,
                                maxLines = 1,
                                overflow = TextOverflow.Ellipsis
                            )
                            Text(
                                text = "Drag the 4 corners or move box to frame the drawing • $title",
                                style = MaterialTheme.typography.bodySmall,
                                color = MaterialTheme.colorScheme.onSurfaceVariant,
                                maxLines = 1,
                                overflow = TextOverflow.Ellipsis
                            )
                        }
                    }

                    Row(
                        horizontalArrangement = Arrangement.spacedBy(8.dp),
                        verticalAlignment = Alignment.CenterVertically
                    ) {
                        OutlinedButton(
                            onClick = {
                                cropLeft = 0f
                                cropTop = 0f
                                cropRight = 1f
                                cropBottom = 1f
                            },
                            shape = RoundedCornerShape(14.dp),
                            modifier = Modifier
                                .height(44.dp)
                                .testTag("crop_reset_button")
                        ) {
                            Icon(Icons.Rounded.RestartAlt, contentDescription = null, modifier = Modifier.size(18.dp))
                            Spacer(modifier = Modifier.width(6.dp))
                            Text("Full Image", maxLines = 1, softWrap = false)
                        }
                        IconButton(
                            onClick = onDismiss,
                            modifier = Modifier.size(44.dp)
                        ) {
                            Icon(Icons.Rounded.Close, contentDescription = "Close cropper")
                        }
                    }
                }

                // Crop Workspace: dark outer mat + solid white sheet strictly beneath the fitted image
                Box(
                    modifier = Modifier
                        .fillMaxWidth()
                        .weight(1f)
                        .clip(RoundedCornerShape(16.dp))
                        .background(Color(0xFF0F172A))
                        .padding(16.dp),
                    contentAlignment = Alignment.Center
                ) {
                    Canvas(
                        modifier = Modifier
                            .fillMaxSize()
                            .onSizeChanged { stageSizePx = it }
                            .pointerInput(sourceBitmap, stageSizePx) {
                                if (stageSizePx.width <= 0 || stageSizePx.height <= 0) return@pointerInput
                                val fitted = computeFittedImageRect(
                                    containerWidth = stageSizePx.width.toFloat(),
                                    containerHeight = stageSizePx.height.toFloat(),
                                    bitmapWidth = sourceBitmap.width,
                                    bitmapHeight = sourceBitmap.height
                                )
                                val hitRadius = with(density) { 44.dp.toPx() }

                                detectDragGestures(
                                    onDragStart = { start ->
                                        val lx = fitted.left + cropLeft * fitted.width
                                        val rx = fitted.left + cropRight * fitted.width
                                        val ty = fitted.top + cropTop * fitted.height
                                        val by = fitted.top + cropBottom * fitted.height

                                        val cornerDistances = listOf(
                                            CropDragHandle.TOP_LEFT to hypot(start.x - lx, start.y - ty),
                                            CropDragHandle.TOP_RIGHT to hypot(start.x - rx, start.y - ty),
                                            CropDragHandle.BOTTOM_LEFT to hypot(start.x - lx, start.y - by),
                                            CropDragHandle.BOTTOM_RIGHT to hypot(start.x - rx, start.y - by)
                                        )
                                        val nearestCorner = cornerDistances.minByOrNull { it.second }

                                        activeHandle = when {
                                            nearestCorner != null && nearestCorner.second <= hitRadius -> nearestCorner.first
                                            start.x in lx..rx && start.y in ty..by -> CropDragHandle.MOVE_BOX
                                            else -> CropDragHandle.NONE
                                        }
                                    },
                                    onDragEnd = { activeHandle = CropDragHandle.NONE },
                                    onDragCancel = { activeHandle = CropDragHandle.NONE },
                                    onDrag = { change, dragAmount ->
                                        change.consume()
                                        val dx = dragAmount.x / fitted.width
                                        val dy = dragAmount.y / fitted.height
                                        when (activeHandle) {
                                            CropDragHandle.TOP_LEFT -> {
                                                cropLeft = (cropLeft + dx).coerceIn(0f, cropRight - minSpan)
                                                cropTop = (cropTop + dy).coerceIn(0f, cropBottom - minSpan)
                                            }
                                            CropDragHandle.TOP_RIGHT -> {
                                                cropRight = (cropRight + dx).coerceIn(cropLeft + minSpan, 1f)
                                                cropTop = (cropTop + dy).coerceIn(0f, cropBottom - minSpan)
                                            }
                                            CropDragHandle.BOTTOM_LEFT -> {
                                                cropLeft = (cropLeft + dx).coerceIn(0f, cropRight - minSpan)
                                                cropBottom = (cropBottom + dy).coerceIn(cropTop + minSpan, 1f)
                                            }
                                            CropDragHandle.BOTTOM_RIGHT -> {
                                                cropRight = (cropRight + dx).coerceIn(cropLeft + minSpan, 1f)
                                                cropBottom = (cropBottom + dy).coerceIn(cropTop + minSpan, 1f)
                                            }
                                            CropDragHandle.MOVE_BOX -> {
                                                val w = cropRight - cropLeft
                                                val h = cropBottom - cropTop
                                                val nextL = (cropLeft + dx).coerceIn(0f, 1f - w)
                                                val nextT = (cropTop + dy).coerceIn(0f, 1f - h)
                                                cropLeft = nextL
                                                cropRight = nextL + w
                                                cropTop = nextT
                                                cropBottom = nextT + h
                                            }
                                            CropDragHandle.NONE -> Unit
                                        }
                                    }
                                )
                            }
                    ) {
                        val fitted = computeFittedImageRect(
                            containerWidth = size.width,
                            containerHeight = size.height,
                            bitmapWidth = sourceBitmap.width,
                            bitmapHeight = sourceBitmap.height
                        )
                        val imgLeft = fitted.left
                        val imgTop = fitted.top
                        val fittedW = fitted.width
                        val fittedH = fitted.height

                        // 1. Solid white sheet strictly behind the fitted image bounds (makes transparent PNGs crisp!)
                        drawRect(
                            color = Color.White,
                            topLeft = Offset(imgLeft, imgTop),
                            size = Size(fittedW, fittedH)
                        )

                        // 2. Source bitmap drawn into the exact same pixel-aligned rectangle
                        drawImage(
                            image = imageBitmap,
                            dstOffset = IntOffset(imgLeft.roundToInt(), imgTop.roundToInt()),
                            dstSize = IntSize(
                                fittedW.roundToInt().coerceAtLeast(1),
                                fittedH.roundToInt().coerceAtLeast(1)
                            )
                        )

                        val lx = imgLeft + cropLeft * fittedW
                        val rx = imgLeft + cropRight * fittedW
                        val ty = imgTop + cropTop * fittedH
                        val by = imgTop + cropBottom * fittedH
                        val bw = (rx - lx).coerceAtLeast(1f)
                        val bh = (by - ty).coerceAtLeast(1f)

                        // 3. Dimming scrim outside selected crop region (within image sheet bounds)
                        val scrim = Color(0xFF0F172A).copy(alpha = 0.54f)
                        drawRect(scrim, topLeft = Offset(imgLeft, imgTop), size = Size(fittedW, (ty - imgTop).coerceAtLeast(0f)))
                        drawRect(scrim, topLeft = Offset(imgLeft, by), size = Size(fittedW, (imgTop + fittedH - by).coerceAtLeast(0f)))
                        drawRect(scrim, topLeft = Offset(imgLeft, ty), size = Size((lx - imgLeft).coerceAtLeast(0f), (by - ty).coerceAtLeast(0f)))
                        drawRect(scrim, topLeft = Offset(rx, ty), size = Size((imgLeft + fittedW - rx).coerceAtLeast(0f), (by - ty).coerceAtLeast(0f)))

                        // 4. Rule-of-thirds guides (clearly visible on white paper)
                        val gridColor = Color(0xFF0284C7).copy(alpha = 0.35f)
                        for (i in 1..2) {
                            val gx = lx + bw * i / 3f
                            val gy = ty + bh * i / 3f
                            drawLine(gridColor, Offset(gx, ty), Offset(gx, by), strokeWidth = 1.6f)
                            drawLine(gridColor, Offset(lx, gy), Offset(rx, gy), strokeWidth = 1.6f)
                        }

                        // 5. Crisp high-contrast crop frame border
                        drawRect(
                            color = Color(0xFF0284C7),
                            topLeft = Offset(lx, ty),
                            size = Size(bw, bh),
                            style = Stroke(width = 4.5f)
                        )

                        // 6. 4 Chunky Corner Handles
                        val handleR = with(density) { 12.dp.toPx() }
                        listOf(
                            Offset(lx, ty),
                            Offset(rx, ty),
                            Offset(lx, by),
                            Offset(rx, by)
                        ).forEach { corner ->
                            drawCircle(color = Color(0xFF0284C7), radius = handleR + 3f, center = corner)
                            drawCircle(color = Color.White, radius = handleR - 1f, center = corner)
                        }
                    }
                }

                // Bottom Action Row
                Row(
                    modifier = Modifier.fillMaxWidth(),
                    verticalAlignment = Alignment.CenterVertically,
                    horizontalArrangement = Arrangement.SpaceBetween
                ) {
                    val pxW = ((cropRight - cropLeft) * sourceBitmap.width).roundToInt().coerceAtLeast(1)
                    val pxH = ((cropBottom - cropTop) * sourceBitmap.height).roundToInt().coerceAtLeast(1)
                    Text(
                        text = "Selected Area: $pxW × $pxH px",
                        style = MaterialTheme.typography.labelLarge,
                        color = MaterialTheme.colorScheme.onSurfaceVariant,
                        maxLines = 1,
                        overflow = TextOverflow.Ellipsis
                    )

                    Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                        OutlinedButton(
                            onClick = onDismiss,
                            shape = RoundedCornerShape(14.dp),
                            modifier = Modifier.height(48.dp)
                        ) {
                            Text("Cancel", maxLines = 1, softWrap = false)
                        }
                        Button(
                            onClick = {
                                val x = (cropLeft * sourceBitmap.width).roundToInt().coerceIn(0, sourceBitmap.width - 1)
                                val y = (cropTop * sourceBitmap.height).roundToInt().coerceIn(0, sourceBitmap.height - 1)
                                val w = ((cropRight - cropLeft) * sourceBitmap.width)
                                    .roundToInt()
                                    .coerceIn(1, sourceBitmap.width - x)
                                val h = ((cropBottom - cropTop) * sourceBitmap.height)
                                    .roundToInt()
                                    .coerceIn(1, sourceBitmap.height - y)
                                val cropped = Bitmap.createBitmap(sourceBitmap, x, y, w, h)
                                onConfirmCrop(cropped)
                            },
                            colors = ButtonDefaults.buttonColors(
                                containerColor = MaterialTheme.colorScheme.primary,
                                contentColor = Color.White
                            ),
                            shape = RoundedCornerShape(14.dp),
                            modifier = Modifier
                                .height(48.dp)
                                .testTag("confirm_crop_import_button")
                        ) {
                            Icon(Icons.Rounded.Check, contentDescription = null)
                            Spacer(modifier = Modifier.width(6.dp))
                            Text("Crop & Import into Game", maxLines = 1, softWrap = false)
                        }
                    }
                }
            }
        }
    }
}
