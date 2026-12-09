package com.example.game.wordscramble

import android.graphics.Bitmap
import android.graphics.Canvas as AndroidCanvas
import android.graphics.Color as AndroidColor
import android.graphics.Paint as AndroidPaint
import android.graphics.RectF as AndroidRectF
import androidx.activity.compose.BackHandler
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.ExperimentalLayoutApi
import androidx.compose.foundation.layout.FlowRow
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.Backspace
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
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.toArgb
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.example.multiplayer.MultiplayerSplitStage
import com.example.ui.components.WinnerCelebrationOverlay
import com.example.ui.theme.LocalIsDarkStudio
import com.example.ui.theme.PlayerLaneTheme
import com.example.viewmodel.DrawableUiState
import kotlinx.coroutines.delay
import kotlin.random.Random

private enum class ScrambleTier(val label: String) {
    G1_2("G1–2 (4-Letter)"),
    G3_4("G3–4 (5-Letter)"),
    G5("G5 (6–7 Letter)")
}

private data class ScrambleWord(
    val word: String,
    val category: String,
    val clue: String
)

private val SCRAMBLE_G1_2 = listOf(
    ScrambleWord("FROG", "Animals", "Green pond jumper"),
    ScrambleWord("STAR", "Space", "Twinkles in the night sky"),
    ScrambleWord("TREE", "Nature", "Has trunk, branches, and leaves"),
    ScrambleWord("BOAT", "Travel", "Sails across water"),
    ScrambleWord("CAKE", "Food", "Sweet birthday treat"),
    ScrambleWord("BIRD", "Animals", "Flies with feathered wings"),
    ScrambleWord("BOOK", "School", "Full of stories to read"),
    ScrambleWord("FISH", "Ocean", "Swims with fins and scales"),
    ScrambleWord("MOON", "Space", "Orbits around the Earth"),
    ScrambleWord("RAIN", "Weather", "Water falling from clouds")
)

private val SCRAMBLE_G3_4 = listOf(
    ScrambleWord("TIGER", "Animals", "Striped jungle big cat"),
    ScrambleWord("EARTH", "Space", "Our blue-and-green home planet"),
    ScrambleWord("OCEAN", "Geography", "Huge deep salty sea"),
    ScrambleWord("PIZZA", "Food", "Cheesy round baked slices"),
    ScrambleWord("GLOBE", "School", "Round map of the world"),
    ScrambleWord("RIVER", "Nature", "Flows from hills to sea"),
    ScrambleWord("ROBOT", "Tech", "Programmable helper machine"),
    ScrambleWord("MUSIC", "Arts", "Melody played on instruments"),
    ScrambleWord("CLOUD", "Weather", "Floats high in the sky"),
    ScrambleWord("WHALE", "Ocean", "Largest animal on Earth")
)

private val SCRAMBLE_G5 = listOf(
    ScrambleWord("PLANET", "Space", "Large world orbiting a star"),
    ScrambleWord("JUNGLE", "Nature", "Dense tropical rainforest"),
    ScrambleWord("GALAXY", "Space", "Billions of stars spinning together"),
    ScrambleWord("ISLAND", "Geography", "Land surrounded by water"),
    ScrambleWord("FOSSIL", "Science", "Ancient imprint preserved in rock"),
    ScrambleWord("COMPASS", "Explore", "Points north to guide travelers"),
    ScrambleWord("VOLCANO", "Science", "Mountain that erupts with lava"),
    ScrambleWord("RAINBOW", "Weather", "Seven colorful sky arcs"),
    ScrambleWord("PYRAMID", "History", "Ancient triangular monument"),
    ScrambleWord("DOLPHIN", "Ocean", "Clever leaping marine mammal")
)

private const val WORDS_TO_WIN = 6

private data class LetterTile(val id: Int, val char: Char)

private fun scrambleWordTiles(word: String, seed: Long): List<LetterTile> {
    val rng = Random(seed)
    val tiles = word.mapIndexed { idx, ch -> LetterTile(idx, ch) }.toMutableList()
    for (attempt in 0 until 10) {
        tiles.shuffle(rng)
        if (tiles.map { it.char }.joinToString("") != word) break
    }
    return tiles
}

