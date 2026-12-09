package com.example.game.patternquest

import android.graphics.Bitmap
import android.graphics.Canvas as AndroidCanvas
import android.graphics.Color as AndroidColor
import android.graphics.Paint as AndroidPaint
import android.graphics.RectF as AndroidRectF
import androidx.activity.compose.BackHandler
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.Canvas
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
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.CheckCircle
import androidx.compose.material.icons.rounded.QuestionMark
import androidx.compose.material.icons.rounded.RestartAlt
import androidx.compose.material.icons.rounded.SaveAlt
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
import androidx.compose.ui.graphics.drawscope.DrawScope
import androidx.compose.ui.graphics.toArgb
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
import kotlin.math.cos
import kotlin.math.sin
import kotlin.random.Random

private enum class PatternLevel(val label: String) {
    STARTER("Starter"),
    GENIUS("Genius")
}

private enum class PatternShape { CIRCLE, SQUARE, TRIANGLE, DIAMOND, STAR, HEXAGON }

private val PATTERN_COLORS = listOf(
    Color(0xFFEF4444), // Red
    Color(0xFF2563EB), // Blue
    Color(0xFF10B981), // Green
    Color(0xFFF59E0B), // Amber
    Color(0xFF7C3AED), // Purple
    Color(0xFFEC4899)  // Pink
)

private data class PatternToken(
    val shape: PatternShape,
    val color: Color,
    val count: Int = 1
)

private data class PatternRound(
    val ruleLabel: String,
    val sequence: List<PatternToken>,
    val answer: PatternToken,
    val choices: List<PatternToken>
)

private const val PATTERN_ROUNDS_TO_WIN = 6

private fun generatePatternRounds(level: PatternLevel, seed: Long): List<PatternRound> {
    val rng = Random(seed)
    return List(PATTERN_ROUNDS_TO_WIN) { roundIdx ->
        val shapes = PatternShape.entries.shuffled(rng)
        val colors = PATTERN_COLORS.shuffled(rng)

        val (ruleLabel, seq, ans) = when (level) {
            PatternLevel.STARTER -> {
                when (roundIdx % 3) {
                    0 -> {
                        // A B A B A ?
                        val a = PatternToken(shapes[0], colors[0])
                        val b = PatternToken(shapes[1], colors[1])
                        Triple("AB Pattern", listOf(a, b, a, b, a), b)
                    }
                    1 -> {
                        // A B C A B ?
                        val a = PatternToken(shapes[0], colors[0])
                        val b = PatternToken(shapes[1], colors[1])
                        val c = PatternToken(shapes[2], colors[2])
                        Triple("ABC Pattern", listOf(a, b, c, a, b), c)
                    }
                    else -> {
                        // A A B A A ?
                        val a = PatternToken(shapes[0], colors[0])
                        val b = PatternToken(shapes[1], colors[1])
                        Triple("AAB Pattern", listOf(a, a, b, a, a), b)
                    }
                }
            }
            PatternLevel.GENIUS -> {
                when (roundIdx % 3) {
                    0 -> {
                        // Independent Shape AB + Color ABC!
                        val seqTokens = (0 until 5).map { i ->
                            PatternToken(shapes[i % 2], colors[i % 3])
                        }
                        val nextAns = PatternToken(shapes[5 % 2], colors[5 % 3])
                        Triple("Dual Rule", seqTokens, nextAns)
                    }
                    1 -> {
                        // Growing Count 1, 2, 3, 1, 2, ?
                        val sh = shapes[0]
                        val seqTokens = (0 until 5).map { i ->
                            PatternToken(sh, colors[i % 3], count = (i % 3) + 1)
                        }
                        val nextAns = PatternToken(sh, colors[5 % 3], count = (5 % 3) + 1)
                        Triple("Count Pattern", seqTokens, nextAns)
                    }
                    else -> {
                        // A B B A B ?
                        val a = PatternToken(shapes[0], colors[0], count = 2)
                        val b = PatternToken(shapes[1], colors[1], count = 1)
                        Triple("ABB Pattern", listOf(a, b, b, a, b), b)
                    }
                }
            }
        }

        val choiceSet = linkedSetOf(ans)
        var guard = 0
        while (choiceSet.size < 4 && guard < 40) {
            guard++
            val distractor = PatternToken(
                shape = shapes[rng.nextInt(4)],
                color = colors[rng.nextInt(4)],
                count = if (level == PatternLevel.GENIUS && ans.count > 1 || seq.any { it.count > 1 }) rng.nextInt(1, 4) else 1
            )
            choiceSet.add(distractor)
        }
        PatternRound(
            ruleLabel = ruleLabel,
            sequence = seq,
            answer = ans,
            choices = choiceSet.toList().shuffled(rng)
        )
    }
}

