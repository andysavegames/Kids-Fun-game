package com.example.multiplayer

import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.RowScope
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.WindowInsets
import androidx.compose.foundation.layout.fillMaxHeight
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.safeDrawing
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.layout.windowInsetsPadding
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.rounded.ArrowBack
import androidx.compose.material.icons.rounded.Edit
import androidx.compose.material.icons.rounded.Groups
import androidx.compose.material.icons.rounded.Lock
import androidx.compose.material.icons.rounded.Pause
import androidx.compose.material.icons.rounded.PlayArrow
import androidx.compose.material.icons.rounded.Replay
import androidx.compose.material.icons.rounded.Settings
import androidx.compose.material.icons.rounded.Timer
import androidx.compose.material3.FilledTonalIconButton
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.material3.minimumInteractiveComponentSize
import androidx.compose.runtime.Composable
import androidx.compose.runtime.staticCompositionLocalOf
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import com.example.R
import com.example.ui.components.formatTimerClock
import com.example.ui.theme.LocalIsDarkStudio
import com.example.ui.theme.PlayerLaneTheme
import com.example.ui.theme.PlayerLaneThemes

data class ClassroomTimerControls(
    val defaultMinutes: Int = 1,
    val onStartOrToggle: () -> Unit = {},
    val onResetToPaused: () -> Unit = {}
)

val LocalClassroomTimerControls = staticCompositionLocalOf { ClassroomTimerControls() }

data class GameQuickSettingsControls(
    val onOpenQuickSettings: () -> Unit = {}
)

val LocalGameQuickSettingsControls = staticCompositionLocalOf { GameQuickSettingsControls() }

/**
 * Default reusable 1-to-4 player classroom stage for ALL 7 games in Drawable.
 * Equipped with:
 * - Tappable Student Name Tags (Player 1–4 badges) in both Single Player and Multiplayer modes.
 * - Built-in Classroom Countdown Timer with manual Start/Pause + Reset controls.
 * - Automatic Dark/Light Studio contrast support and board-lock indicator when time is up.
 */
