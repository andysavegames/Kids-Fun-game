package com.example.game.memoryflip

import android.graphics.Bitmap
import android.graphics.Canvas as AndroidCanvas
import android.graphics.Color as AndroidColor
import android.graphics.Paint as AndroidPaint
import android.graphics.RectF as AndroidRectF
import androidx.activity.compose.BackHandler
import androidx.compose.animation.core.animateFloatAsState
import androidx.compose.animation.core.spring
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxHeight
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.AutoAwesome
import androidx.compose.material.icons.rounded.Cake
import androidx.compose.material.icons.rounded.CheckCircle
import androidx.compose.material.icons.rounded.Eco
import androidx.compose.material.icons.rounded.MusicNote
import androidx.compose.material.icons.rounded.Pets
import androidx.compose.material.icons.rounded.QuestionMark
import androidx.compose.material.icons.rounded.RestartAlt
import androidx.compose.material.icons.rounded.RocketLaunch
import androidx.compose.material.icons.rounded.SaveAlt
import androidx.compose.material.icons.rounded.SportsSoccer
import androidx.compose.material.icons.rounded.Star
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.FilledTonalButton
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.material3.minimumInteractiveComponentSize
import androidx.compose.runtime.Composable
import androidx.compose.runtime.DisposableEffect
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableLongStateOf
import androidx.compose.runtime.mutableStateListOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberUpdatedState
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.graphics.toArgb
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import com.example.multiplayer.MultiplayerSplitStage
import com.example.ui.components.WinnerCelebrationOverlay
import com.example.ui.theme.LocalIsDarkStudio
import com.example.ui.theme.PlayerLaneTheme
import com.example.viewmodel.DrawableUiState
import kotlinx.coroutines.delay
import kotlin.random.Random

private enum class MemoryBoardSize(
    val label: String,
    val cols: Int,
    val rows: Int
) {
    CLASSIC("3×4 (6 Pairs)", 3, 4),
    PRO("4×4 (8 Pairs)", 4, 4);

    val pairCount: Int get() = (cols * rows) / 2
}

private data class MemorySymbol(
    val pairId: Int,
    val label: String,
    val icon: ImageVector,
    val color: Color
)

private val MEMORY_SYMBOLS = listOf(
    MemorySymbol(0, "Star", Icons.Rounded.Star, Color(0xFFF59E0B)),
    MemorySymbol(1, "Rocket", Icons.Rounded.RocketLaunch, Color(0xFF2563EB)),
    MemorySymbol(2, "Pets", Icons.Rounded.Pets, Color(0xFFF97316)),
    MemorySymbol(3, "Leaf", Icons.Rounded.Eco, Color(0xFF10B981)),
    MemorySymbol(4, "Cake", Icons.Rounded.Cake, Color(0xFFEC4899)),
    MemorySymbol(5, "Music", Icons.Rounded.MusicNote, Color(0xFF7C3AED)),
    MemorySymbol(6, "Soccer", Icons.Rounded.SportsSoccer, Color(0xFF0EA5E9)),
    MemorySymbol(7, "Sparkle", Icons.Rounded.AutoAwesome, Color(0xFFE11D48))
)

private data class MemoryCardTile(
    val slotIndex: Int,
    val symbol: MemorySymbol,
    val isFaceUp: Boolean = false,
    val isMatched: Boolean = false
)

private class MemoryPlayerState(
    val boardSize: MemoryBoardSize,
    seed: Long
) {
    val cards = mutableStateListOf<MemoryCardTile>()
    var firstFlippedSlot by mutableIntStateOf(-1)
    var secondFlippedSlot by mutableIntStateOf(-1)
    var isResolvingMismatch by mutableStateOf(false)
    var mismatchTick by mutableIntStateOf(0)
    var matchedPairs by mutableIntStateOf(0)
    var moves by mutableIntStateOf(0)
    var completed by mutableStateOf(false)

    init {
        val rng = Random(seed)
        val chosen = MEMORY_SYMBOLS.take(boardSize.pairCount)
        val deck = (chosen + chosen).shuffled(rng)
        deck.forEachIndexed { idx, sym ->
            cards.add(MemoryCardTile(slotIndex = idx, symbol = sym))
        }
    }

    fun progressPercent(): Int =
        ((matchedPairs.toFloat() / boardSize.pairCount.toFloat()) * 100f).toInt().coerceIn(0, 100)
}

