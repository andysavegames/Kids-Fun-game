package com.example.ui.screens

import android.content.Intent
import android.net.Uri
import androidx.activity.compose.BackHandler
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.WindowInsets
import androidx.compose.foundation.layout.fillMaxHeight
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.safeDrawing
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.layout.windowInsetsPadding
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.rounded.ArrowBack
import androidx.compose.material.icons.automirrored.rounded.KeyboardArrowRight
import androidx.compose.material.icons.rounded.Add
import androidx.compose.material.icons.rounded.AlternateEmail
import androidx.compose.material.icons.rounded.Campaign
import androidx.compose.material.icons.rounded.CheckCircle
import androidx.compose.material.icons.rounded.CloudDownload
import androidx.compose.material.icons.rounded.DarkMode
import androidx.compose.material.icons.rounded.Email
import androidx.compose.material.icons.rounded.ErrorOutline
import androidx.compose.material.icons.rounded.FolderOpen
import androidx.compose.material.icons.rounded.Height
import androidx.compose.material.icons.rounded.ImageSearch
import androidx.compose.material.icons.rounded.Info
import androidx.compose.material.icons.rounded.LightMode
import androidx.compose.material.icons.rounded.MusicNote
import androidx.compose.material.icons.rounded.Palette
import androidx.compose.material.icons.rounded.Person
import androidx.compose.material.icons.rounded.Refresh
import androidx.compose.material.icons.rounded.Remove
import androidx.compose.material.icons.rounded.SettingsBrightness
import androidx.compose.material.icons.rounded.SystemUpdate
import androidx.compose.material.icons.rounded.Timer
import androidx.compose.material.icons.rounded.TouchApp
import androidx.compose.material.icons.rounded.VolumeUp
import androidx.compose.material.icons.rounded.ZoomIn
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.CircularProgressIndicator
import androidx.compose.material3.FilledTonalButton
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.LinearProgressIndicator
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Slider
import androidx.compose.material3.Surface
import androidx.compose.material3.Switch
import androidx.compose.material3.Text
import androidx.compose.material3.minimumInteractiveComponentSize
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import com.example.BuildConfig
import com.example.R
import com.example.settings.AppThemeMode
import com.example.settings.COMPACT_TOOLBAR_HEIGHT_FRACTION
import com.example.settings.CelebrationSoundStyle
import com.example.settings.DEFAULT_TOOLBAR_HEIGHT_FRACTION
import com.example.settings.MAX_TOOLBAR_HEIGHT_FRACTION
import com.example.settings.MIN_TOOLBAR_HEIGHT_FRACTION
import com.example.settings.STANDARD_TOOLBAR_HEIGHT_FRACTION
import com.example.settings.SoundSettings
import com.example.settings.TALL_TOOLBAR_HEIGHT_FRACTION
import com.example.update.GitHubUpdateManager
import com.example.update.UpdateUiState
import java.util.Locale
import kotlin.math.roundToInt

private enum class SettingsGroup {
    APPEARANCE,
    SOUND_AND_CELEBRATION,
    CLASSROOM_TIMER,
    APP_UPDATES,
    SEARCH_SOURCES,
    ABOUT
}

/**
 * Grouped Settings Screen:
 * - Initially displays clickable Settings Groups (Appearance, Sound & Celebrations, Classroom Timer, App Updates, Search & Sources, About).
 * - Clicking one group opens ONLY that group's related options for a clean, distraction-free classroom UI.
 */
