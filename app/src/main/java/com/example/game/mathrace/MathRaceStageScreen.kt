package com.example.game.mathrace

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
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.CheckCircle
import androidx.compose.material.icons.rounded.DirectionsCar
import androidx.compose.material.icons.rounded.Flag
import androidx.compose.material.icons.rounded.LocalFireDepartment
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
import kotlin.math.max
import kotlin.random.Random

private enum class MathTrack(val label: String) {
    ADD_SUB("+ / −"),
    MUL_DIV("× / ÷"),
    MIXED("Mixed")
}

private data class MathQuestion(
    val prompt: String,
    val answer: Int,
    val choices: List<Int>,
    val dotGroupA: Int? = null,
    val dotGroupB: Int? = null,
    val isAddition: Boolean = true
)

private const val LAPS_TO_WIN = 8

private fun generateMathQuestions(track: MathTrack, seed: Long, count: Int = LAPS_TO_WIN + 6): List<MathQuestion> {
    val rng = Random(seed)
    return List(count) { idx ->
        val mode = when (track) {
            MathTrack.ADD_SUB -> if (idx % 2 == 0) 0 else 1
            MathTrack.MUL_DIV -> if (idx % 2 == 0) 2 else 3
            MathTrack.MIXED -> idx % 4
        }
        val (prompt, ans, gA, gB, isAdd) = when (mode) {
            0 -> {
                val a = rng.nextInt(2, 12)
                val b = rng.nextInt(2, 11)
                Quintuple("$a + $b = ?", a + b, if (a <= 9) a else null, if (b <= 9) b else null, true)
            }
            1 -> {
                val b = rng.nextInt(2, 11)
                val ansVal = rng.nextInt(2, 12)
                val a = b + ansVal
                Quintuple("$a − $b = ?", ansVal, null, null, false)
            }
            2 -> {
                val a = rng.nextInt(2, 10)
                val b = rng.nextInt(2, 10)
                Quintuple("$a × $b = ?", a * b, null, null, true)
            }
            else -> {
                val b = rng.nextInt(2, 10)
                val ansVal = rng.nextInt(2, 10)
                val a = b * ansVal
                Quintuple("$a ÷ $b = ?", ansVal, null, null, false)
            }
        }

        val choiceSet = linkedSetOf(ans)
        val offsets = listOf(-4, -3, -2, -1, 1, 2, 3, 4, 5, -5, 6, 10).shuffled(rng)
        for (off in offsets) {
            if (choiceSet.size >= 4) break
            val candidate = ans + off
            if (candidate >= 0) choiceSet.add(candidate)
        }
        var fallback = ans + 1
        while (choiceSet.size < 4) {
            choiceSet.add(fallback++)
        }
        MathQuestion(
            prompt = prompt,
            answer = ans,
            choices = choiceSet.toList().shuffled(rng),
            dotGroupA = gA,
            dotGroupB = gB,
            isAddition = isAdd
        )
    }
}

private data class Quintuple<A, B, C, D, E>(val first: A, val second: B, val third: C, val fourth: D, val fifth: E)

private class MathPlayerState(val questions: List<MathQuestion>) {
    var solvedCount by mutableIntStateOf(0)
    var questionIndex by mutableIntStateOf(0)
    var streak by mutableIntStateOf(0)
    var bestStreak by mutableIntStateOf(0)
    var wrongChoice by mutableIntStateOf(-999)
    var correctFlashChoice by mutableIntStateOf(-999)
    var feedbackTick by mutableIntStateOf(0)
    var completed by mutableStateOf(false)
    val answeredLog = mutableStateListOf<String>()

    val currentQuestion: MathQuestion
        get() = questions[questionIndex % questions.size]

    fun progressPercent(): Int =
        ((solvedCount.toFloat() / LAPS_TO_WIN.toFloat()) * 100f).toInt().coerceIn(0, 100)
}

