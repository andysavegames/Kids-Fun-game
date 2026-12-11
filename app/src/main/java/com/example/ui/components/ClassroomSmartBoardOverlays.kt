package com.example.ui.components

import android.graphics.Bitmap
import androidx.compose.animation.core.LinearEasing
import androidx.compose.animation.core.RepeatMode
import androidx.compose.animation.core.animateFloat
import androidx.compose.animation.core.infiniteRepeatable
import androidx.compose.animation.core.rememberInfiniteTransition
import androidx.compose.animation.core.tween
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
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
import androidx.compose.foundation.layout.widthIn
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.Celebration
import androidx.compose.material.icons.rounded.Close
import androidx.compose.material.icons.rounded.EmojiEvents
import androidx.compose.material.icons.rounded.Pause
import androidx.compose.material.icons.rounded.Person
import androidx.compose.material.icons.rounded.PlayArrow
import androidx.compose.material.icons.rounded.Replay
import androidx.compose.material.icons.rounded.SaveAlt
import androidx.compose.material.icons.rounded.Timer
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.FilledTonalButton
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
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
import androidx.compose.ui.graphics.drawscope.rotate
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import com.example.ui.theme.PlayerLaneThemes
import kotlin.math.sin
import kotlin.random.Random

/**
 * Dialog allowing teachers to tap any Player 1–4 badge and type that student's name.
 */
@Composable
fun StudentNameEditDialog(
    playerIndex: Int,
    currentName: String,
    onConfirmName: (String) -> Unit,
    onDismiss: () -> Unit
) {
    var draftName by remember(playerIndex, currentName) { mutableStateOf(currentName) }
    val laneTheme = PlayerLaneThemes[playerIndex % PlayerLaneThemes.size]

    AlertDialog(
        onDismissRequest = onDismiss,
        icon = {
            Box(
                modifier = Modifier
                    .size(48.dp)
                    .clip(CircleShape)
                    .background(laneTheme.accent),
                contentAlignment = Alignment.Center
            ) {
                Icon(
                    imageVector = Icons.Rounded.Person,
                    contentDescription = null,
                    tint = laneTheme.badgeText
                )
            }
        },
        title = { Text("Student Name — Player ${playerIndex + 1}") },
        text = {
            Column(verticalArrangement = Arrangement.spacedBy(8.dp)) {
                Text(
                    text = "This name will appear on the board, winner announcements, and saved gallery artworks.",
                    style = MaterialTheme.typography.bodyMedium,
                    color = MaterialTheme.colorScheme.onSurfaceVariant
                )
                OutlinedTextField(
                    value = draftName,
                    onValueChange = { if (it.length <= 24) draftName = it },
                    singleLine = true,
                    placeholder = { Text("Player ${playerIndex + 1}") },
                    modifier = Modifier
                        .fillMaxWidth()
                        .testTag("student_name_input")
                )
            }
        },
        confirmButton = {
            Button(
                onClick = { onConfirmName(draftName.trim()) },
                modifier = Modifier.testTag("student_name_confirm_button")
            ) {
                Text("Save Name")
            }
        },
        dismissButton = {
            Row(horizontalArrangement = Arrangement.spacedBy(4.dp)) {
                if (draftName.isNotEmpty()) {
                    TextButton(onClick = { onConfirmName("") }) {
                        Text("Reset")
                    }
                }
                TextButton(onClick = onDismiss) {
                    Text("Cancel")
                }
            }
        }
    )
}

/**
 * Teacher dialog to start, pause, or reset the Classroom Countdown Timer.
 */