@Composable
fun SettingsScreen(
    updateState: UpdateUiState,
    soundSettings: SoundSettings,
    isPixabayConfigured: Boolean,
    onSetThemeMode: (AppThemeMode) -> Unit,
    onSetHurraySoundEnabled: (Boolean) -> Unit,
    onSetWinnerVoiceEnabled: (Boolean) -> Unit,
    onSetAutoCompleteEnabled: (Boolean) -> Unit,
    onSetTapPopSoundEnabled: (Boolean) -> Unit,
    onSetCelebrationSoundStyle: (CelebrationSoundStyle) -> Unit,
    onPreviewCelebrationSound: () -> Unit,
    onSetAutoStartMultiplayerTimer: (Boolean) -> Unit,
    onSetDefaultTimerMinutes: (Int) -> Unit,
    onSetTwoFingerPanZoomEnabled: (Boolean) -> Unit,
    onSetZoomControlsMinimizedByDefault: (Boolean) -> Unit,
    onSetToolbarHeightFraction: (Float) -> Unit,
    onSetToolbarDragResizeEnabled: (Boolean) -> Unit,
    onCheckForUpdate: () -> Unit,
    onDownloadUpdate: () -> Unit,
    onNavigateBack: () -> Unit
) {
    var activeGroup by remember { mutableStateOf<SettingsGroup?>(null) }

    val handleBack: () -> Unit = {
        if (activeGroup != null) {
            activeGroup = null
        } else {
            onNavigateBack()
        }
    }

    BackHandler(onBack = handleBack)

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
            .padding(horizontal = 24.dp, vertical = 14.dp)
    ) {
        // Top Header
        Row(
            modifier = Modifier.fillMaxWidth(),
            verticalAlignment = Alignment.CenterVertically,
            horizontalArrangement = Arrangement.spacedBy(12.dp)
        ) {
            IconButton(
                onClick = handleBack,
                modifier = Modifier
                    .minimumInteractiveComponentSize()
                    .testTag("settings_back_button")
            ) {
                Icon(
                    imageVector = Icons.AutoMirrored.Rounded.ArrowBack,
                    contentDescription = stringResource(R.string.action_back)
                )
            }

            Column(modifier = Modifier.weight(1f)) {
                Text(
                    text = when (activeGroup) {
                        null -> stringResource(R.string.settings_title)
                        SettingsGroup.APPEARANCE -> stringResource(R.string.settings_group_appearance_title)
                        SettingsGroup.SOUND_AND_CELEBRATION -> stringResource(R.string.settings_group_sound_title)
                        SettingsGroup.CLASSROOM_TIMER -> stringResource(R.string.settings_group_timer_title)
                        SettingsGroup.APP_UPDATES -> stringResource(R.string.settings_group_updates_title)
                        SettingsGroup.SEARCH_SOURCES -> stringResource(R.string.settings_group_search_title)
                        SettingsGroup.ABOUT -> stringResource(R.string.settings_group_about_title)
                    },
                    style = MaterialTheme.typography.headlineMedium,
                    color = MaterialTheme.colorScheme.onBackground
                )
                Text(
                    text = when (activeGroup) {
                        null -> stringResource(R.string.settings_subtitle)
                        SettingsGroup.APPEARANCE -> stringResource(R.string.settings_group_appearance_desc)
                        SettingsGroup.SOUND_AND_CELEBRATION -> stringResource(R.string.settings_group_sound_desc)
                        SettingsGroup.CLASSROOM_TIMER -> stringResource(R.string.settings_group_timer_desc)
                        SettingsGroup.APP_UPDATES -> stringResource(R.string.settings_group_updates_desc)
                        SettingsGroup.SEARCH_SOURCES -> stringResource(R.string.settings_group_search_desc)
                        SettingsGroup.ABOUT -> stringResource(R.string.settings_group_about_desc)
                    },
                    style = MaterialTheme.typography.bodyMedium,
                    color = MaterialTheme.colorScheme.onSurfaceVariant
                )
            }

            if (activeGroup != null) {
                FilledTonalButton(
                    onClick = { activeGroup = null },
                    modifier = Modifier
                        .minimumInteractiveComponentSize()
                        .testTag("settings_all_groups_button")
                ) {
                    Text(stringResource(R.string.settings_all_groups))
                }
            }
        }

        Spacer(modifier = Modifier.height(16.dp))

        when (activeGroup) {
            null -> {
                // Grouped Menu: Balanced 3x2 Landscape Cards
                Column(
                    modifier = Modifier
                        .fillMaxWidth()
                        .weight(1f),
                    verticalArrangement = Arrangement.spacedBy(14.dp)
                ) {
                    Row(
                        modifier = Modifier
                            .fillMaxWidth()
                            .weight(1f),
                        horizontalArrangement = Arrangement.spacedBy(14.dp)
                    ) {
                        SettingsGroupCard(
                            title = stringResource(R.string.settings_group_appearance_title),
                            description = stringResource(R.string.settings_group_appearance_desc),
                            statusBadge = soundSettings.themeMode.displayName,
                            icon = when (soundSettings.themeMode) {
                                AppThemeMode.LIGHT -> Icons.Rounded.LightMode
                                AppThemeMode.DARK -> Icons.Rounded.DarkMode
                                AppThemeMode.SYSTEM -> Icons.Rounded.SettingsBrightness
                            },
                            accent = Color(0xFF9333EA),
                            softBg = Color(0xFFF3E8FF),
                            testTag = "settings_group_appearance",
                            onClick = { activeGroup = SettingsGroup.APPEARANCE },
                            modifier = Modifier
                                .weight(1f)
                                .fillMaxHeight()
                        )

                        SettingsGroupCard(
                            title = stringResource(R.string.settings_group_sound_title),
                            description = stringResource(R.string.settings_group_sound_desc),
                            statusBadge = if (soundSettings.hurraySoundEnabled || soundSettings.winnerVoiceEnabled) {
                                "Active • ${soundSettings.soundStyle.displayName}"
                            } else {
                                "Muted"
                            },
                            icon = Icons.Rounded.VolumeUp,
                            accent = MaterialTheme.colorScheme.primary,
                            softBg = MaterialTheme.colorScheme.primaryContainer,
                            testTag = "settings_group_sound",
                            onClick = { activeGroup = SettingsGroup.SOUND_AND_CELEBRATION },
                            modifier = Modifier
                                .weight(1f)
                                .fillMaxHeight()
                        )

                        SettingsGroupCard(
                            title = stringResource(R.string.settings_group_timer_title),
                            description = stringResource(R.string.settings_group_timer_desc),
                            statusBadge = if (soundSettings.autoStartMultiplayerTimer) {
                                "Auto • ${soundSettings.defaultTimerMinutes} min"
                            } else {
                                "Manual • ${soundSettings.defaultTimerMinutes} min"
                            },
                            icon = Icons.Rounded.Timer,
                            accent = Color(0xFFD97706),
                            softBg = Color(0xFFFEF3C7),
                            testTag = "settings_group_timer",
                            onClick = { activeGroup = SettingsGroup.CLASSROOM_TIMER },
                            modifier = Modifier
                                .weight(1f)
                                .fillMaxHeight()
                        )
                    }

                    Row(
                        modifier = Modifier
                            .fillMaxWidth()
                            .weight(1f),
                        horizontalArrangement = Arrangement.spacedBy(14.dp)
                    ) {
                        SettingsGroupCard(
                            title = stringResource(R.string.settings_group_updates_title),
                            description = stringResource(R.string.settings_group_updates_desc),
                            statusBadge = "Installed v${BuildConfig.VERSION_NAME}",
                            icon = Icons.Rounded.SystemUpdate,
                            accent = MaterialTheme.colorScheme.tertiary,
                            softBg = MaterialTheme.colorScheme.tertiaryContainer,
                            testTag = "settings_group_updates",
                            onClick = { activeGroup = SettingsGroup.APP_UPDATES },
                            modifier = Modifier
                                .weight(1f)
                                .fillMaxHeight()
                        )

                        SettingsGroupCard(
                            title = stringResource(R.string.settings_group_search_title),
                            description = stringResource(R.string.settings_group_search_desc),
                            statusBadge = "HD Clip Art Active",
                            icon = Icons.Rounded.ImageSearch,
                            accent = MaterialTheme.colorScheme.secondary,
                            softBg = MaterialTheme.colorScheme.secondaryContainer,
                            testTag = "settings_group_search",
                            onClick = { activeGroup = SettingsGroup.SEARCH_SOURCES },
                            modifier = Modifier
                                .weight(1f)
                                .fillMaxHeight()
                        )

                        SettingsGroupCard(
                            title = stringResource(R.string.settings_group_about_title),
                            description = stringResource(R.string.settings_group_about_desc),
                            statusBadge = "Build ${BuildConfig.VERSION_CODE}",
                            icon = Icons.Rounded.Info,
                            accent = Color(0xFF0EA5E9),
                            softBg = Color(0xFFE0F2FE),
                            testTag = "settings_group_about",
                            onClick = { activeGroup = SettingsGroup.ABOUT },
                            modifier = Modifier
                                .weight(1f)
                                .fillMaxHeight()
                        )
                    }
                }
            }

            SettingsGroup.APPEARANCE -> {
                AppearanceGroupContent(
                    selectedMode = soundSettings.themeMode,
                    twoFingerPanZoomEnabled = soundSettings.twoFingerPanZoomEnabled,
                    zoomControlsMinimizedByDefault = soundSettings.zoomControlsMinimizedByDefault,
                    toolbarHeightFraction = soundSettings.toolbarHeightFraction,
                    toolbarDragResizeEnabled = soundSettings.toolbarDragResizeEnabled,
                    onSelectMode = onSetThemeMode,
                    onSetTwoFingerPanZoomEnabled = onSetTwoFingerPanZoomEnabled,
                    onSetZoomControlsMinimizedByDefault = onSetZoomControlsMinimizedByDefault,
                    onSetToolbarHeightFraction = onSetToolbarHeightFraction,
                    onSetToolbarDragResizeEnabled = onSetToolbarDragResizeEnabled,
                    modifier = Modifier
                        .fillMaxWidth()
                        .weight(1f)
                )
            }

            SettingsGroup.SOUND_AND_CELEBRATION -> {
                SoundAndCelebrationGroupContent(
                    soundSettings = soundSettings,
                    onSetHurraySoundEnabled = onSetHurraySoundEnabled,
                    onSetWinnerVoiceEnabled = onSetWinnerVoiceEnabled,
                    onSetAutoCompleteEnabled = onSetAutoCompleteEnabled,
                    onSetTapPopSoundEnabled = onSetTapPopSoundEnabled,
                    onSetCelebrationSoundStyle = onSetCelebrationSoundStyle,
                    onPreviewCelebrationSound = onPreviewCelebrationSound,
                    modifier = Modifier
                        .fillMaxWidth()
                        .weight(1f)
                )
            }

            SettingsGroup.CLASSROOM_TIMER -> {
                ClassroomTimerGroupContent(
                    autoStartMultiplayerTimer = soundSettings.autoStartMultiplayerTimer,
                    defaultTimerMinutes = soundSettings.defaultTimerMinutes,
                    onSetAutoStartMultiplayerTimer = onSetAutoStartMultiplayerTimer,
                    onSetDefaultTimerMinutes = onSetDefaultTimerMinutes,
                    modifier = Modifier
                        .fillMaxWidth()
                        .weight(1f)
                )
            }

            SettingsGroup.APP_UPDATES -> {
                AppUpdatesGroupContent(
                    updateState = updateState,
                    onCheckForUpdate = onCheckForUpdate,
                    onDownloadUpdate = onDownloadUpdate,
                    modifier = Modifier
                        .fillMaxWidth()
                        .weight(1f)
                )
            }

            SettingsGroup.SEARCH_SOURCES -> {
                SearchSourcesGroupContent(
                    isPixabayConfigured = isPixabayConfigured,
                    modifier = Modifier
                        .fillMaxWidth()
                        .weight(1f)
                )
            }

            SettingsGroup.ABOUT -> {
                AboutDrawableGroupContent(
                    modifier = Modifier
                        .fillMaxWidth()
                        .weight(1f)
                )
            }
        }
    }
}

@Composable
private fun SettingsGroupCard(
    title: String,
    description: String,
    statusBadge: String,
    icon: ImageVector,
    accent: Color,
    softBg: Color,
    testTag: String,
    onClick: () -> Unit,
    modifier: Modifier = Modifier
) {
    Surface(
        shape = RoundedCornerShape(24.dp),
        color = MaterialTheme.colorScheme.surface,
        shadowElevation = 2.dp,
        border = BorderStroke(1.5.dp, MaterialTheme.colorScheme.outlineVariant),
        modifier = modifier
            .clip(RoundedCornerShape(24.dp))
            .clickable(onClick = onClick)
            .testTag(testTag)
    ) {
        Column(
            modifier = Modifier
                .fillMaxSize()
                .padding(22.dp),
            verticalArrangement = Arrangement.SpaceBetween
        ) {
            Row(
                modifier = Modifier.fillMaxWidth(),
                verticalAlignment = Alignment.CenterVertically,
                horizontalArrangement = Arrangement.SpaceBetween
            ) {
                Box(
                    modifier = Modifier
                        .size(56.dp)
                        .clip(RoundedCornerShape(16.dp))
                        .background(softBg),
                    contentAlignment = Alignment.Center
                ) {
                    Icon(
                        imageVector = icon,
                        contentDescription = null,
                        tint = accent,
                        modifier = Modifier.size(30.dp)
                    )
                }

                Icon(
                    imageVector = Icons.AutoMirrored.Rounded.KeyboardArrowRight,
                    contentDescription = null,
                    tint = MaterialTheme.colorScheme.onSurfaceVariant,
                    modifier = Modifier.size(28.dp)
                )
            }

            Column(verticalArrangement = Arrangement.spacedBy(6.dp)) {
                Text(
                    text = title,
                    style = MaterialTheme.typography.headlineSmall,
                    color = MaterialTheme.colorScheme.onSurface
                )
                Text(
                    text = description,
                    style = MaterialTheme.typography.bodyMedium,
                    color = MaterialTheme.colorScheme.onSurfaceVariant
                )
            }

            Surface(
                shape = RoundedCornerShape(50),
                color = softBg
            ) {
                Text(
                    text = statusBadge,
                    style = MaterialTheme.typography.labelLarge,
                    color = accent,
                    modifier = Modifier.padding(horizontal = 12.dp, vertical = 5.dp)
                )
            }
        }
    }
}