@Composable
fun MathRaceStageScreen(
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

    var track by remember { mutableStateOf(MathTrack.ADD_SUB) }
    var roundSeed by remember { mutableLongStateOf(System.currentTimeMillis()) }

    val sharedQuestions = remember(track, roundSeed) {
        generateMathQuestions(track, roundSeed)
    }

    val playerStates = remember(track, roundSeed) {
        List(4) { MathPlayerState(sharedQuestions) }
    }

    val latestPlayerCount by rememberUpdatedState(uiState.playerCount)
    val latestPlayerNames by rememberUpdatedState(uiState.playerNames)
    val latestStates by rememberUpdatedState(playerStates)

    val bitmapAccents = remember {
        listOf(Color(0xFF2563EB), Color(0xFFEC4899), Color(0xFF10B981), Color(0xFFF97316))
    }

    fun captureAllBitmaps(): List<Bitmap> =
        (0 until latestPlayerCount).map { idx ->
            renderMathCardBitmap(
                playerName = latestPlayerNames.getOrNull(idx) ?: "Player ${idx + 1}",
                state = latestStates[idx],
                accentColor = bitmapAccents[idx % bitmapAccents.size],
                trackLabel = track.label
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
            sessionSubtitle = "${track.label} • First to $LAPS_TO_WIN Laps Wins!",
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
                MathTrack.entries.forEach { option ->
                    val selected = track == option
                    FilledTonalButton(
                        onClick = {
                            track = option
                            roundSeed = System.currentTimeMillis()
                            onDismissWinnerCelebration()
                        },
                        colors = ButtonDefaults.filledTonalButtonColors(
                            containerColor = if (selected) MaterialTheme.colorScheme.primary else MaterialTheme.colorScheme.surfaceVariant,
                            contentColor = if (selected) Color.White else MaterialTheme.colorScheme.onSurfaceVariant
                        ),
                        contentPadding = PaddingValues(horizontal = 10.dp, vertical = 4.dp),
                        modifier = Modifier.testTag("math_track_${option.name.lowercase()}")
                    ) {
                        Text(option.label, style = MaterialTheme.typography.labelLarge)
                    }
                }

                Button(
                    onClick = { onSaveArtworks("Math Race (${track.label})", captureAllBitmaps()) },
                    shape = RoundedCornerShape(50),
                    contentPadding = PaddingValues(horizontal = 12.dp, vertical = 6.dp),
                    modifier = Modifier.testTag("math_save_button")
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
                    modifier = Modifier.testTag("math_new_round_button")
                ) {
                    Icon(Icons.Rounded.RestartAlt, contentDescription = "New race", modifier = Modifier.size(18.dp))
                }
            }
        ) { playerIndex, laneTheme, laneModifier ->
            MathRaceLane(
                playerIndex = playerIndex,
                isCompact = uiState.playerCount >= 3,
                laneTheme = laneTheme,
                state = playerStates[playerIndex],
                isLocked = uiState.isBoardLocked,
                onPlayTapPop = onPlayTapPop,
                onPlayGentleNudge = onPlayGentleNudge,
                onPlayerWon = {
                    if (uiState.winnerCelebration?.isVisible != true) {
                        onTriggerWinner(playerIndex, "Math Race (${track.label})")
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
private fun MathRaceLane(
    playerIndex: Int,
    isCompact: Boolean,
    laneTheme: PlayerLaneTheme,
    state: MathPlayerState,
    isLocked: Boolean,
    onPlayTapPop: () -> Unit,
    onPlayGentleNudge: () -> Unit,
    onPlayerWon: () -> Unit,
    modifier: Modifier = Modifier
) {
    val isDark = LocalIsDarkStudio.current
    val laneAccent = laneTheme.accent
    val q = state.currentQuestion

    val animatedProgress by animateFloatAsState(
        targetValue = (state.solvedCount.toFloat() / LAPS_TO_WIN.toFloat()).coerceIn(0f, 1f),
        animationSpec = spring(dampingRatio = 0.72f, stiffness = 360f),
        label = "math_race_progress"
    )

    LaunchedEffect(state.feedbackTick) {
        if (state.wrongChoice != -999) {
            delay(360L)
            state.wrongChoice = -999
        }
        if (state.correctFlashChoice != -999) {
            delay(280L)
            state.correctFlashChoice = -999
            if (state.solvedCount >= LAPS_TO_WIN) {
                state.completed = true
                onPlayerWon()
            } else {
                state.questionIndex += 1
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
        // Race Track Progress Header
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
                    text = "Lap ${state.solvedCount}/$LAPS_TO_WIN",
                    style = if (isCompact) MaterialTheme.typography.labelSmall else MaterialTheme.typography.labelLarge,
                    fontWeight = FontWeight.Bold,
                    color = laneAccent,
                    modifier = Modifier.padding(horizontal = 10.dp, vertical = 4.dp)
                )
            }

            if (state.streak >= 2) {
                Surface(
                    shape = RoundedCornerShape(50),
                    color = Color(0xFFFEF3C7),
                    border = BorderStroke(1.dp, Color(0xFFF59E0B))
                ) {
                    Row(
                        modifier = Modifier.padding(horizontal = 8.dp, vertical = 3.dp),
                        verticalAlignment = Alignment.CenterVertically,
                        horizontalArrangement = Arrangement.spacedBy(3.dp)
                    ) {
                        Icon(Icons.Rounded.LocalFireDepartment, contentDescription = null, tint = Color(0xFFEA580C), modifier = Modifier.size(14.dp))
                        Text("${state.streak}×", style = MaterialTheme.typography.labelSmall, fontWeight = FontWeight.ExtraBold, color = Color(0xFF9A3412))
                    }
                }
            }
        }

        // Visual Race Track Strip
        Surface(
            shape = RoundedCornerShape(50),
            color = MaterialTheme.colorScheme.surfaceVariant,
            border = BorderStroke(1.dp, MaterialTheme.colorScheme.outlineVariant),
            modifier = Modifier
                .fillMaxWidth()
                .height(if (isCompact) 28.dp else 34.dp)
        ) {
            Box(modifier = Modifier.fillMaxSize().padding(horizontal = 6.dp), contentAlignment = Alignment.CenterStart) {
                Box(
                    modifier = Modifier
                        .fillMaxWidth(animatedProgress.coerceAtLeast(0.08f))
                        .fillMaxHeight(0.68f)
                        .clip(RoundedCornerShape(50))
                        .background(laneAccent.copy(alpha = 0.28f))
                )
                Row(
                    modifier = Modifier.fillMaxWidth(),
                    verticalAlignment = Alignment.CenterVertically
                ) {
                    if (animatedProgress > 0.02f) {
                        Spacer(modifier = Modifier.weight(animatedProgress.coerceAtMost(0.99f)))
                    }
                    Surface(
                        shape = CircleShape,
                        color = laneAccent,
                        modifier = Modifier.size(if (isCompact) 22.dp else 26.dp)
                    ) {
                        Box(contentAlignment = Alignment.Center) {
                            Icon(Icons.Rounded.DirectionsCar, contentDescription = null, tint = Color.White, modifier = Modifier.size(14.dp))
                        }
                    }
                    val remaining = (1f - animatedProgress).coerceAtLeast(0.01f)
                    Spacer(modifier = Modifier.weight(remaining))
                    Icon(Icons.Rounded.Flag, contentDescription = "Finish", tint = Color(0xFF10B981), modifier = Modifier.size(18.dp))
                }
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
                        Text("Finish Line Reached!", style = MaterialTheme.typography.titleMedium, fontWeight = FontWeight.Bold, textAlign = TextAlign.Center)
                        Text("Best Streak: ${state.bestStreak} in a row", style = MaterialTheme.typography.labelLarge, color = MaterialTheme.colorScheme.onSurfaceVariant)
                    }
                }
            }
        } else {
            // Equation Display Card
            Surface(
                shape = RoundedCornerShape(22.dp),
                color = if (isDark) MaterialTheme.colorScheme.surfaceContainer else Color.White,
                border = BorderStroke(2.dp, laneAccent.copy(alpha = 0.45f)),
                shadowElevation = 3.dp,
                modifier = Modifier
                    .fillMaxWidth()
                    .weight(0.45f)
            ) {
                Column(
                    modifier = Modifier
                        .fillMaxSize()
                        .padding(12.dp),
                    horizontalAlignment = Alignment.CenterHorizontally,
                    verticalArrangement = Arrangement.Center
                ) {
                    Text(
                        text = q.prompt,
                        fontSize = if (isCompact) 26.sp else 40.sp,
                        fontWeight = FontWeight.ExtraBold,
                        color = MaterialTheme.colorScheme.onSurface,
                        textAlign = TextAlign.Center
                    )

                    // Visual counting dot groups for easy addition
                    if (q.isAddition && q.dotGroupA != null && q.dotGroupB != null && !isCompact) {
                        Spacer(modifier = Modifier.height(10.dp))
                        Row(
                            horizontalArrangement = Arrangement.spacedBy(10.dp),
                            verticalAlignment = Alignment.CenterVertically
                        ) {
                            DotGroupChip(count = q.dotGroupA, color = Color(0xFF2563EB))
                            Text("+", fontWeight = FontWeight.ExtraBold, color = MaterialTheme.colorScheme.onSurfaceVariant)
                            DotGroupChip(count = q.dotGroupB, color = Color(0xFFF97316))
                        }
                    }
                }
            }

            // 2x2 Tactile Answer Grid
            Column(
                modifier = Modifier
                    .fillMaxWidth()
                    .weight(0.55f),
                verticalArrangement = Arrangement.spacedBy(if (isCompact) 8.dp else 12.dp)
            ) {
                val rows = q.choices.chunked(2)
                rows.forEachIndexed { rIdx, rowChoices ->
                    Row(
                        modifier = Modifier
                            .fillMaxWidth()
                            .weight(1f),
                        horizontalArrangement = Arrangement.spacedBy(if (isCompact) 8.dp else 12.dp)
                    ) {
                        rowChoices.forEachIndexed { cIdx, choiceVal ->
                            val isWrong = state.wrongChoice == choiceVal
                            val isRightFlash = state.correctFlashChoice == choiceVal
                            val bgColor = when {
                                isRightFlash -> Color(0xFF10B981)
                                isWrong -> Color(0xFFEF4444)
                                else -> if (isDark) MaterialTheme.colorScheme.surfaceContainerHigh else Color.White
                            }
                            val textColor = if (isRightFlash || isWrong) Color.White else MaterialTheme.colorScheme.onSurface
                            val borderColor = when {
                                isRightFlash -> Color(0xFF059669)
                                isWrong -> Color(0xFFDC2626)
                                else -> laneAccent.copy(alpha = 0.55f)
                            }

                            Surface(
                                shape = RoundedCornerShape(18.dp),
                                color = bgColor,
                                border = BorderStroke(2.dp, borderColor),
                                shadowElevation = 2.dp,
                                modifier = Modifier
                                    .weight(1f)
                                    .fillMaxHeight()
                                    .clip(RoundedCornerShape(18.dp))
                                    .clickable(enabled = !isLocked && !state.completed && state.correctFlashChoice == -999) {
                                        if (choiceVal == q.answer) {
                                            state.correctFlashChoice = choiceVal
                                            state.wrongChoice = -999
                                            state.solvedCount += 1
                                            state.streak += 1
                                            state.bestStreak = max(state.bestStreak, state.streak)
                                            state.answeredLog.add(q.prompt.replace("?", q.answer.toString()))
                                            state.feedbackTick += 1
                                            onPlayTapPop()
                                        } else {
                                            state.wrongChoice = choiceVal
                                            state.streak = 0
                                            state.feedbackTick += 1
                                            onPlayGentleNudge()
                                        }
                                    }
                                    .minimumInteractiveComponentSize()
                                    .testTag("math_choice_p${playerIndex}_${rIdx}_${cIdx}")
                            ) {
                                Box(contentAlignment = Alignment.Center) {
                                    Text(
                                        text = choiceVal.toString(),
                                        fontSize = if (isCompact) 24.sp else 34.sp,
                                        fontWeight = FontWeight.ExtraBold,
                                        color = textColor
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
private fun DotGroupChip(count: Int, color: Color) {
    Surface(
        shape = RoundedCornerShape(12.dp),
        color = color.copy(alpha = 0.1f),
        border = BorderStroke(1.dp, color.copy(alpha = 0.3f))
    ) {
        Row(
            modifier = Modifier.padding(horizontal = 8.dp, vertical = 5.dp),
            horizontalArrangement = Arrangement.spacedBy(4.dp)
        ) {
            repeat(count.coerceAtMost(9)) {
                Box(
                    modifier = Modifier
                        .size(8.dp)
                        .clip(CircleShape)
                        .background(color)
                )
            }
        }
    }
}

private fun renderMathCardBitmap(
    playerName: String,
    state: MathPlayerState,
    accentColor: Color,
    trackLabel: String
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
    c.drawText("Math Race ($trackLabel)", 60f, 92f, titlePaint)
    titlePaint.textSize = 26f
    titlePaint.isFakeBoldText = false
    c.drawText("$playerName • ${state.solvedCount}/$LAPS_TO_WIN Laps • Best Streak ${state.bestStreak}×", 60f, 138f, titlePaint)

    val eqPaint = AndroidPaint(AndroidPaint.ANTI_ALIAS_FLAG).apply {
        color = AndroidColor.parseColor("#0F172A")
        textSize = 32f
        isFakeBoldText = true
    }
    val rowBg = AndroidPaint(AndroidPaint.ANTI_ALIAS_FLAG).apply {
        color = AndroidColor.parseColor("#DCFCE7")
    }
    var y = 225f
    state.answeredLog.take(8).forEach { line ->
        c.drawRoundRect(AndroidRectF(48f, y - 40f, 592f, y + 18f), 16f, 16f, rowBg)
        c.drawText("✓  $line", 76f, y, eqPaint)
        y += 68f
    }
    return bmp
}