@Composable
fun MultiplayerSplitStage(
    game: DrawableGameDescriptor,
    sessionSubtitle: String,
    playerCount: Int,
    playerNames: List<String> = List(4) { "" },
    timerRemainingSeconds: Int? = null,
    isTimerRunning: Boolean = false,
    isBoardLocked: Boolean = false,
    onPlayerCountChange: (Int) -> Unit,
    onEditPlayerName: (Int) -> Unit = {},
    onTimerClick: () -> Unit = {},
    onNavigateBack: () -> Unit,
    teacherActions: @Composable RowScope.() -> Unit,
    modifier: Modifier = Modifier,
    laneContent: @Composable (playerIndex: Int, laneTheme: PlayerLaneTheme, laneModifier: Modifier) -> Unit
) {
    val clampedPlayers = playerCount.coerceIn(game.minPlayers, game.maxPlayers)
    val isSinglePlayer = clampedPlayers == 1
    val isDark = LocalIsDarkStudio.current

    Column(
        modifier = modifier
            .fillMaxSize()
            .background(MaterialTheme.colorScheme.background)
            .windowInsetsPadding(WindowInsets.safeDrawing)
    ) {
        // Slim Top Classroom Teacher Bar
        Surface(
            color = MaterialTheme.colorScheme.surface,
            tonalElevation = 2.dp,
            shadowElevation = 2.dp,
            modifier = Modifier.fillMaxWidth()
        ) {
            Row(
                modifier = Modifier
                    .fillMaxWidth()
                    .padding(horizontal = 10.dp, vertical = 5.dp),
                verticalAlignment = Alignment.CenterVertically,
                horizontalArrangement = Arrangement.spacedBy(8.dp)
            ) {
                IconButton(
                    onClick = onNavigateBack,
                    modifier = Modifier
                        .minimumInteractiveComponentSize()
                        .testTag("stage_back_button")
                ) {
                    Icon(
                        imageVector = Icons.AutoMirrored.Rounded.ArrowBack,
                        contentDescription = stringResource(R.string.action_back),
                        tint = MaterialTheme.colorScheme.onSurface
                    )
                }

                // Game title & current drawing/puzzle name
                Row(
                    verticalAlignment = Alignment.CenterVertically,
                    horizontalArrangement = Arrangement.spacedBy(8.dp),
                    modifier = Modifier.weight(1f)
                ) {
                    Box(
                        modifier = Modifier
                            .size(32.dp)
                            .clip(RoundedCornerShape(10.dp))
                            .background(MaterialTheme.colorScheme.primaryContainer),
                        contentAlignment = Alignment.Center
                    ) {
                        Icon(
                            imageVector = game.icon,
                            contentDescription = null,
                            tint = MaterialTheme.colorScheme.primary,
                            modifier = Modifier.size(18.dp)
                        )
                    }
                    Column(modifier = Modifier.weight(1f)) {
                        Text(
                            text = stringResource(game.titleRes),
                            style = MaterialTheme.typography.titleMedium,
                            color = MaterialTheme.colorScheme.onSurface,
                            maxLines = 1,
                            overflow = TextOverflow.Ellipsis
                        )
                        Text(
                            text = sessionSubtitle,
                            style = MaterialTheme.typography.labelSmall,
                            color = MaterialTheme.colorScheme.onSurfaceVariant,
                            maxLines = 1,
                            overflow = TextOverflow.Ellipsis
                        )
                    }
                }

                // In Single Player, show a tappable Student Name Tag pill in the top bar
                if (isSinglePlayer) {
                    val studentLabel = playerNames.getOrNull(0).orEmpty().ifBlank { "Player 1" }
                    Surface(
                        shape = RoundedCornerShape(12.dp),
                        color = MaterialTheme.colorScheme.primaryContainer,
                        modifier = Modifier
                            .clip(RoundedCornerShape(12.dp))
                            .clickable { onEditPlayerName(0) }
                            .testTag("single_player_name_badge")
                    ) {
                        Row(
                            modifier = Modifier.padding(horizontal = 10.dp, vertical = 7.dp),
                            verticalAlignment = Alignment.CenterVertically,
                            horizontalArrangement = Arrangement.spacedBy(5.dp)
                        ) {
                            Text(
                                text = studentLabel,
                                style = MaterialTheme.typography.labelLarge,
                                color = MaterialTheme.colorScheme.onPrimaryContainer,
                                maxLines = 1
                            )
                            Icon(
                                imageVector = Icons.Rounded.Edit,
                                contentDescription = "Edit student name",
                                tint = MaterialTheme.colorScheme.onPrimaryContainer,
                                modifier = Modifier.size(14.dp)
                            )
                        }
                    }
                }

                // Classroom Countdown Timer Control Pill (Manual Start/Pause + Reset + Duration Picker)
                val timerControls = LocalClassroomTimerControls.current
                val displaySeconds = timerRemainingSeconds ?: (timerControls.defaultMinutes * 60)
                val isUrgent = timerRemainingSeconds != null && isTimerRunning && timerRemainingSeconds in 1..15
                Surface(
                    shape = RoundedCornerShape(12.dp),
                    color = when {
                        isUrgent -> MaterialTheme.colorScheme.error
                        isTimerRunning -> MaterialTheme.colorScheme.secondaryContainer
                        else -> MaterialTheme.colorScheme.surfaceVariant
                    },
                    modifier = Modifier.testTag("stage_timer_pill")
                ) {
                    Row(
                        modifier = Modifier.padding(horizontal = 4.dp, vertical = 3.dp),
                        verticalAlignment = Alignment.CenterVertically,
                        horizontalArrangement = Arrangement.spacedBy(2.dp)
                    ) {
                        // Tapping the clock readout opens the duration picker (1m / 2m / 3m / 5m / 10m)
                        Row(
                            modifier = Modifier
                                .clip(RoundedCornerShape(9.dp))
                                .clickable(onClick = onTimerClick)
                                .padding(horizontal = 7.dp, vertical = 4.dp)
                                .testTag("stage_timer_button"),
                            verticalAlignment = Alignment.CenterVertically,
                            horizontalArrangement = Arrangement.spacedBy(4.dp)
                        ) {
                            Icon(
                                imageVector = if (isBoardLocked) Icons.Rounded.Lock else Icons.Rounded.Timer,
                                contentDescription = "Configure Classroom Timer",
                                tint = when {
                                    isUrgent -> Color.White
                                    isTimerRunning -> MaterialTheme.colorScheme.onSecondaryContainer
                                    else -> MaterialTheme.colorScheme.onSurfaceVariant
                                },
                                modifier = Modifier.size(16.dp)
                            )
                            Text(
                                text = formatTimerClock(displaySeconds),
                                style = MaterialTheme.typography.labelLarge,
                                fontWeight = FontWeight.Bold,
                                color = when {
                                    isUrgent -> Color.White
                                    isTimerRunning -> MaterialTheme.colorScheme.onSecondaryContainer
                                    else -> MaterialTheme.colorScheme.onSurfaceVariant
                                }
                            )
                        }

                        // Explicit Start / Pause Button (Timer ONLY starts when user taps Start!)
                        Box(
                            modifier = Modifier
                                .size(30.dp)
                                .clip(RoundedCornerShape(8.dp))
                                .background(
                                    if (isTimerRunning) MaterialTheme.colorScheme.secondary
                                    else MaterialTheme.colorScheme.primary
                                )
                                .clickable(onClick = timerControls.onStartOrToggle)
                                .testTag("stage_timer_start_pause_button"),
                            contentAlignment = Alignment.Center
                        ) {
                            Icon(
                                imageVector = if (isTimerRunning) Icons.Rounded.Pause else Icons.Rounded.PlayArrow,
                                contentDescription = if (isTimerRunning) "Pause Timer" else "Start Timer",
                                tint = Color.White,
                                modifier = Modifier.size(17.dp)
                            )
                        }

                        // Explicit Reset Timer Button (resets back to full duration and stays paused)
                        Box(
                            modifier = Modifier
                                .size(30.dp)
                                .clip(RoundedCornerShape(8.dp))
                                .background(
                                    if (isUrgent) Color.White.copy(alpha = 0.2f)
                                    else MaterialTheme.colorScheme.surface.copy(alpha = 0.85f)
                                )
                                .clickable(onClick = timerControls.onResetToPaused)
                                .testTag("stage_timer_reset_button"),
                            contentAlignment = Alignment.Center
                        ) {
                            Icon(
                                imageVector = Icons.Rounded.Replay,
                                contentDescription = "Reset Timer",
                                tint = if (isUrgent) Color.White else MaterialTheme.colorScheme.onSurface,
                                modifier = Modifier.size(16.dp)
                            )
                        }
                    }
                }

                // 1P / 2P / 3P / 4P Mode Switcher
                PlayerCountSelector(
                    minPlayers = game.minPlayers,
                    maxPlayers = game.maxPlayers,
                    selectedCount = clampedPlayers,
                    onSelect = onPlayerCountChange
                )

                // Game-specific teacher controls
                Row(
                    verticalAlignment = Alignment.CenterVertically,
                    horizontalArrangement = Arrangement.spacedBy(5.dp),
                    content = teacherActions
                )

                // Universal In-Game Quick Settings Gear Button (available across all games)
                val quickSettingsControls = LocalGameQuickSettingsControls.current
                FilledTonalIconButton(
                    onClick = quickSettingsControls.onOpenQuickSettings,
                    modifier = Modifier
                        .size(40.dp)
                        .testTag("stage_settings_button")
                ) {
                    Icon(
                        imageVector = Icons.Rounded.Settings,
                        contentDescription = stringResource(R.string.stage_settings_content_desc),
                        tint = MaterialTheme.colorScheme.onSecondaryContainer,
                        modifier = Modifier.size(20.dp)
                    )
                }
            }
        }

        // Main Workspace: Full Studio (1P) or Vertical Split-Screen Columns (2P-4P)
        Row(
            modifier = Modifier
                .fillMaxWidth()
                .weight(1f)
                .padding(horizontal = if (isSinglePlayer) 8.dp else 4.dp, vertical = if (isSinglePlayer) 8.dp else 4.dp)
                .testTag("multiplayer_split_row"),
            horizontalArrangement = Arrangement.spacedBy(4.dp)
        ) {
            for (playerIndex in 0 until clampedPlayers) {
                val laneTheme = PlayerLaneThemes[playerIndex % PlayerLaneThemes.size]
                val studentLabel = playerNames.getOrNull(playerIndex).orEmpty()
                    .ifBlank { stringResource(R.string.player_label, playerIndex + 1) }

                Surface(
                    shape = RoundedCornerShape(if (isSinglePlayer) 20.dp else 18.dp),
                    color = MaterialTheme.colorScheme.surface,
                    shadowElevation = if (isSinglePlayer) 2.dp else 1.dp,
                    modifier = Modifier
                        .weight(1f)
                        .fillMaxHeight()
                        .border(
                            width = if (isSinglePlayer) 1.5.dp else 2.dp,
                            color = if (isSinglePlayer) MaterialTheme.colorScheme.outlineVariant else laneTheme.borderColor,
                            shape = RoundedCornerShape(if (isSinglePlayer) 20.dp else 18.dp)
                        )
                        .testTag("player_lane_$playerIndex")
                ) {
                    Column(modifier = Modifier.fillMaxSize()) {
                        if (!isSinglePlayer) {
                            // Tappable Color-Coded Student Name Strip for Multiplayer Split-Screen
                            Row(
                                modifier = Modifier
                                    .fillMaxWidth()
                                    .background(laneTheme.surfaceTint(isDark))
                                    .clickable { onEditPlayerName(playerIndex) }
                                    .padding(horizontal = 10.dp, vertical = 5.dp)
                                    .testTag("player_name_badge_$playerIndex"),
                                verticalAlignment = Alignment.CenterVertically,
                                horizontalArrangement = Arrangement.SpaceBetween
                            ) {
                                Row(
                                    verticalAlignment = Alignment.CenterVertically,
                                    horizontalArrangement = Arrangement.spacedBy(6.dp),
                                    modifier = Modifier.weight(1f)
                                ) {
                                    Box(
                                        modifier = Modifier
                                            .size(22.dp)
                                            .clip(CircleShape)
                                            .background(laneTheme.accent),
                                        contentAlignment = Alignment.Center
                                    ) {
                                        Text(
                                            text = "${playerIndex + 1}",
                                            style = MaterialTheme.typography.labelMedium,
                                            fontWeight = FontWeight.ExtraBold,
                                            color = laneTheme.badgeText
                                        )
                                    }
                                    Text(
                                        text = studentLabel,
                                        style = MaterialTheme.typography.titleSmall,
                                        color = MaterialTheme.colorScheme.onSurface,
                                        maxLines = 1,
                                        overflow = TextOverflow.Ellipsis
                                    )
                                }
                                Spacer(modifier = Modifier.width(4.dp))
                                Icon(
                                    imageVector = Icons.Rounded.Edit,
                                    contentDescription = "Rename $studentLabel",
                                    tint = laneTheme.accent,
                                    modifier = Modifier.size(14.dp)
                                )
                            }
                        }

                        laneContent(
                            playerIndex,
                            laneTheme,
                            Modifier
                                .fillMaxWidth()
                                .weight(1f)
                        )
                    }
                }
            }
        }
    }
}