@Composable
fun ClassroomTimerDialog(
    remainingSeconds: Int?,
    isRunning: Boolean,
    defaultMinutes: Int = 1,
    onStartTimer: (Int) -> Unit,
    onTogglePause: () -> Unit,
    onResetTimer: (Int) -> Unit,
    onDismiss: () -> Unit
) {
    var selectedMinutes by remember(defaultMinutes) { mutableIntStateOf(defaultMinutes) }
    val displaySeconds = remainingSeconds ?: (selectedMinutes * 60)

    AlertDialog(
        onDismissRequest = onDismiss,
        icon = {
            Icon(
                imageVector = Icons.Rounded.Timer,
                contentDescription = null,
                tint = MaterialTheme.colorScheme.primary,
                modifier = Modifier.size(34.dp)
            )
        },
        title = { Text("Classroom Countdown Timer") },
        text = {
            Column(
                verticalArrangement = Arrangement.spacedBy(14.dp),
                horizontalAlignment = Alignment.CenterHorizontally
            ) {
                Text(
                    text = "Timer stays paused until you click Start. When time is up, all boards lock automatically!",
                    style = MaterialTheme.typography.bodyMedium,
                    color = MaterialTheme.colorScheme.onSurfaceVariant,
                    textAlign = TextAlign.Center
                )

                Surface(
                    shape = RoundedCornerShape(16.dp),
                    color = MaterialTheme.colorScheme.primaryContainer
                ) {
                    Text(
                        text = formatTimerClock(displaySeconds),
                        style = MaterialTheme.typography.displaySmall,
                        fontWeight = FontWeight.ExtraBold,
                        color = MaterialTheme.colorScheme.onPrimaryContainer,
                        modifier = Modifier.padding(horizontal = 24.dp, vertical = 10.dp)
                    )
                }

                Row(
                    modifier = Modifier.fillMaxWidth(),
                    horizontalArrangement = Arrangement.spacedBy(6.dp)
                ) {
                    listOf(1, 2, 3, 5, 10).forEach { mins ->
                        val active = selectedMinutes == mins
                        Surface(
                            shape = RoundedCornerShape(14.dp),
                            color = if (active) MaterialTheme.colorScheme.primary
                            else MaterialTheme.colorScheme.surfaceVariant,
                            modifier = Modifier
                                .weight(1f)
                                .height(48.dp)
                                .clip(RoundedCornerShape(14.dp))
                                .clickable {
                                    selectedMinutes = mins
                                    if (!isRunning) {
                                        onResetTimer(mins * 60)
                                    }
                                }
                                .testTag("timer_preset_${mins}m")
                        ) {
                            Box(contentAlignment = Alignment.Center) {
                                Text(
                                    text = "${mins}m",
                                    style = MaterialTheme.typography.titleSmall,
                                    fontWeight = FontWeight.Bold,
                                    color = if (active) MaterialTheme.colorScheme.onPrimary
                                    else MaterialTheme.colorScheme.onSurfaceVariant
                                )
                            }
                        }
                    }
                }
            }
        },
        confirmButton = {
            Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                FilledTonalButton(
                    onClick = { onResetTimer(selectedMinutes * 60) },
                    modifier = Modifier.testTag("timer_dialog_reset_button")
                ) {
                    Icon(
                        imageVector = Icons.Rounded.Replay,
                        contentDescription = null,
                        modifier = Modifier.size(18.dp)
                    )
                    Spacer(modifier = Modifier.width(4.dp))
                    Text("Reset")
                }

                if (isRunning) {
                    Button(
                        onClick = onTogglePause,
                        modifier = Modifier.testTag("timer_pause_button")
                    ) {
                        Icon(
                            imageVector = Icons.Rounded.Pause,
                            contentDescription = null,
                            modifier = Modifier.size(18.dp)
                        )
                        Spacer(modifier = Modifier.width(4.dp))
                        Text("Pause")
                    }
                } else {
                    Button(
                        onClick = {
                            if (remainingSeconds != null && remainingSeconds > 0 && remainingSeconds < selectedMinutes * 60) {
                                onTogglePause()
                            } else {
                                onStartTimer(selectedMinutes * 60)
                            }
                            onDismiss()
                        },
                        modifier = Modifier.testTag("timer_start_button")
                    ) {
                        Icon(imageVector = Icons.Rounded.PlayArrow, contentDescription = null)
                        Spacer(modifier = Modifier.width(4.dp))
                        Text("Start")
                    }
                }
            }
        },
        dismissButton = {
            TextButton(onClick = onDismiss) {
                Text("Close")
            }
        }
    )
}

/**
 * Full-screen Confetti Showcase displaying all 1–4 locked student artworks side-by-side when the Classroom Timer ends.
 */
