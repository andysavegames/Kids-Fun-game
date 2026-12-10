package com.example.ui.components

import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.layout.widthIn
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.rounded.ArrowForward
import androidx.compose.material.icons.rounded.Add
import androidx.compose.material.icons.rounded.Close
import androidx.compose.material.icons.rounded.DarkMode
import androidx.compose.material.icons.rounded.Height
import androidx.compose.material.icons.rounded.LightMode
import androidx.compose.material.icons.rounded.MusicNote
import androidx.compose.material.icons.rounded.Refresh
import androidx.compose.material.icons.rounded.Remove
import androidx.compose.material.icons.rounded.Settings
import androidx.compose.material.icons.rounded.SettingsBrightness
import androidx.compose.material.icons.rounded.TouchApp
import androidx.compose.material.icons.rounded.VolumeUp
import androidx.compose.material.icons.rounded.ZoomIn
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.FilledTonalButton
import androidx.compose.material3.FilledTonalIconButton
import androidx.compose.material3.HorizontalDivider
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Slider
import androidx.compose.material3.Surface
import androidx.compose.material3.Switch
import androidx.compose.material3.Text
import androidx.compose.material3.minimumInteractiveComponentSize
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.window.Dialog
import androidx.compose.ui.window.DialogProperties
import com.example.R
import com.example.settings.AppThemeMode
import com.example.settings.COMPACT_TOOLBAR_HEIGHT_FRACTION
import com.example.settings.DEFAULT_TOOLBAR_HEIGHT_FRACTION
import com.example.settings.MAX_TOOLBAR_HEIGHT_FRACTION
import com.example.settings.MIN_TOOLBAR_HEIGHT_FRACTION
import com.example.settings.STANDARD_TOOLBAR_HEIGHT_FRACTION
import com.example.settings.SoundSettings
import com.example.settings.TALL_TOOLBAR_HEIGHT_FRACTION
import kotlin.math.abs
import kotlin.math.roundToInt

/**
 * Translucent, classroom-ready Quick Settings overlay accessible directly from the top bar
 * during any active game without disturbing students' live drawings or timer state.
 */