private class PatternPlayerState(val rounds: List<PatternRound>) {
    var solvedCount by mutableIntStateOf(0)
    var wrongChoiceIdx by mutableIntStateOf(-1)
    var solvedFlash by mutableStateOf(false)
    var feedbackTick by mutableIntStateOf(0)
    var completed by mutableStateOf(false)

    val currentRound: PatternRound
        get() = rounds[solvedCount.coerceIn(0, rounds.lastIndex)]

    fun progressPercent(): Int =
        ((solvedCount.toFloat() / PATTERN_ROUNDS_TO_WIN.toFloat()) * 100f).toInt().coerceIn(0, 100)
}

@Composable
fun PatternQuestStageScreen(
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

    var level by remember { mutableStateOf(PatternLevel.STARTER) }
    var roundSeed by remember { mutableLongStateOf(System.currentTimeMillis()) }

    val sharedRounds = remember(level, roundSeed) {
        generatePatternRounds(level, roundSeed)
    }

    val playerStates = remember(level, roundSeed) {
        List(4) { PatternPlayerState(sharedRounds) }
    }

    val latestPlayerCount by rememberUpdatedState(uiState.playerCount)
    val latestPlayerNames by rememberUpdatedState(uiState.playerNames)
    val latestStates by rememberUpdatedState(playerStates)

    val bitmapAccents = remember {
        listOf(Color(0xFF2563EB), Color(0xFFEC4899), Color(0xFF10B981), Color(0xFFF97316))
    }

    fun captureAllBitmaps(): List<Bitmap> =
        (0 until latestPlayerCount).map { idx ->
            renderPatternCardBitmap(
                playerName = latestPlayerNames.getOrNull(idx) ?: "Player ${idx + 1}",
                state = latestStates[idx],
                accentColor = bitmapAccents[idx % bitmapAccents.size],
                levelLabel = level.label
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
            sessionSubtitle = "${level.label} • Complete $PATTERN_ROUNDS_TO_WIN Visual Sequences",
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
                PatternLevel.entries.forEach { option ->
                    val selected = level == option
                    FilledTonalButton(
                        onClick = {
                            level = option
                            roundSeed = System.currentTimeMillis()
                            onDismissWinnerCelebration()
                        },
                        colors = ButtonDefaults.filledTonalButtonColors(
                            containerColor = if (selected) MaterialTheme.colorScheme.primary else MaterialTheme.colorScheme.surfaceVariant,
                            contentColor = if (selected) Color.White else MaterialTheme.colorScheme.onSurfaceVariant
                        ),
                        contentPadding = PaddingValues(horizontal = 10.dp, vertical = 4.dp),
                        modifier = Modifier.testTag("pattern_level_${option.name.lowercase()}")
                    ) {
                        Text(option.label, style = MaterialTheme.typography.labelLarge)
                    }
                }

                Button(
                    onClick = { onSaveArtworks("Pattern Quest (${level.label})", captureAllBitmaps()) },
                    shape = RoundedCornerShape(50),
                    contentPadding = PaddingValues(horizontal = 12.dp, vertical = 6.dp),
                    modifier = Modifier.testTag("pattern_save_button")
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
                    modifier = Modifier.testTag("pattern_new_round_button")
                ) {
                    Icon(Icons.Rounded.RestartAlt, contentDescription = "New patterns", modifier = Modifier.size(18.dp))
                }
            }
        ) { playerIndex, laneTheme, laneModifier ->
            PatternQuestLane(
                playerIndex = playerIndex,
                isCompact = uiState.playerCount >= 3,
                laneTheme = laneTheme,
                state = playerStates[playerIndex],
                isLocked = uiState.isBoardLocked,
                onPlayTapPop = onPlayTapPop,
                onPlayGentleNudge = onPlayGentleNudge,
                onPlayerWon = {
                    if (uiState.winnerCelebration?.isVisible != true) {
                        onTriggerWinner(playerIndex, "Pattern Quest (${level.label})")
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
private fun PatternQuestLane(
    playerIndex: Int,
    isCompact: Boolean,
    laneTheme: PlayerLaneTheme,
    state: PatternPlayerState,
    isLocked: Boolean,
    onPlayTapPop: () -> Unit,
    onPlayGentleNudge: () -> Unit,
    onPlayerWon: () -> Unit,
    modifier: Modifier = Modifier
) {
    val isDark = LocalIsDarkStudio.current
    val laneAccent = laneTheme.accent
    val round = state.currentRound

    LaunchedEffect(state.feedbackTick) {
        if (state.wrongChoiceIdx >= 0) {
            delay(360L)
            state.wrongChoiceIdx = -1
        }
        if (state.solvedFlash) {
            delay(460L)
            state.solvedFlash = false
            if (state.solvedCount + 1 >= PATTERN_ROUNDS_TO_WIN) {
                state.solvedCount = PATTERN_ROUNDS_TO_WIN
                state.completed = true
                onPlayerWon()
            } else {
                state.solvedCount += 1
            }
        }
    }

    Column(
        modifier = modifier
            .fillMaxSize()
            .padding(if (isCompact) 8.dp else 14.dp),
        horizontalAlignment = Alignment.CenterHorizontally,
        verticalArrangement = Arrangement.spacedBy(if (isCompact) 8.dp else 14.dp)
    ) {
        // Status header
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
                    text = "Quest ${(state.solvedCount + 1).coerceAtMost(PATTERN_ROUNDS_TO_WIN)}/$PATTERN_ROUNDS_TO_WIN",
                    style = if (isCompact) MaterialTheme.typography.labelSmall else MaterialTheme.typography.labelLarge,
                    fontWeight = FontWeight.Bold,
                    color = laneAccent,
                    modifier = Modifier.padding(horizontal = 10.dp, vertical = 4.dp)
                )
            }

            Text(
                text = round.ruleLabel,
                style = MaterialTheme.typography.labelMedium,
                fontWeight = FontWeight.SemiBold,
                color = MaterialTheme.colorScheme.onSurfaceVariant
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
                        Text("Pattern Master!", style = MaterialTheme.typography.titleMedium, fontWeight = FontWeight.Bold, textAlign = TextAlign.Center)
                        Text("All $PATTERN_ROUNDS_TO_WIN puzzles solved!", style = MaterialTheme.typography.labelLarge, color = MaterialTheme.colorScheme.onSurfaceVariant)
                    }
                }
            }
        } else {
            // Pattern Sequence Strip
            Surface(
                shape = RoundedCornerShape(20.dp),
                color = if (isDark) MaterialTheme.colorScheme.surfaceContainer else Color.White,
                border = BorderStroke(1.5.dp, laneAccent.copy(alpha = 0.45f)),
                shadowElevation = 2.dp,
                modifier = Modifier
                    .fillMaxWidth()
                    .weight(0.42f)
            ) {
                Column(
                    modifier = Modifier
                        .fillMaxSize()
                        .padding(if (isCompact) 8.dp else 12.dp),
                    verticalArrangement = Arrangement.Center,
                    horizontalAlignment = Alignment.CenterHorizontally
                ) {
                    Text(
                        text = "What comes next?",
                        style = if (isCompact) MaterialTheme.typography.labelMedium else MaterialTheme.typography.titleSmall,
                        fontWeight = FontWeight.Bold,
                        color = MaterialTheme.colorScheme.onSurfaceVariant
                    )
                    Spacer(modifier = Modifier.height(if (isCompact) 8.dp else 12.dp))
                    Row(
                        modifier = Modifier.fillMaxWidth(),
                        horizontalArrangement = Arrangement.spacedBy(if (isCompact) 4.dp else 8.dp),
                        verticalAlignment = Alignment.CenterVertically
                    ) {
                        round.sequence.forEach { token ->
                            Surface(
                                shape = RoundedCornerShape(12.dp),
                                color = MaterialTheme.colorScheme.surfaceVariant.copy(alpha = 0.45f),
                                modifier = Modifier
                                    .weight(1f)
                                    .height(if (isCompact) 48.dp else 72.dp)
                            ) {
                                Canvas(modifier = Modifier.fillMaxSize().padding(6.dp)) {
                                    drawPatternToken(token)
                                }
                            }
                        }

                        // Mystery "?" slot
                        Surface(
                            shape = RoundedCornerShape(12.dp),
                            color = if (state.solvedFlash) Color(0xFF10B981).copy(alpha = 0.18f) else laneAccent.copy(alpha = 0.14f),
                            border = BorderStroke(2.dp, if (state.solvedFlash) Color(0xFF10B981) else laneAccent),
                            modifier = Modifier
                                .weight(1f)
                                .height(if (isCompact) 48.dp else 72.dp)
                        ) {
                            Box(contentAlignment = Alignment.Center) {
                                if (state.solvedFlash) {
                                    Canvas(modifier = Modifier.fillMaxSize().padding(6.dp)) {
                                        drawPatternToken(round.answer)
                                    }
                                } else {
                                    Icon(
                                        imageVector = Icons.Rounded.QuestionMark,
                                        contentDescription = "Missing pattern",
                                        tint = laneAccent,
                                        modifier = Modifier.size(if (isCompact) 24.dp else 34.dp)
                                    )
                                }
                            }
                        }
                    }
                }
            }

            // 2x2 Choice Tiles
            Column(
                modifier = Modifier
                    .fillMaxWidth()
                    .weight(0.58f),
                verticalArrangement = Arrangement.spacedBy(if (isCompact) 8.dp else 12.dp)
            ) {
                val rows = round.choices.chunked(2)
                rows.forEachIndexed { rIdx, pair ->
                    Row(
                        modifier = Modifier
                            .fillMaxWidth()
                            .weight(1f),
                        horizontalArrangement = Arrangement.spacedBy(if (isCompact) 8.dp else 12.dp)
                    ) {
                        pair.forEachIndexed { cIdx, candidate ->
                            val flatIdx = rIdx * 2 + cIdx
                            val isWrong = state.wrongChoiceIdx == flatIdx
                            val isCorrect = state.solvedFlash && candidate == round.answer
                            Surface(
                                shape = RoundedCornerShape(18.dp),
                                color = when {
                                    isCorrect -> Color(0xFF10B981).copy(alpha = 0.2f)
                                    isWrong -> Color(0xFFEF4444).copy(alpha = 0.18f)
                                    else -> if (isDark) MaterialTheme.colorScheme.surfaceContainerHigh else Color.White
                                },
                                border = BorderStroke(
                                    width = 2.dp,
                                    color = when {
                                        isCorrect -> Color(0xFF10B981)
                                        isWrong -> Color(0xFFEF4444)
                                        else -> laneAccent.copy(alpha = 0.45f)
                                    }
                                ),
                                shadowElevation = 2.dp,
                                modifier = Modifier
                                    .weight(1f)
                                    .fillMaxHeight()
                                    .clip(RoundedCornerShape(18.dp))
                                    .clickable(enabled = !isLocked && !state.completed && !state.solvedFlash) {
                                        if (candidate == round.answer) {
                                            state.solvedFlash = true
                                            state.wrongChoiceIdx = -1
                                            state.feedbackTick += 1
                                            onPlayTapPop()
                                        } else {
                                            state.wrongChoiceIdx = flatIdx
                                            state.feedbackTick += 1
                                            onPlayGentleNudge()
                                        }
                                    }
                                    .minimumInteractiveComponentSize()
                                    .testTag("pattern_choice_p${playerIndex}_$flatIdx")
                            ) {
                                Box(contentAlignment = Alignment.Center) {
                                    Canvas(
                                        modifier = Modifier
                                            .size(if (isCompact) 54.dp else 82.dp)
                                            .padding(6.dp)
                                    ) {
                                        drawPatternToken(candidate)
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

private fun DrawScope.drawPatternToken(token: PatternToken) {
    val w = size.width
    val h = size.height
    val count = token.count.coerceIn(1, 3)
    val centers = when (count) {
        1 -> listOf(Offset(w / 2f, h / 2f))
        2 -> listOf(Offset(w * 0.30f, h / 2f), Offset(w * 0.70f, h / 2f))
        else -> listOf(Offset(w * 0.50f, h * 0.28f), Offset(w * 0.28f, h * 0.70f), Offset(w * 0.72f, h * 0.70f))
    }
    val baseR = minOf(w, h) * when (count) {
        1 -> 0.40f
        2 -> 0.24f
        else -> 0.20f
    }
    centers.forEach { center ->
        drawSingleShape(token.shape, token.color, center, baseR)
    }
}

private fun DrawScope.drawSingleShape(shape: PatternShape, color: Color, c: Offset, r: Float) {
    when (shape) {
        PatternShape.CIRCLE -> drawCircle(color = color, radius = r, center = c)
        PatternShape.SQUARE -> drawRoundRect(
            color = color,
            topLeft = Offset(c.x - r * 0.9f, c.y - r * 0.9f),
            size = Size(r * 1.8f, r * 1.8f),
            cornerRadius = CornerRadius(r * 0.28f)
        )
        PatternShape.TRIANGLE -> {
            val p = Path().apply {
                moveTo(c.x, c.y - r)
                lineTo(c.x + r * 0.96f, c.y + r * 0.85f)
                lineTo(c.x - r * 0.96f, c.y + r * 0.85f)
                close()
            }
            drawPath(p, color = color)
        }
        PatternShape.DIAMOND -> {
            val p = Path().apply {
                moveTo(c.x, c.y - r)
                lineTo(c.x + r * 0.86f, c.y)
                lineTo(c.x, c.y + r)
                lineTo(c.x - r * 0.86f, c.y)
                close()
            }
            drawPath(p, color = color)
        }
        PatternShape.STAR -> {
            val p = Path()
            for (i in 0 until 10) {
                val rad = if (i % 2 == 0) r else r * 0.46f
                val a = Math.toRadians(-90.0 + i * 36.0)
                val x = c.x + rad * cos(a).toFloat()
                val y = c.y + rad * sin(a).toFloat()
                if (i == 0) p.moveTo(x, y) else p.lineTo(x, y)
            }
            p.close()
            drawPath(p, color = color)
        }
        PatternShape.HEXAGON -> {
            val p = Path()
            for (i in 0 until 6) {
                val a = Math.toRadians(-90.0 + i * 60.0)
                val x = c.x + r * cos(a).toFloat()
                val y = c.y + r * sin(a).toFloat()
                if (i == 0) p.moveTo(x, y) else p.lineTo(x, y)
            }
            p.close()
            drawPath(p, color = color)
        }
    }
}

private fun renderPatternCardBitmap(
    playerName: String,
    state: PatternPlayerState,
    accentColor: Color,
    levelLabel: String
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
    c.drawText("Pattern Quest • $levelLabel", 60f, 92f, titlePaint)
    titlePaint.textSize = 26f
    titlePaint.isFakeBoldText = false
    c.drawText("$playerName • ${state.solvedCount}/$PATTERN_ROUNDS_TO_WIN Puzzles Solved", 60f, 138f, titlePaint)

    val pillPaint = AndroidPaint(AndroidPaint.ANTI_ALIAS_FLAG)
    val txtPaint = AndroidPaint(AndroidPaint.ANTI_ALIAS_FLAG).apply {
        textSize = 30f
        isFakeBoldText = true
    }
    var y = 232f
    state.rounds.forEachIndexed { idx, r ->
        val done = idx < state.solvedCount
        pillPaint.color = if (done) AndroidColor.parseColor("#DCFCE7") else AndroidColor.parseColor("#F1F5F9")
        c.drawRoundRect(AndroidRectF(48f, y - 42f, 592f, y + 24f), 18f, 18f, pillPaint)
        txtPaint.color = if (done) AndroidColor.parseColor("#15803D") else AndroidColor.parseColor("#64748B")
        c.drawText(if (done) "✓  Round ${idx + 1}: ${r.ruleLabel}" else "○  Round ${idx + 1}: ${r.ruleLabel}", 76f, y, txtPaint)
        y += 88f
    }
    return bmp
}
