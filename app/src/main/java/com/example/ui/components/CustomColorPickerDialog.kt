package com.example.ui.components

import android.graphics.Color as AndroidColor
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.gestures.detectDragGestures
import androidx.compose.foundation.gestures.detectTapGestures
import androidx.compose.foundation.interaction.MutableInteractionSource
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.BoxWithConstraints
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.layout.widthIn
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.Check
import androidx.compose.material.icons.rounded.Close
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableFloatStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.graphics.luminance
import androidx.compose.ui.graphics.toArgb
import androidx.compose.ui.input.pointer.pointerInput
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.compose.ui.window.Dialog
import androidx.compose.ui.window.DialogProperties
import com.example.R
import com.example.ui.theme.PlayerLaneThemes

/**
 * Compact, refined Custom Color Picker Dialog (mini 2D color pad, rainbow hue bar,
 * 5 numbered preset slots, and Apply button).
 */
@Composable
fun CustomColorPickerDialog(
    playerIndex: Int,
    initialColor: Color,
    currentPresets: List<Color>,
    onUseColorNow: (Color) -> Unit,
    onAssignToPreset: (presetIndex: Int, Color) -> Unit,
    onDismiss: () -> Unit
) {
    Dialog(
        onDismissRequest = onDismiss,
        properties = DialogProperties(usePlatformDefaultWidth = false)
    ) {
        CompactColorPickerCard(
            playerIndex = playerIndex,
            initialColor = initialColor,
            currentPresets = currentPresets,
            isCompactLane = false,
            onUseColorNow = onUseColorNow,
            onAssignToPreset = onAssignToPreset,
            onDismiss = onDismiss,
            modifier = Modifier
                .widthIn(min = 240.dp, max = 276.dp)
                .testTag("custom_color_picker_dialog")
        )
    }
}

fun contrastLabelColor(background: Color): Color {
    return if (background.luminance() > 0.52f) Color(0xFF1E293B) else Color.White
}

/**
 * Compact, independent per-player Custom Color Picker Popover rendered strictly INSIDE
 * a single player's lane so neighboring players in 2P–4P split-screen are never blocked.
 * Features a sleek mini 2D color pad, slim rainbow hue bar, 5 numbered preset slots, and Apply.
 */
@Composable
fun InlineCustomColorPickerOverlay(
    playerIndex: Int,
    initialColor: Color,
    currentPresets: List<Color>,
    onUseColorNow: (Color) -> Unit,
    onAssignToPreset: (presetIndex: Int, Color) -> Unit,
    onDismiss: () -> Unit,
    modifier: Modifier = Modifier
) {
    BoxWithConstraints(
        modifier = modifier
            .fillMaxSize()
            .background(Color.Black.copy(alpha = 0.22f))
            .clickable(
                interactionSource = remember { MutableInteractionSource() },
                indication = null,
                onClick = onDismiss
            )
            .testTag("inline_custom_color_picker_lane_$playerIndex")
    ) {
        val isSingleOrWide = maxWidth >= 520.dp
        val isMediumLane = maxWidth >= 340.dp
        val isCompactLane = maxWidth < 340.dp

        val cardWidth = when {
            isSingleOrWide -> 258.dp
            isMediumLane -> 232.dp
            else -> (maxWidth - 16.dp).coerceIn(196.dp, 224.dp)
        }

        // Float neatly right beside the left color rail in wider lanes, centered in narrow 4P lanes
        val alignment = if (isSingleOrWide) Alignment.CenterStart else Alignment.Center
        val startPadding = if (isSingleOrWide) 84.dp else 8.dp

        Box(
            modifier = Modifier
                .fillMaxSize()
                .padding(start = startPadding, end = 8.dp, top = 8.dp, bottom = 8.dp),
            contentAlignment = alignment
        ) {
            CompactColorPickerCard(
                playerIndex = playerIndex,
                initialColor = initialColor,
                currentPresets = currentPresets,
                isCompactLane = isCompactLane,
                onUseColorNow = onUseColorNow,
                onAssignToPreset = onAssignToPreset,
                onDismiss = onDismiss,
                modifier = Modifier.width(cardWidth)
            )
        }
    }
}

