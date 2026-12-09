package com.example.game.wordsearch

import android.graphics.Bitmap
import android.graphics.Canvas as AndroidCanvas
import android.graphics.Color as AndroidColor
import android.graphics.Paint as AndroidPaint
import android.graphics.RectF as AndroidRectF
import androidx.activity.compose.BackHandler
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.gestures.detectDragGestures
import androidx.compose.foundation.gestures.detectTapGestures
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.BoxWithConstraints
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.ExperimentalLayoutApi
import androidx.compose.foundation.layout.FlowRow
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.aspectRatio
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.CheckCircle
import androidx.compose.material.icons.rounded.Lightbulb
import androidx.compose.material.icons.rounded.RestartAlt
import androidx.compose.material.icons.rounded.SaveAlt
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.FilledTonalButton
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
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
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.StrokeCap
import androidx.compose.ui.graphics.toArgb
import androidx.compose.ui.input.pointer.pointerInput
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.text.style.TextDecoration
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.example.multiplayer.MultiplayerSplitStage
import com.example.ui.components.WinnerCelebrationOverlay
import com.example.ui.theme.LocalIsDarkStudio
import com.example.ui.theme.PlayerLaneTheme
import com.example.viewmodel.DrawableUiState
import kotlinx.coroutines.delay
import kotlin.math.abs
import kotlin.math.max
import kotlin.math.min
import kotlin.math.roundToInt
import kotlin.math.sign
import kotlin.random.Random

private enum class WordSearchTier(
    val label: String,
    val gridSize: Int,
    val wordCount: Int,
    val allowDiagonal: Boolean
) {
    EASY("G1–2 (6×6)", 6, 4, false),
    MEDIUM("G3–4 (7×7)", 7, 5, true),
    CHALLENGE("G5 (8×8)", 8, 6, true)
}

private data class WordThemePack(
    val themeName: String,
    val words: List<String>
)

private val CLASSROOM_WORD_PACKS = listOf(
    WordThemePack("Animals", listOf("TIGER", "PANDA", "WHALE", "ZEBRA", "EAGLE", "OTTER", "KOALA", "SHARK", "FROG", "BEAR")),
    WordThemePack("Space", listOf("EARTH", "ORBIT", "COMET", "VENUS", "SOLAR", "MOON", "STAR", "MARS", "ASTRO", "RING")),
    WordThemePack("Nature", listOf("RIVER", "CLOUD", "STORM", "PLANT", "FOREST", "CORAL", "LEAF", "RAIN", "SEED", "HILL")),
    WordThemePack("School", listOf("BOOKS", "GLOBE", "CHALK", "PAINT", "RULER", "GRAPH", "MATH", "READ", "QUIZ", "NOTE")),
    WordThemePack("Ocean", listOf("SHELL", "WAVES", "SQUID", "CRAB", "KELP", "SEAL", "REEF", "TIDE", "FISH", "BOAT")),
    WordThemePack("World", listOf("JAPAN", "EGYPT", "INDIA", "ITALY", "KENYA", "PERU", "SPAIN", "CHINA", "ALPS", "NILE"))
)

private data class GridCell(val row: Int, val col: Int)

private data class PlacedWord(
    val word: String,
    val start: GridCell,
    val end: GridCell,
    val cells: List<GridCell>,
    val highlightColor: Color
)

private data class WordSearchBoard(
    val themeName: String,
    val gridSize: Int,
    val letters: List<List<Char>>,
    val placedWords: List<PlacedWord>
)

private val WORD_HIGHLIGHT_PALETTE = listOf(
    Color(0xFF3B82F6),
    Color(0xFF10B981),
    Color(0xFFF59E0B),
    Color(0xFFEC4899),
    Color(0xFF8B5CF6),
    Color(0xFF06B6D4)
)