@Composable
private fun AppearanceGroupContent(
    selectedMode: AppThemeMode,
    twoFingerPanZoomEnabled: Boolean,
    zoomControlsMinimizedByDefault: Boolean,
    toolbarHeightFraction: Float,
    toolbarDragResizeEnabled: Boolean,
    onSelectMode: (AppThemeMode) -> Unit,
    onSetTwoFingerPanZoomEnabled: (Boolean) -> Unit,
    onSetZoomControlsMinimizedByDefault: (Boolean) -> Unit,
    onSetToolbarHeightFraction: (Float) -> Unit,
    onSetToolbarDragResizeEnabled: (Boolean) -> Unit,
    modifier: Modifier = Modifier
) {
    val heightPercent = (toolbarHeightFraction * 100f).roundToInt()
    Column(
        modifier = modifier.verticalScroll(rememberScrollState()),
        verticalArrangement = Arrangement.spacedBy(14.dp)
    ) {
        Row(
            modifier = Modifier
                .fillMaxWidth()
                .height(232.dp),
            horizontalArrangement = Arrangement.spacedBy(16.dp)
        ) {
            AppThemeMode.entries.forEach { mode ->
                val isSelected = mode == selectedMode
                val icon = when (mode) {
                    AppThemeMode.LIGHT -> Icons.Rounded.LightMode
                    AppThemeMode.DARK -> Icons.Rounded.DarkMode
                    AppThemeMode.SYSTEM -> Icons.Rounded.SettingsBrightness
                }
                val previewBg = when (mode) {
                    AppThemeMode.LIGHT -> Color(0xFFFFFBF5)
                    AppThemeMode.DARK -> Color(0xFF0F172A)
                    AppThemeMode.SYSTEM -> Color(0xFF334155)
                }
                val previewFg = when (mode) {
                    AppThemeMode.LIGHT -> Color(0xFF1E293B)
                    AppThemeMode.DARK -> Color(0xFFF1F5F9)
                    AppThemeMode.SYSTEM -> Color(0xFFE2E8F0)
                }

                Surface(
                    shape = RoundedCornerShape(24.dp),
                    color = MaterialTheme.colorScheme.surface,
                    shadowElevation = if (isSelected) 6.dp else 2.dp,
                    border = BorderStroke(
                        width = if (isSelected) 3.dp else 1.5.dp,
                        color = if (isSelected) MaterialTheme.colorScheme.primary else MaterialTheme.colorScheme.outlineVariant
                    ),
                    modifier = Modifier
                        .weight(1f)
                        .fillMaxHeight()
                        .clip(RoundedCornerShape(24.dp))
                        .clickable { onSelectMode(mode) }
                        .testTag("settings_theme_${mode.name.lowercase()}")
                ) {
                    Column(
                        modifier = Modifier
                            .fillMaxSize()
                            .padding(16.dp),
                        verticalArrangement = Arrangement.SpaceBetween,
                        horizontalAlignment = Alignment.CenterHorizontally
                    ) {
                        Box(
                            modifier = Modifier
                                .fillMaxWidth()
                                .height(72.dp)
                                .clip(RoundedCornerShape(16.dp))
                                .background(previewBg),
                            contentAlignment = Alignment.Center
                        ) {
                            Icon(
                                imageVector = icon,
                                contentDescription = null,
                                tint = previewFg,
                                modifier = Modifier.size(38.dp)
                            )
                        }

                        Column(
                            horizontalAlignment = Alignment.CenterHorizontally,
                            verticalArrangement = Arrangement.spacedBy(4.dp)
                        ) {
                            Text(
                                text = mode.displayName,
                                style = MaterialTheme.typography.titleMedium,
                                fontWeight = FontWeight.Bold,
                                color = MaterialTheme.colorScheme.onSurface
                            )
                            Text(
                                text = mode.description,
                                style = MaterialTheme.typography.bodySmall,
                                color = MaterialTheme.colorScheme.onSurfaceVariant
                            )
                        }

                        Surface(
                            shape = RoundedCornerShape(50),
                            color = if (isSelected) MaterialTheme.colorScheme.primary else MaterialTheme.colorScheme.surfaceVariant
                        ) {
                            Row(
                                modifier = Modifier.padding(horizontal = 14.dp, vertical = 6.dp),
                                verticalAlignment = Alignment.CenterVertically,
                                horizontalArrangement = Arrangement.spacedBy(6.dp)
                            ) {
                                if (isSelected) {
                                    Icon(
                                        imageVector = Icons.Rounded.CheckCircle,
                                        contentDescription = null,
                                        tint = MaterialTheme.colorScheme.onPrimary,
                                        modifier = Modifier.size(16.dp)
                                    )
                                }
                                Text(
                                    text = if (isSelected) "Active Theme" else "Select Theme",
                                    style = MaterialTheme.typography.labelMedium,
                                    color = if (isSelected) MaterialTheme.colorScheme.onPrimary else MaterialTheme.colorScheme.onSurfaceVariant
                                )
                            }
                        }
                    }
                }
            }
        }

        // Player Toolbar Size & Scale Card (Slider + Presets + Drag-to-Resize Toggle)
        Surface(
            shape = RoundedCornerShape(20.dp),
            color = MaterialTheme.colorScheme.surface,
            shadowElevation = 2.dp,
            border = BorderStroke(1.5.dp, MaterialTheme.colorScheme.outlineVariant),
            modifier = Modifier.fillMaxWidth()
        ) {
            Column(
                modifier = Modifier
                    .fillMaxWidth()
                    .padding(18.dp),
                verticalArrangement = Arrangement.spacedBy(12.dp)
            ) {
                Row(
                    modifier = Modifier.fillMaxWidth(),
                    verticalAlignment = Alignment.CenterVertically,
                    horizontalArrangement = Arrangement.SpaceBetween
                ) {
                    Row(
                        verticalAlignment = Alignment.CenterVertically,
                        horizontalArrangement = Arrangement.spacedBy(12.dp),
                        modifier = Modifier.weight(1f)
                    ) {
                        Box(
                            modifier = Modifier
                                .size(44.dp)
                                .clip(RoundedCornerShape(14.dp))
                                .background(MaterialTheme.colorScheme.primaryContainer),
                            contentAlignment = Alignment.Center
                        ) {
                            Icon(
                                imageVector = Icons.Rounded.Height,
                                contentDescription = null,
                                tint = MaterialTheme.colorScheme.onPrimaryContainer,
                                modifier = Modifier.size(24.dp)
                            )
                        }
                        Column(verticalArrangement = Arrangement.spacedBy(2.dp)) {
                            Text(
                                text = stringResource(R.string.settings_toolbar_scale_title),
                                style = MaterialTheme.typography.titleMedium,
                                fontWeight = FontWeight.Bold,
                                color = MaterialTheme.colorScheme.onSurface
                            )
                            Text(
                                text = stringResource(R.string.settings_toolbar_scale_desc),
                                style = MaterialTheme.typography.bodySmall,
                                color = MaterialTheme.colorScheme.onSurfaceVariant
                            )
                        }
                    }

                    Row(
                        verticalAlignment = Alignment.CenterVertically,
                        horizontalArrangement = Arrangement.spacedBy(8.dp)
                    ) {
                        Surface(
                            shape = RoundedCornerShape(50),
                            color = MaterialTheme.colorScheme.primaryContainer
                        ) {
                            Text(
                                text = "$heightPercent%",
                                style = MaterialTheme.typography.titleMedium,
                                fontWeight = FontWeight.ExtraBold,
                                color = MaterialTheme.colorScheme.onPrimaryContainer,
                                modifier = Modifier
                                    .padding(horizontal = 14.dp, vertical = 6.dp)
                                    .testTag("settings_toolbar_height_value")
                            )
                        }
                        FilledTonalButton(
                            onClick = { onSetToolbarHeightFraction(DEFAULT_TOOLBAR_HEIGHT_FRACTION) },
                            enabled = kotlin.math.abs(toolbarHeightFraction - DEFAULT_TOOLBAR_HEIGHT_FRACTION) > 0.01f,
                            modifier = Modifier
                                .minimumInteractiveComponentSize()
                                .testTag("settings_toolbar_height_reset")
                        ) {
                            Icon(
                                imageVector = Icons.Rounded.Refresh,
                                contentDescription = null,
                                modifier = Modifier.size(18.dp)
                            )
                            Spacer(modifier = Modifier.width(6.dp))
                            Text(text = stringResource(R.string.settings_toolbar_reset))
                        }
                    }
                }

                // Quick - / Slider / + Vertical Height Adjustment Row
                Row(
                    modifier = Modifier.fillMaxWidth(),
                    verticalAlignment = Alignment.CenterVertically,
                    horizontalArrangement = Arrangement.spacedBy(10.dp)
                ) {
                    val canShrink = toolbarHeightFraction > MIN_TOOLBAR_HEIGHT_FRACTION + 0.01f
                    val canGrow = toolbarHeightFraction < MAX_TOOLBAR_HEIGHT_FRACTION - 0.01f

                    Box(
                        modifier = Modifier
                            .size(40.dp)
                            .clip(CircleShape)
                            .background(
                                if (canShrink) MaterialTheme.colorScheme.primaryContainer
                                else MaterialTheme.colorScheme.surfaceVariant
                            )
                            .clickable(enabled = canShrink) {
                                onSetToolbarHeightFraction(
                                    (toolbarHeightFraction - 0.05f)
                                        .coerceIn(MIN_TOOLBAR_HEIGHT_FRACTION, MAX_TOOLBAR_HEIGHT_FRACTION)
                                )
                            }
                            .testTag("settings_toolbar_height_decrease"),
                        contentAlignment = Alignment.Center
                    ) {
                        Icon(
                            imageVector = Icons.Rounded.Remove,
                            contentDescription = stringResource(R.string.toolbar_height_decrease),
                            tint = if (canShrink) MaterialTheme.colorScheme.onPrimaryContainer
                            else MaterialTheme.colorScheme.onSurfaceVariant.copy(alpha = 0.4f),
                            modifier = Modifier.size(20.dp)
                        )
                    }

                    Slider(
                        value = toolbarHeightFraction,
                        onValueChange = { onSetToolbarHeightFraction(it) },
                        valueRange = MIN_TOOLBAR_HEIGHT_FRACTION..MAX_TOOLBAR_HEIGHT_FRACTION,
                        modifier = Modifier
                            .weight(1f)
                            .testTag("settings_toolbar_height_slider")
                    )

                    Box(
                        modifier = Modifier
                            .size(40.dp)
                            .clip(CircleShape)
                            .background(
                                if (canGrow) MaterialTheme.colorScheme.primaryContainer
                                else MaterialTheme.colorScheme.surfaceVariant
                            )
                            .clickable(enabled = canGrow) {
                                onSetToolbarHeightFraction(
                                    (toolbarHeightFraction + 0.05f)
                                        .coerceIn(MIN_TOOLBAR_HEIGHT_FRACTION, MAX_TOOLBAR_HEIGHT_FRACTION)
                                )
                            }
                            .testTag("settings_toolbar_height_increase"),
                        contentAlignment = Alignment.Center
                    ) {
                        Icon(
                            imageVector = Icons.Rounded.Add,
                            contentDescription = stringResource(R.string.toolbar_height_increase),
                            tint = if (canGrow) MaterialTheme.colorScheme.onPrimaryContainer
                            else MaterialTheme.colorScheme.onSurfaceVariant.copy(alpha = 0.4f),
                            modifier = Modifier.size(20.dp)
                        )
                    }
                }

                Row(
                    modifier = Modifier.fillMaxWidth(),
                    horizontalArrangement = Arrangement.spacedBy(10.dp),
                    verticalAlignment = Alignment.CenterVertically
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
                            "default"
                        ),
                        Triple(
                            stringResource(R.string.settings_toolbar_preset_large),
                            TALL_TOOLBAR_HEIGHT_FRACTION,
                            "large"
                        )
                    )
                    presets.forEach { (label, presetValue, tagKey) ->
                        val isPresetSelected = kotlin.math.abs(toolbarHeightFraction - presetValue) < 0.03f
                        FilledTonalButton(
                            onClick = { onSetToolbarHeightFraction(presetValue) },
                            colors = ButtonDefaults.filledTonalButtonColors(
                                containerColor = if (isPresetSelected) MaterialTheme.colorScheme.primary
                                else MaterialTheme.colorScheme.surfaceVariant,
                                contentColor = if (isPresetSelected) MaterialTheme.colorScheme.onPrimary
                                else MaterialTheme.colorScheme.onSurfaceVariant
                            ),
                            modifier = Modifier
                                .weight(1f)
                                .minimumInteractiveComponentSize()
                                .testTag("settings_toolbar_preset_$tagKey")
                        ) {
                            Text(
                                text = "$label (${(presetValue * 100f).roundToInt()}%)",
                                fontWeight = FontWeight.Bold
                            )
                        }
                    }
                }

                SettingsSwitchRow(
                    icon = Icons.Rounded.Height,
                    title = stringResource(R.string.settings_toolbar_drag_title),
                    description = stringResource(R.string.settings_toolbar_drag_desc),
                    checked = toolbarDragResizeEnabled,
                    onCheckedChange = onSetToolbarDragResizeEnabled,
                    testTag = "settings_switch_toolbar_drag_resize"
                )
            }
        }

        // Canvas & Zoom Controls Card
        Surface(
            shape = RoundedCornerShape(20.dp),
            color = MaterialTheme.colorScheme.surface,
            shadowElevation = 2.dp,
            border = BorderStroke(1.5.dp, MaterialTheme.colorScheme.outlineVariant),
            modifier = Modifier.fillMaxWidth()
        ) {
            Column(
                modifier = Modifier
                    .fillMaxWidth()
                    .padding(10.dp),
                verticalArrangement = Arrangement.spacedBy(8.dp)
            ) {
                SettingsSwitchRow(
                    icon = Icons.Rounded.ZoomIn,
                    title = stringResource(R.string.settings_zoom_minimized_title),
                    description = stringResource(R.string.settings_zoom_minimized_desc),
                    checked = zoomControlsMinimizedByDefault,
                    onCheckedChange = onSetZoomControlsMinimizedByDefault,
                    testTag = "settings_switch_zoom_minimized_default"
                )
                SettingsSwitchRow(
                    icon = Icons.Rounded.TouchApp,
                    title = stringResource(R.string.settings_two_finger_title),
                    description = stringResource(R.string.settings_two_finger_desc),
                    checked = twoFingerPanZoomEnabled,
                    onCheckedChange = onSetTwoFingerPanZoomEnabled,
                    testTag = "settings_switch_two_finger_pan_zoom"
                )
            }
        }
    }
}

