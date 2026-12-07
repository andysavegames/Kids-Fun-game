package com.example.ui.components

import androidx.compose.animation.core.LinearEasing
import androidx.compose.animation.core.RepeatMode
import androidx.compose.animation.core.animateFloat
import androidx.compose.animation.core.infiniteRepeatable
import androidx.compose.animation.core.rememberInfiniteTransition
import androidx.compose.animation.core.tween
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.layout.widthIn
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.Celebration
import androidx.compose.material.icons.rounded.EmojiEvents
import androidx.compose.material.icons.rounded.Replay
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.FilledTonalButton
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.drawscope.rotate
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import com.example.R
import com.example.ui.theme.PlayerLaneThemes
import kotlin.math.sin
import kotlin.random.Random

private data class ConfettiPiece(
    val xFraction: Float,
    val yOffset: Float,
    val speed: Float,
    val sizeDp: Float,
    val color: Color,
    val phase: Float
)

/**
 * Joyful animated confetti + golden trophy celebration banner shown when a student
 * completes a drawing or wins a multiplayer race.
 */
@Composable
fun WinnerCelebrationOverlay(
    winnerPlayerIndex: Int,
    isMultiplayer: Boolean,
    templateTitle: String,
    onKeepColoring: () -> Unit,
    onPlayNewRound: () -> Unit
) {
    val winnerNumber = winnerPlayerIndex + 1
    val winnerAccent = PlayerLaneThemes[winnerPlayerIndex % PlayerLaneThemes.size].accent

    val confetti = remember {
        val rng = Random(2026)
        val palette = listOf(
            Color(0xFFEF4444),
            Color(0xFFFACC15),
            Color(0xFF22C55E),
            Color(0xFF38BDF8),
            Color(0xFFA855F7),
            Color(0xFFFB923C),
            Color(0xFFEC4899)
        )
        List(56) {
            ConfettiPiece(
                xFraction = rng.nextFloat(),
                yOffset = rng.nextFloat(),
                speed = 0.6f + rng.nextFloat() * 0.9f,
                sizeDp = 7f + rng.nextFloat() * 8f,
                color = palette[it % palette.size],
                phase = rng.nextFloat() * 6.28f
            )
        }
    }

    val infinite = rememberInfiniteTransition(label = "confettiFall")
    val progress by infinite.animateFloat(
        initialValue = 0f,
        targetValue = 1f,
        animationSpec = infiniteRepeatable(
            animation = tween(durationMillis = 3600, easing = LinearEasing),
            repeatMode = RepeatMode.Restart
        ),
        label = "confettiProgress"
    )

    Box(
        modifier = Modifier
            .fillMaxSize()
            .background(Color.Black.copy(alpha = 0.45f))
            .testTag("winner_celebration_overlay"),
        contentAlignment = Alignment.Center
    ) {
        // Animated Falling Confetti Layer
        Canvas(modifier = Modifier.fillMaxSize()) {
            confetti.forEach { piece ->
                val yFrac = (piece.yOffset + progress * piece.speed) % 1.15f - 0.08f
                val sway = sin((progress * 6.28f + piece.phase).toDouble()).toFloat() * 18f
                val px = piece.xFraction * size.width + sway
                val py = yFrac * size.height
                val s = piece.sizeDp.dp.toPx()
                rotate(degrees = (progress * 360f * piece.speed + piece.phase * 40f), pivot = Offset(px, py)) {
                    drawRect(
                        color = piece.color,
                        topLeft = Offset(px - s / 2f, py - s / 2f),
                        size = Size(s, s * 0.58f)
                    )
                }
            }
        }

        // Celebration Card
        Surface(
            shape = RoundedCornerShape(30.dp),
            color = MaterialTheme.colorScheme.surface,
            shadowElevation = 10.dp,
            border = BorderStroke(3.dp, if (isMultiplayer) winnerAccent else Color(0xFFF59E0B)),
            modifier = Modifier
                .widthIn(min = 380.dp, max = 560.dp)
                .padding(24.dp)
        ) {
            Column(
                modifier = Modifier.padding(horizontal = 30.dp, vertical = 26.dp),
                horizontalAlignment = Alignment.CenterHorizontally,
                verticalArrangement = Arrangement.spacedBy(14.dp)
            ) {
                Box(
                    modifier = Modifier
                        .size(82.dp)
                        .clip(CircleShape)
                        .background(Color(0xFFFEF3C7)),
                    contentAlignment = Alignment.Center
                ) {
                    Icon(
                        imageVector = Icons.Rounded.EmojiEvents,
                        contentDescription = null,
                        tint = Color(0xFFD97706),
                        modifier = Modifier.size(48.dp)
                    )
                }

                Surface(
                    shape = RoundedCornerShape(50),
                    color = if (isMultiplayer) winnerAccent else MaterialTheme.colorScheme.primary
                ) {
                    Row(
                        modifier = Modifier.padding(horizontal = 16.dp, vertical = 6.dp),
                        verticalAlignment = Alignment.CenterVertically,
                        horizontalArrangement = Arrangement.spacedBy(6.dp)
                    ) {
                        Icon(
                            imageVector = Icons.Rounded.Celebration,
                            contentDescription = null,
                            tint = Color.White,
                            modifier = Modifier.size(18.dp)
                        )
                        Text(
                            text = if (isMultiplayer) "1st Place Winner!" else "Masterpiece Complete!",
                            style = MaterialTheme.typography.labelLarge,
                            fontWeight = FontWeight.ExtraBold,
                            color = Color.White
                        )
                    }
                }

                Text(
                    text = if (isMultiplayer) {
                        stringResource(R.string.celebration_winner_title, winnerNumber)
                    } else {
                        stringResource(R.string.celebration_single_title)
                    },
                    style = MaterialTheme.typography.headlineMedium,
                    fontWeight = FontWeight.ExtraBold,
                    color = MaterialTheme.colorScheme.onSurface,
                    textAlign = TextAlign.Center
                )

                Text(
                    text = if (isMultiplayer) {
                        stringResource(R.string.celebration_winner_subtitle, winnerNumber, templateTitle)
                    } else {
                        stringResource(R.string.celebration_single_subtitle, templateTitle)
                    },
                    style = MaterialTheme.typography.bodyLarge,
                    color = MaterialTheme.colorScheme.onSurfaceVariant,
                    textAlign = TextAlign.Center
                )

                Spacer(modifier = Modifier.height(4.dp))

                Row(
                    horizontalArrangement = Arrangement.spacedBy(12.dp),
                    verticalAlignment = Alignment.CenterVertically
                ) {
                    FilledTonalButton(
                        onClick = onKeepColoring,
                        shape = RoundedCornerShape(14.dp),
                        modifier = Modifier
                            .height(52.dp)
                            .testTag("celebration_keep_coloring_button")
                    ) {
                        Text(
                            text = stringResource(R.string.celebration_keep_coloring),
                            style = MaterialTheme.typography.titleSmall
                        )
                    }

                    Button(
                        onClick = onPlayNewRound,
                        colors = ButtonDefaults.buttonColors(
                            containerColor = if (isMultiplayer) winnerAccent else MaterialTheme.colorScheme.primary,
                            contentColor = Color.White
                        ),
                        shape = RoundedCornerShape(14.dp),
                        modifier = Modifier
                            .height(52.dp)
                            .testTag("celebration_new_round_button")
                    ) {
                        Icon(
                            imageVector = Icons.Rounded.Replay,
                            contentDescription = null,
                            modifier = Modifier.size(20.dp)
                        )
                        Spacer(modifier = Modifier.width(6.dp))
                        Text(
                            text = stringResource(R.string.celebration_new_round),
                            style = MaterialTheme.typography.titleSmall
                        )
                    }
                }
            }
        }
    }
}
