package com.example.game.spellingpop

import android.graphics.Bitmap
import android.graphics.Canvas as AndroidCanvas
import android.graphics.Color as AndroidColor
import android.graphics.Paint as AndroidPaint
import android.graphics.RectF as AndroidRectF
import androidx.activity.compose.BackHandler
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.ExperimentalLayoutApi
import androidx.compose.foundation.layout.FlowRow
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.AutoAwesome
import androidx.compose.material.icons.rounded.CheckCircle
import androidx.compose.material.icons.rounded.Lightbulb
import androidx.compose.material.icons.rounded.RestartAlt
import androidx.compose.material.icons.rounded.SaveAlt
import androidx.compose.material.icons.rounded.Shuffle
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
import androidx.compose.ui.geometry.CornerRadius
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.Path
import androidx.compose.ui.graphics.StrokeCap
import androidx.compose.ui.graphics.drawscope.DrawScope
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.graphics.toArgb
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.example.multiplayer.MultiplayerSplitStage
import com.example.ui.components.WinnerCelebrationOverlay
import com.example.ui.theme.LocalIsDarkStudio
import com.example.ui.theme.PlayerLaneTheme
import com.example.viewmodel.DrawableUiState
import kotlinx.coroutines.delay
import kotlin.math.cos
import kotlin.math.sin
import kotlin.random.Random

private enum class SpellingTier(val label: String) {
    EASY("Easy"),
    MEDIUM("Medium"),
    HARD("Challenge")
}

private enum class ClueIcon {
    SUN, STAR, FISH, BOAT, TREE, CAKE, HOUSE, CLOUD, CROWN, HEART,
    APPLE, ROCKET, PLANET, FLOWER, RAINBOW, GUITAR, BOOK, MOON, TRAIN, CASTLE
}

private data class SpellingWord(
    val word: String,
    val clue: String,
    val icon: ClueIcon,
    val accent: Color
)

private val EASY_WORDS = listOf(
    SpellingWord("SUN", "Shines bright in the daytime sky", ClueIcon.SUN, Color(0xFFF59E0B)),
    SpellingWord("STAR", "Twinkles high in the night sky", ClueIcon.STAR, Color(0xFFEAB308)),
    SpellingWord("FISH", "Swims with fins in the water", ClueIcon.FISH, Color(0xFF0EA5E9)),
    SpellingWord("BOAT", "Sails across the ocean waves", ClueIcon.BOAT, Color(0xFF2563EB)),
    SpellingWord("TREE", "Tall plant with green leaves", ClueIcon.TREE, Color(0xFF16A34A)),
    SpellingWord("CAKE", "Sweet treat for a birthday party", ClueIcon.CAKE, Color(0xFFEC4899)),
    SpellingWord("MOON", "Glows silver in the night sky", ClueIcon.MOON, Color(0xFF6366F1)),
    SpellingWord("BOOK", "Filled with stories to read", ClueIcon.BOOK, Color(0xFF8B5CF6))
)

private val MEDIUM_WORDS = listOf(
    SpellingWord("APPLE", "Crisp red or green fruit", ClueIcon.APPLE, Color(0xFFEF4444)),
    SpellingWord("HOUSE", "A cozy place where families live", ClueIcon.HOUSE, Color(0xFFF97316)),
    SpellingWord("CLOUD", "Fluffy white puff floating above", ClueIcon.CLOUD, Color(0xFF0284C7)),
    SpellingWord("CROWN", "Golden hat worn by a monarch", ClueIcon.CROWN, Color(0xFFD97706)),
    SpellingWord("HEART", "Symbol of kindness and love", ClueIcon.HEART, Color(0xFFE11D48)),
    SpellingWord("TRAIN", "Rides fast along steel tracks", ClueIcon.TRAIN, Color(0xFF059669)),
    SpellingWord("PLANT", "Grows from a tiny seed in soil", ClueIcon.FLOWER, Color(0xFF10B981)),
    SpellingWord("SHINE", "To glow brightly like the sun", ClueIcon.SUN, Color(0xFFF59E0B))
)

private val HARD_WORDS = listOf(
    SpellingWord("ROCKET", "Blasts off into outer space", ClueIcon.ROCKET, Color(0xFF2563EB)),
    SpellingWord("PLANET", "Giant world orbiting a star", ClueIcon.PLANET, Color(0xFF7C3AED)),
    SpellingWord("FLOWER", "Blooms with colorful petals", ClueIcon.FLOWER, Color(0xFFEC4899)),
    SpellingWord("CASTLE", "Stone fortress with tall towers", ClueIcon.CASTLE, Color(0xFF6366F1)),
    SpellingWord("GUITAR", "Musical instrument with strings", ClueIcon.GUITAR, Color(0xFFD97706)),
    SpellingWord("RAINBOW", "Colorful arc after the rain", ClueIcon.RAINBOW, Color(0xFF0EA5E9)),
    SpellingWord("SAILOR", "Explorer steering a sea vessel", ClueIcon.BOAT, Color(0xFF0284C7)),
    SpellingWord("GARDEN", "Sunny patch full of trees & blooms", ClueIcon.TREE, Color(0xFF16A34A))
)