@Composable
private fun SoundAndCelebrationGroupContent(
    soundSettings: SoundSettings,
    onSetHurraySoundEnabled: (Boolean) -> Unit,
    onSetWinnerVoiceEnabled: (Boolean) -> Unit,
    onSetAutoCompleteEnabled: (Boolean) -> Unit,
    onSetTapPopSoundEnabled: (Boolean) -> Unit,
    onSetCelebrationSoundStyle: (CelebrationSoundStyle) -> Unit,
    onPreviewCelebrationSound: () -> Unit,
    modifier: Modifier = Modifier
) {
    Row(
        modifier = modifier,
        horizontalArrangement = Arrangement.spacedBy(18.dp)
    ) {
        // Left Panel: Switches for Hurray Sound, Winner Voice Announcement, Auto-Detect, Tap Pop Sound
        Surface(
            shape = RoundedCornerShape(24.dp),
            color = MaterialTheme.colorScheme.surface,
            shadowElevation = 2.dp,
            border = BorderStroke(1.5.dp, MaterialTheme.colorScheme.outlineVariant),
            modifier = Modifier
                .weight(0.56f)
                .fillMaxHeight()
        ) {
            Column(
                modifier = Modifier
                    .fillMaxSize()
                    .verticalScroll(rememberScrollState())
                    .padding(22.dp),
                verticalArrangement = Arrangement.spacedBy(14.dp)
            ) {
                SettingsSwitchRow(
                    icon = Icons.Rounded.MusicNote,
                    title = stringResource(R.string.settings_sound_hurray_title),
                    description = stringResource(R.string.settings_sound_hurray_desc),
                    checked = soundSettings.hurraySoundEnabled,
                    onCheckedChange = onSetHurraySoundEnabled,
                    testTag = "settings_switch_hurray_sound"
                )

                SettingsSwitchRow(
                    icon = Icons.Rounded.Campaign,
                    title = stringResource(R.string.settings_sound_voice_title),
                    description = stringResource(R.string.settings_sound_voice_desc),
                    checked = soundSettings.winnerVoiceEnabled,
                    onCheckedChange = onSetWinnerVoiceEnabled,
                    testTag = "settings_switch_winner_voice"
                )

                SettingsSwitchRow(
                    icon = Icons.Rounded.TouchApp,
                    title = stringResource(R.string.settings_sound_pop_title),
                    description = stringResource(R.string.settings_sound_pop_desc),
                    checked = soundSettings.tapPopSoundEnabled,
                    onCheckedChange = onSetTapPopSoundEnabled,
                    testTag = "settings_switch_tap_pop"
                )
            }
        }

        // Right Panel: Celebration Sound Style Picker + Test Sound Button
        Surface(
            shape = RoundedCornerShape(24.dp),
            color = MaterialTheme.colorScheme.surface,
            shadowElevation = 2.dp,
            border = BorderStroke(1.5.dp, MaterialTheme.colorScheme.outlineVariant),
            modifier = Modifier
                .weight(0.44f)
                .fillMaxHeight()
        ) {
            Column(
                modifier = Modifier
                    .fillMaxSize()
                    .padding(22.dp),
                verticalArrangement = Arrangement.SpaceBetween
            ) {
                Column(verticalArrangement = Arrangement.spacedBy(10.dp)) {
                    Text(
                        text = "Hurray Sound Style",
                        style = MaterialTheme.typography.titleLarge,
                        color = MaterialTheme.colorScheme.onSurface
                    )
                    Text(
                        text = "Pick the celebration sound played when a student finishes first.",
                        style = MaterialTheme.typography.bodyMedium,
                        color = MaterialTheme.colorScheme.onSurfaceVariant
                    )

                    Spacer(modifier = Modifier.height(4.dp))

                    CelebrationSoundStyle.entries.forEach { style ->
                        val isSelected = style == soundSettings.soundStyle
                        Surface(
                            shape = RoundedCornerShape(16.dp),
                            color = if (isSelected) {
                                MaterialTheme.colorScheme.primaryContainer
                            } else {
                                MaterialTheme.colorScheme.surfaceContainerLow
                            },
                            border = BorderStroke(
                                width = if (isSelected) 2.dp else 1.dp,
                                color = if (isSelected) {
                                    MaterialTheme.colorScheme.primary
                                } else {
                                    MaterialTheme.colorScheme.outlineVariant
                                }
                            ),
                            modifier = Modifier
                                .fillMaxWidth()
                                .clip(RoundedCornerShape(16.dp))
                                .clickable(enabled = soundSettings.hurraySoundEnabled) {
                                    onSetCelebrationSoundStyle(style)
                                }
                                .testTag("settings_sound_style_${style.name.lowercase()}")
                        ) {
                            Row(
                                modifier = Modifier.padding(horizontal = 14.dp, vertical = 12.dp),
                                verticalAlignment = Alignment.CenterVertically,
                                horizontalArrangement = Arrangement.SpaceBetween
                            ) {
                                Column(modifier = Modifier.weight(1f)) {
                                    Text(
                                        text = style.displayName,
                                        style = MaterialTheme.typography.titleSmall,
                                        fontWeight = FontWeight.Bold,
                                        color = MaterialTheme.colorScheme.onSurface
                                    )
                                    Text(
                                        text = style.description,
                                        style = MaterialTheme.typography.bodySmall,
                                        color = MaterialTheme.colorScheme.onSurfaceVariant
                                    )
                                }
                                if (isSelected) {
                                    Icon(
                                        imageVector = Icons.Rounded.CheckCircle,
                                        contentDescription = "Selected",
                                        tint = MaterialTheme.colorScheme.primary,
                                        modifier = Modifier.size(22.dp)
                                    )
                                }
                            }
                        }
                    }
                }

                Button(
                    onClick = onPreviewCelebrationSound,
                    enabled = soundSettings.hurraySoundEnabled || soundSettings.winnerVoiceEnabled,
                    shape = RoundedCornerShape(14.dp),
                    modifier = Modifier
                        .fillMaxWidth()
                        .height(54.dp)
                        .testTag("settings_test_celebration_button")
                ) {
                    Icon(
                        imageVector = Icons.Rounded.VolumeUp,
                        contentDescription = null,
                        modifier = Modifier.size(22.dp)
                    )
                    Spacer(modifier = Modifier.width(8.dp))
                    Text(
                        text = stringResource(R.string.settings_sound_test),
                        style = MaterialTheme.typography.titleMedium
                    )
                }
            }
        }
    }
}