@Composable
private fun PlayerCountSelector(
    minPlayers: Int,
    maxPlayers: Int,
    selectedCount: Int,
    onSelect: (Int) -> Unit
) {
    Surface(
        shape = RoundedCornerShape(12.dp),
        color = MaterialTheme.colorScheme.surfaceVariant,
        modifier = Modifier.testTag("player_count_selector")
    ) {
        Row(
            modifier = Modifier.padding(3.dp),
            verticalAlignment = Alignment.CenterVertically,
            horizontalArrangement = Arrangement.spacedBy(2.dp)
        ) {
            Icon(
                imageVector = Icons.Rounded.Groups,
                contentDescription = null,
                tint = MaterialTheme.colorScheme.onSurfaceVariant,
                modifier = Modifier
                    .padding(horizontal = 4.dp)
                    .size(16.dp)
            )
            for (count in minPlayers..maxPlayers) {
                val isSelected = count == selectedCount
                Box(
                    modifier = Modifier
                        .clip(RoundedCornerShape(9.dp))
                        .background(
                            if (isSelected) MaterialTheme.colorScheme.primary
                            else MaterialTheme.colorScheme.surfaceVariant
                        )
                        .clickable { onSelect(count) }
                        .padding(horizontal = 7.dp, vertical = 5.dp)
                        .testTag("player_count_${count}p"),
                    contentAlignment = Alignment.Center
                ) {
                    Text(
                        text = "${count}P",
                        style = MaterialTheme.typography.labelMedium,
                        fontWeight = FontWeight.Bold,
                        color = if (isSelected) MaterialTheme.colorScheme.onPrimary
                        else MaterialTheme.colorScheme.onSurfaceVariant
                    )
                }
            }
        }
    }
}