private data class LetterBubble(
    val id: Int,
    val letter: Char,
    val color: Color,
    val used: Boolean = false
)

private val BUBBLE_PALETTE = listOf(
    Color(0xFF2563EB),
    Color(0xFFEC4899),
    Color(0xFF10B981),
    Color(0xFFF97316),
    Color(0xFF7C3AED),
    Color(0xFF0EA5E9),
    Color(0xFFE11D48),
    Color(0xFF059669)
)

private const val WORDS_PER_ROUND = 5

private class SpellingPlayerState(initialWords: List<SpellingWord>, seed: Long) {
    var words by mutableStateOf(initialWords)
    var wordIndex by mutableIntStateOf(0)
    var filledCount by mutableIntStateOf(0)
    var wrongBubbleId by mutableIntStateOf(-1)
    var wrongFlashTick by mutableIntStateOf(0)
    var justCompletedWord by mutableStateOf(false)
    var completedWordsCount by mutableIntStateOf(0)
    var mistakes by mutableIntStateOf(0)
    var hintsUsed by mutableIntStateOf(0)
    var completed by mutableStateOf(false)
    val bubbles = mutableStateListOf<LetterBubble>()
    val solvedWords = mutableStateListOf<String>()

    init {
        loadBubblesForCurrentWord(seed)
    }

    val currentWord: SpellingWord
        get() = words[wordIndex.coerceIn(0, words.lastIndex)]

    fun loadBubblesForCurrentWord(seed: Long) {
        val rng = Random(seed + wordIndex * 31L)
        val target = currentWord.word
        val decoyPool = ('A'..'Z').filter { it !in target }.shuffled(rng)
        val decoyCount = if (target.length <= 4) 2 else 3
        val chars = (target.toList() + decoyPool.take(decoyCount)).shuffled(rng)
        bubbles.clear()
        chars.forEachIndexed { idx, ch ->
            bubbles.add(
                LetterBubble(
                    id = idx,
                    letter = ch,
                    color = BUBBLE_PALETTE[(idx + wordIndex) % BUBBLE_PALETTE.size],
                    used = false
                )
            )
        }
        filledCount = 0
        wrongBubbleId = -1
        justCompletedWord = false
    }

    fun reshuffleRemaining(seed: Long) {
        val rng = Random(seed)
        val shuffled = bubbles.toList().shuffled(rng)
        bubbles.clear()
        bubbles.addAll(shuffled)
    }

    fun progressPercent(): Int {
        if (completed) return 100
        val targetLen = currentWord.word.length.coerceAtLeast(1)
        val partial = filledCount.toFloat() / targetLen.toFloat()
        val totalFraction = (completedWordsCount + partial) / WORDS_PER_ROUND.toFloat()
        return (totalFraction * 100f).toInt().coerceIn(0, 99)
    }
}