@Composable
private fun ClassroomTimerGroupContent(
    autoStartMultiplayerTimer: Boolean,
    defaultTimerMinutes: Int,
    onSetAutoStartMultiplayerTimer: (Boolean) -> Unit,
    onSetDefaultTimerMinutes: (Int) -> Unit,
    modifier: Modifier = Modifier
) {
    Row(
        modifier = modifier,
        horizontalArrangement = Arrangement.spacedBy(18.dp)
    ) {
        // Left Panel: Auto-start switch & multiplayer winner explanation
        Surface(
            shape = RoundedCornerShape(24.dp),
            color = MaterialTheme.colorScheme.surface,
            shadowElevation = 2.dp,
            border = BorderStroke(1.5.dp, MaterialTheme.colorScheme.outlineVariant),
            modifier = Modifier
                .weight(0.50f)
                .fillMaxHeight()
        ) {
            Column(
                modifier = Modifier
                    .fillMaxSize()
                    .padding(22.dp),
                verticalArrangement = Arrangement.spacedBy(16.dp)
            ) {
                SettingsSwitchRow(
                    icon = Icons.Rounded.Timer,
                    title = stringResource(R.string.settings_timer_autostart_title),
                    description = stringResource(R.string.settings_timer_autostart_desc),
                    checked = autoStartMultiplayerTimer,
                    onCheckedChange = onSetAutoStartMultiplayerTimer,
                    testTag = "settings_switch_autostart_timer"
                )

                Surface(
                    shape = RoundedCornerShape(16.dp),
                    color = MaterialTheme.colorScheme.tertiaryContainer.copy(alpha = 0.55f),
                    modifier = Modifier.fillMaxWidth()
                ) {
                    Column(
                        modifier = Modifier.padding(16.dp),
                        verticalArrangement = Arrangement.spacedBy(6.dp)
                    ) {
                        Text(
                            text = "How Multiplayer Timed Rounds Work",
                            style = MaterialTheme.typography.titleSmall,
                            fontWeight = FontWeight.Bold,
                            color = MaterialTheme.colorScheme.onTertiaryContainer
                        )
                        Text(
                            text = "When the timer hits 00:00 in 2–4 player mode, all boards lock automatically. Drawable compares every student's coloring progress percentage and crowns the highest-progress student as the winner with Hurray audio and confetti!",
                            style = MaterialTheme.typography.bodyMedium,
                            color = MaterialTheme.colorScheme.onTertiaryContainer
                        )
                    }
                }
            }
        }

        // Right Panel: Default Duration Picker (1, 2, 3, 5, 10 minutes — 1 min default)
        Surface(
            shape = RoundedCornerShape(24.dp),
            color = MaterialTheme.colorScheme.surface,
            shadowElevation = 2.dp,
            border = BorderStroke(1.5.dp, MaterialTheme.colorScheme.outlineVariant),
            modifier = Modifier
                .weight(0.50f)
                .fillMaxHeight()
        ) {
            Column(
                modifier = Modifier
                    .fillMaxSize()
                    .padding(22.dp),
                verticalArrangement = Arrangement.spacedBy(12.dp)
            ) {
                Text(
                    text = stringResource(R.string.settings_timer_default_title),
                    style = MaterialTheme.typography.titleLarge,
                    color = MaterialTheme.colorScheme.onSurface
                )
                Text(
                    text = stringResource(R.string.settings_timer_default_desc),
                    style = MaterialTheme.typography.bodyMedium,
                    color = MaterialTheme.colorScheme.onSurfaceVariant
                )

                Spacer(modifier = Modifier.height(4.dp))

                val options = listOf(
                    1 to "1 Minute (Default — quick classroom sprint)",
                    2 to "2 Minutes (short drawing match)",
                    3 to "3 Minutes (standard classroom round)",
                    5 to "5 Minutes (detailed artwork session)",
                    10 to "10 Minutes (extended studio session)"
                )

                Column(
                    modifier = Modifier.verticalScroll(rememberScrollState()),
                    verticalArrangement = Arrangement.spacedBy(10.dp)
                ) {
                    options.forEach { (mins, subtitle) ->
                        val isSelected = defaultTimerMinutes == mins
                        Surface(
                            shape = RoundedCornerShape(16.dp),
                            color = if (isSelected) MaterialTheme.colorScheme.primaryContainer
                            else MaterialTheme.colorScheme.surfaceContainerLow,
                            border = BorderStroke(
                                width = if (isSelected) 2.dp else 1.dp,
                                color = if (isSelected) MaterialTheme.colorScheme.primary
                                else MaterialTheme.colorScheme.outlineVariant
                            ),
                            modifier = Modifier
                                .fillMaxWidth()
                                .clip(RoundedCornerShape(16.dp))
                                .clickable { onSetDefaultTimerMinutes(mins) }
                                .testTag("settings_timer_duration_${mins}m")
                        ) {
                            Row(
                                modifier = Modifier.padding(horizontal = 16.dp, vertical = 12.dp),
                                verticalAlignment = Alignment.CenterVertically,
                                horizontalArrangement = Arrangement.SpaceBetween
                            ) {
                                Column(modifier = Modifier.weight(1f)) {
                                    Text(
                                        text = if (mins == 1) "1 Minute" else "$mins Minutes",
                                        style = MaterialTheme.typography.titleSmall,
                                        fontWeight = FontWeight.Bold,
                                        color = MaterialTheme.colorScheme.onSurface
                                    )
                                    Text(
                                        text = subtitle,
                                        style = MaterialTheme.typography.bodySmall,
                                        color = MaterialTheme.colorScheme.onSurfaceVariant
                                    )
                                }
                                if (isSelected) {
                                    Icon(
                                        imageVector = Icons.Rounded.CheckCircle,
                                        contentDescription = "Selected",
                                        tint = MaterialTheme.colorScheme.primary,
                                        modifier = Modifier.size(22.dp)
                                    )
                                }
                            }
                        }
                    }
                }
            }
        }
    }
}

@Composable
private fun SettingsSwitchRow(
    icon: ImageVector,
    title: String,
    description: String,
    checked: Boolean,
    onCheckedChange: (Boolean) -> Unit,
    testTag: String
) {
    Surface(
        shape = RoundedCornerShape(16.dp),
        color = MaterialTheme.colorScheme.surfaceContainerLow,
        modifier = Modifier
            .fillMaxWidth()
            .clip(RoundedCornerShape(16.dp))
            .clickable { onCheckedChange(!checked) }
    ) {
        Row(
            modifier = Modifier
                .fillMaxWidth()
                .padding(horizontal = 16.dp, vertical = 14.dp),
            verticalAlignment = Alignment.CenterVertically,
            horizontalArrangement = Arrangement.spacedBy(14.dp)
        ) {
            Box(
                modifier = Modifier
                    .size(44.dp)
                    .clip(RoundedCornerShape(12.dp))
                    .background(MaterialTheme.colorScheme.primaryContainer),
                contentAlignment = Alignment.Center
            ) {
                Icon(
                    imageVector = icon,
                    contentDescription = null,
                    tint = MaterialTheme.colorScheme.primary,
                    modifier = Modifier.size(24.dp)
                )
            }
            Column(modifier = Modifier.weight(1f)) {
                Text(
                    text = title,
                    style = MaterialTheme.typography.titleMedium,
                    color = MaterialTheme.colorScheme.onSurface
                )
                Text(
                    text = description,
                    style = MaterialTheme.typography.bodySmall,
                    color = MaterialTheme.colorScheme.onSurfaceVariant
                )
            }
            Switch(
                checked = checked,
                onCheckedChange = onCheckedChange,
                modifier = Modifier.testTag(testTag)
            )
        }
    }
}

