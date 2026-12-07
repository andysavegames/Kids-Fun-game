package com.example.ui.components

import android.graphics.Color as AndroidColor
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.gestures.detectDragGestures
import androidx.compose.foundation.gestures.detectTapGestures
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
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
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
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
import androidx.compose.ui.graphics.luminance
import androidx.compose.ui.graphics.toArgb
import androidx.compose.ui.input.pointer.pointerInput
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.window.Dialog
import androidx.compose.ui.window.DialogProperties
import com.example.R
import com.example.ui.theme.CustomPickerQuickSwatches

/**
 * Interactive Custom Color Picker for a player lane:
 * - 2D Saturation/Brightness color field + Rainbow Hue Slider + 18 quick swatches
 * - "Use Color Now" applies the color immediately
 * - "Save to Preset Slot 1–5" assigns the chosen custom color directly to preset 1..5
 *   (which resets automatically when Reset All / Clear All is clicked)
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
    val initialHsv = remember(initialColor) {
        FloatArray(3).also { AndroidColor.colorToHSV(initialColor.toArgb(), it) }
    }
    var hue by remember { mutableFloatStateOf(initialHsv[0]) }
    var saturation by remember { mutableFloatStateOf(initialHsv[1].coerceAtLeast(0.15f)) }
    var value by remember { mutableFloatStateOf(initialHsv[2].coerceAtLeast(0.25f)) }

    val pickedColor = Color(AndroidColor.HSVToColor(floatArrayOf(hue, saturation, value)))
    val pureHueColor = Color(AndroidColor.HSVToColor(floatArrayOf(hue, 1f, 1f)))

    Dialog(
        onDismissRequest = onDismiss,
        properties = DialogProperties(usePlatformDefaultWidth = false)
    ) {
        Surface(
            shape = RoundedCornerShape(26.dp),
            color = MaterialTheme.colorScheme.background,
            tonalElevation = 6.dp,
            modifier = Modifier
                .fillMaxWidth(0.84f)
                .widthIn(max = 760.dp)
                .padding(14.dp)
                .testTag("custom_color_picker_dialog")
        ) {
            Column(
                modifier = Modifier.padding(20.dp),
                verticalArrangement = Arrangement.spacedBy(14.dp)
            ) {
                // Header
                Row(
                    modifier = Modifier.fillMaxWidth(),
                    verticalAlignment = Alignment.CenterVertically,
                    horizontalArrangement = Arrangement.SpaceBetween
                ) {
                    Row(
                        verticalAlignment = Alignment.CenterVertically,
                        horizontalArrangement = Arrangement.spacedBy(10.dp)
                    ) {
                        Box(
                            modifier = Modifier
                                .size(34.dp)
                                .clip(CircleShape)
                                .background(pickedColor)
                                .border(2.dp, MaterialTheme.colorScheme.onBackground, CircleShape)
                        )
                        Text(
                            text = stringResource(R.string.custom_picker_title, playerIndex + 1),
                            style = MaterialTheme.typography.headlineSmall,
                            color = MaterialTheme.colorScheme.onBackground
                        )
                    }
                    IconButton(onClick = onDismiss) {
                        Icon(
                            imageVector = Icons.Rounded.Close,
                            contentDescription = stringResource(R.string.action_close)
                        )
                    }
                }

                // Main Landscape 2-Column Picker Body
                Row(
                    modifier = Modifier.fillMaxWidth(),
                    horizontalArrangement = Arrangement.spacedBy(18.dp)
                ) {
                    // Left Column: 2D Saturation/Value Field + Rainbow Hue Bar
                    Column(
                        modifier = Modifier.weight(1.1f),
                        verticalArrangement = Arrangement.spacedBy(12.dp)
                    ) {
                        // 2D Saturation x Value Color Pad
                        Canvas(
                            modifier = Modifier
                                .fillMaxWidth()
                                .height(180.dp)
                                .clip(RoundedCornerShape(16.dp))
                                .border(1.5.dp, MaterialTheme.colorScheme.outline, RoundedCornerShape(16.dp))
                                .pointerInput(Unit) {
                                    detectTapGestures { offset ->
                                        saturation = (offset.x / size.width).coerceIn(0f, 1f)
                                        value = (1f - offset.y / size.height).coerceIn(0f, 1f)
                                    }
                                }
                                .pointerInput(Unit) {
                                    detectDragGestures { change, _ ->
                                        change.consume()
                                        saturation = (change.position.x / size.width).coerceIn(0f, 1f)
                                        value = (1f - change.position.y / size.height).coerceIn(0f, 1f)
                                    }
                                }
                                .testTag("custom_picker_sv_pad")
                        ) {
                            // Horizontal white -> pure hue
                            drawRect(
                                brush = Brush.horizontalGradient(
                                    colors = listOf(Color.White, pureHueColor)
                                )
                            )
                            // Vertical transparent -> black
                            drawRect(
                                brush = Brush.verticalGradient(
                                    colors = listOf(Color.Transparent, Color.Black)
                                )
                            )
                            val cx = saturation * size.width
                            val cy = (1f - value) * size.height
                            drawCircle(
                                color = Color.White,
                                radius = 11.dp.toPx(),
                                center = Offset(cx, cy)
                            )
                            drawCircle(
                                color = pickedColor,
                                radius = 8.dp.toPx(),
                                center = Offset(cx, cy)
                            )
                        }

                        // Rainbow Hue Strip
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
                        Canvas(
                            modifier = Modifier
                                .fillMaxWidth()
                                .height(36.dp)
                                .clip(RoundedCornerShape(18.dp))
                                .border(1.5.dp, MaterialTheme.colorScheme.outline, RoundedCornerShape(18.dp))
                                .pointerInput(Unit) {
                                    detectTapGestures { offset ->
                                        hue = ((offset.x / size.width).coerceIn(0f, 1f)) * 360f
                                    }
                                }
                                .pointerInput(Unit) {
                                    detectDragGestures { change, _ ->
                                        change.consume()
                                        hue = ((change.position.x / size.width).coerceIn(0f, 1f)) * 360f
                                    }
                                }
                                .testTag("custom_picker_hue_bar")
                        ) {
                            drawRect(brush = Brush.horizontalGradient(hueColors))
                            val hx = (hue / 360f) * size.width
                            drawCircle(
                                color = Color.White,
                                radius = 14.dp.toPx(),
                                center = Offset(hx, size.height / 2f)
                            )
                            drawCircle(
                                color = pureHueColor,
                                radius = 10.dp.toPx(),
                                center = Offset(hx, size.height / 2f)
                            )
                        }
                    }

                    // Right Column: Quick Swatches + Save to Preset 1-5 + Use Now
                    Column(
                        modifier = Modifier.weight(1f),
                        verticalArrangement = Arrangement.spacedBy(12.dp)
                    ) {
                        Text(
                            text = "Quick Colors",
                            style = MaterialTheme.typography.titleSmall,
                            color = MaterialTheme.colorScheme.onSurfaceVariant
                        )

                        // 3 rows x 6 quick color circles
                        Column(verticalArrangement = Arrangement.spacedBy(6.dp)) {
                            CustomPickerQuickSwatches.chunked(6).forEachIndexed { rowIdx, rowColors ->
                                Row(
                                    modifier = Modifier.fillMaxWidth(),
                                    horizontalArrangement = Arrangement.spacedBy(6.dp)
                                ) {
                                    rowColors.forEachIndexed { colIdx, swatch ->
                                        Box(
                                            modifier = Modifier
                                                .weight(1f)
                                                .height(34.dp)
                                                .clip(CircleShape)
                                                .background(swatch)
                                                .border(
                                                    width = 1.5.dp,
                                                    color = Color.White,
                                                    shape = CircleShape
                                                )
                                                .clickable {
                                                    val hsv = FloatArray(3)
                                                    AndroidColor.colorToHSV(swatch.toArgb(), hsv)
                                                    hue = hsv[0]
                                                    saturation = hsv[1]
                                                    value = hsv[2]
                                                }
                                                .testTag("quick_swatch_${rowIdx * 6 + colIdx}")
                                        )
                                    }
                                }
                            }
                        }

                        // Save Picked Custom Color to Preset 1–5
                        Surface(
                            shape = RoundedCornerShape(16.dp),
                            color = MaterialTheme.colorScheme.surface,
                            border = androidx.compose.foundation.BorderStroke(
                                1.dp,
                                MaterialTheme.colorScheme.outlineVariant
                            )
                        ) {
                            Column(
                                modifier = Modifier
                                    .fillMaxWidth()
                                    .padding(12.dp),
                                verticalArrangement = Arrangement.spacedBy(8.dp)
                            ) {
                                Text(
                                    text = stringResource(R.string.custom_picker_set_preset),
                                    style = MaterialTheme.typography.labelLarge,
                                    color = MaterialTheme.colorScheme.onSurface
                                )
                                Row(
                                    modifier = Modifier.fillMaxWidth(),
                                    horizontalArrangement = Arrangement.SpaceBetween
                                ) {
                                    currentPresets.forEachIndexed { slotIdx, slotColor ->
                                        Box(
                                            modifier = Modifier
                                                .size(46.dp)
                                                .clip(CircleShape)
                                                .background(slotColor)
                                                .border(
                                                    width = 2.dp,
                                                    color = MaterialTheme.colorScheme.onSurface.copy(alpha = 0.7f),
                                                    shape = CircleShape
                                                )
                                                .clickable {
                                                    onAssignToPreset(slotIdx, pickedColor)
                                                    onDismiss()
                                                }
                                                .testTag("assign_preset_slot_${slotIdx + 1}"),
                                            contentAlignment = Alignment.Center
                                        ) {
                                            Text(
                                                text = "${slotIdx + 1}",
                                                style = MaterialTheme.typography.titleMedium,
                                                fontWeight = FontWeight.ExtraBold,
                                                color = contrastLabelColor(slotColor)
                                            )
                                        }
                                    }
                                }
                            }
                        }

                        // Use Picked Color Now
                        Button(
                            onClick = {
                                onUseColorNow(pickedColor)
                                onDismiss()
                            },
                            shape = RoundedCornerShape(14.dp),
                            modifier = Modifier
                                .fillMaxWidth()
                                .height(48.dp)
                                .testTag("custom_picker_use_now_button")
                        ) {
                            Icon(
                                imageVector = Icons.Rounded.Check,
                                contentDescription = null,
                                modifier = Modifier.size(20.dp)
                            )
                            Spacer(modifier = Modifier.width(6.dp))
                            Text(
                                text = stringResource(R.string.custom_picker_use_now),
                                style = MaterialTheme.typography.titleSmall
                            )
                        }
                    }
                }
            }
        }
    }
}

fun contrastLabelColor(background: Color): Color {
    return if (background.luminance() > 0.52f) Color(0xFF1E293B) else Color.White
}