@Composable
fun SpellingPopStageScreen(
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

    var tier by remember { mutableStateOf(SpellingTier.EASY) }
    var roundSeed by remember { mutableLongStateOf(System.currentTimeMillis()) }

    val roundWords = remember(tier, roundSeed) {
        val pool = when (tier) {
            SpellingTier.EASY -> EASY_WORDS
            SpellingTier.MEDIUM -> MEDIUM_WORDS
            SpellingTier.HARD -> HARD_WORDS
        }
        pool.shuffled(Random(roundSeed)).take(WORDS_PER_ROUND)
    }

    val playerStates = remember(tier, roundSeed) {
        List(4) { idx -> SpellingPlayerState(roundWords, roundSeed + idx * 97L) }
    }

    val latestPlayerCount by rememberUpdatedState(uiState.playerCount)
    val latestPlayerNames by rememberUpdatedState(uiState.playerNames)
    val latestStates by rememberUpdatedState(playerStates)

    fun captureAllBitmaps(): List<Bitmap> =
        (0 until latestPlayerCount).map { idx ->
            renderSpellingCardBitmap(
                playerName = latestPlayerNames.getOrNull(idx) ?: "Player ${idx + 1}",
                state = latestStates[idx],
                accentColor = BUBBLE_PALETTE[idx % BUBBLE_PALETTE.size],
                tierLabel = tier.label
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
            sessionSubtitle = "${tier.label} • Spell $WORDS_PER_ROUND Picture Words",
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
                SpellingTier.entries.forEach { option ->
                    val selected = tier == option
                    FilledTonalButton(
                        onClick = {
                            tier = option
                            roundSeed = System.currentTimeMillis()
                            onDismissWinnerCelebration()
                        },
                        colors = ButtonDefaults.filledTonalButtonColors(
                            containerColor = if (selected) MaterialTheme.colorScheme.primary else MaterialTheme.colorScheme.surfaceVariant,
                            contentColor = if (selected) Color.White else MaterialTheme.colorScheme.onSurfaceVariant
                        ),
                        contentPadding = androidx.compose.foundation.layout.PaddingValues(horizontal = 10.dp, vertical = 4.dp),
                        modifier = Modifier.testTag("spelling_tier_${option.name.lowercase()}")
                    ) {
                        Text(option.label, style = MaterialTheme.typography.labelLarge)
                    }
                }

                Button(
                    onClick = { onSaveArtworks("Spelling Pop (${tier.label})", captureAllBitmaps()) },
                    shape = RoundedCornerShape(50),
                    contentPadding = androidx.compose.foundation.layout.PaddingValues(horizontal = 12.dp, vertical = 6.dp),
                    modifier = Modifier.testTag("spelling_save_button")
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
                    contentPadding = androidx.compose.foundation.layout.PaddingValues(horizontal = 10.dp, vertical = 4.dp),
                    modifier = Modifier.testTag("spelling_new_round_button")
                ) {
                    Icon(Icons.Rounded.RestartAlt, contentDescription = "New words", modifier = Modifier.size(18.dp))
                }
            }
        ) { playerIndex, laneTheme, laneModifier ->
            SpellingPopLane(
                playerIndex = playerIndex,
                isCompact = uiState.playerCount >= 3,
                laneTheme = laneTheme,
                state = playerStates[playerIndex],
                isLocked = uiState.isBoardLocked,
                onPlayTapPop = onPlayTapPop,
                onPlayGentleNudge = onPlayGentleNudge,
                onPlayerWon = {
                    if (uiState.winnerCelebration?.isVisible != true) {
                        onTriggerWinner(playerIndex, "Spelling Pop (${tier.label})")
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

@OptIn(ExperimentalLayoutApi::class)
@Composable
private fun SpellingPopLane(
    playerIndex: Int,
    isCompact: Boolean,
    laneTheme: PlayerLaneTheme,
    state: SpellingPlayerState,
    isLocked: Boolean,
    onPlayTapPop: () -> Unit,
    onPlayGentleNudge: () -> Unit,
    onPlayerWon: () -> Unit,
    modifier: Modifier = Modifier
) {
    val isDark = LocalIsDarkStudio.current
    val laneAccent = laneTheme.accent
    val word = state.currentWord

    LaunchedEffect(state.wrongFlashTick) {
        if (state.wrongBubbleId >= 0) {
            delay(360L)
            state.wrongBubbleId = -1
        }
    }

    LaunchedEffect(state.justCompletedWord) {
        if (state.justCompletedWord) {
            delay(620L)
            if (state.wordIndex + 1 >= WORDS_PER_ROUND) {
                state.completed = true
                onPlayerWon()
            } else {
                state.wordIndex += 1
                state.loadBubblesForCurrentWord(System.currentTimeMillis() + playerIndex * 19L)
            }
        }
    }

    Column(
        modifier = modifier
            .fillMaxSize()
            .padding(if (isCompact) 8.dp else 14.dp),
        horizontalAlignment = Alignment.CenterHorizontally,
        verticalArrangement = Arrangement.spacedBy(if (isCompact) 8.dp else 12.dp)
    ) {
        // Top status & quick actions bar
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
                    text = "Word ${(state.wordIndex + 1).coerceAtMost(WORDS_PER_ROUND)}/$WORDS_PER_ROUND • ${state.progressPercent()}%",
                    style = if (isCompact) MaterialTheme.typography.labelSmall else MaterialTheme.typography.labelLarge,
                    fontWeight = FontWeight.Bold,
                    color = laneAccent,
                    modifier = Modifier.padding(horizontal = 10.dp, vertical = 4.dp)
                )
            }

            Row(horizontalArrangement = Arrangement.spacedBy(4.dp)) {
                Surface(
                    shape = RoundedCornerShape(50),
                    color = Color(0xFFFEF3C7),
                    border = BorderStroke(1.dp, Color(0xFFF59E0B).copy(alpha = 0.5f)),
                    modifier = Modifier
                        .clip(RoundedCornerShape(50))
                        .clickable(enabled = !isLocked && !state.completed && !state.justCompletedWord) {
                            val expectedChar = word.word.getOrNull(state.filledCount) ?: return@clickable
                            val matchIdx = state.bubbles.indexOfFirst { !it.used && it.letter == expectedChar }
                            if (matchIdx >= 0) {
                                state.bubbles[matchIdx] = state.bubbles[matchIdx].copy(used = true)
                                state.filledCount += 1
                                state.hintsUsed += 1
                                onPlayTapPop()
                                if (state.filledCount >= word.word.length) {
                                    state.completedWordsCount += 1
                                    state.solvedWords.add(word.word)
                                    state.justCompletedWord = true
                                }
                            }
                        }
                        .testTag("spelling_hint_p$playerIndex")
                ) {
                    Row(
                        modifier = Modifier.padding(horizontal = 8.dp, vertical = 5.dp),
                        verticalAlignment = Alignment.CenterVertically,
                        horizontalArrangement = Arrangement.spacedBy(3.dp)
                    ) {
                        Icon(Icons.Rounded.Lightbulb, contentDescription = "Hint", tint = Color(0xFFD97706), modifier = Modifier.size(15.dp))
                        if (!isCompact) {
                            Text("Hint", style = MaterialTheme.typography.labelSmall, fontWeight = FontWeight.Bold, color = Color(0xFF92400E))
                        }
                    }
                }

                Surface(
                    shape = RoundedCornerShape(50),
                    color = MaterialTheme.colorScheme.surfaceVariant,
                    modifier = Modifier
                        .clip(RoundedCornerShape(50))
                        .clickable(enabled = !isLocked && !state.completed) {
                            state.reshuffleRemaining(System.currentTimeMillis() + playerIndex)
                        }
                        .testTag("spelling_shuffle_p$playerIndex")
                ) {
                    Box(modifier = Modifier.padding(horizontal = 8.dp, vertical = 5.dp)) {
                        Icon(Icons.Rounded.Shuffle, contentDescription = "Shuffle letters", modifier = Modifier.size(15.dp))
                    }
                }
            }
        }

        if (state.completed) {
            // Finished Card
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
                        Text("All $WORDS_PER_ROUND Words Spelled!", style = MaterialTheme.typography.titleMedium, fontWeight = FontWeight.Bold, textAlign = TextAlign.Center)
                        Text(state.solvedWords.joinToString(" • "), style = MaterialTheme.typography.labelLarge, color = MaterialTheme.colorScheme.onSurfaceVariant, textAlign = TextAlign.Center)
                    }
                }
            }
        } else {
            // Clue Illustration Card
            Surface(
                shape = RoundedCornerShape(20.dp),
                color = if (isDark) MaterialTheme.colorScheme.surfaceContainer else Color.White,
                border = BorderStroke(1.5.dp, word.accent.copy(alpha = 0.45f)),
                shadowElevation = 2.dp,
                modifier = Modifier.fillMaxWidth()
            ) {
                Column(
                    modifier = Modifier.padding(if (isCompact) 10.dp else 14.dp),
                    horizontalAlignment = Alignment.CenterHorizontally,
                    verticalArrangement = Arrangement.spacedBy(6.dp)
                ) {
                    Box(
                        modifier = Modifier
                            .size(if (isCompact) 72.dp else 96.dp)
                            .clip(RoundedCornerShape(18.dp))
                            .background(word.accent.copy(alpha = 0.14f)),
                        contentAlignment = Alignment.Center
                    ) {
                        Canvas(modifier = Modifier.fillMaxSize().padding(10.dp)) {
                            drawClueIcon(word.icon, word.accent)
                        }
                    }

                    Text(
                        text = word.clue,
                        style = if (isCompact) MaterialTheme.typography.bodySmall else MaterialTheme.typography.bodyMedium,
                        fontWeight = FontWeight.SemiBold,
                        color = MaterialTheme.colorScheme.onSurface,
                        textAlign = TextAlign.Center,
                        maxLines = 2,
                        overflow = TextOverflow.Ellipsis
                    )
                }
            }

            // Letter Slots Row
            Row(
                horizontalArrangement = Arrangement.spacedBy(if (isCompact) 4.dp else 8.dp),
                verticalAlignment = Alignment.CenterVertically,
                modifier = Modifier.padding(vertical = 2.dp)
            ) {
                val slotSize = when {
                    word.word.length >= 7 && isCompact -> 32.dp
                    isCompact -> 38.dp
                    else -> 50.dp
                }
                word.word.forEachIndexed { idx, ch ->
                    val filled = idx < state.filledCount
                    val isNext = idx == state.filledCount
                    Surface(
                        shape = RoundedCornerShape(12.dp),
                        color = when {
                            state.justCompletedWord -> Color(0xFF10B981)
                            filled -> laneAccent
                            isNext -> laneAccent.copy(alpha = 0.14f)
                            else -> MaterialTheme.colorScheme.surfaceVariant.copy(alpha = 0.65f)
                        },
                        border = BorderStroke(
                            width = if (isNext) 2.dp else 1.2.dp,
                            color = when {
                                state.justCompletedWord -> Color(0xFF059669)
                                filled -> laneAccent
                                isNext -> laneAccent
                                else -> MaterialTheme.colorScheme.outlineVariant
                            }
                        ),
                        modifier = Modifier.size(slotSize)
                    ) {
                        Box(contentAlignment = Alignment.Center) {
                            Text(
                                text = if (filled) ch.toString() else "",
                                fontSize = if (isCompact) 18.sp else 24.sp,
                                fontWeight = FontWeight.ExtraBold,
                                color = Color.White
                            )
                        }
                    }
                }
            }

            if (state.justCompletedWord) {
                Row(
                    verticalAlignment = Alignment.CenterVertically,
                    horizontalArrangement = Arrangement.spacedBy(6.dp)
                ) {
                    Icon(Icons.Rounded.AutoAwesome, contentDescription = null, tint = Color(0xFF10B981), modifier = Modifier.size(18.dp))
                    Text(
                        text = "${word.word}! Awesome!",
                        style = MaterialTheme.typography.titleSmall,
                        fontWeight = FontWeight.Bold,
                        color = Color(0xFF10B981)
                    )
                }
            }

            // Floating Letter Bubbles Grid
            Box(
                modifier = Modifier
                    .weight(1f)
                    .fillMaxWidth(),
                contentAlignment = Alignment.Center
            ) {
                FlowRow(
                    horizontalArrangement = Arrangement.spacedBy(if (isCompact) 8.dp else 12.dp, Alignment.CenterHorizontally),
                    verticalArrangement = Arrangement.spacedBy(if (isCompact) 8.dp else 12.dp)
                ) {
                    val bubbleSize = if (isCompact) 48.dp else 60.dp
                    state.bubbles.forEachIndexed { idx, bubble ->
                        val isWrong = state.wrongBubbleId == bubble.id
                        Surface(
                            shape = CircleShape,
                            color = when {
                                bubble.used -> MaterialTheme.colorScheme.surfaceVariant.copy(alpha = 0.25f)
                                isWrong -> Color(0xFFEF4444)
                                else -> bubble.color
                            },
                            shadowElevation = if (bubble.used) 0.dp else 4.dp,
                            border = if (bubble.used) BorderStroke(1.dp, MaterialTheme.colorScheme.outlineVariant.copy(alpha = 0.4f)) else null,
                            modifier = Modifier
                                .size(bubbleSize)
                                .clip(CircleShape)
                                .clickable(enabled = !isLocked && !bubble.used && !state.justCompletedWord && !state.completed) {
                                    val expected = word.word.getOrNull(state.filledCount)
                                    if (bubble.letter == expected) {
                                        state.bubbles[idx] = bubble.copy(used = true)
                                        state.filledCount += 1
                                        state.wrongBubbleId = -1
                                        onPlayTapPop()
                                        if (state.filledCount >= word.word.length) {
                                            state.completedWordsCount += 1
                                            state.solvedWords.add(word.word)
                                            state.justCompletedWord = true
                                        }
                                    } else {
                                        state.wrongBubbleId = bubble.id
                                        state.wrongFlashTick += 1
                                        state.mistakes += 1
                                        onPlayGentleNudge()
                                    }
                                }
                                .minimumInteractiveComponentSize()
                                .testTag("spelling_bubble_p${playerIndex}_${bubble.id}")
                        ) {
                            Box(contentAlignment = Alignment.Center) {
                                Text(
                                    text = if (bubble.used) "" else bubble.letter.toString(),
                                    fontSize = if (isCompact) 20.sp else 26.sp,
                                    fontWeight = FontWeight.ExtraBold,
                                    color = Color.White
                                )
                            }
                        }
                    }
                }
            }
        }
    }
}