@Composable
private fun AppUpdatesGroupContent(
    updateState: UpdateUiState,
    onCheckForUpdate: () -> Unit,
    onDownloadUpdate: () -> Unit,
    modifier: Modifier = Modifier
) {
    val context = LocalContext.current

    Row(
        modifier = modifier,
        horizontalArrangement = Arrangement.spacedBy(18.dp)
    ) {
        // Left Panel: Version Info & Check CTA
        Surface(
            shape = RoundedCornerShape(24.dp),
            color = MaterialTheme.colorScheme.surface,
            shadowElevation = 2.dp,
            border = BorderStroke(1.5.dp, MaterialTheme.colorScheme.outlineVariant),
            modifier = Modifier
                .weight(0.44f)
                .fillMaxHeight()
        ) {
            Column(
                modifier = Modifier
                    .fillMaxSize()
                    .padding(22.dp),
                verticalArrangement = Arrangement.SpaceBetween
            ) {
                Column(verticalArrangement = Arrangement.spacedBy(14.dp)) {
                    Surface(
                        shape = RoundedCornerShape(16.dp),
                        color = MaterialTheme.colorScheme.surfaceContainerLow,
                        modifier = Modifier.fillMaxWidth()
                    ) {
                        Column(
                            modifier = Modifier.padding(16.dp),
                            verticalArrangement = Arrangement.spacedBy(4.dp)
                        ) {
                            Text(
                                text = "Installed Version",
                                style = MaterialTheme.typography.labelLarge,
                                color = MaterialTheme.colorScheme.onSurfaceVariant
                            )
                            Text(
                                text = "v${BuildConfig.VERSION_NAME} (Build ${BuildConfig.VERSION_CODE})",
                                style = MaterialTheme.typography.headlineSmall,
                                color = MaterialTheme.colorScheme.primary
                            )
                        }
                    }

                    Surface(
                        shape = RoundedCornerShape(16.dp),
                        color = MaterialTheme.colorScheme.surfaceContainerLow,
                        modifier = Modifier.fillMaxWidth()
                    ) {
                        Column(
                            modifier = Modifier.padding(16.dp),
                            verticalArrangement = Arrangement.spacedBy(4.dp)
                        ) {
                            Text(
                                text = "GitHub Release Source",
                                style = MaterialTheme.typography.labelLarge,
                                color = MaterialTheme.colorScheme.onSurfaceVariant
                            )
                            Text(
                                text = GitHubUpdateManager.GITHUB_REPO,
                                style = MaterialTheme.typography.titleMedium,
                                color = MaterialTheme.colorScheme.onSurface
                            )
                            Text(
                                text = "Checks main/version.json and downloads v1.x APKs directly inside Drawable.",
                                style = MaterialTheme.typography.bodyMedium,
                                color = MaterialTheme.colorScheme.onSurfaceVariant
                            )
                        }
                    }
                }

                Button(
                    onClick = onCheckForUpdate,
                    enabled = updateState !is UpdateUiState.Checking && updateState !is UpdateUiState.Downloading,
                    shape = RoundedCornerShape(14.dp),
                    modifier = Modifier
                        .fillMaxWidth()
                        .height(54.dp)
                        .testTag("settings_check_update_button")
                ) {
                    Icon(
                        imageVector = Icons.Rounded.Refresh,
                        contentDescription = null,
                        modifier = Modifier.size(20.dp)
                    )
                    Spacer(modifier = Modifier.width(8.dp))
                    Text(
                        text = stringResource(R.string.settings_check_update),
                        style = MaterialTheme.typography.titleMedium
                    )
                }
            }
        }

        // Right Panel: Live Update Status & In-App Downloader
        Surface(
            shape = RoundedCornerShape(24.dp),
            color = MaterialTheme.colorScheme.surface,
            shadowElevation = 2.dp,
            border = BorderStroke(1.5.dp, MaterialTheme.colorScheme.outlineVariant),
            modifier = Modifier
                .weight(0.56f)
                .fillMaxHeight()
        ) {
            Box(
                modifier = Modifier
                    .fillMaxSize()
                    .padding(24.dp),
                contentAlignment = Alignment.Center
            ) {
                when (updateState) {
                    is UpdateUiState.Idle -> {
                        Column(
                            horizontalAlignment = Alignment.CenterHorizontally,
                            verticalArrangement = Arrangement.spacedBy(12.dp)
                        ) {
                            Box(
                                modifier = Modifier
                                    .size(68.dp)
                                    .clip(CircleShape)
                                    .background(MaterialTheme.colorScheme.primaryContainer),
                                contentAlignment = Alignment.Center
                            ) {
                                Icon(
                                    imageVector = Icons.Rounded.SystemUpdate,
                                    contentDescription = null,
                                    tint = MaterialTheme.colorScheme.primary,
                                    modifier = Modifier.size(34.dp)
                                )
                            }
                            Text(
                                text = stringResource(R.string.update_idle_title),
                                style = MaterialTheme.typography.headlineSmall
                            )
                            Text(
                                text = stringResource(R.string.update_idle_subtitle),
                                style = MaterialTheme.typography.bodyLarge,
                                color = MaterialTheme.colorScheme.onSurfaceVariant
                            )
                        }
                    }

                    is UpdateUiState.Checking -> {
                        Column(
                            horizontalAlignment = Alignment.CenterHorizontally,
                            verticalArrangement = Arrangement.spacedBy(14.dp)
                        ) {
                            CircularProgressIndicator(modifier = Modifier.size(44.dp))
                            Text(
                                text = stringResource(R.string.update_checking),
                                style = MaterialTheme.typography.titleMedium
                            )
                        }
                    }

                    is UpdateUiState.UpToDate -> {
                        Column(
                            horizontalAlignment = Alignment.CenterHorizontally,
                            verticalArrangement = Arrangement.spacedBy(12.dp)
                        ) {
                            Icon(
                                imageVector = Icons.Rounded.CheckCircle,
                                contentDescription = null,
                                tint = MaterialTheme.colorScheme.tertiary,
                                modifier = Modifier.size(64.dp)
                            )
                            Text(
                                text = stringResource(R.string.update_up_to_date),
                                style = MaterialTheme.typography.headlineSmall
                            )
                            Text(
                                text = "Installed v${updateState.currentVersionName} matches latest GitHub release v${updateState.latestCheckedVersion}.",
                                style = MaterialTheme.typography.bodyLarge,
                                color = MaterialTheme.colorScheme.onSurfaceVariant
                            )
                        }
                    }

                    is UpdateUiState.UpdateAvailable -> {
                        val info = updateState.releaseInfo
                        Column(
                            modifier = Modifier.fillMaxSize(),
                            verticalArrangement = Arrangement.SpaceBetween
                        ) {
                            Column(verticalArrangement = Arrangement.spacedBy(12.dp)) {
                                Surface(
                                    shape = RoundedCornerShape(50),
                                    color = MaterialTheme.colorScheme.tertiaryContainer
                                ) {
                                    Text(
                                        text = "New Version Available: v${info.versionName}",
                                        style = MaterialTheme.typography.labelLarge,
                                        color = MaterialTheme.colorScheme.onTertiaryContainer,
                                        modifier = Modifier.padding(horizontal = 14.dp, vertical = 6.dp)
                                    )
                                }
                                Text(
                                    text = "Drawable ${info.tag} (Build ${info.versionCode})",
                                    style = MaterialTheme.typography.headlineSmall
                                )
                                Surface(
                                    shape = RoundedCornerShape(14.dp),
                                    color = MaterialTheme.colorScheme.surfaceContainerLow,
                                    modifier = Modifier.fillMaxWidth()
                                ) {
                                    Column(
                                        modifier = Modifier.padding(14.dp),
                                        verticalArrangement = Arrangement.spacedBy(6.dp)
                                    ) {
                                        Text(
                                            text = "What's New",
                                            style = MaterialTheme.typography.titleSmall,
                                            color = MaterialTheme.colorScheme.primary
                                        )
                                        Text(
                                            text = info.releaseNotes,
                                            style = MaterialTheme.typography.bodyLarge
                                        )
                                        Text(
                                            text = "APK File: ${info.apkFileName}",
                                            style = MaterialTheme.typography.labelMedium,
                                            color = MaterialTheme.colorScheme.onSurfaceVariant
                                        )
                                    }
                                }
                            }

                            Button(
                                onClick = onDownloadUpdate,
                                colors = ButtonDefaults.buttonColors(
                                    containerColor = MaterialTheme.colorScheme.tertiary,
                                    contentColor = Color.White
                                ),
                                shape = RoundedCornerShape(14.dp),
                                modifier = Modifier
                                    .fillMaxWidth()
                                    .height(54.dp)
                                    .testTag("settings_download_update_button")
                            ) {
                                Icon(
                                    imageVector = Icons.Rounded.CloudDownload,
                                    contentDescription = null,
                                    modifier = Modifier.size(22.dp)
                                )
                                Spacer(modifier = Modifier.width(8.dp))
                                Text(
                                    text = stringResource(R.string.update_download_now),
                                    style = MaterialTheme.typography.titleMedium
                                )
                            }
                        }
                    }

                    is UpdateUiState.Downloading -> {
                        Column(
                            modifier = Modifier.fillMaxWidth(),
                            horizontalAlignment = Alignment.CenterHorizontally,
                            verticalArrangement = Arrangement.spacedBy(14.dp)
                        ) {
                            Icon(
                                imageVector = Icons.Rounded.CloudDownload,
                                contentDescription = null,
                                tint = MaterialTheme.colorScheme.primary,
                                modifier = Modifier.size(52.dp)
                            )
                            Text(
                                text = "Downloading ${updateState.releaseInfo.apkFileName}…",
                                style = MaterialTheme.typography.titleLarge
                            )
                            if (updateState.totalBytes > 0L) {
                                LinearProgressIndicator(
                                    progress = { updateState.progressPercent / 100f },
                                    modifier = Modifier
                                        .fillMaxWidth()
                                        .height(10.dp)
                                        .clip(CircleShape)
                                )
                                Text(
                                    text = "${updateState.progressPercent}%  •  ${formatMb(updateState.downloadedBytes)} / ${formatMb(updateState.totalBytes)}",
                                    style = MaterialTheme.typography.titleSmall,
                                    color = MaterialTheme.colorScheme.primary
                                )
                            } else {
                                LinearProgressIndicator(
                                    modifier = Modifier
                                        .fillMaxWidth()
                                        .height(10.dp)
                                        .clip(CircleShape)
                                )
                                Text(
                                    text = "Downloaded ${formatMb(updateState.downloadedBytes)}",
                                    style = MaterialTheme.typography.titleSmall,
                                    color = MaterialTheme.colorScheme.primary
                                )
                            }
                        }
                    }

                    is UpdateUiState.Downloaded -> {
                        val canInstallDirectly = GitHubUpdateManager.canRequestPackageInstalls(context)
                        Column(
                            horizontalAlignment = Alignment.CenterHorizontally,
                            verticalArrangement = Arrangement.spacedBy(12.dp)
                        ) {
                            Icon(
                                imageVector = Icons.Rounded.CheckCircle,
                                contentDescription = null,
                                tint = MaterialTheme.colorScheme.tertiary,
                                modifier = Modifier.size(56.dp)
                            )
                            Text(
                                text = stringResource(R.string.update_downloaded_title),
                                style = MaterialTheme.typography.headlineSmall
                            )
                            Text(
                                text = "Saved ${updateState.savedLocationLabel}. Tap Install Update Now to install directly on this board.",
                                style = MaterialTheme.typography.bodyMedium,
                                color = MaterialTheme.colorScheme.onSurfaceVariant
                            )
                            Row(
                                horizontalArrangement = Arrangement.spacedBy(10.dp),
                                verticalAlignment = Alignment.CenterVertically
                            ) {
                                Button(
                                    onClick = {
                                        GitHubUpdateManager.launchApkInstaller(
                                            context = context,
                                            apkFilePath = updateState.localApkPath
                                        )
                                    },
                                    colors = ButtonDefaults.buttonColors(
                                        containerColor = MaterialTheme.colorScheme.tertiary,
                                        contentColor = MaterialTheme.colorScheme.onTertiary
                                    ),
                                    modifier = Modifier
                                        .height(52.dp)
                                        .testTag("settings_install_apk_button")
                                ) {
                                    Icon(
                                        imageVector = Icons.Rounded.SystemUpdate,
                                        contentDescription = null,
                                        modifier = Modifier.size(20.dp)
                                    )
                                    Spacer(modifier = Modifier.width(8.dp))
                                    Text(
                                        text = if (canInstallDirectly) "Install Update Now" else "Allow Unknown Apps & Install",
                                        style = MaterialTheme.typography.titleMedium
                                    )
                                }

                                FilledTonalButton(
                                    onClick = { GitHubUpdateManager.openDownloadsFolder(context) },
                                    modifier = Modifier
                                        .height(52.dp)
                                        .testTag("settings_open_downloads_button")
                                ) {
                                    Icon(
                                        imageVector = Icons.Rounded.FolderOpen,
                                        contentDescription = null,
                                        modifier = Modifier.size(20.dp)
                                    )
                                    Spacer(modifier = Modifier.width(6.dp))
                                    Text(
                                        text = "Downloads",
                                        style = MaterialTheme.typography.titleSmall
                                    )
                                }
                            }
                        }
                    }

                    is UpdateUiState.Error -> {
                        Column(
                            horizontalAlignment = Alignment.CenterHorizontally,
                            verticalArrangement = Arrangement.spacedBy(12.dp)
                        ) {
                            Icon(
                                imageVector = Icons.Rounded.ErrorOutline,
                                contentDescription = null,
                                tint = MaterialTheme.colorScheme.error,
                                modifier = Modifier.size(56.dp)
                            )
                            Text(
                                text = "Update Check Issue",
                                style = MaterialTheme.typography.headlineSmall,
                                color = MaterialTheme.colorScheme.error
                            )
                            Text(
                                text = updateState.message,
                                style = MaterialTheme.typography.bodyLarge,
                                color = MaterialTheme.colorScheme.onSurfaceVariant
                            )
                        }
                    }
                }
            }
        }
    }
}