@Composable
fun MemoryFlipStageScreen(
    uiState: DrawableUiState,
    onNavigateBack: () -> Unit,
    onPlayerCountChange: (Int) -> Unit,
    onEditPlayerName: (Int) -> Unit,
    onTimerClick: () -> Unit,
    onPlayTapPop: () -> Unit,
    onPlayGentleNudge: () -> Unit,
    onTriggerWinner: (playerIndex: Int, title: String) -> Unit,
    onSaveArtworks: (title: String, bitmaps: List<Bitmap>) -> Unit,
    onDismissWinnerCelebration: () -> Unit,
    onRegisterSnapshotProvider: ((() -> List<Bitmap>)?) -> Unit,
    onRegisterProgressProvider: ((() -> List<Int>)?) -> Unit
) {
    BackHandler(onBack = onNavigateBack)

    var boardSize by remember { mutableStateOf(MemoryBoardSize.CLASSIC) }
    var roundSeed by remember { mutableLongStateOf(System.currentTimeMillis()) }

    val playerStates = remember(boardSize, roundSeed) {
        List(4) { idx -> MemoryPlayerState(boardSize, roundSeed + idx * 131L) }
    }

    val latestPlayerCount by rememberUpdatedState(uiState.playerCount)
    val latestPlayerNames by rememberUpdatedState(uiState.playerNames)
    val latestStates by rememberUpdatedState(playerStates)

    val bitmapAccents = remember {
        listOf(Color(0xFF2563EB), Color(0xFFEC4899), Color(0xFF10B981), Color(0xFFF97316))
    }

    fun captureAllBitmaps(): List<Bitmap> =
        (0 until latestPlayerCount).map { idx ->
            renderMemoryCardBitmap(
                playerName = latestPlayerNames.getOrNull(idx) ?: "Player ${idx + 1}",
                state = latestStates[idx],
                accentColor = bitmapAccents[idx % bitmapAccents.size]
            )
        }

    DisposableEffect(Unit) {
        onRegisterSnapshotProvider { captureAllBitmaps() }
        onRegisterProgressProvider {
            (0 until latestPlayerCount).map { idx -> latestStates[idx].progressPercent() }
        }
        onDispose {
            onRegisterSnapshotProvider(null)
            onRegisterProgressProvider(null)
        }
    }

    Box(modifier = Modifier.fillMaxSize()) {
        MultiplayerSplitStage(
            game = uiState.activeGame,
            sessionSubtitle = "${boardSize.label} • Match All Hidden Pairs",
            playerCount = uiState.playerCount,
            playerNames = uiState.playerNames,
            timerRemainingSeconds = uiState.timerRemainingSeconds,
            isTimerRunning = uiState.isTimerRunning,
            isBoardLocked = uiState.isBoardLocked,
            onNavigateBack = onNavigateBack,
            onPlayerCountChange = onPlayerCountChange,
            onEditPlayerName = onEditPlayerName,
            onTimerClick = onTimerClick,
            teacherActions = {
                MemoryBoardSize.entries.forEach { option ->
                    val selected = boardSize == option
                    FilledTonalButton(
                        onClick = {
                            boardSize = option
                            roundSeed = System.currentTimeMillis()
                            onDismissWinnerCelebration()
                        },
                        colors = ButtonDefaults.filledTonalButtonColors(
                            containerColor = if (selected) MaterialTheme.colorScheme.primary else MaterialTheme.colorScheme.surfaceVariant,
                            contentColor = if (selected) Color.White else MaterialTheme.colorScheme.onSurfaceVariant
                        ),
                        contentPadding = PaddingValues(horizontal = 10.dp, vertical = 4.dp),
                        modifier = Modifier.testTag("memory_size_${option.name.lowercase()}")
                    ) {
                        Text(option.label, style = MaterialTheme.typography.labelLarge)
                    }
                }

                Button(
                    onClick = { onSaveArtworks("Memory Flip (${boardSize.label})", captureAllBitmaps()) },
                    shape = RoundedCornerShape(50),
                    contentPadding = PaddingValues(horizontal = 12.dp, vertical = 6.dp),
                    modifier = Modifier.testTag("memory_save_button")
                ) {
                    Icon(Icons.Rounded.SaveAlt, contentDescription = null, modifier = Modifier.size(16.dp))
                    Spacer(modifier = Modifier.width(4.dp))
                    Text("Save", style = MaterialTheme.typography.labelLarge)
                }

                FilledTonalButton(
                    onClick = {
                        roundSeed = System.currentTimeMillis()
                        onDismissWinnerCelebration()
                    },
                    contentPadding = PaddingValues(horizontal = 10.dp, vertical = 4.dp),
                    modifier = Modifier.testTag("memory_new_round_button")
                ) {
                    Icon(Icons.Rounded.RestartAlt, contentDescription = "Shuffle deck", modifier = Modifier.size(18.dp))
                }
            }
        ) { playerIndex, laneTheme, laneModifier ->
            MemoryFlipLane(
                playerIndex = playerIndex,
                isCompact = uiState.playerCount >= 3,
                laneTheme = laneTheme,
                state = playerStates[playerIndex],
                isLocked = uiState.isBoardLocked,
                onPlayTapPop = onPlayTapPop,
                onPlayGentleNudge = onPlayGentleNudge,
                onPlayerWon = {
                    if (uiState.winnerCelebration?.isVisible != true) {
                        onTriggerWinner(playerIndex, "Memory Flip (${boardSize.label})")
                    }
                },
                modifier = laneModifier
            )
        }

        uiState.winnerCelebration?.takeIf { it.isVisible }?.let { celebration ->
            WinnerCelebrationOverlay(
                winnerPlayerIndex = celebration.winnerPlayerIndex,
                winnerDisplayName = celebration.winnerDisplayName,
                isMultiplayer = celebration.isMultiplayer,
                templateTitle = celebration.templateTitle,
                onKeepColoring = onDismissWinnerCelebration,
                onPlayNewRound = {
                    onDismissWinnerCelebration()
                    roundSeed = System.currentTimeMillis()
                }
            )
        }
    }
}