@Composable
fun InGameQuickSettingsDialog(
    soundSettings: SoundSettings,
    onSetToolbarHeightFraction: (Float) -> Unit,
    onSetToolbarDragResizeEnabled: (Boolean) -> Unit,
    onSetZoomControlsMinimizedByDefault: (Boolean) -> Unit,
    onSetTwoFingerPanZoomEnabled: (Boolean) -> Unit,
    onSetThemeMode: (AppThemeMode) -> Unit,
    onSetHurraySoundEnabled: (Boolean) -> Unit,
    onSetTapPopSoundEnabled: (Boolean) -> Unit,
    onOpenAllSettings: () -> Unit,
    onDismiss: () -> Unit
) {
    val heightPercent = (soundSettings.toolbarHeightFraction * 100f).roundToInt()

    Dialog(
        onDismissRequest = onDismiss,
        properties = DialogProperties(usePlatformDefaultWidth = false)
    ) {
        Surface(
            shape = RoundedCornerShape(24.dp),
            color = MaterialTheme.colorScheme.surface.copy(alpha = 0.97f),
            tonalElevation = 6.dp,
            shadowElevation = 12.dp,
            border = BorderStroke(1.5.dp, MaterialTheme.colorScheme.outlineVariant),
            modifier = Modifier
                .padding(horizontal = 20.dp, vertical = 16.dp)
                .widthIn(min = 340.dp, max = 560.dp)
                .heightIn(max = 580.dp)
                .testTag("in_game_quick_settings_dialog")
        ) {
            Column(
                modifier = Modifier
                    .fillMaxWidth()
                    .padding(18.dp),
                verticalArrangement = Arrangement.spacedBy(12.dp)
            ) {
                // Header
                Row(
                    modifier = Modifier.fillMaxWidth(),
                    verticalAlignment = Alignment.CenterVertically,
                    horizontalArrangement = Arrangement.spacedBy(10.dp)
                ) {
                    Box(
                        modifier = Modifier
                            .size(40.dp)
                            .clip(RoundedCornerShape(12.dp))
                            .background(MaterialTheme.colorScheme.primaryContainer),
                        contentAlignment = Alignment.Center
                    ) {
                        Icon(
                            imageVector = Icons.Rounded.Settings,
                            contentDescription = null,
                            tint = MaterialTheme.colorScheme.onPrimaryContainer,
                            modifier = Modifier.size(22.dp)
                        )
                    }
                    Column(modifier = Modifier.weight(1f)) {
                        Text(
                            text = stringResource(R.string.quick_settings_title),
                            style = MaterialTheme.typography.titleLarge,
                            fontWeight = FontWeight.Bold,
                            color = MaterialTheme.colorScheme.onSurface
                        )
                        Text(
                            text = stringResource(R.string.quick_settings_subtitle),
                            style = MaterialTheme.typography.bodySmall,
                            color = MaterialTheme.colorScheme.onSurfaceVariant
                        )
                    }
                    IconButton(
                        onClick = onDismiss,
                        modifier = Modifier
                            .minimumInteractiveComponentSize()
                            .testTag("quick_settings_close_button")
                    ) {
                        Icon(
                            imageVector = Icons.Rounded.Close,
                            contentDescription = stringResource(R.string.quick_settings_done),
                            tint = MaterialTheme.colorScheme.onSurfaceVariant
                        )
                    }
                }

                HorizontalDivider(color = MaterialTheme.colorScheme.outlineVariant)

                // Scrollable controls body
                Column(
                    modifier = Modifier
                        .fillMaxWidth()
                        .weight(1f, fill = false)
                        .verticalScroll(rememberScrollState()),
                    verticalArrangement = Arrangement.spacedBy(12.dp)
                ) {
                    // 1. Toolbar Vertical Height Controls
                    Surface(
                        shape = RoundedCornerShape(16.dp),
                        color = MaterialTheme.colorScheme.surfaceContainerLow,
                        border = BorderStroke(1.dp, MaterialTheme.colorScheme.outlineVariant),
                        modifier = Modifier.fillMaxWidth()
                    ) {
                        Column(
                            modifier = Modifier
                                .fillMaxWidth()
                                .padding(14.dp),
                            verticalArrangement = Arrangement.spacedBy(10.dp)
                        ) {
                            Row(
                                modifier = Modifier.fillMaxWidth(),
                                verticalAlignment = Alignment.CenterVertically,
                                horizontalArrangement = Arrangement.SpaceBetween
                            ) {
                                Row(
                                    verticalAlignment = Alignment.CenterVertically,
                                    horizontalArrangement = Arrangement.spacedBy(8.dp),
                                    modifier = Modifier.weight(1f)
                                ) {
                                    Icon(
                                        imageVector = Icons.Rounded.Height,
                                        contentDescription = null,
                                        tint = MaterialTheme.colorScheme.primary,
                                        modifier = Modifier.size(20.dp)
                                    )
                                    Text(
                                        text = stringResource(R.string.settings_toolbar_scale_title),
                                        style = MaterialTheme.typography.titleSmall,
                                        fontWeight = FontWeight.Bold,
                                        color = MaterialTheme.colorScheme.onSurface
                                    )
                                }
                                Row(
                                    verticalAlignment = Alignment.CenterVertically,
                                    horizontalArrangement = Arrangement.spacedBy(6.dp)
                                ) {
                                    Surface(
                                        shape = RoundedCornerShape(50),
                                        color = MaterialTheme.colorScheme.primaryContainer
                                    ) {
                                        Text(
                                            text = "$heightPercent%",
                                            style = MaterialTheme.typography.labelLarge,
                                            fontWeight = FontWeight.ExtraBold,
                                            color = MaterialTheme.colorScheme.onPrimaryContainer,
                                            modifier = Modifier
                                                .padding(horizontal = 10.dp, vertical = 4.dp)
                                                .testTag("quick_settings_toolbar_height_value")
                                        )
                                    }
                                    FilledTonalIconButton(
                                        onClick = { onSetToolbarHeightFraction(DEFAULT_TOOLBAR_HEIGHT_FRACTION) },
                                        enabled = abs(soundSettings.toolbarHeightFraction - DEFAULT_TOOLBAR_HEIGHT_FRACTION) > 0.01f,
                                        modifier = Modifier
                                            .size(34.dp)
                                            .testTag("quick_settings_toolbar_height_reset")
                                    ) {
                                        Icon(
                                            imageVector = Icons.Rounded.Refresh,
                                            contentDescription = stringResource(R.string.settings_toolbar_reset),
                                            modifier = Modifier.size(16.dp)
                                        )
                                    }
                                }
                            }

                            // Preset buttons: Compact / Standard / Tall
                            Row(
                                modifier = Modifier.fillMaxWidth(),
                                horizontalArrangement = Arrangement.spacedBy(8.dp)
                            ) {
                                val presets = listOf(
                                    Triple(
                                        stringResource(R.string.settings_toolbar_preset_compact),
                                        COMPACT_TOOLBAR_HEIGHT_FRACTION,
                                        "compact"
                                    ),
                                    Triple(
                                        stringResource(R.string.settings_toolbar_preset_default),
                                        STANDARD_TOOLBAR_HEIGHT_FRACTION,
                                        "standard"
                                    ),
                                    Triple(
                                        stringResource(R.string.settings_toolbar_preset_large),
                                        TALL_TOOLBAR_HEIGHT_FRACTION,
                                        "tall"
                                    )
                                )
                                presets.forEach { (label, presetVal, tagKey) ->
                                    val selected = abs(soundSettings.toolbarHeightFraction - presetVal) < 0.03f
                                    FilledTonalButton(
                                        onClick = { onSetToolbarHeightFraction(presetVal) },
                                        colors = ButtonDefaults.filledTonalButtonColors(
                                            containerColor = if (selected) MaterialTheme.colorScheme.primary
                                            else MaterialTheme.colorScheme.surfaceVariant,
                                            contentColor = if (selected) MaterialTheme.colorScheme.onPrimary
                                            else MaterialTheme.colorScheme.onSurfaceVariant
                                        ),
                                        modifier = Modifier
                                            .weight(1f)
                                            .testTag("quick_settings_height_preset_$tagKey")
                                    ) {
                                        Text(
                                            text = "$label ${(presetVal * 100f).roundToInt()}%",
                                            style = MaterialTheme.typography.labelMedium,
                                            fontWeight = FontWeight.Bold,
                                            maxLines = 1
                                        )
                                    }
                                }
                            }

                            // Stepper - / Slider / Stepper +
                            Row(
                                modifier = Modifier.fillMaxWidth(),
                                verticalAlignment = Alignment.CenterVertically,
                                horizontalArrangement = Arrangement.spacedBy(8.dp)
                            ) {
                                val canShrink = soundSettings.toolbarHeightFraction > MIN_TOOLBAR_HEIGHT_FRACTION + 0.01f
                                val canGrow = soundSettings.toolbarHeightFraction < MAX_TOOLBAR_HEIGHT_FRACTION - 0.01f

                                Box(
                                    modifier = Modifier
                                        .size(34.dp)
                                        .clip(CircleShape)
                                        .background(
                                            if (canShrink) MaterialTheme.colorScheme.primaryContainer
                                            else MaterialTheme.colorScheme.surfaceVariant
                                        )
                                        .clickable(enabled = canShrink) {
                                            onSetToolbarHeightFraction(
                                                (soundSettings.toolbarHeightFraction - 0.05f)
                                                    .coerceIn(MIN_TOOLBAR_HEIGHT_FRACTION, MAX_TOOLBAR_HEIGHT_FRACTION)
                                            )
                                        }
                                        .testTag("quick_settings_height_decrease"),
                                    contentAlignment = Alignment.Center
                                ) {
                                    Icon(
                                        imageVector = Icons.Rounded.Remove,
                                        contentDescription = stringResource(R.string.toolbar_height_decrease),
                                        tint = if (canShrink) MaterialTheme.colorScheme.onPrimaryContainer
                                        else MaterialTheme.colorScheme.onSurfaceVariant.copy(alpha = 0.4f),
                                        modifier = Modifier.size(18.dp)
                                    )
                                }

                                Slider(
                                    value = soundSettings.toolbarHeightFraction,
                                    onValueChange = onSetToolbarHeightFraction,
                                    valueRange = MIN_TOOLBAR_HEIGHT_FRACTION..MAX_TOOLBAR_HEIGHT_FRACTION,
                                    modifier = Modifier
                                        .weight(1f)
                                        .testTag("quick_settings_toolbar_height_slider")
                                )

                                Box(
                                    modifier = Modifier
                                        .size(34.dp)
                                        .clip(CircleShape)
                                        .background(
                                            if (canGrow) MaterialTheme.colorScheme.primaryContainer
                                            else MaterialTheme.colorScheme.surfaceVariant
                                        )
                                        .clickable(enabled = canGrow) {
                                            onSetToolbarHeightFraction(
                                                (soundSettings.toolbarHeightFraction + 0.05f)
                                                    .coerceIn(MIN_TOOLBAR_HEIGHT_FRACTION, MAX_TOOLBAR_HEIGHT_FRACTION)
                                            )
                                        }
                                        .testTag("quick_settings_height_increase"),
                                    contentAlignment = Alignment.Center
                                ) {
                                    Icon(
                                        imageVector = Icons.Rounded.Add,
                                        contentDescription = stringResource(R.string.toolbar_height_increase),
                                        tint = if (canGrow) MaterialTheme.colorScheme.onPrimaryContainer
                                        else MaterialTheme.colorScheme.onSurfaceVariant.copy(alpha = 0.4f),
                                        modifier = Modifier.size(18.dp)
                                    )
                                }
                            }

                            QuickSettingsSwitchRow(
                                icon = Icons.Rounded.Height,
                                title = stringResource(R.string.settings_toolbar_drag_title),
                                checked = soundSettings.toolbarDragResizeEnabled,
                                onCheckedChange = onSetToolbarDragResizeEnabled,
                                testTag = "quick_settings_switch_drag_resize"
                            )
                        }
                    }

                    // 2. Canvas & Zoom Controls
                    Surface(
                        shape = RoundedCornerShape(16.dp),
                        color = MaterialTheme.colorScheme.surfaceContainerLow,
                        border = BorderStroke(1.dp, MaterialTheme.colorScheme.outlineVariant),
                        modifier = Modifier.fillMaxWidth()
                    ) {
                        Column(
                            modifier = Modifier
                                .fillMaxWidth()
                                .padding(14.dp),
                            verticalArrangement = Arrangement.spacedBy(8.dp)
                        ) {
                            QuickSettingsSwitchRow(
                                icon = Icons.Rounded.ZoomIn,
                                title = stringResource(R.string.settings_zoom_minimized_title),
                                checked = soundSettings.zoomControlsMinimizedByDefault,
                                onCheckedChange = onSetZoomControlsMinimizedByDefault,
                                testTag = "quick_settings_switch_zoom_minimized"
                            )
                            QuickSettingsSwitchRow(
                                icon = Icons.Rounded.TouchApp,
                                title = stringResource(R.string.settings_two_finger_title),
                                checked = soundSettings.twoFingerPanZoomEnabled,
                                onCheckedChange = onSetTwoFingerPanZoomEnabled,
                                testTag = "quick_settings_switch_two_finger"
                            )
                        }
                    }

                    // 3. Theme & Quick Audio Controls
                    Surface(
                        shape = RoundedCornerShape(16.dp),
                        color = MaterialTheme.colorScheme.surfaceContainerLow,
                        border = BorderStroke(1.dp, MaterialTheme.colorScheme.outlineVariant),
                        modifier = Modifier.fillMaxWidth()
                    ) {
                        Column(
                            modifier = Modifier
                                .fillMaxWidth()
                                .padding(14.dp),
                            verticalArrangement = Arrangement.spacedBy(10.dp)
                        ) {
                            Row(
                                modifier = Modifier.fillMaxWidth(),
                                horizontalArrangement = Arrangement.spacedBy(8.dp)
                            ) {
                                AppThemeMode.entries.forEach { mode ->
                                    val isSelected = mode == soundSettings.themeMode
                                    val icon = when (mode) {
                                        AppThemeMode.LIGHT -> Icons.Rounded.LightMode
                                        AppThemeMode.DARK -> Icons.Rounded.DarkMode
                                        AppThemeMode.SYSTEM -> Icons.Rounded.SettingsBrightness
                                    }
                                    FilledTonalButton(
                                        onClick = { onSetThemeMode(mode) },
                                        colors = ButtonDefaults.filledTonalButtonColors(
                                            containerColor = if (isSelected) MaterialTheme.colorScheme.primary
                                            else MaterialTheme.colorScheme.surfaceVariant,
                                            contentColor = if (isSelected) MaterialTheme.colorScheme.onPrimary
                                            else MaterialTheme.colorScheme.onSurfaceVariant
                                        ),
                                        modifier = Modifier
                                            .weight(1f)
                                            .testTag("quick_settings_theme_${mode.name.lowercase()}")
                                    ) {
                                        Icon(
                                            imageVector = icon,
                                            contentDescription = null,
                                            modifier = Modifier.size(16.dp)
                                        )
                                        Spacer(modifier = Modifier.width(5.dp))
                                        Text(
                                            text = when (mode) {
                                                AppThemeMode.LIGHT -> "Light"
                                                AppThemeMode.DARK -> "Dark"
                                                AppThemeMode.SYSTEM -> "Auto"
                                            },
                                            style = MaterialTheme.typography.labelMedium,
                                            fontWeight = FontWeight.Bold
                                        )
                                    }
                                }
                            }

                            QuickSettingsSwitchRow(
                                icon = Icons.Rounded.MusicNote,
                                title = stringResource(R.string.settings_sound_hurray_title),
                                checked = soundSettings.hurraySoundEnabled,
                                onCheckedChange = onSetHurraySoundEnabled,
                                testTag = "quick_settings_switch_hurray"
                            )
                            QuickSettingsSwitchRow(
                                icon = Icons.Rounded.VolumeUp,
                                title = stringResource(R.string.settings_sound_pop_title),
                                checked = soundSettings.tapPopSoundEnabled,
                                onCheckedChange = onSetTapPopSoundEnabled,
                                testTag = "quick_settings_switch_tap_pop"
                            )
                        }
                    }
                }

                // Footer Actions
                Row(
                    modifier = Modifier.fillMaxWidth(),
                    horizontalArrangement = Arrangement.spacedBy(10.dp),
                    verticalAlignment = Alignment.CenterVertically
                ) {
                    FilledTonalButton(
                        onClick = onOpenAllSettings,
                        modifier = Modifier
                            .weight(1f)
                            .minimumInteractiveComponentSize()
                            .testTag("quick_settings_all_settings_button")
                    ) {
                        Text(
                            text = stringResource(R.string.quick_settings_all_settings),
                            fontWeight = FontWeight.Bold
                        )
                        Spacer(modifier = Modifier.width(6.dp))
                        Icon(
                            imageVector = Icons.AutoMirrored.Rounded.ArrowForward,
                            contentDescription = null,
                            modifier = Modifier.size(18.dp)
                        )
                    }

                    Button(
                        onClick = onDismiss,
                        modifier = Modifier
                            .minimumInteractiveComponentSize()
                            .testTag("quick_settings_done_button")
                    ) {
                        Text(
                            text = stringResource(R.string.quick_settings_done),
                            fontWeight = FontWeight.Bold
                        )
                    }
                }
            }
        }
    }
}

@Composable
private fun QuickSettingsSwitchRow(
    icon: ImageVector,
    title: String,
    checked: Boolean,
    onCheckedChange: (Boolean) -> Unit,
    testTag: String
) {
    Row(
        modifier = Modifier
            .fillMaxWidth()
            .clip(RoundedCornerShape(12.dp))
            .clickable { onCheckedChange(!checked) }
            .padding(horizontal = 6.dp, vertical = 4.dp),
        verticalAlignment = Alignment.CenterVertically,
        horizontalArrangement = Arrangement.spacedBy(10.dp)
    ) {
        Icon(
            imageVector = icon,
            contentDescription = null,
            tint = MaterialTheme.colorScheme.primary,
            modifier = Modifier.size(20.dp)
        )
        Text(
            text = title,
            style = MaterialTheme.typography.bodyMedium,
            fontWeight = FontWeight.SemiBold,
            color = MaterialTheme.colorScheme.onSurface,
            modifier = Modifier.weight(1f)
        )
        Switch(
            checked = checked,
            onCheckedChange = onCheckedChange,
            modifier = Modifier.testTag(testTag)
        )
    }
}