@Composable
private fun SearchSourcesGroupContent(
    isPixabayConfigured: Boolean,
    modifier: Modifier = Modifier
) {
    Surface(
        shape = RoundedCornerShape(24.dp),
        color = MaterialTheme.colorScheme.surface,
        shadowElevation = 2.dp,
        border = BorderStroke(1.5.dp, MaterialTheme.colorScheme.outlineVariant),
        modifier = modifier
    ) {
        Column(
            modifier = Modifier
                .fillMaxSize()
                .verticalScroll(rememberScrollState())
                .padding(24.dp),
            verticalArrangement = Arrangement.spacedBy(14.dp)
        ) {
            Text(
                text = "Google Images & Pinterest Clip Art Search Sources",
                style = MaterialTheme.typography.titleLarge
            )

            Surface(
                shape = RoundedCornerShape(16.dp),
                color = MaterialTheme.colorScheme.surfaceContainerLow,
                modifier = Modifier.fillMaxWidth()
            ) {
                Column(
                    modifier = Modifier.padding(16.dp),
                    verticalArrangement = Arrangement.spacedBy(4.dp)
                ) {
                    Text(
                        text = "1. Google Images (SafeSearch B&W Line Art) — Active (Free, No Key)",
                        style = MaterialTheme.typography.titleMedium,
                        color = MaterialTheme.colorScheme.primary
                    )
                    Text(
                        text = "Automatically appends black-and-white clip art coloring-page filters and SafeSearch. Press & hold any preview image (or tap Import Preview) to Direct Import or Crop & Import.",
                        style = MaterialTheme.typography.bodyMedium,
                        color = MaterialTheme.colorScheme.onSurfaceVariant
                    )
                }
            }

            Surface(
                shape = RoundedCornerShape(16.dp),
                color = MaterialTheme.colorScheme.surfaceContainerLow,
                modifier = Modifier.fillMaxWidth()
            ) {
                Column(
                    modifier = Modifier.padding(16.dp),
                    verticalArrangement = Arrangement.spacedBy(4.dp)
                ) {
                    Text(
                        text = "2. Pinterest Clip Art (Zero Login Wall) — Active (Free, No Key)",
                        style = MaterialTheme.typography.titleMedium,
                        color = MaterialTheme.colorScheme.secondary
                    )
                    Text(
                        text = "Searches Pinterest's vast black-and-white kids clip art and coloring sheet collection via Google Images (site:pinterest.com) with instant long-press import & crop and no sign-in popups.",
                        style = MaterialTheme.typography.bodyMedium,
                        color = MaterialTheme.colorScheme.onSurfaceVariant
                    )
                }
            }

            Surface(
                shape = RoundedCornerShape(16.dp),
                color = MaterialTheme.colorScheme.surfaceContainerLow,
                modifier = Modifier.fillMaxWidth()
            ) {
                Column(
                    modifier = Modifier.padding(16.dp),
                    verticalArrangement = Arrangement.spacedBy(4.dp)
                ) {
                    Text(
                        text = "3. Pinterest Web Browser — Active (Free, No Key)",
                        style = MaterialTheme.typography.titleMedium,
                        color = MaterialTheme.colorScheme.tertiary
                    )
                    Text(
                        text = "Browse Pinterest Pins directly inside Search Image with automatic coloring-page query enrichment and long-press Direct Import or Crop.",
                        style = MaterialTheme.typography.bodyMedium,
                        color = MaterialTheme.colorScheme.onSurfaceVariant
                    )
                }
            }

            if (isPixabayConfigured) {
                Surface(
                    shape = RoundedCornerShape(16.dp),
                    color = MaterialTheme.colorScheme.surfaceContainerLow,
                    modifier = Modifier.fillMaxWidth()
                ) {
                    Column(
                        modifier = Modifier.padding(16.dp),
                        verticalArrangement = Arrangement.spacedBy(4.dp)
                    ) {
                        Text(
                            text = "4. Pixabay Safe Search Illustrations — Active",
                            style = MaterialTheme.typography.titleMedium,
                            color = MaterialTheme.colorScheme.primary
                        )
                        Text(
                            text = "Adds extra safe-search HD black-and-white illustrations.",
                            style = MaterialTheme.typography.bodyMedium,
                            color = MaterialTheme.colorScheme.onSurfaceVariant
                        )
                    }
                }
            }

            Surface(
                shape = RoundedCornerShape(16.dp),
                color = MaterialTheme.colorScheme.tertiaryContainer.copy(alpha = 0.55f),
                modifier = Modifier.fillMaxWidth()
            ) {
                Column(
                    modifier = Modifier.padding(16.dp),
                    verticalArrangement = Arrangement.spacedBy(4.dp)
                ) {
                    Text(
                        text = "Strict HD Quality & Line-Art Filter Enabled",
                        style = MaterialTheme.typography.titleSmall,
                        color = MaterialTheme.colorScheme.onTertiaryContainer
                    )
                    Text(
                        text = "Low-resolution thumbnails, blurry scans, and full-color photos are automatically rejected during both web clip art import and device photo import.",
                        style = MaterialTheme.typography.bodyMedium,
                        color = MaterialTheme.colorScheme.onTertiaryContainer
                    )
                }
            }
        }
    }
}