private fun DrawScope.drawClueIcon(icon: ClueIcon, accent: Color) {
    val w = size.width
    val h = size.height
    val cx = w / 2f
    val cy = h / 2f
    val r = minOf(w, h) * 0.34f
    val stroke = Stroke(width = minOf(w, h) * 0.06f, cap = StrokeCap.Round)

    when (icon) {
        ClueIcon.SUN -> {
            drawCircle(color = accent, radius = r * 0.72f, center = Offset(cx, cy))
            for (i in 0 until 8) {
                val a = Math.toRadians(i * 45.0)
                drawLine(
                    color = accent,
                    start = Offset(cx + (r * 0.92f) * cos(a).toFloat(), cy + (r * 0.92f) * sin(a).toFloat()),
                    end = Offset(cx + (r * 1.32f) * cos(a).toFloat(), cy + (r * 1.32f) * sin(a).toFloat()),
                    strokeWidth = stroke.width,
                    cap = StrokeCap.Round
                )
            }
        }
        ClueIcon.STAR -> {
            val path = Path()
            for (i in 0 until 10) {
                val rad = if (i % 2 == 0) r * 1.25f else r * 0.55f
                val a = Math.toRadians(-90.0 + i * 36.0)
                val x = cx + rad * cos(a).toFloat()
                val y = cy + rad * sin(a).toFloat()
                if (i == 0) path.moveTo(x, y) else path.lineTo(x, y)
            }
            path.close()
            drawPath(path, color = accent)
        }
        ClueIcon.FISH -> {
            drawOval(color = accent, topLeft = Offset(cx - r * 1.1f, cy - r * 0.65f), size = Size(r * 1.7f, r * 1.3f))
            val tail = Path().apply {
                moveTo(cx + r * 0.5f, cy)
                lineTo(cx + r * 1.25f, cy - r * 0.65f)
                lineTo(cx + r * 1.25f, cy + r * 0.65f)
                close()
            }
            drawPath(tail, color = accent)
            drawCircle(Color.White, radius = r * 0.16f, center = Offset(cx - r * 0.55f, cy - r * 0.12f))
        }
        ClueIcon.BOAT -> {
            val hull = Path().apply {
                moveTo(cx - r * 1.2f, cy + r * 0.35f)
                lineTo(cx + r * 1.2f, cy + r * 0.35f)
                lineTo(cx + r * 0.85f, cy + r * 0.95f)
                lineTo(cx - r * 0.85f, cy + r * 0.95f)
                close()
            }
            drawPath(hull, color = accent)
            val sail = Path().apply {
                moveTo(cx, cy - r * 1.15f)
                lineTo(cx + r * 0.95f, cy + r * 0.2f)
                lineTo(cx, cy + r * 0.2f)
                close()
            }
            drawPath(sail, color = accent.copy(alpha = 0.72f))
        }
        ClueIcon.TREE -> {
            drawRoundRect(Color(0xFF92400E), Offset(cx - r * 0.24f, cy + r * 0.3f), Size(r * 0.48f, r * 0.95f), CornerRadius(6f))
            drawCircle(accent, radius = r * 0.78f, center = Offset(cx, cy - r * 0.35f))
            drawCircle(accent, radius = r * 0.58f, center = Offset(cx - r * 0.55f, cy + r * 0.05f))
            drawCircle(accent, radius = r * 0.58f, center = Offset(cx + r * 0.55f, cy + r * 0.05f))
        }
        ClueIcon.CAKE -> {
            drawRoundRect(accent, Offset(cx - r * 1.0f, cy - r * 0.15f), Size(r * 2.0f, r * 1.15f), CornerRadius(12f))
            drawRoundRect(Color.White.copy(alpha = 0.55f), Offset(cx - r * 1.0f, cy + r * 0.25f), Size(r * 2.0f, r * 0.25f), CornerRadius(4f))
            drawRoundRect(Color(0xFFF59E0B), Offset(cx - r * 0.14f, cy - r * 0.85f), Size(r * 0.28f, r * 0.7f), CornerRadius(6f))
            drawCircle(Color(0xFFEF4444), radius = r * 0.22f, center = Offset(cx, cy - r * 1.05f))
        }
        ClueIcon.HOUSE -> {
            val roof = Path().apply {
                moveTo(cx, cy - r * 1.1f)
                lineTo(cx + r * 1.2f, cy - r * 0.1f)
                lineTo(cx - r * 1.2f, cy - r * 0.1f)
                close()
            }
            drawPath(roof, color = accent)
            drawRoundRect(accent.copy(alpha = 0.72f), Offset(cx - r * 0.85f, cy - r * 0.1f), Size(r * 1.7f, r * 1.15f), CornerRadius(8f))
            drawRoundRect(Color.White, Offset(cx - r * 0.24f, cy + r * 0.35f), Size(r * 0.48f, r * 0.7f), CornerRadius(6f))
        }
        ClueIcon.CLOUD -> {
            drawCircle(accent, radius = r * 0.65f, center = Offset(cx - r * 0.5f, cy + r * 0.15f))
            drawCircle(accent, radius = r * 0.82f, center = Offset(cx, cy - r * 0.15f))
            drawCircle(accent, radius = r * 0.62f, center = Offset(cx + r * 0.55f, cy + r * 0.15f))
            drawRoundRect(accent, Offset(cx - r * 0.85f, cy + r * 0.1f), Size(r * 1.7f, r * 0.68f), CornerRadius(14f))
        }
        ClueIcon.CROWN -> {
            val crown = Path().apply {
                moveTo(cx - r * 1.1f, cy + r * 0.75f)
                lineTo(cx - r * 1.1f, cy - r * 0.55f)
                lineTo(cx - r * 0.45f, cy + r * 0.1f)
                lineTo(cx, cy - r * 0.85f)
                lineTo(cx + r * 0.45f, cy + r * 0.1f)
                lineTo(cx + r * 1.1f, cy - r * 0.55f)
                lineTo(cx + r * 1.1f, cy + r * 0.75f)
                close()
            }
            drawPath(crown, color = accent)
        }
        ClueIcon.HEART -> {
            drawCircle(accent, radius = r * 0.62f, center = Offset(cx - r * 0.48f, cy - r * 0.25f))
            drawCircle(accent, radius = r * 0.62f, center = Offset(cx + r * 0.48f, cy - r * 0.25f))
            val tri = Path().apply {
                moveTo(cx - r * 1.04f, cy - r * 0.02f)
                lineTo(cx + r * 1.04f, cy - r * 0.02f)
                lineTo(cx, cy + r * 1.1f)
                close()
            }
            drawPath(tri, color = accent)
        }
        ClueIcon.APPLE -> {
            drawCircle(accent, radius = r * 0.88f, center = Offset(cx, cy + r * 0.12f))
            drawLine(Color(0xFF92400E), Offset(cx, cy - r * 0.65f), Offset(cx + r * 0.15f, cy - r * 1.15f), strokeWidth = stroke.width, cap = StrokeCap.Round)
            drawOval(Color(0xFF16A34A), Offset(cx + r * 0.1f, cy - r * 1.12f), Size(r * 0.62f, r * 0.34f))
        }
        ClueIcon.ROCKET -> {
            val body = Path().apply {
                moveTo(cx, cy - r * 1.25f)
                lineTo(cx + r * 0.55f, cy - r * 0.15f)
                lineTo(cx + r * 0.55f, cy + r * 0.75f)
                lineTo(cx - r * 0.55f, cy + r * 0.75f)
                lineTo(cx - r * 0.55f, cy - r * 0.15f)
                close()
            }
            drawPath(body, color = accent)
            drawCircle(Color.White, radius = r * 0.24f, center = Offset(cx, cy - r * 0.1f))
            drawCircle(Color(0xFFF97316), radius = r * 0.28f, center = Offset(cx, cy + r * 0.98f))
        }
        ClueIcon.PLANET -> {
            drawCircle(accent, radius = r * 0.75f, center = Offset(cx, cy))
            drawOval(
                color = accent.copy(alpha = 0.8f),
                topLeft = Offset(cx - r * 1.32f, cy - r * 0.32f),
                size = Size(r * 2.64f, r * 0.64f),
                style = stroke
            )
        }
        ClueIcon.FLOWER -> {
            for (i in 0 until 6) {
                val a = Math.toRadians(i * 60.0)
                drawCircle(accent, radius = r * 0.45f, center = Offset(cx + r * 0.62f * cos(a).toFloat(), cy + r * 0.62f * sin(a).toFloat()))
            }
            drawCircle(Color(0xFFFACC15), radius = r * 0.4f, center = Offset(cx, cy))
        }
        ClueIcon.RAINBOW -> {
            val cols = listOf(Color(0xFFEF4444), Color(0xFFF59E0B), Color(0xFF10B981), Color(0xFF3B82F6))
            cols.forEachIndexed { i, c ->
                val inset = i * r * 0.25f
                drawArc(
                    color = c,
                    startAngle = 180f,
                    sweepAngle = 180f,
                    useCenter = false,
                    topLeft = Offset(cx - r * 1.15f + inset, cy - r * 0.55f + inset),
                    size = Size((r * 1.15f - inset) * 2f, (r * 1.15f - inset) * 2f),
                    style = Stroke(width = r * 0.22f, cap = StrokeCap.Round)
                )
            }
        }
        ClueIcon.GUITAR -> {
            drawCircle(accent, radius = r * 0.65f, center = Offset(cx - r * 0.3f, cy + r * 0.45f))
            drawCircle(Color.White, radius = r * 0.22f, center = Offset(cx - r * 0.3f, cy + r * 0.45f))
            drawLine(accent, Offset(cx, cy + r * 0.1f), Offset(cx + r * 0.95f, cy - r * 0.95f), strokeWidth = stroke.width * 1.4f, cap = StrokeCap.Round)
        }
        ClueIcon.BOOK -> {
            drawRoundRect(accent, Offset(cx - r * 1.1f, cy - r * 0.72f), Size(r * 1.05f, r * 1.45f), CornerRadius(10f))
            drawRoundRect(accent.copy(alpha = 0.78f), Offset(cx + r * 0.05f, cy - r * 0.72f), Size(r * 1.05f, r * 1.45f), CornerRadius(10f))
            drawLine(Color.White, Offset(cx, cy - r * 0.72f), Offset(cx, cy + r * 0.73f), strokeWidth = stroke.width * 0.7f)
        }
        ClueIcon.MOON -> {
            drawCircle(accent, radius = r * 0.95f, center = Offset(cx - r * 0.1f, cy))
            drawCircle(Color.White, radius = r * 0.78f, center = Offset(cx + r * 0.32f, cy - r * 0.15f))
        }
        ClueIcon.TRAIN -> {
            drawRoundRect(accent, Offset(cx - r * 1.05f, cy - r * 0.55f), Size(r * 2.1f, r * 1.1f), CornerRadius(12f))
            drawRoundRect(accent.copy(alpha = 0.75f), Offset(cx + r * 0.25f, cy - r * 1.05f), Size(r * 0.7f, r * 0.55f), CornerRadius(8f))
            drawCircle(Color(0xFF1F2937), radius = r * 0.28f, center = Offset(cx - r * 0.55f, cy + r * 0.72f))
            drawCircle(Color(0xFF1F2937), radius = r * 0.28f, center = Offset(cx + r * 0.55f, cy + r * 0.72f))
        }
        ClueIcon.CASTLE -> {
            drawRoundRect(accent, Offset(cx - r * 1.0f, cy - r * 0.25f), Size(r * 2.0f, r * 1.25f), CornerRadius(8f))
            drawRoundRect(accent, Offset(cx - r * 1.0f, cy - r * 0.85f), Size(r * 0.55f, r * 0.65f), CornerRadius(4f))
            drawRoundRect(accent, Offset(cx + r * 0.45f, cy - r * 0.85f), Size(r * 0.55f, r * 0.65f), CornerRadius(4f))
            drawRoundRect(Color.White, Offset(cx - r * 0.28f, cy + r * 0.35f), Size(r * 0.56f, r * 0.65f), CornerRadius(16f))
        }
    }
}