@Composable
private fun CompactColorPickerCard(
    playerIndex: Int,
    initialColor: Color,
    currentPresets: List<Color>,
    isCompactLane: Boolean,
    onUseColorNow: (Color) -> Unit,
    onAssignToPreset: (presetIndex: Int, Color) -> Unit,
    onDismiss: () -> Unit,
    modifier: Modifier = Modifier
) {
    val initialHsv = remember(playerIndex, initialColor) {
        FloatArray(3).also { AndroidColor.colorToHSV(initialColor.toArgb(), it) }
    }
    var hue by remember(playerIndex) { mutableFloatStateOf(initialHsv[0]) }
    var saturation by remember(playerIndex) { mutableFloatStateOf(initialHsv[1].coerceAtLeast(0.12f)) }
    var value by remember(playerIndex) { mutableFloatStateOf(initialHsv[2].coerceAtLeast(0.22f)) }

    val pickedColor = Color(AndroidColor.HSVToColor(floatArrayOf(hue, saturation, value)))
    val pureHueColor = Color(AndroidColor.HSVToColor(floatArrayOf(hue, 1f, 1f)))
    val laneAccent = PlayerLaneThemes[playerIndex % PlayerLaneThemes.size].accent
    val hexText = remember(pickedColor) {
        String.format("#%06X", 0xFFFFFF and pickedColor.toArgb())
    }

    val hueColors = remember {
        listOf(
            Color(0xFFFF0000),
            Color(0xFFFFFF00),
            Color(0xFF00FF00),
            Color(0xFF00FFFF),
            Color(0xFF0000FF),
            Color(0xFFFF00FF),
            Color(0xFFFF0000)
        )
    }

    val padHeight: Dp = if (isCompactLane) 92.dp else 110.dp
    val hueHeight: Dp = if (isCompactLane) 20.dp else 22.dp
    val slotSize: Dp = if (isCompactLane) 28.dp else 32.dp
    val cardPadding: Dp = if (isCompactLane) 10.dp else 12.dp

    Surface(
        shape = RoundedCornerShape(18.dp),
        color = MaterialTheme.colorScheme.surface,
        shadowElevation = 10.dp,
        border = BorderStroke(1.5.dp, laneAccent.copy(alpha = 0.65f)),
        modifier = modifier.clickable(
            interactionSource = remember { MutableInteractionSource() },
            indication = null,
            onClick = {}
        )
    ) {
        Column(
            modifier = Modifier.padding(cardPadding),
            verticalArrangement = Arrangement.spacedBy(if (isCompactLane) 8.dp else 10.dp)
        ) {
            // Compact Header: Live Preview Swatch + Title/Hex + Close
            Row(
                modifier = Modifier.fillMaxWidth(),
                verticalAlignment = Alignment.CenterVertically,
                horizontalArrangement = Arrangement.SpaceBetween
            ) {
                Row(
                    verticalAlignment = Alignment.CenterVertically,
                    horizontalArrangement = Arrangement.spacedBy(7.dp),
                    modifier = Modifier.weight(1f)
                ) {
                    Box(
                        modifier = Modifier
                            .size(22.dp)
                            .clip(CircleShape)
                            .background(pickedColor)
                            .border(1.5.dp, MaterialTheme.colorScheme.onSurface.copy(alpha = 0.7f), CircleShape)
                    )
                    Column {
                        Text(
                            text = if (isCompactLane) "P${playerIndex + 1} Color" else "Custom Color",
                            style = MaterialTheme.typography.labelLarge,
                            fontWeight = FontWeight.ExtraBold,
                            color = MaterialTheme.colorScheme.onSurface,
                            maxLines = 1
                        )
                        Text(
                            text = hexText,
                            fontSize = 10.sp,
                            fontWeight = FontWeight.Medium,
                            color = MaterialTheme.colorScheme.onSurfaceVariant,
                            maxLines = 1
                        )
                    }
                }

                Box(
                    modifier = Modifier
                        .size(26.dp)
                        .clip(CircleShape)
                        .background(MaterialTheme.colorScheme.surfaceContainerHigh)
                        .clickable(onClick = onDismiss)
                        .testTag("inline_picker_close_$playerIndex"),
                    contentAlignment = Alignment.Center
                ) {
                    Icon(
                        imageVector = Icons.Rounded.Close,
                        contentDescription = stringResource(R.string.action_close),
                        tint = MaterialTheme.colorScheme.onSurfaceVariant,
                        modifier = Modifier.size(15.dp)
                    )
                }
            }

            // Mini 2D Saturation x Value Color Pad
            Canvas(
                modifier = Modifier
                    .fillMaxWidth()
                    .height(padHeight)
                    .clip(RoundedCornerShape(12.dp))
                    .border(1.dp, MaterialTheme.colorScheme.outlineVariant, RoundedCornerShape(12.dp))
                    .pointerInput(playerIndex) {
                        detectTapGestures { offset ->
                            saturation = (offset.x / size.width).coerceIn(0f, 1f)
                            value = (1f - offset.y / size.height).coerceIn(0f, 1f)
                        }
                    }
                    .pointerInput(playerIndex) {
                        detectDragGestures { change, _ ->
                            change.consume()
                            saturation = (change.position.x / size.width).coerceIn(0f, 1f)
                            value = (1f - change.position.y / size.height).coerceIn(0f, 1f)
                        }
                    }
                    .testTag("inline_picker_sv_pad_$playerIndex")
            ) {
                drawRect(brush = Brush.horizontalGradient(listOf(Color.White, pureHueColor)))
                drawRect(brush = Brush.verticalGradient(listOf(Color.Transparent, Color.Black)))
                val cx = saturation * size.width
                val cy = (1f - value) * size.height
                drawCircle(
                    color = Color.Black.copy(alpha = 0.35f),
                    radius = 8.5.dp.toPx(),
                    center = Offset(cx, cy),
                    style = Stroke(width = 2.dp.toPx())
                )
                drawCircle(
                    color = Color.White,
                    radius = 7.5.dp.toPx(),
                    center = Offset(cx, cy)
                )
                drawCircle(
                    color = pickedColor,
                    radius = 5.5.dp.toPx(),
                    center = Offset(cx, cy)
                )
            }

            // Slim Rainbow Hue Bar
            Canvas(
                modifier = Modifier
                    .fillMaxWidth()
                    .height(hueHeight)
                    .clip(RoundedCornerShape(50))
                    .border(1.dp, MaterialTheme.colorScheme.outlineVariant, RoundedCornerShape(50))
                    .pointerInput(playerIndex) {
                        detectTapGestures { offset ->
                            hue = ((offset.x / size.width).coerceIn(0f, 1f)) * 360f
                        }
                    }
                    .pointerInput(playerIndex) {
                        detectDragGestures { change, _ ->
                            change.consume()
                            hue = ((change.position.x / size.width).coerceIn(0f, 1f)) * 360f
                        }
                    }
                    .testTag("inline_picker_hue_bar_$playerIndex")
            ) {
                drawRect(brush = Brush.horizontalGradient(hueColors))
                val hx = (hue / 360f) * size.width
                drawCircle(
                    color = Color.Black.copy(alpha = 0.25f),
                    radius = (hueHeight * 0.46f).toPx(),
                    center = Offset(hx, size.height / 2f)
                )
                drawCircle(
                    color = Color.White,
                    radius = (hueHeight * 0.42f).toPx(),
                    center = Offset(hx, size.height / 2f)
                )
                drawCircle(
                    color = pureHueColor,
                    radius = (hueHeight * 0.27f).toPx(),
                    center = Offset(hx, size.height / 2f)
                )
            }

            // Compact Preset Slots 1–5
            Column(verticalArrangement = Arrangement.spacedBy(5.dp)) {
                Text(
                    text = stringResource(R.string.custom_picker_slots_label),
                    fontSize = 10.sp,
                    fontWeight = FontWeight.Bold,
                    color = MaterialTheme.colorScheme.onSurfaceVariant
                )
                Row(
                    modifier = Modifier.fillMaxWidth(),
                    horizontalArrangement = Arrangement.SpaceBetween,
                    verticalAlignment = Alignment.CenterVertically
                ) {
                    currentPresets.forEachIndexed { slotIdx, slotColor ->
                        Box(
                            modifier = Modifier
                                .size(slotSize)
                                .clip(CircleShape)
                                .background(slotColor)
                                .border(
                                    width = 1.5.dp,
                                    color = MaterialTheme.colorScheme.onSurface.copy(alpha = 0.55f),
                                    shape = CircleShape
                                )
                                .clickable {
                                    onAssignToPreset(slotIdx, pickedColor)
                                    onDismiss()
                                }
                                .testTag("inline_assign_preset_${playerIndex}_${slotIdx + 1}"),
                            contentAlignment = Alignment.Center
                        ) {
                            Text(
                                text = "${slotIdx + 1}",
                                fontSize = if (isCompactLane) 11.sp else 12.sp,
                                fontWeight = FontWeight.ExtraBold,
                                color = contrastLabelColor(slotColor)
                            )
                        }
                    }
                }
            }

            // Sleek Apply Action Button
            Button(
                onClick = {
                    onUseColorNow(pickedColor)
                    onDismiss()
                },
                shape = RoundedCornerShape(12.dp),
                contentPadding = PaddingValues(horizontal = 12.dp, vertical = 0.dp),
                colors = ButtonDefaults.buttonColors(
                    containerColor = laneAccent,
                    contentColor = Color.White
                ),
                modifier = Modifier
                    .fillMaxWidth()
                    .height(if (isCompactLane) 34.dp else 36.dp)
                    .testTag("inline_picker_use_now_$playerIndex")
            ) {
                Icon(
                    imageVector = Icons.Rounded.Check,
                    contentDescription = null,
                    modifier = Modifier.size(16.dp)
                )
                Spacer(modifier = Modifier.width(5.dp))
                Text(
                    text = stringResource(R.string.custom_picker_apply),
                    style = MaterialTheme.typography.labelLarge,
                    fontWeight = FontWeight.ExtraBold
                )
            }
        }
    }
}