@Composable
private fun MemoryFlipLane(
    playerIndex: Int,
    isCompact: Boolean,
    laneTheme: PlayerLaneTheme,
    state: MemoryPlayerState,
    isLocked: Boolean,
    onPlayTapPop: () -> Unit,
    onPlayGentleNudge: () -> Unit,
    onPlayerWon: () -> Unit,
    modifier: Modifier = Modifier
) {
    val isDark = LocalIsDarkStudio.current
    val laneAccent = laneTheme.accent

    LaunchedEffect(state.mismatchTick) {
        if (state.isResolvingMismatch) {
            delay(650L)
            val f1 = state.firstFlippedSlot
            val f2 = state.secondFlippedSlot
            if (f1 in state.cards.indices) state.cards[f1] = state.cards[f1].copy(isFaceUp = false)
            if (f2 in state.cards.indices) state.cards[f2] = state.cards[f2].copy(isFaceUp = false)
            state.firstFlippedSlot = -1
            state.secondFlippedSlot = -1
            state.isResolvingMismatch = false
        }
    }

    Column(
        modifier = modifier
            .fillMaxSize()
            .padding(if (isCompact) 6.dp else 12.dp),
        verticalArrangement = Arrangement.spacedBy(if (isCompact) 6.dp else 10.dp)
    ) {
        // Status strip
        Row(
            modifier = Modifier.fillMaxWidth(),
            verticalAlignment = Alignment.CenterVertically,
            horizontalArrangement = Arrangement.SpaceBetween
        ) {
            Surface(
                shape = RoundedCornerShape(50),
                color = laneAccent.copy(alpha = 0.14f),
                border = BorderStroke(1.dp, laneAccent.copy(alpha = 0.45f))
            ) {
                Text(
                    text = "Pairs ${state.matchedPairs}/${state.boardSize.pairCount}",
                    style = if (isCompact) MaterialTheme.typography.labelSmall else MaterialTheme.typography.labelLarge,
                    fontWeight = FontWeight.Bold,
                    color = laneAccent,
                    modifier = Modifier.padding(horizontal = 10.dp, vertical = 4.dp)
                )
            }

            Text(
                text = "${state.moves} flips",
                style = MaterialTheme.typography.labelMedium,
                color = MaterialTheme.colorScheme.onSurfaceVariant,
                fontWeight = FontWeight.SemiBold
            )
        }

        if (state.completed) {
            Box(modifier = Modifier.weight(1f).fillMaxWidth(), contentAlignment = Alignment.Center) {
                Surface(
                    shape = RoundedCornerShape(22.dp),
                    color = Color(0xFF10B981).copy(alpha = 0.14f),
                    border = BorderStroke(2.dp, Color(0xFF10B981))
                ) {
                    Column(
                        modifier = Modifier.padding(20.dp),
                        horizontalAlignment = Alignment.CenterHorizontally,
                        verticalArrangement = Arrangement.spacedBy(8.dp)
                    ) {
                        Icon(Icons.Rounded.CheckCircle, contentDescription = null, tint = Color(0xFF10B981), modifier = Modifier.size(48.dp))
                        Text("All Pairs Matched!", style = MaterialTheme.typography.titleMedium, fontWeight = FontWeight.Bold, textAlign = TextAlign.Center)
                        Text("Cleared in ${state.moves} moves", style = MaterialTheme.typography.labelLarge, color = MaterialTheme.colorScheme.onSurfaceVariant)
                    }
                }
            }
        } else {
            // Card Grid filling available lane cleanly
            Column(
                modifier = Modifier
                    .weight(1f)
                    .fillMaxWidth(),
                verticalArrangement = Arrangement.spacedBy(if (isCompact) 6.dp else 10.dp)
            ) {
                val cols = state.boardSize.cols
                val rows = state.boardSize.rows
                for (r in 0 until rows) {
                    Row(
                        modifier = Modifier
                            .fillMaxWidth()
                            .weight(1f),
                        horizontalArrangement = Arrangement.spacedBy(if (isCompact) 6.dp else 10.dp)
                    ) {
                        for (c in 0 until cols) {
                            val idx = r * cols + c
                            val card = state.cards[idx]
                            val revealed = card.isFaceUp || card.isMatched
                            val flipScale by animateFloatAsState(
                                targetValue = if (revealed) 1f else 0.96f,
                                animationSpec = spring(dampingRatio = 0.65f, stiffness = 420f),
                                label = "card_scale_$idx"
                            )

                            Surface(
                                shape = RoundedCornerShape(if (isCompact) 12.dp else 16.dp),
                                color = when {
                                    card.isMatched -> card.symbol.color.copy(alpha = 0.18f)
                                    revealed -> if (isDark) MaterialTheme.colorScheme.surfaceContainerHigh else Color.White
                                    else -> laneAccent
                                },
                                border = BorderStroke(
                                    width = if (card.isMatched) 2.dp else 1.5.dp,
                                    color = when {
                                        card.isMatched -> Color(0xFF10B981)
                                        revealed -> card.symbol.color
                                        else -> Color.White.copy(alpha = 0.35f)
                                    }
                                ),
                                shadowElevation = if (card.isMatched) 1.dp else 3.dp,
                                modifier = Modifier
                                    .weight(1f)
                                    .fillMaxHeight()
                                    .graphicsLayer {
                                        scaleX = flipScale
                                        scaleY = flipScale
                                    }
                                    .clip(RoundedCornerShape(if (isCompact) 12.dp else 16.dp))
                                    .clickable(enabled = !isLocked && !state.isResolvingMismatch && !revealed && !state.completed) {
                                        state.cards[idx] = card.copy(isFaceUp = true)
                                        if (state.firstFlippedSlot < 0) {
                                            state.firstFlippedSlot = idx
                                            onPlayTapPop()
                                        } else {
                                            state.secondFlippedSlot = idx
                                            state.moves += 1
                                            val firstCard = state.cards[state.firstFlippedSlot]
                                            if (firstCard.symbol.pairId == card.symbol.pairId) {
                                                state.cards[state.firstFlippedSlot] = firstCard.copy(isMatched = true)
                                                state.cards[idx] = state.cards[idx].copy(isMatched = true)
                                                state.firstFlippedSlot = -1
                                                state.secondFlippedSlot = -1
                                                state.matchedPairs += 1
                                                onPlayTapPop()
                                                if (state.matchedPairs >= state.boardSize.pairCount) {
                                                    state.completed = true
                                                    onPlayerWon()
                                                }
                                            } else {
                                                state.isResolvingMismatch = true
                                                state.mismatchTick += 1
                                                onPlayGentleNudge()
                                            }
                                        }
                                    }
                                    .minimumInteractiveComponentSize()
                                    .testTag("memory_card_p${playerIndex}_$idx")
                            ) {
                                Box(contentAlignment = Alignment.Center) {
                                    if (revealed) {
                                        Box(
                                            modifier = Modifier
                                                .size(if (isCompact) 36.dp else 52.dp)
                                                .clip(CircleShape)
                                                .background(card.symbol.color.copy(alpha = 0.16f)),
                                            contentAlignment = Alignment.Center
                                        ) {
                                            Icon(
                                                imageVector = card.symbol.icon,
                                                contentDescription = card.symbol.label,
                                                tint = card.symbol.color,
                                                modifier = Modifier.size(if (isCompact) 22.dp else 32.dp)
                                            )
                                        }
                                    } else {
                                        Icon(
                                            imageVector = Icons.Rounded.QuestionMark,
                                            contentDescription = "Hidden card",
                                            tint = Color.White.copy(alpha = 0.85f),
                                            modifier = Modifier.size(if (isCompact) 20.dp else 28.dp)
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

private fun renderMemoryCardBitmap(
    playerName: String,
    state: MemoryPlayerState,
    accentColor: Color
): Bitmap {
    val bmp = Bitmap.createBitmap(640, 800, Bitmap.Config.ARGB_8888)
    val c = AndroidCanvas(bmp)
    c.drawColor(AndroidColor.WHITE)

    val headerPaint = AndroidPaint(AndroidPaint.ANTI_ALIAS_FLAG).apply { color = accentColor.toArgb() }
    c.drawRoundRect(AndroidRectF(32f, 32f, 608f, 162f), 28f, 28f, headerPaint)

    val titlePaint = AndroidPaint(AndroidPaint.ANTI_ALIAS_FLAG).apply {
        color = AndroidColor.WHITE
        textSize = 38f
        isFakeBoldText = true
    }
    c.drawText("Memory Flip • ${state.boardSize.label}", 60f, 92f, titlePaint)
    titlePaint.textSize = 26f
    titlePaint.isFakeBoldText = false
    c.drawText("$playerName • ${state.matchedPairs}/${state.boardSize.pairCount} Pairs • ${state.moves} Moves", 60f, 138f, titlePaint)

    val cols = state.boardSize.cols
    val rows = state.boardSize.rows
    val pad = 44f
    val gap = 16f
    val cellW = (640f - pad * 2 - gap * (cols - 1)) / cols
    val cellH = (560f - gap * (rows - 1)) / rows
    val cardPaint = AndroidPaint(AndroidPaint.ANTI_ALIAS_FLAG)
    val labelPaint = AndroidPaint(AndroidPaint.ANTI_ALIAS_FLAG).apply {
        color = AndroidColor.WHITE
        textSize = 24f
        textAlign = AndroidPaint.Align.CENTER
        isFakeBoldText = true
    }

    for (r in 0 until rows) {
        for (col in 0 until cols) {
            val card = state.cards[r * cols + col]
            val x = pad + col * (cellW + gap)
            val y = 200f + r * (cellH + gap)
            cardPaint.color = if (card.isMatched) card.symbol.color.toArgb() else AndroidColor.parseColor("#CBD5E1")
            c.drawRoundRect(AndroidRectF(x, y, x + cellW, y + cellH), 18f, 18f, cardPaint)
            if (card.isMatched) {
                c.drawText(card.symbol.label, x + cellW / 2f, y + cellH / 2f + 8f, labelPaint)
            }
        }
    }
    return bmp
}