private fun renderSpellingCardBitmap(
    playerName: String,
    state: SpellingPlayerState,
    accentColor: Color,
    tierLabel: String
): Bitmap {
    val bmp = Bitmap.createBitmap(640, 800, Bitmap.Config.ARGB_8888)
    val c = AndroidCanvas(bmp)
    c.drawColor(AndroidColor.WHITE)

    val headerPaint = AndroidPaint(AndroidPaint.ANTI_ALIAS_FLAG).apply { color = accentColor.toArgb() }
    c.drawRoundRect(AndroidRectF(32f, 32f, 608f, 162f), 28f, 28f, headerPaint)

    val titlePaint = AndroidPaint(AndroidPaint.ANTI_ALIAS_FLAG).apply {
        color = AndroidColor.WHITE
        textSize = 40f
        isFakeBoldText = true
    }
    c.drawText("Spelling Pop • $tierLabel", 60f, 92f, titlePaint)
    titlePaint.textSize = 28f
    titlePaint.isFakeBoldText = false
    c.drawText("$playerName — ${state.progressPercent()}% Complete", 60f, 138f, titlePaint)

    val bodyPaint = AndroidPaint(AndroidPaint.ANTI_ALIAS_FLAG).apply {
        color = AndroidColor.parseColor("#1E293B")
        textSize = 36f
        isFakeBoldText = true
    }
    val pillPaint = AndroidPaint(AndroidPaint.ANTI_ALIAS_FLAG).apply {
        color = AndroidColor.parseColor("#EFF6FF")
    }
    var y = 230f
    state.words.forEachIndexed { idx, w ->
        val solved = idx < state.solvedWords.size
        pillPaint.color = if (solved) AndroidColor.parseColor("#DCFCE7") else AndroidColor.parseColor("#F1F5F9")
        c.drawRoundRect(AndroidRectF(48f, y - 48f, 592f, y + 26f), 20f, 20f, pillPaint)
        bodyPaint.color = if (solved) AndroidColor.parseColor("#15803D") else AndroidColor.parseColor("#64748B")
        val label = if (solved) "✓  ${w.word}" else "${idx + 1}.  ${"_ ".repeat(w.word.length).trim()}"
        c.drawText(label, 78f, y, bodyPaint)
        y += 96f
    }
    return bmp
}