private fun buildWordSearchBoard(tier: WordSearchTier, seed: Long): WordSearchBoard {
    val rng = Random(seed)
    val pack = CLASSROOM_WORD_PACKS[abs(seed.toInt()) % CLASSROOM_WORD_PACKS.size]
    val size = tier.gridSize
    val grid = Array(size) { CharArray(size) { '\u0000' } }
    val candidates = pack.words
        .filter { it.length <= size }
        .shuffled(rng)

    val directions = buildList {
        add(0 to 1)   // Left -> Right
        add(1 to 0)   // Top -> Bottom
        if (tier.allowDiagonal) {
            add(1 to 1)   // Diagonal down-right
            add(-1 to 1)  // Diagonal up-right
        }
    }

    val placed = mutableListOf<PlacedWord>()

    for (word in candidates) {
        if (placed.size >= tier.wordCount) break
        var didPlace = false
        val shuffledDirs = directions.shuffled(rng)
        for (attempt in 0 until 60) {
            val (dr, dc) = shuffledDirs[attempt % shuffledDirs.size]
            val minR = if (dr < 0) word.length - 1 else 0
            val maxR = if (dr > 0) size - word.length else size - 1
            val minC = if (dc < 0) word.length - 1 else 0
            val maxC = if (dc > 0) size - word.length else size - 1
            if (minR > maxR || minC > maxC) continue

            val startR = rng.nextInt(minR, maxR + 1)
            val startC = rng.nextInt(minC, maxC + 1)

            var fits = true
            for (k in word.indices) {
                val r = startR + dr * k
                val c = startC + dc * k
                val existing = grid[r][c]
                if (existing != '\u0000' && existing != word[k]) {
                    fits = false
                    break
                }
            }
            if (fits) {
                val cells = mutableListOf<GridCell>()
                for (k in word.indices) {
                    val r = startR + dr * k
                    val c = startC + dc * k
                    grid[r][c] = word[k]
                    cells.add(GridCell(r, c))
                }
                placed.add(
                    PlacedWord(
                        word = word,
                        start = cells.first(),
                        end = cells.last(),
                        cells = cells,
                        highlightColor = WORD_HIGHLIGHT_PALETTE[placed.size % WORD_HIGHLIGHT_PALETTE.size]
                    )
                )
                didPlace = true
                break
            }
        }
        if (!didPlace) continue
    }

    // Fill blank cells with common friendly classroom alphabet letters
    val fillerLetters = "AEIOURSTLNMDCPBGHKFWY"
    for (r in 0 until size) {
        for (c in 0 until size) {
            if (grid[r][c] == '\u0000') {
                grid[r][c] = fillerLetters[rng.nextInt(fillerLetters.length)]
            }
        }
    }

    return WordSearchBoard(
        themeName = pack.themeName,
        gridSize = size,
        letters = grid.map { it.toList() },
        placedWords = placed
    )
}

private fun computeLineCells(start: GridCell, end: GridCell): List<GridCell> {
    val dr = end.row - start.row
    val dc = end.col - start.col
    if (dr == 0 && dc == 0) return listOf(start)

    // Snap drag angle cleanly to horizontal, vertical, or 45-degree diagonal
    val absR = abs(dr)
    val absC = abs(dc)
    val stepR: Int
    val stepC: Int
    val steps: Int

    when {
        absR == 0 || absC > absR * 2 -> {
            stepR = 0
            stepC = dc.sign
            steps = absC
        }
        absC == 0 || absR > absC * 2 -> {
            stepR = dr.sign
            stepC = 0
            steps = absR
        }
        else -> {
            stepR = dr.sign
            stepC = dc.sign
            steps = min(absR, absC)
        }
    }

    return List(steps + 1) { k ->
        GridCell(start.row + stepR * k, start.col + stepC * k)
    }
}

private class WordSearchPlayerState(val board: WordSearchBoard) {
    val foundWords = mutableStateListOf<String>()
    var dragStartCell by mutableStateOf<GridCell?>(null)
    var dragCurrentCell by mutableStateOf<GridCell?>(null)
    var tappedAnchorCell by mutableStateOf<GridCell?>(null)
    var hintCell by mutableStateOf<GridCell?>(null)
    var hintTick by mutableIntStateOf(0)
    var completed by mutableStateOf(false)

    fun progressPercent(): Int {
        val total = max(1, board.placedWords.size)
        return ((foundWords.size.toFloat() / total.toFloat()) * 100f).toInt().coerceIn(0, 100)
    }

    fun activeLineCells(): List<GridCell> {
        val s = dragStartCell ?: return emptyList()
        val e = dragCurrentCell ?: s
        return computeLineCells(s, e)
    }

