package com.example.ui.components

import android.graphics.Bitmap
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.gestures.detectDragGestures
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.BoxWithConstraints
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
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.asImageBitmap
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.input.pointer.pointerInput
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.text.font.FontWeight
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

/**
 * Interactive classroom smart-board image cropper.
 * Lets teachers drag any of the 4 large corner handles or slide the crop box to trim
 * margins/watermarks from a Google Images or Pinterest drawing and import straight into the game.
 */
@Composable
fun ImageCropDialog(
    sourceBitmap: Bitmap,
    title: String,
    onConfirmCrop: (Bitmap) -> Unit,
    onDismiss: () -> Unit
) {
    // Normalized crop coordinates [0f..1f] relative to the fitted image rectangle
    var cropLeft by remember(sourceBitmap) { mutableFloatStateOf(0.05f) }
    var cropTop by remember(sourceBitmap) { mutableFloatStateOf(0.05f) }
    var cropRight by remember(sourceBitmap) { mutableFloatStateOf(0.95f) }
    var cropBottom by remember(sourceBitmap) { mutableFloatStateOf(0.95f) }

    val minSpan = 0.14f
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
                .fillMaxWidth(0.90f)
                .fillMaxHeight(0.90f)
                .testTag("image_crop_dialog")
        ) {
            Column(
                modifier = Modifier
                    .fillMaxSize()
                    .padding(16.dp),
                verticalArrangement = Arrangement.spacedBy(12.dp)
            ) {
                // Header
                Row(
                    modifier = Modifier.fillMaxWidth(),
                    verticalAlignment = Alignment.CenterVertically,
                    horizontalArrangement = Arrangement.SpaceBetween
                ) {
                    Row(
                        verticalAlignment = Alignment.CenterVertically,
                        horizontalArrangement = Arrangement.spacedBy(8.dp)
                    ) {
                        Icon(
                            imageVector = Icons.Rounded.Crop,
                            contentDescription = null,
                            tint = MaterialTheme.colorScheme.primary
                        )
                        Column {
                            Text(
                                text = "Crop Drawing",
                                style = MaterialTheme.typography.titleLarge,
                                fontWeight = FontWeight.Bold
                            )
                            Text(
                                text = "Drag the 4 corners or move box to frame the drawing cleanly • $title",
                                style = MaterialTheme.typography.bodySmall,
                                color = MaterialTheme.colorScheme.onSurfaceVariant
                            )
                        }
                    }

                    Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                        OutlinedButton(
                            onClick = {
                                cropLeft = 0.02f
                                cropTop = 0.02f
                                cropRight = 0.98f
                                cropBottom = 0.98f
                            },
                            modifier = Modifier.testTag("crop_reset_button")
                        ) {
                            Icon(Icons.Rounded.RestartAlt, contentDescription = null, modifier = Modifier.size(18.dp))
                            Spacer(modifier = Modifier.width(4.dp))
                            Text("Full Image")
                        }
                        IconButton(onClick = onDismiss) {
                            Icon(Icons.Rounded.Close, contentDescription = "Close cropper")
                        }
                    }
                }

                // Crop Workspace
                BoxWithConstraints(
                    modifier = Modifier
                        .fillMaxWidth()
                        .weight(1f)
                        .background(Color(0xFF0F172A), RoundedCornerShape(16.dp))
                        .padding(12.dp),
                    contentAlignment = Alignment.Center
                ) {
                    val containerW = with(density) { maxWidth.toPx() }.coerceAtLeast(1f)
                    val containerH = with(density) { maxHeight.toPx() }.coerceAtLeast(1f)
                    val bmpAspect = sourceBitmap.width.toFloat() / sourceBitmap.height.coerceAtLeast(1).toFloat()
                    val containerAspect = containerW / containerH

                    val fittedW: Float
                    val fittedH: Float
                    if (bmpAspect > containerAspect) {
                        fittedW = containerW
                        fittedH = containerW / bmpAspect
                    } else {
                        fittedH = containerH
                        fittedW = containerH * bmpAspect
                    }
                    val imgLeft = (containerW - fittedW) / 2f
                    val imgTop = (containerH - fittedH) / 2f

                    var activeHandle by remember { mutableStateOf(CropDragHandle.NONE) }

                    Box(
                        modifier = Modifier
                            .fillMaxSize()
                            .pointerInput(sourceBitmap, fittedW, fittedH) {
                                detectDragGestures(
                                    onDragStart = { start ->
                                        val lx = imgLeft + cropLeft * fittedW
                                        val rx = imgLeft + cropRight * fittedW
                                        val ty = imgTop + cropTop * fittedH
                                        val by = imgTop + cropBottom * fittedH
                                        val hitRadius = with(density) { 42.dp.toPx() }

                                        activeHandle = when {
                                            hypot(start.x - lx, start.y - ty) <= hitRadius -> CropDragHandle.TOP_LEFT
                                            hypot(start.x - rx, start.y - ty) <= hitRadius -> CropDragHandle.TOP_RIGHT
                                            hypot(start.x - lx, start.y - by) <= hitRadius -> CropDragHandle.BOTTOM_LEFT
                                            hypot(start.x - rx, start.y - by) <= hitRadius -> CropDragHandle.BOTTOM_RIGHT
                                            start.x in lx..rx && start.y in ty..by -> CropDragHandle.MOVE_BOX
                                            else -> CropDragHandle.NONE
                                        }
                                    },
                                    onDragEnd = { activeHandle = CropDragHandle.NONE },
                                    onDragCancel = { activeHandle = CropDragHandle.NONE },
                                    onDrag = { change, dragAmount ->
                                        change.consume()
                                        val dx = dragAmount.x / fittedW
                                        val dy = dragAmount.y / fittedH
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
                        Image(
                            bitmap = sourceBitmap.asImageBitmap(),
                            contentDescription = "Crop source preview",
                            contentScale = ContentScale.Fit,
                            modifier = Modifier.fillMaxSize()
                        )

                        Canvas(modifier = Modifier.fillMaxSize()) {
                            val lx = imgLeft + cropLeft * fittedW
                            val rx = imgLeft + cropRight * fittedW
                            val ty = imgTop + cropTop * fittedH
                            val by = imgTop + cropBottom * fittedH
                            val scrim = Color.Black.copy(alpha = 0.56f)

                            // Scrim around crop box
                            drawRect(scrim, topLeft = Offset(imgLeft, imgTop), size = Size(fittedW, (ty - imgTop).coerceAtLeast(0f)))
                            drawRect(scrim, topLeft = Offset(imgLeft, by), size = Size(fittedW, (imgTop + fittedH - by).coerceAtLeast(0f)))
                            drawRect(scrim, topLeft = Offset(imgLeft, ty), size = Size((lx - imgLeft).coerceAtLeast(0f), (by - ty).coerceAtLeast(0f)))
                            drawRect(scrim, topLeft = Offset(rx, ty), size = Size((imgLeft + fittedW - rx).coerceAtLeast(0f), (by - ty).coerceAtLeast(0f)))

                            // Rule-of-thirds grid
                            val bw = (rx - lx).coerceAtLeast(1f)
                            val bh = (by - ty).coerceAtLeast(1f)
                            for (i in 1..2) {
                                val gx = lx + bw * i / 3f
                                val gy = ty + bh * i / 3f
                                drawLine(Color.White.copy(alpha = 0.35f), Offset(gx, ty), Offset(gx, by), strokeWidth = 1.5f)
                                drawLine(Color.White.copy(alpha = 0.35f), Offset(lx, gy), Offset(rx, gy), strokeWidth = 1.5f)
                            }

                            // Crop frame border
                            drawRect(
                                color = Color(0xFF38BDF8),
                                topLeft = Offset(lx, ty),
                                size = Size(bw, bh),
                                style = Stroke(width = 4f)
                            )

                            // 4 Chunky Corner Handles
                            val handleR = with(density) { 14.dp.toPx() }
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
                        text = "Selected Area: ${pxW} × ${pxH} px",
                        style = MaterialTheme.typography.labelLarge,
                        color = MaterialTheme.colorScheme.onSurfaceVariant
                    )

                    Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                        OutlinedButton(
                            onClick = onDismiss,
                            shape = RoundedCornerShape(14.dp),
                            modifier = Modifier.height(48.dp)
                        ) {
                            Text("Cancel")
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
                            Text("Crop & Import into Game")
                        }
                    }
                }
            }
        }
    }
}