private enum class ScrambleStatus { TYPING, CORRECT, WRONG }

private class ScramblePlayerState(val words: List<ScrambleWord>, val seed: Long) {
    var solvedCount by mutableIntStateOf(0)
    var wordIndex by mutableIntStateOf(0)
    var status by mutableStateOf(ScrambleStatus.TYPING)
    var feedbackTick by mutableIntStateOf(0)
    var completed by mutableStateOf(false)
    val solvedLog = mutableStateListOf<String>()

    val currentWord: ScrambleWord
        get() = words[wordIndex % words.size]

    val poolTiles = mutableStateListOf<LetterTile>()
    val chosenTiles = mutableStateListOf<LetterTile>()

    init {
        loadCurrentWord(seed)
    }

    fun loadCurrentWord(s: Long) {
        poolTiles.clear()
        chosenTiles.clear()
        poolTiles.addAll(scrambleWordTiles(currentWord.word, s + wordIndex * 31L))
        status = ScrambleStatus.TYPING
    }

    fun progressPercent(): Int =
        ((solvedCount.toFloat() / WORDS_TO_WIN.toFloat()) * 100f).toInt().coerceIn(0, 100)
}

@Composable
fun WordScrambleStageScreen(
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

    var tier by remember { mutableStateOf(ScrambleTier.G1_2) }
    var roundSeed by remember { mutableLongStateOf(System.currentTimeMillis()) }

    val sharedWords = remember(tier, roundSeed) {
        val bank = when (tier) {
            ScrambleTier.G1_2 -> SCRAMBLE_G1_2
            ScrambleTier.G3_4 -> SCRAMBLE_G3_4
            ScrambleTier.G5 -> SCRAMBLE_G5
        }
        bank.shuffled(Random(roundSeed))
    }

    val playerStates = remember(tier, roundSeed) {
        List(4) { ScramblePlayerState(sharedWords, roundSeed) }
    }

    val latestPlayerCount by rememberUpdatedState(uiState.playerCount)
    val latestPlayerNames by rememberUpdatedState(uiState.playerNames)
    val latestStates by rememberUpdatedState(playerStates)

    val bitmapAccents = remember {
        listOf(Color(0xFF0EA5E9), Color(0xFFEC4899), Color(0xFF10B981), Color(0xFFF97316))
    }

    fun captureAllBitmaps(): List<Bitmap> =
        (0 until latestPlayerCount).map { idx ->
            renderScrambleBitmap(
                playerName = latestPlayerNames.getOrNull(idx) ?: "Player ${idx + 1}",
                state = latestStates[idx],
                accentColor = bitmapAccents[idx % bitmapAccents.size],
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
            sessionSubtitle = "${tier.label} • Unscramble $WORDS_TO_WIN vocabulary words to win!",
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
                ScrambleTier.entries.forEach { option ->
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
                        contentPadding = PaddingValues(horizontal = 10.dp, vertical = 4.dp),
                        modifier = Modifier.testTag("scramble_tier_${option.name.lowercase()}")
                    ) {
                        Text(option.label, style = MaterialTheme.typography.labelLarge)
                    }
                }

                Button(
                    onClick = { onSaveArtworks("Word Scramble (${tier.label})", captureAllBitmaps()) },
                    shape = RoundedCornerShape(50),
                    contentPadding = PaddingValues(horizontal = 12.dp, vertical = 6.dp),
                    modifier = Modifier.testTag("scramble_save_button")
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
                    modifier = Modifier.testTag("scramble_new_round_button")
                ) {
                    Icon(Icons.Rounded.RestartAlt, contentDescription = "New words", modifier = Modifier.size(18.dp))
                }
            }
        ) { playerIndex, laneTheme, laneModifier ->
            WordScrambleLane(
                playerIndex = playerIndex,
                isCompact = uiState.playerCount >= 3,
                laneTheme = laneTheme,
                state = playerStates[playerIndex],
                isLocked = uiState.isBoardLocked,
                onPlayTapPop = onPlayTapPop,
                onPlayGentleNudge = onPlayGentleNudge,
                onPlayerWon = {
                    if (uiState.winnerCelebration?.isVisible != true) {
                        onTriggerWinner(playerIndex, "Word Scramble (${tier.label})")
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
private fun WordScrambleLane(
    playerIndex: Int,
    isCompact: Boolean,
    laneTheme: PlayerLaneTheme,
    state: ScramblePlayerState,
    isLocked: Boolean,
    onPlayTapPop: () -> Unit,
    onPlayGentleNudge: () -> Unit,
    onPlayerWon: () -> Unit,
    modifier: Modifier = Modifier
) {
    val isDark = LocalIsDarkStudio.current
    val laneAccent = laneTheme.accent
    val item = state.currentWord

    LaunchedEffect(state.feedbackTick) {
        when (state.status) {
            ScrambleStatus.CORRECT -> {
                delay(520L)
                if (state.solvedCount >= WORDS_TO_WIN) {
                    state.completed = true
                    onPlayerWon()
                } else {
                    state.wordIndex += 1
                    state.loadCurrentWord(System.currentTimeMillis())
                }
            }
            ScrambleStatus.WRONG -> {
                delay(520L)
                state.status = ScrambleStatus.TYPING
            }
            ScrambleStatus.TYPING -> Unit
        }
    }

    fun checkComplete() {
        if (state.chosenTiles.size == item.word.length) {
            val attempt = state.chosenTiles.map { it.char }.joinToString("")
            if (attempt == item.word) {
                state.solvedCount += 1
                state.solvedLog.add("${item.word} (${item.category})")
                state.status = ScrambleStatus.CORRECT
                state.feedbackTick += 1
                onPlayTapPop()
            } else {
                state.status = ScrambleStatus.WRONG
                state.feedbackTick += 1
                onPlayGentleNudge()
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
        // Header Badge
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
                    text = "Word ${state.solvedCount + 1}/$WORDS_TO_WIN • ${item.category}",
                    style = if (isCompact) MaterialTheme.typography.labelSmall else MaterialTheme.typography.labelLarge,
                    fontWeight = FontWeight.Bold,
                    color = laneAccent,
                    modifier = Modifier.padding(horizontal = 10.dp, vertical = 4.dp)
                )
            }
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
                        Text("Word Wizard!", style = MaterialTheme.typography.titleMedium, fontWeight = FontWeight.Bold, textAlign = TextAlign.Center)
                        Text("All $WORDS_TO_WIN Words Unscrambled!", style = MaterialTheme.typography.labelLarge, color = MaterialTheme.colorScheme.onSurfaceVariant)
                    }
                }
            }
        } else {
            // Clue Card + Answer Slots
            Surface(
                shape = RoundedCornerShape(20.dp),
                color = when (state.status) {
                    ScrambleStatus.CORRECT -> Color(0xFF10B981).copy(alpha = 0.15f)
                    ScrambleStatus.WRONG -> Color(0xFFEF4444).copy(alpha = 0.14f)
                    ScrambleStatus.TYPING -> if (isDark) MaterialTheme.colorScheme.surfaceContainer else Color.White
                },
                border = BorderStroke(
                    2.dp,
                    when (state.status) {
                        ScrambleStatus.CORRECT -> Color(0xFF10B981)
                        ScrambleStatus.WRONG -> Color(0xFFEF4444)
                        ScrambleStatus.TYPING -> laneAccent.copy(alpha = 0.45f)
                    }
                ),
                modifier = Modifier
                    .fillMaxWidth()
                    .weight(0.48f)
            ) {
                Column(
                    modifier = Modifier
                        .fillMaxSize()
                        .padding(if (isCompact) 8.dp else 12.dp),
                    horizontalAlignment = Alignment.CenterHorizontally,
                    verticalArrangement = Arrangement.SpaceEvenly
                ) {
                    Text(
                        text = item.clue,
                        style = if (isCompact) MaterialTheme.typography.bodySmall else MaterialTheme.typography.bodyLarge,
                        color = MaterialTheme.colorScheme.onSurfaceVariant,
                        fontWeight = FontWeight.Bold,
                        textAlign = TextAlign.Center
                    )

                    // Answer Tray Slots
                    val slotSize = when {
                        isCompact && item.word.length >= 7 -> 34.dp
                        isCompact -> 40.dp
                        item.word.length >= 7 -> 46.dp
                        else -> 54.dp
                    }
                    Row(
                        horizontalArrangement = Arrangement.spacedBy(if (isCompact) 5.dp else 8.dp),
                        verticalAlignment = Alignment.CenterVertically
                    ) {
                        for (i in item.word.indices) {
                            val tile = state.chosenTiles.getOrNull(i)
                            Surface(
                                shape = RoundedCornerShape(12.dp),
                                color = when {
                                    tile == null -> MaterialTheme.colorScheme.surfaceVariant
                                    state.status == ScrambleStatus.CORRECT -> Color(0xFF10B981)
                                    state.status == ScrambleStatus.WRONG -> Color(0xFFEF4444)
                                    else -> laneAccent
                                },
                                border = BorderStroke(
                                    width = if (tile != null) 2.dp else 1.5.dp,
                                    color = if (tile != null) Color.White.copy(alpha = 0.5f) else laneAccent.copy(alpha = 0.4f)
                                ),
                                modifier = Modifier
                                    .size(slotSize)
                                    .clip(RoundedCornerShape(12.dp))
                                    .clickable(enabled = !isLocked && tile != null && state.status != ScrambleStatus.CORRECT) {
                                        if (tile != null) {
                                            state.chosenTiles.remove(tile)
                                            state.poolTiles.add(tile)
                                            onPlayTapPop()
                                        }
                                    }
                                    .testTag("scramble_slot_p${playerIndex}_$i")
                            ) {
                                Box(contentAlignment = Alignment.Center) {
                                    Text(
                                        text = tile?.char?.toString() ?: "",
                                        fontSize = if (isCompact) 18.sp else 24.sp,
                                        fontWeight = FontWeight.Black,
                                        color = Color.White
                                    )
                                }
                            }
                        }
                    }
                }
            }

            // Shuffled Letter Rack
            val tileSize = if (isCompact) 44.dp else 54.dp
            Box(
                modifier = Modifier
                    .fillMaxWidth()
                    .weight(0.36f),
                contentAlignment = Alignment.Center
            ) {
                FlowRow(
                    horizontalArrangement = Arrangement.spacedBy(if (isCompact) 6.dp else 10.dp, Alignment.CenterHorizontally),
                    verticalArrangement = Arrangement.spacedBy(if (isCompact) 6.dp else 10.dp)
                ) {
                    state.poolTiles.forEachIndexed { idx, tile ->
                        Surface(
                            shape = RoundedCornerShape(14.dp),
                            color = if (isDark) MaterialTheme.colorScheme.surfaceContainerHigh else Color(0xFFFFFBEB),
                            border = BorderStroke(2.dp, Color(0xFFD97706)),
                            shadowElevation = 3.dp,
                            modifier = Modifier
                                .size(tileSize)
                                .clip(RoundedCornerShape(14.dp))
                                .clickable(enabled = !isLocked && state.status != ScrambleStatus.CORRECT) {
                                    state.poolTiles.remove(tile)
                                    state.chosenTiles.add(tile)
                                    onPlayTapPop()
                                    checkComplete()
                                }
                                .testTag("scramble_tile_p${playerIndex}_$idx")
                        ) {
                            Box(contentAlignment = Alignment.Center) {
                                Text(
                                    text = tile.char.toString(),
                                    fontSize = if (isCompact) 20.sp else 26.sp,
                                    fontWeight = FontWeight.ExtraBold,
                                    color = if (isDark) Color(0xFFFDE68A) else Color(0xFF78350F)
                                )
                            }
                        }
                    }
                }
            }

            // Helper Action Row: Shuffle, Hint Next Letter, Clear
            Row(
                modifier = Modifier.fillMaxWidth(),
                horizontalArrangement = Arrangement.spacedBy(8.dp, Alignment.CenterHorizontally),
                verticalAlignment = Alignment.CenterVertically
            ) {
                FilledTonalButton(
                    onClick = {
                        state.poolTiles.shuffle()
                        onPlayTapPop()
                    },
                    enabled = !isLocked && state.poolTiles.size > 1,
                    contentPadding = PaddingValues(horizontal = 10.dp, vertical = 6.dp),
                    modifier = Modifier
                        .minimumInteractiveComponentSize()
                        .testTag("scramble_shuffle_p$playerIndex")
                ) {
                    Icon(Icons.Rounded.Shuffle, contentDescription = "Shuffle", modifier = Modifier.size(16.dp))
                }

                FilledTonalButton(
                    onClick = {
                        // Reveal the next matching letter cleanly
                        var prefixLen = 0
                        while (prefixLen < state.chosenTiles.size &&
                            state.chosenTiles[prefixLen].char == item.word[prefixLen]
                        ) {
                            prefixLen++
                        }
                        while (state.chosenTiles.size > prefixLen) {
                            val removed = state.chosenTiles.removeAt(state.chosenTiles.lastIndex)
                            state.poolTiles.add(removed)
                        }
                        if (prefixLen < item.word.length) {
                            val needed = item.word[prefixLen]
                            val found = state.poolTiles.firstOrNull { it.char == needed }
                            if (found != null) {
                                state.poolTiles.remove(found)
                                state.chosenTiles.add(found)
                                onPlayTapPop()
                                checkComplete()
                            }
                        }
                    },
                    enabled = !isLocked && state.status != ScrambleStatus.CORRECT,
                    contentPadding = PaddingValues(horizontal = 12.dp, vertical = 6.dp),
                    modifier = Modifier
                        .minimumInteractiveComponentSize()
                        .testTag("scramble_hint_p$playerIndex")
                ) {
                    Icon(Icons.Rounded.Lightbulb, contentDescription = "Hint letter", modifier = Modifier.size(16.dp))
                    Spacer(modifier = Modifier.width(4.dp))
                    Text("Hint", style = MaterialTheme.typography.labelLarge)
                }

                FilledTonalButton(
                    onClick = {
                        if (state.chosenTiles.isNotEmpty()) {
                            val last = state.chosenTiles.removeAt(state.chosenTiles.lastIndex)
                            state.poolTiles.add(last)
                            onPlayTapPop()
                        }
                    },
                    enabled = !isLocked && state.chosenTiles.isNotEmpty() && state.status != ScrambleStatus.CORRECT,
                    contentPadding = PaddingValues(horizontal = 10.dp, vertical = 6.dp),
                    modifier = Modifier
                        .minimumInteractiveComponentSize()
                        .testTag("scramble_back_p$playerIndex")
                ) {
                    Icon(Icons.Rounded.Backspace, contentDescription = "Undo letter", modifier = Modifier.size(16.dp))
                }
            }
        }
    }
}