    fun tryMatchCells(cells: List<GridCell>): PlacedWord? {
        if (cells.size < 2) return null
        val forward = cells.map { board.letters[it.row][it.col] }.joinToString("")
        val backward = forward.reversed()
        val matched = board.placedWords.firstOrNull { pw ->
            pw.word !in foundWords && (pw.word == forward || pw.word == backward) &&
                (pw.cells == cells || pw.cells == cells.reversed())
        }
        if (matched != null) {
            foundWords.add(matched.word)
            hintCell = null
            if (foundWords.size >= board.placedWords.size) {
                completed = true
            }
        }
        return matched
    }
}

@Composable
fun WordSearchStageScreen(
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

    var tier by remember { mutableStateOf(WordSearchTier.EASY) }
    var roundSeed by remember { mutableLongStateOf(System.currentTimeMillis()) }

    val sharedBoard = remember(tier, roundSeed) {
        buildWordSearchBoard(tier, roundSeed)
    }

    val playerStates = remember(tier, roundSeed) {
        List(4) { WordSearchPlayerState(sharedBoard) }
    }

    val latestPlayerCount by rememberUpdatedState(uiState.playerCount)
    val latestPlayerNames by rememberUpdatedState(uiState.playerNames)
    val latestStates by rememberUpdatedState(playerStates)

    val bitmapAccents = remember {
        listOf(Color(0xFF2563EB), Color(0xFFEC4899), Color(0xFF10B981), Color(0xFFF97316))
    }

    fun captureAllBitmaps(): List<Bitmap> =
        (0 until latestPlayerCount).map { idx ->
            renderWordSearchBitmap(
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
            sessionSubtitle = "${sharedBoard.themeName} • Swipe or tap Start→End to highlight all ${sharedBoard.placedWords.size} words!",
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
                WordSearchTier.entries.forEach { option ->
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
                        modifier = Modifier.testTag("wordsearch_tier_${option.name.lowercase()}")
                    ) {
                        Text(option.label, style = MaterialTheme.typography.labelLarge)
                    }
                }

                FilledTonalButton(
                    onClick = {
                        playerStates.forEach { st ->
                            val nextUnfound = st.board.placedWords.firstOrNull { it.word !in st.foundWords }
                            if (nextUnfound != null) {
                                st.hintCell = nextUnfound.start
                                st.hintTick += 1
                            }
                        }
                        onPlayTapPop()
                    },
                    contentPadding = PaddingValues(horizontal = 10.dp, vertical = 4.dp),
                    modifier = Modifier.testTag("wordsearch_hint_button")
                ) {
                    Icon(Icons.Rounded.Lightbulb, contentDescription = "Hint", modifier = Modifier.size(16.dp))
                    Spacer(modifier = Modifier.width(4.dp))
                    Text("Hint", style = MaterialTheme.typography.labelLarge)
                }

                Button(
                    onClick = { onSaveArtworks("Word Search (${sharedBoard.themeName})", captureAllBitmaps()) },
                    shape = RoundedCornerShape(50),
                    contentPadding = PaddingValues(horizontal = 12.dp, vertical = 6.dp),
                    modifier = Modifier.testTag("wordsearch_save_button")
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
                    modifier = Modifier.testTag("wordsearch_new_board_button")
                ) {
                    Icon(Icons.Rounded.RestartAlt, contentDescription = "New puzzle", modifier = Modifier.size(18.dp))
                }
            }
        ) { playerIndex, laneTheme, laneModifier ->
            WordSearchLane(
                playerIndex = playerIndex,
                isCompact = uiState.playerCount >= 3,
                laneTheme = laneTheme,
                state = playerStates[playerIndex],
                isLocked = uiState.isBoardLocked,
                onPlayTapPop = onPlayTapPop,
                onPlayGentleNudge = onPlayGentleNudge,
                onPlayerWon = {
                    if (uiState.winnerCelebration?.isVisible != true) {
                        onTriggerWinner(playerIndex, "Word Search (${sharedBoard.themeName})")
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
private fun WordSearchLane(
    playerIndex: Int,
    isCompact: Boolean,
    laneTheme: PlayerLaneTheme,
    state: WordSearchPlayerState,
    isLocked: Boolean,
    onPlayTapPop: () -> Unit,
    onPlayGentleNudge: () -> Unit,
    onPlayerWon: () -> Unit,
    modifier: Modifier = Modifier
) {
    val isDark = LocalIsDarkStudio.current
    val laneAccent = laneTheme.accent
    val board = state.board

    LaunchedEffect(state.hintTick) {
        if (state.hintCell != null) {
            delay(2500L)
            state.hintCell = null
        }
    }

    Column(
        modifier = modifier
            .fillMaxSize()
            .padding(if (isCompact) 6.dp else 12.dp),
        horizontalAlignment = Alignment.CenterHorizontally,
        verticalArrangement = Arrangement.spacedBy(if (isCompact) 6.dp else 10.dp)
    ) {
        // Word Bank Chips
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
                    text = "${board.themeName} • ${state.foundWords.size}/${board.placedWords.size}",
                    style = if (isCompact) MaterialTheme.typography.labelSmall else MaterialTheme.typography.labelLarge,
                    fontWeight = FontWeight.Bold,
                    color = laneAccent,
                    modifier = Modifier.padding(horizontal = 10.dp, vertical = 4.dp)
                )
            }
            if (state.tappedAnchorCell != null) {
                Text(
                    text = "Tap end letter",
                    style = MaterialTheme.typography.labelSmall,
                    color = MaterialTheme.colorScheme.secondary,
                    fontWeight = FontWeight.Bold
                )
            }
        }

        FlowRow(
            modifier = Modifier.fillMaxWidth(),
            horizontalArrangement = Arrangement.spacedBy(6.dp, Alignment.CenterHorizontally),
            verticalArrangement = Arrangement.spacedBy(5.dp)
        ) {
            board.placedWords.forEach { pw ->
                val isFound = pw.word in state.foundWords
                Surface(
                    shape = RoundedCornerShape(50),
                    color = if (isFound) pw.highlightColor.copy(alpha = 0.22f)
                    else if (isDark) MaterialTheme.colorScheme.surfaceContainer else Color.White,
                    border = BorderStroke(
                        width = if (isFound) 1.5.dp else 1.dp,
                        color = if (isFound) pw.highlightColor else MaterialTheme.colorScheme.outlineVariant
                    )
                ) {
                    Row(
                        modifier = Modifier.padding(horizontal = if (isCompact) 8.dp else 10.dp, vertical = 4.dp),
                        verticalAlignment = Alignment.CenterVertically,
                        horizontalArrangement = Arrangement.spacedBy(4.dp)
                    ) {
                        if (isFound) {
                            Icon(
                                Icons.Rounded.CheckCircle,
                                contentDescription = null,
                                tint = pw.highlightColor,
                                modifier = Modifier.size(13.dp)
                            )
                        }
                        Text(
                            text = pw.word,
                            style = if (isCompact) MaterialTheme.typography.labelSmall else MaterialTheme.typography.labelMedium,
                            fontWeight = FontWeight.ExtraBold,
                            textDecoration = if (isFound) TextDecoration.LineThrough else TextDecoration.None,
                            color = if (isFound) pw.highlightColor else MaterialTheme.colorScheme.onSurface
                        )
                    }
                }
            }
        }

        // Interactive Letter Grid
        BoxWithConstraints(
            modifier = Modifier
                .weight(1f)
                .fillMaxWidth(),
            contentAlignment = Alignment.Center
        ) {
            val gridSide = minOf(maxWidth, maxHeight)
            Surface(
                shape = RoundedCornerShape(18.dp),
                color = if (isDark) MaterialTheme.colorScheme.surfaceContainer else Color.White,
                border = BorderStroke(2.dp, laneAccent.copy(alpha = 0.45f)),
                shadowElevation = 3.dp,
                modifier = Modifier
                    .size(gridSide)
                    .aspectRatio(1f)
                    .testTag("wordsearch_grid_p$playerIndex")
            ) {
                val n = board.gridSize
                Box(
                    modifier = Modifier
                        .fillMaxSize()
                        .padding(6.dp)
                        .pointerInput(board, isLocked, state.completed) {
                            if (isLocked || state.completed) return@pointerInput
                            detectTapGestures { offset ->
                                val cellW = size.width.toFloat() / n
                                val cellH = size.height.toFloat() / n
                                val col = (offset.x / cellW).toInt().coerceIn(0, n - 1)
                                val row = (offset.y / cellH).toInt().coerceIn(0, n - 1)
                                val tapped = GridCell(row, col)
                                val anchor = state.tappedAnchorCell
                                if (anchor == null) {
                                    state.tappedAnchorCell = tapped
                                    onPlayTapPop()
                                } else if (anchor == tapped) {
                                    state.tappedAnchorCell = null
                                } else {
                                    val line = computeLineCells(anchor, tapped)
                                    val hit = state.tryMatchCells(line)
                                    state.tappedAnchorCell = null
                                    if (hit != null) {
                                        onPlayTapPop()
                                        if (state.completed) onPlayerWon()
                                    } else {
                                        onPlayGentleNudge()
                                    }
                                }
                            }
                        }
                        .pointerInput(board, isLocked, state.completed) {
                            if (isLocked || state.completed) return@pointerInput
                            detectDragGestures(
                                onDragStart = { startOffset ->
                                    val cellW = size.width.toFloat() / n
                                    val cellH = size.height.toFloat() / n
                                    val col = (startOffset.x / cellW).toInt().coerceIn(0, n - 1)
                                    val row = (startOffset.y / cellH).toInt().coerceIn(0, n - 1)
                                    state.tappedAnchorCell = null
                                    state.dragStartCell = GridCell(row, col)
                                    state.dragCurrentCell = GridCell(row, col)
                                },
                                onDrag = { change, _ ->
                                    change.consume()
                                    val cellW = size.width.toFloat() / n
                                    val cellH = size.height.toFloat() / n
                                    val col = (change.position.x / cellW).toInt().coerceIn(0, n - 1)
                                    val row = (change.position.y / cellH).toInt().coerceIn(0, n - 1)
                                    state.dragCurrentCell = GridCell(row, col)
                                },
                                onDragEnd = {
                                    val line = state.activeLineCells()
                                    state.dragStartCell = null
                                    state.dragCurrentCell = null
                                    if (line.size >= 2) {
                                        val hit = state.tryMatchCells(line)
                                        if (hit != null) {
                                            onPlayTapPop()
                                            if (state.completed) onPlayerWon()
                                        } else {
                                            onPlayGentleNudge()
                                        }
                                    }
                                },
                                onDragCancel = {
                                    state.dragStartCell = null
                                    state.dragCurrentCell = null
                                }
                            )
                        }
                ) {
                    val activeCells = state.activeLineCells()
                    val activeCellSet = remember(activeCells) { activeCells.toSet() }

                    // Highlighter Ribbon Canvas behind letters
                    Canvas(modifier = Modifier.fillMaxSize()) {
                        val cellW = size.width / n
                        val cellH = size.height / n
                        val strokeW = minOf(cellW, cellH) * 0.72f

                        fun centerOf(cell: GridCell) = Offset(
                            x = (cell.col + 0.5f) * cellW,
                            y = (cell.row + 0.5f) * cellH
                        )

                        // Subtle grid lines
                        val gridLineColor = if (isDark) Color.White.copy(alpha = 0.08f) else Color(0xFFE2E8F0)
                        for (i in 1 until n) {
                            drawLine(gridLineColor, Offset(i * cellW, 0f), Offset(i * cellW, size.height), strokeWidth = 1.5f)
                            drawLine(gridLineColor, Offset(0f, i * cellH), Offset(size.width, i * cellH), strokeWidth = 1.5f)
                        }

                        // Found word highlight pills
                        board.placedWords.forEach { pw ->
                            if (pw.word in state.foundWords) {
                                drawLine(
                                    color = pw.highlightColor.copy(alpha = 0.30f),
                                    start = centerOf(pw.start),
                                    end = centerOf(pw.end),
                                    strokeWidth = strokeW,
                                    cap = StrokeCap.Round
                                )
                            }
                        }

                        // Hint pulse circle
                        state.hintCell?.let { hc ->
                            drawCircle(
                                color = Color(0xFFF59E0B).copy(alpha = 0.38f),
                                radius = minOf(cellW, cellH) * 0.44f,
                                center = centerOf(hc)
                            )
                        }

                        // Tap anchor circle
                        state.tappedAnchorCell?.let { ac ->
                            drawCircle(
                                color = laneAccent.copy(alpha = 0.34f),
                                radius = minOf(cellW, cellH) * 0.42f,
                                center = centerOf(ac)
                            )
                        }

                        // Active drag highlight pill
                        if (activeCells.isNotEmpty()) {
                            drawLine(
                                color = laneAccent.copy(alpha = 0.38f),
                                start = centerOf(activeCells.first()),
                                end = centerOf(activeCells.last()),
                                strokeWidth = strokeW,
                                cap = StrokeCap.Round
                            )
                        }
                    }

                    // Crisp Letters Overlay
                    val letterSp = when {
                        isCompact && n >= 8 -> 12.sp
                        isCompact && n == 7 -> 14.sp
                        isCompact -> 16.sp
                        n >= 8 -> 18.sp
                        n == 7 -> 21.sp
                        else -> 24.sp
                    }
                    Column(modifier = Modifier.fillMaxSize()) {
                        for (r in 0 until n) {
                            Row(
                                modifier = Modifier
                                    .fillMaxWidth()
                                    .weight(1f)
                            ) {
                                for (c in 0 until n) {
                                    val cell = GridCell(r, c)
                                    val isHighlighted = cell in activeCellSet || cell == state.tappedAnchorCell
                                    Box(
                                        modifier = Modifier
                                            .weight(1f)
                                            .fillMaxSize(),
                                        contentAlignment = Alignment.Center
                                    ) {
                                        Text(
                                            text = board.letters[r][c].toString(),
                                            fontSize = letterSp,
                                            fontWeight = if (isHighlighted) FontWeight.Black else FontWeight.ExtraBold,
                                            color = if (isHighlighted) laneAccent else MaterialTheme.colorScheme.onSurface,
                                            textAlign = TextAlign.Center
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

private fun renderWordSearchBitmap(
    playerName: String,
    state: WordSearchPlayerState,
    accentColor: Color
): Bitmap {
    val bmp = Bitmap.createBitmap(640, 800, Bitmap.Config.ARGB_8888)
    val c = AndroidCanvas(bmp)
    c.drawColor(AndroidColor.WHITE)

    val headerPaint = AndroidPaint(AndroidPaint.ANTI_ALIAS_FLAG).apply { color = accentColor.toArgb() }
    c.drawRoundRect(AndroidRectF(32f, 32f, 608f, 152f), 26f, 26f, headerPaint)

    val titlePaint = AndroidPaint(AndroidPaint.ANTI_ALIAS_FLAG).apply {
        color = AndroidColor.WHITE
        textSize = 36f
        isFakeBoldText = true
    }
    c.drawText("Word Search: ${state.board.themeName}", 56f, 88f, titlePaint)
    titlePaint.textSize = 24f
    titlePaint.isFakeBoldText = false
    c.drawText("$playerName • Found ${state.foundWords.size}/${state.board.placedWords.size} words", 56f, 130f, titlePaint)

    val n = state.board.gridSize
    val left = 70f
    val top = 190f
    val gridSizePx = 500f
    val cellPx = gridSizePx / n

    // Highlight found words
    state.board.placedWords.forEach { pw ->
        if (pw.word in state.foundWords) {
            val hl = AndroidPaint(AndroidPaint.ANTI_ALIAS_FLAG).apply {
                color = pw.highlightColor.copy(alpha = 0.35f).toArgb()
                strokeWidth = cellPx * 0.68f
                strokeCap = AndroidPaint.Cap.ROUND
            }
            c.drawLine(
                left + (pw.start.col + 0.5f) * cellPx,
                top + (pw.start.row + 0.5f) * cellPx,
                left + (pw.end.col + 0.5f) * cellPx,
                top + (pw.end.row + 0.5f) * cellPx,
                hl
            )
        }
    }

    val letterPaint = AndroidPaint(AndroidPaint.ANTI_ALIAS_FLAG).apply {
        color = AndroidColor.parseColor("#0F172A")
        textSize = (cellPx * 0.55f).roundToInt().toFloat()
        isFakeBoldText = true
        textAlign = AndroidPaint.Align.CENTER
    }
    for (r in 0 until n) {
        for (col in 0 until n) {
            val cx = left + (col + 0.5f) * cellPx
            val cy = top + (r + 0.68f) * cellPx
            c.drawText(state.board.letters[r][col].toString(), cx, cy, letterPaint)
        }
    }
    return bmp
}