@Composable
private fun AboutDrawableGroupContent(
    modifier: Modifier = Modifier
) {
    val context = LocalContext.current

    Surface(
        shape = RoundedCornerShape(24.dp),
        color = MaterialTheme.colorScheme.surface,
        shadowElevation = 2.dp,
        border = BorderStroke(1.5.dp, MaterialTheme.colorScheme.outlineVariant),
        modifier = modifier
    ) {
        Column(
            modifier = Modifier
                .fillMaxSize()
                .verticalScroll(rememberScrollState())
                .padding(24.dp),
            verticalArrangement = Arrangement.spacedBy(16.dp)
        ) {
            Row(
                verticalAlignment = Alignment.CenterVertically,
                horizontalArrangement = Arrangement.spacedBy(14.dp)
            ) {
                Box(
                    modifier = Modifier
                        .size(62.dp)
                        .clip(RoundedCornerShape(18.dp))
                        .background(MaterialTheme.colorScheme.primary),
                    contentAlignment = Alignment.Center
                ) {
                    Icon(
                        imageVector = Icons.Rounded.Palette,
                        contentDescription = null,
                        tint = Color.White,
                        modifier = Modifier.size(34.dp)
                    )
                }
                Column {
                    Text(
                        text = stringResource(R.string.app_name),
                        style = MaterialTheme.typography.headlineSmall
                    )
                    Text(
                        text = "Version ${BuildConfig.VERSION_NAME} (Build ${BuildConfig.VERSION_CODE})",
                        style = MaterialTheme.typography.titleSmall,
                        color = MaterialTheme.colorScheme.primary
                    )
                }
            }

            // Creator / Developer Details Card
            Surface(
                shape = RoundedCornerShape(18.dp),
                color = MaterialTheme.colorScheme.primaryContainer.copy(alpha = 0.45f),
                border = BorderStroke(1.dp, MaterialTheme.colorScheme.primary.copy(alpha = 0.35f)),
                modifier = Modifier
                    .fillMaxWidth()
                    .testTag("about_creator_card")
            ) {
                Column(
                    modifier = Modifier.padding(18.dp),
                    verticalArrangement = Arrangement.spacedBy(12.dp)
                ) {
                    Row(
                        verticalAlignment = Alignment.CenterVertically,
                        horizontalArrangement = Arrangement.spacedBy(12.dp)
                    ) {
                        Box(
                            modifier = Modifier
                                .size(46.dp)
                                .clip(CircleShape)
                                .background(MaterialTheme.colorScheme.primary),
                            contentAlignment = Alignment.Center
                        ) {
                            Icon(
                                imageVector = Icons.Rounded.Person,
                                contentDescription = null,
                                tint = MaterialTheme.colorScheme.onPrimary,
                                modifier = Modifier.size(26.dp)
                            )
                        }
                        Column {
                            Text(
                                text = "Created By",
                                style = MaterialTheme.typography.labelMedium,
                                color = MaterialTheme.colorScheme.primary
                            )
                            Text(
                                text = stringResource(R.string.about_creator_name),
                                style = MaterialTheme.typography.titleLarge,
                                fontWeight = FontWeight.Bold,
                                color = MaterialTheme.colorScheme.onSurface
                            )
                        }
                    }

                    Row(
                        modifier = Modifier.fillMaxWidth(),
                        horizontalArrangement = Arrangement.spacedBy(12.dp)
                    ) {
                        Surface(
                            shape = RoundedCornerShape(14.dp),
                            color = MaterialTheme.colorScheme.surface,
                            border = BorderStroke(1.dp, MaterialTheme.colorScheme.outlineVariant),
                            modifier = Modifier
                                .weight(1f)
                                .clip(RoundedCornerShape(14.dp))
                                .clickable {
                                    runCatching {
                                        val intent = Intent(
                                            Intent.ACTION_SENDTO,
                                            Uri.parse("mailto:badri9th@gmail.com")
                                        )
                                        context.startActivity(intent)
                                    }
                                }
                                .testTag("about_creator_email")
                        ) {
                            Row(
                                modifier = Modifier.padding(horizontal = 14.dp, vertical = 12.dp),
                                verticalAlignment = Alignment.CenterVertically,
                                horizontalArrangement = Arrangement.spacedBy(10.dp)
                            ) {
                                Icon(
                                    imageVector = Icons.Rounded.Email,
                                    contentDescription = "Email",
                                    tint = MaterialTheme.colorScheme.primary,
                                    modifier = Modifier.size(22.dp)
                                )
                                Column {
                                    Text(
                                        text = "Gmail",
                                        style = MaterialTheme.typography.labelSmall,
                                        color = MaterialTheme.colorScheme.onSurfaceVariant
                                    )
                                    Text(
                                        text = stringResource(R.string.about_creator_email),
                                        style = MaterialTheme.typography.titleSmall,
                                        fontWeight = FontWeight.SemiBold,
                                        color = MaterialTheme.colorScheme.onSurface
                                    )
                                }
                            }
                        }

                        Surface(
                            shape = RoundedCornerShape(14.dp),
                            color = MaterialTheme.colorScheme.surface,
                            border = BorderStroke(1.dp, MaterialTheme.colorScheme.outlineVariant),
                            modifier = Modifier
                                .weight(1f)
                                .clip(RoundedCornerShape(14.dp))
                                .clickable {
                                    runCatching {
                                        val intent = Intent(
                                            Intent.ACTION_VIEW,
                                            Uri.parse("https://www.instagram.com/badri9th/")
                                        )
                                        context.startActivity(intent)
                                    }
                                }
                                .testTag("about_creator_instagram")
                        ) {
                            Row(
                                modifier = Modifier.padding(horizontal = 14.dp, vertical = 12.dp),
                                verticalAlignment = Alignment.CenterVertically,
                                horizontalArrangement = Arrangement.spacedBy(10.dp)
                            ) {
                                Icon(
                                    imageVector = Icons.Rounded.AlternateEmail,
                                    contentDescription = "Instagram",
                                    tint = MaterialTheme.colorScheme.secondary,
                                    modifier = Modifier.size(22.dp)
                                )
                                Column {
                                    Text(
                                        text = "Instagram",
                                        style = MaterialTheme.typography.labelSmall,
                                        color = MaterialTheme.colorScheme.onSurfaceVariant
                                    )
                                    Text(
                                        text = stringResource(R.string.about_creator_instagram),
                                        style = MaterialTheme.typography.titleSmall,
                                        fontWeight = FontWeight.SemiBold,
                                        color = MaterialTheme.colorScheme.onSurface
                                    )
                                }
                            }
                        }
                    }
                }
            }

            Surface(
                shape = RoundedCornerShape(16.dp),
                color = MaterialTheme.colorScheme.surfaceContainerLow,
                modifier = Modifier.fillMaxWidth()
            ) {
                Column(
                    modifier = Modifier.padding(16.dp),
                    verticalArrangement = Arrangement.spacedBy(6.dp)
                ) {
                    Text(
                        text = "Classroom Smart-Board Design",
                        style = MaterialTheme.typography.titleMedium
                    )
                    Text(
                        text = "Built for Classes 1–5 on 75-inch landscape smart boards with Single Player and 2–4 Player simultaneous multi-touch vertical split-screen coloring.",
                        style = MaterialTheme.typography.bodyMedium,
                        color = MaterialTheme.colorScheme.onSurfaceVariant
                    )
                }
            }

            Surface(
                shape = RoundedCornerShape(16.dp),
                color = MaterialTheme.colorScheme.surfaceContainerLow,
                modifier = Modifier.fillMaxWidth()
            ) {
                Column(
                    modifier = Modifier.padding(16.dp),
                    verticalArrangement = Arrangement.spacedBy(6.dp)
                ) {
                    Text(
                        text = "100% On-Device Privacy",
                        style = MaterialTheme.typography.titleMedium
                    )
                    Text(
                        text = "No student login required. Imported drawings, saved gallery artworks, and sound preferences stay safely stored locally on the classroom device.",
                        style = MaterialTheme.typography.bodyMedium,
                        color = MaterialTheme.colorScheme.onSurfaceVariant
                    )
                }
            }
        }
    }
}

private fun formatMb(bytes: Long): String {
    val mb = bytes / (1024.0 * 1024.0)
    return String.format(Locale.US, "%.1f MB", mb)
}