@Composable
fun ConfettiShowcaseOverlay(
    playerCount: Int,
    playerNames: List<String>,
    snapshots: List<Bitmap?>,
    playerProgressPercents: List<Int> = emptyList(),
    winnerPlayerIndices: List<Int> = emptyList(),
    onSaveAllToGallery: () -> Unit,
    onStartNewRound: () -> Unit,
    onUnlockAndContinue: () -> Unit
) {
    val confetti = remember {
        val rng = Random(777)
        val colors = listOf(
            Color(0xFFEF4444), Color(0xFFFACC15), Color(0xFF22C55E),
            Color(0xFF38BDF8), Color(0xFFA855F7), Color(0xFFFB923C), Color(0xFFEC4899)
        )
        List(64) {
            Triple(rng.nextFloat(), rng.nextFloat(), colors[it % colors.size])
        }
    }
    val infinite = rememberInfiniteTransition(label = "showcaseConfetti")
    val progress by infinite.animateFloat(
        initialValue = 0f,
        targetValue = 1f,
        animationSpec = infiniteRepeatable(
            animation = tween(3200, easing = LinearEasing),
            repeatMode = RepeatMode.Restart
        ),
        label = "showcaseProgress"
    )

    val hasMultiplayerWinner = playerCount >= 2 && winnerPlayerIndices.isNotEmpty()
    val winnerNames = winnerPlayerIndices.map { idx ->
        playerNames.getOrNull(idx).orEmpty().ifBlank { "Player ${idx + 1}" }
    }
    val topPercent = winnerPlayerIndices.firstOrNull()?.let { playerProgressPercents.getOrNull(it) } ?: 0
    val headerTitle = if (hasMultiplayerWinner) {
        if (winnerNames.size == 1) {
            "Hurray! ${winnerNames.first()} Wins ($topPercent%)!"
        } else {
            "Hurray! It's a Tie: ${winnerNames.joinToString(" & ")} ($topPercent%)!"
        }
    } else {
        "Time's Up! Classroom Art Showcase"
    }
    val headerSubtitle = if (hasMultiplayerWinner) {
        "Time's up! Highest progress wins — admire all $playerCount artworks side-by-side!"
    } else {
        "Boards are locked so everyone can admire all $playerCount masterpieces side-by-side!"
    }

    Box(
        modifier = Modifier
            .fillMaxSize()
            .background(Color.Black.copy(alpha = 0.65f))
            .testTag("confetti_showcase_overlay"),
        contentAlignment = Alignment.Center
    ) {
        Canvas(modifier = Modifier.fillMaxSize()) {
            confetti.forEachIndexed { idx, (xf, yf, col) ->
                val speed = 0.65f + (idx % 5) * 0.14f
                val yPos = ((yf + progress * speed) % 1.12f - 0.06f) * size.height
                val xPos = xf * size.width + sin((progress * 6.28f + idx).toDouble()).toFloat() * 16f
                val s = (8 + idx % 6).dp.toPx()
                rotate(progress * 360f * speed, pivot = Offset(xPos, yPos)) {
                    drawRect(col, topLeft = Offset(xPos - s / 2f, yPos - s / 2f), size = Size(s, s * 0.55f))
                }
            }
        }

        Surface(
            shape = RoundedCornerShape(28.dp),
            color = MaterialTheme.colorScheme.surface,
            shadowElevation = 10.dp,
            modifier = Modifier
                .fillMaxWidth(0.92f)
                .fillMaxHeight(0.88f)
        ) {
            Column(
                modifier = Modifier
                    .fillMaxSize()
                    .padding(20.dp),
                verticalArrangement = Arrangement.spacedBy(14.dp)
            ) {
                // Header
                Row(
                    modifier = Modifier.fillMaxWidth(),
                    verticalAlignment = Alignment.CenterVertically,
                    horizontalArrangement = Arrangement.SpaceBetween
                ) {
                    Row(
                        modifier = Modifier.weight(1f),
                        verticalAlignment = Alignment.CenterVertically,
                        horizontalArrangement = Arrangement.spacedBy(10.dp)
                    ) {
                        Box(
                            modifier = Modifier
                                .size(50.dp)
                                .clip(CircleShape)
                                .background(if (hasMultiplayerWinner) Color(0xFFFDE68A) else Color(0xFFFEF3C7)),
                            contentAlignment = Alignment.Center
                        ) {
                            Icon(
                                imageVector = if (hasMultiplayerWinner) Icons.Rounded.EmojiEvents else Icons.Rounded.Celebration,
                                contentDescription = null,
                                tint = Color(0xFFB45309),
                                modifier = Modifier.size(30.dp)
                            )
                        }
                        Column(modifier = Modifier.weight(1f)) {
                            Text(
                                text = headerTitle,
                                style = MaterialTheme.typography.headlineSmall,
                                fontWeight = FontWeight.ExtraBold,
                                maxLines = 1,
                                overflow = TextOverflow.Ellipsis
                            )
                            Text(
                                text = headerSubtitle,
                                style = MaterialTheme.typography.bodyMedium,
                                color = MaterialTheme.colorScheme.onSurfaceVariant,
                                maxLines = 1,
                                overflow = TextOverflow.Ellipsis
                            )
                        }
                    }

                    Spacer(modifier = Modifier.width(8.dp))

                    Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                        Button(
                            onClick = onSaveAllToGallery,
                            colors = ButtonDefaults.buttonColors(
                                containerColor = MaterialTheme.colorScheme.tertiary,
                                contentColor = MaterialTheme.colorScheme.onTertiary
                            ),
                            modifier = Modifier.testTag("showcase_save_all_button")
                        ) {
                            Icon(imageVector = Icons.Rounded.SaveAlt, contentDescription = null)
                            Spacer(modifier = Modifier.width(6.dp))
                            Text("Save All")
                        }
                        FilledTonalButton(
                            onClick = onStartNewRound,
                            modifier = Modifier.testTag("showcase_new_round_button")
                        ) {
                            Icon(imageVector = Icons.Rounded.Replay, contentDescription = null)
                            Spacer(modifier = Modifier.width(6.dp))
                            Text("New Round")
                        }
                        FilledTonalButton(onClick = onUnlockAndContinue) {
                            Text("Unlock")
                        }
                    }
                }

                // Side-by-side Artworks Grid
                Row(
                    modifier = Modifier
                        .fillMaxWidth()
                        .weight(1f),
                    horizontalArrangement = Arrangement.spacedBy(12.dp)
                ) {
                    val hasProgressScores = playerProgressPercents.size >= playerCount
                    for (idx in 0 until playerCount) {
                        val laneTheme = PlayerLaneThemes[idx % PlayerLaneThemes.size]
                        val displayName = playerNames.getOrNull(idx).orEmpty().ifBlank { "Player ${idx + 1}" }
                        val bmp = snapshots.getOrNull(idx)
                        val isWinner = hasMultiplayerWinner && idx in winnerPlayerIndices
                        val pct = if (hasProgressScores) playerProgressPercents[idx] else null
                        val rank = if (hasProgressScores && playerCount >= 2) {
                            1 + (0 until playerCount).count { playerProgressPercents[it] > (pct ?: 0) }
                        } else null

                        Surface(
                            shape = RoundedCornerShape(20.dp),
                            color = if (isWinner) Color(0xFFFFFBEB) else MaterialTheme.colorScheme.surfaceContainerLow,
                            border = BorderStroke(
                                width = if (isWinner) 3.5.dp else 2.5.dp,
                                color = if (isWinner) Color(0xFFF59E0B) else laneTheme.accent
                            ),
                            modifier = Modifier
                                .weight(1f)
                                .fillMaxHeight()
                        ) {
                            Column(
                                modifier = Modifier
                                    .fillMaxSize()
                                    .padding(10.dp),
                                horizontalAlignment = Alignment.CenterHorizontally,
                                verticalArrangement = Arrangement.spacedBy(8.dp)
                            ) {
                                Row(
                                    verticalAlignment = Alignment.CenterVertically,
                                    horizontalArrangement = Arrangement.spacedBy(6.dp)
                                ) {
                                    Surface(
                                        shape = RoundedCornerShape(50),
                                        color = laneTheme.accent
                                    ) {
                                        Text(
                                            text = displayName,
                                            style = MaterialTheme.typography.titleSmall,
                                            fontWeight = FontWeight.ExtraBold,
                                            color = laneTheme.badgeText,
                                            maxLines = 1,
                                            overflow = TextOverflow.Ellipsis,
                                            modifier = Modifier.padding(horizontal = 12.dp, vertical = 4.dp)
                                        )
                                    }

                                    if (pct != null) {
                                        Surface(
                                            shape = RoundedCornerShape(50),
                                            color = if (isWinner) Color(0xFFF59E0B)
                                            else MaterialTheme.colorScheme.secondaryContainer
                                        ) {
                                            Row(
                                                modifier = Modifier.padding(horizontal = 10.dp, vertical = 4.dp),
                                                verticalAlignment = Alignment.CenterVertically,
                                                horizontalArrangement = Arrangement.spacedBy(4.dp)
                                            ) {
                                                if (isWinner) {
                                                    Icon(
                                                        imageVector = Icons.Rounded.EmojiEvents,
                                                        contentDescription = null,
                                                        tint = Color.White,
                                                        modifier = Modifier.size(14.dp)
                                                    )
                                                }
                                                val badgeLabel = when {
                                                    isWinner -> "Winner • $pct%"
                                                    rank != null -> "#$rank • $pct%"
                                                    else -> "$pct%"
                                                }
                                                Text(
                                                    text = badgeLabel,
                                                    style = MaterialTheme.typography.labelMedium,
                                                    fontWeight = FontWeight.ExtraBold,
                                                    color = if (isWinner) Color.White
                                                    else MaterialTheme.colorScheme.onSecondaryContainer
                                                )
                                            }
                                        }
                                    }
                                }

                                Box(
                                    modifier = Modifier
                                        .fillMaxWidth()
                                        .weight(1f)
                                        .clip(RoundedCornerShape(14.dp))
                                        .background(Color.White),
                                    contentAlignment = Alignment.Center
                                ) {
                                    if (bmp != null && !bmp.isRecycled) {
                                        Image(
                                            bitmap = bmp.asImageBitmap(),
                                            contentDescription = displayName,
                                            contentScale = ContentScale.Fit,
                                            modifier = Modifier
                                                .fillMaxSize()
                                                .padding(6.dp)
                                        )
                                    } else {
                                        Text(
                                            text = "Artwork Ready!",
                                            style = MaterialTheme.typography.titleMedium,
                                            color = MaterialTheme.colorScheme.onSurfaceVariant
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
}

/**
 * Compact floating colored reference card toggled from the top bar for younger students' inspiration.
 */
@Composable
fun ReferencePreviewFloatingCard(
    title: String,
    referenceBitmap: Bitmap?,
    onClose: () -> Unit,
    modifier: Modifier = Modifier,
    imageAspectRatio: Float = 3f / 4f,
    imageContentScale: ContentScale = ContentScale.Fit
) {
    Surface(
        shape = RoundedCornerShape(18.dp),
        color = MaterialTheme.colorScheme.surface,
        shadowElevation = 6.dp,
        border = BorderStroke(2.dp, MaterialTheme.colorScheme.primary),
        modifier = modifier
            .widthIn(min = 148.dp, max = 196.dp)
            .testTag("reference_preview_card")
    ) {
        Column(modifier = Modifier.padding(8.dp)) {
            Row(
                modifier = Modifier.fillMaxWidth(),
                verticalAlignment = Alignment.CenterVertically,
                horizontalArrangement = Arrangement.SpaceBetween
            ) {
                Text(
                    text = title,
                    style = MaterialTheme.typography.labelLarge,
                    color = MaterialTheme.colorScheme.primary,
                    maxLines = 1,
                    overflow = TextOverflow.Ellipsis,
                    modifier = Modifier.weight(1f)
                )
                IconButton(onClick = onClose, modifier = Modifier.size(28.dp)) {
                    Icon(
                        imageVector = Icons.Rounded.Close,
                        contentDescription = "Hide Reference",
                        modifier = Modifier.size(16.dp)
                    )
                }
            }
            Box(
                modifier = Modifier
                    .fillMaxWidth()
                    .aspectRatio(imageAspectRatio)
                    .clip(RoundedCornerShape(12.dp))
                    .background(Color.White),
                contentAlignment = Alignment.Center
            ) {
                if (referenceBitmap != null && !referenceBitmap.isRecycled) {
                    Image(
                        bitmap = referenceBitmap.asImageBitmap(),
                        contentDescription = "Solved Reference Picture",
                        contentScale = imageContentScale,
                        modifier = Modifier
                            .fillMaxSize()
                            .padding(if (imageContentScale == ContentScale.Crop) 0.dp else 4.dp)
                    )
                }
            }
        }
    }
}

fun formatTimerClock(totalSeconds: Int): String {
    val safe = totalSeconds.coerceAtLeast(0)
    val mins = safe / 60
    val secs = safe % 60
    return String.format("%02d:%02d", mins, secs)
}
