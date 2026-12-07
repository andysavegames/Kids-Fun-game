package com.example.multiplayer

import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.RowScope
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
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.rounded.ArrowBack
import androidx.compose.material.icons.rounded.Groups
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.material3.minimumInteractiveComponentSize
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import com.example.R
import com.example.ui.theme.PlayerLaneTheme
import com.example.ui.theme.PlayerLaneThemes

/**
 * Default reusable 1-to-4 player classroom stage for Drawable.
 * - Single Player (1P): Full-height spacious studio container without extra header strips.
 * - Multiplayer (2P–4P): Vertical split-screen dividing the 75" landscape smart board
 *   into equal side-by-side multi-touch lanes with color-coded player badges.
 */
@Composable
fun MultiplayerSplitStage(
    game: DrawableGameDescriptor,
    sessionSubtitle: String,
    playerCount: Int,
    onPlayerCountChange: (Int) -> Unit,
    onNavigateBack: () -> Unit,
    teacherActions: @Composable RowScope.() -> Unit,
    modifier: Modifier = Modifier,
    laneContent: @Composable (playerIndex: Int, laneTheme: PlayerLaneTheme, laneModifier: Modifier) -> Unit
) {
    val clampedPlayers = playerCount.coerceIn(game.minPlayers, game.maxPlayers)
    val isSinglePlayer = clampedPlayers == 1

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
                    .padding(horizontal = 12.dp, vertical = 6.dp),
                verticalAlignment = Alignment.CenterVertically,
                horizontalArrangement = Arrangement.spacedBy(10.dp)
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

                // Game title & current drawing name
                Row(
                    verticalAlignment = Alignment.CenterVertically,
                    horizontalArrangement = Arrangement.spacedBy(8.dp),
                    modifier = Modifier.weight(1f)
                ) {
                    Box(
                        modifier = Modifier
                            .size(34.dp)
                            .clip(RoundedCornerShape(10.dp))
                            .background(MaterialTheme.colorScheme.primaryContainer),
                        contentAlignment = Alignment.Center
                    ) {
                        Icon(
                            imageVector = game.icon,
                            contentDescription = null,
                            tint = MaterialTheme.colorScheme.primary,
                            modifier = Modifier.size(20.dp)
                        )
                    }
                    Column(modifier = Modifier.weight(1f)) {
                        Text(
                            text = stringResource(game.titleRes),
                            style = MaterialTheme.typography.titleLarge,
                            color = MaterialTheme.colorScheme.onSurface,
                            maxLines = 1,
                            overflow = TextOverflow.Ellipsis
                        )
                        Text(
                            text = sessionSubtitle,
                            style = MaterialTheme.typography.labelMedium,
                            color = MaterialTheme.colorScheme.onSurfaceVariant,
                            maxLines = 1,
                            overflow = TextOverflow.Ellipsis
                        )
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
                    horizontalArrangement = Arrangement.spacedBy(6.dp),
                    content = teacherActions
                )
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
                            // Color-Coded Player Identity Strip for Multiplayer Split-Screen
                            Row(
                                modifier = Modifier
                                    .fillMaxWidth()
                                    .background(laneTheme.softTint)
                                    .padding(horizontal = 10.dp, vertical = 4.dp),
                                verticalAlignment = Alignment.CenterVertically,
                                horizontalArrangement = Arrangement.SpaceBetween
                            ) {
                                Row(
                                    verticalAlignment = Alignment.CenterVertically,
                                    horizontalArrangement = Arrangement.spacedBy(6.dp)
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
                                        text = stringResource(R.string.player_label, playerIndex + 1),
                                        style = MaterialTheme.typography.titleSmall,
                                        color = MaterialTheme.colorScheme.onSurface,
                                        maxLines = 1,
                                        overflow = TextOverflow.Ellipsis
                                    )
                                }
                                Box(
                                    modifier = Modifier
                                        .width(24.dp)
                                        .height(4.dp)
                                        .clip(CircleShape)
                                        .background(laneTheme.accent.copy(alpha = 0.7f))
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
        shape = RoundedCornerShape(14.dp),
        color = MaterialTheme.colorScheme.surfaceVariant,
        modifier = Modifier.testTag("player_count_selector")
    ) {
        Row(
            modifier = Modifier.padding(4.dp),
            verticalAlignment = Alignment.CenterVertically,
            horizontalArrangement = Arrangement.spacedBy(2.dp)
        ) {
            Icon(
                imageVector = Icons.Rounded.Groups,
                contentDescription = null,
                tint = MaterialTheme.colorScheme.onSurfaceVariant,
                modifier = Modifier
                    .padding(horizontal = 6.dp)
                    .size(18.dp)
            )
            for (count in minPlayers..maxPlayers) {
                val isSelected = count == selectedCount
                Box(
                    modifier = Modifier
                        .clip(RoundedCornerShape(10.dp))
                        .background(
                            if (isSelected) MaterialTheme.colorScheme.primary
                            else MaterialTheme.colorScheme.surfaceVariant
                        )
                        .clickable { onSelect(count) }
                        .minimumInteractiveComponentSize()
                        .padding(horizontal = 8.dp, vertical = 4.dp)
                        .testTag("player_count_${count}p"),
                    contentAlignment = Alignment.Center
                ) {
                    Text(
                        text = "${count}P",
                        style = MaterialTheme.typography.labelLarge,
                        color = if (isSelected) MaterialTheme.colorScheme.onPrimary
                        else MaterialTheme.colorScheme.onSurfaceVariant
                    )
                }
            }
        }
    }
}