private fun renderScrambleBitmap(
    playerName: String,
    state: ScramblePlayerState,
    accentColor: Color,
    tierLabel: String
): Bitmap {
    val bmp = Bitmap.createBitmap(640, 800, Bitmap.Config.ARGB_8888)
    val c = AndroidCanvas(bmp)
    c.drawColor(AndroidColor.WHITE)

    val headerPaint = AndroidPaint(AndroidPaint.ANTI_ALIAS_FLAG).apply { color = accentColor.toArgb() }
    c.drawRoundRect(AndroidRectF(32f, 32f, 608f, 158f), 28f, 28f, headerPaint)

    val titlePaint = AndroidPaint(AndroidPaint.ANTI_ALIAS_FLAG).apply {
        color = AndroidColor.WHITE
        textSize = 36f
        isFakeBoldText = true
    }
    c.drawText("Word Scramble ($tierLabel)", 56f, 88f, titlePaint)
    titlePaint.textSize = 24f
    titlePaint.isFakeBoldText = false
    c.drawText("$playerName • ${state.solvedCount}/$WORDS_TO_WIN Words Unscrambled", 56f, 134f, titlePaint)

    val rowBg = AndroidPaint(AndroidPaint.ANTI_ALIAS_FLAG).apply { color = AndroidColor.parseColor("#FEF3C7") }
    val rowText = AndroidPaint(AndroidPaint.ANTI_ALIAS_FLAG).apply {
        color = AndroidColor.parseColor("#78350F")
        textSize = 28f
        isFakeBoldText = true
    }
    var y = 230f
    state.solvedLog.take(7).forEach { line ->
        c.drawRoundRect(AndroidRectF(48f, y - 38f, 592f, y + 18f), 16f, 16f, rowBg)
        c.drawText("✓  $line", 72f, y, rowText)
        y += 74f
    }
    return bmp
}
