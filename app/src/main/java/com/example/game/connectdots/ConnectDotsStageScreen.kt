package com.example.game.connectdots

import android.graphics.Bitmap
import android.graphics.Canvas as AndroidCanvas
import android.graphics.Color as AndroidColor
import android.graphics.Paint as AndroidPaint
import android.graphics.Path as AndroidPath
import android.graphics.Typeface
import androidx.activity.compose.BackHandler
import com.example.ui.components.ResizableBottomToolbarContainer
import com.example.ui.components.ZoomableGameCanvasBox
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.gestures.detectDragGestures
import androidx.compose.foundation.gestures.detectTapGestures
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.aspectRatio
import androidx.compose.foundation.layout.fillMaxHeight
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.rounded.Undo
import androidx.compose.material.icons.rounded.AutoAwesome
import androidx.compose.material.icons.rounded.CheckCircle
import androidx.compose.material.icons.rounded.DeleteOutline
import androidx.compose.material.icons.rounded.FormatColorFill
import androidx.compose.material.icons.rounded.RestartAlt
import androidx.compose.material.icons.rounded.SaveAlt
import androidx.compose.material.icons.rounded.SortByAlpha
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.FilledTonalButton
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.DisposableEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableStateListOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.Path
import androidx.compose.ui.graphics.StrokeCap
import androidx.compose.ui.graphics.StrokeJoin
import androidx.compose.ui.graphics.drawscope.Fill
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.graphics.drawscope.drawIntoCanvas
import androidx.compose.ui.graphics.nativeCanvas
import androidx.compose.ui.graphics.toArgb
import androidx.compose.ui.input.pointer.pointerInput
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import com.example.multiplayer.MultiplayerSplitStage
import com.example.ui.components.WinnerCelebrationOverlay
import com.example.ui.components.contrastLabelColor
import com.example.ui.theme.DefaultFivePresets
import com.example.ui.theme.LocalIsDarkStudio
import com.example.ui.theme.PlayerLaneTheme
import com.example.viewmodel.DrawableUiState
import kotlin.math.hypot

private data class DotPuzzle(
    val id: String,
    val title: String,
    val dots: List<Pair<Float, Float>>,
    val eyePos: Pair<Float, Float>? = null
)

private object DotPuzzleCatalog {
    val whale = DotPuzzle(
        id = "whale",
        title = "Happy Whale",
        dots = listOf(
            0.16f to 0.56f, 0.22f to 0.36f, 0.42f to 0.28f, 0.62f to 0.34f,
            0.74f to 0.50f, 0.88f to 0.34f, 0.86f to 0.56f, 0.90f to 0.72f,
            0.72f to 0.64f, 0.52f to 0.74f, 0.26f to 0.72f
        ),
        eyePos = 0.30f to 0.50f
    )
    val cat = DotPuzzle(
        id = "cat",
        title = "Cute Cat",
        dots = listOf(
            0.24f to 0.34f, 0.22f to 0.14f, 0.38f to 0.26f, 0.62f to 0.26f,
            0.78f to 0.14f, 0.76f to 0.34f, 0.84f to 0.58f, 0.68f to 0.80f,
            0.32f to 0.80f, 0.16f to 0.58f
        ),
        eyePos = 0.38f to 0.48f
    )
    val sailboat = DotPuzzle(
        id = "boat",
        title = "Sailboat",
        dots = listOf(
            0.50f to 0.12f, 0.76f to 0.54f, 0.52f to 0.54f, 0.52f to 0.60f,
            0.84f to 0.60f, 0.72f to 0.82f, 0.28f to 0.82f, 0.16f to 0.60f,
            0.48f to 0.60f, 0.48f to 0.54f, 0.24f to 0.54f
        )
    )
    val rocket = DotPuzzle(
        id = "rocket",
        title = "Space Rocket",
        dots = listOf(
            0.50f to 0.10f, 0.66f to 0.32f, 0.66f to 0.58f, 0.82f to 0.78f,
            0.64f to 0.74f, 0.50f to 0.90f, 0.36f to 0.74f, 0.18f to 0.78f,
            0.34f to 0.58f, 0.34f to 0.32f
        ),
        eyePos = 0.50f to 0.44f
    )
    val all = listOf(whale, cat, sailboat, rocket)
}

private data class FreehandDotStroke(
    val points: List<Pair<Float, Float>>,
    val color: Color,
    val isRainbow: Boolean
)

private data class ConnectDotsLaneState(
    val connectedCount: Int = 1, // First dot starts active, next target is index 1
    val shapeRevealed: Boolean = false,
    val bodyFillColor: Color? = null,
    val selectedPresetIndex: Int = 0,
    val isRainbowBrush: Boolean = false,
    val isFillTool: Boolean = true,
    val brushStrokes: List<FreehandDotStroke> = emptyList()
)

/**
 * Game 4: Connect the Dots & Color (1–4 Player Vertical Split-Screen Ready).
 * - Teacher toggles between Class 1–2 (1→2→3) and Class 3–5 (A→B→C).
 * - Phase 1: Tap numbered/lettered dots in sequence to reveal the hidden picture.
 * - Phase 2: Immediately flood-fill or rainbow-paint the revealed animal/vehicle!
 */
@Composable
fun ConnectDotsStageScreen(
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
    onRegisterSnapshotProvider: ((() -> List<Bitmap>)?) -> Unit
) {
    BackHandler(onBack = onNavigateBack)

    var puzzleIndex by remember { mutableIntStateOf(0) }
    var isAlphabetMode by remember { mutableStateOf(false) } // false = 1->2->3, true = A->B->C
    val puzzle = DotPuzzleCatalog.all[puzzleIndex % DotPuzzleCatalog.all.size]

    val laneStates = remember {
        mutableStateListOf(
            ConnectDotsLaneState(),
            ConnectDotsLaneState(),
            ConnectDotsLaneState(),
            ConnectDotsLaneState()
        )
    }

    fun resetAllLanes() {
        for (i in 0 until 4) {
            laneStates[i] = ConnectDotsLaneState()
        }
        onDismissWinnerCelebration()
    }

    DisposableEffect(puzzle.id, uiState.playerCount) {
        onRegisterSnapshotProvider {
            (0 until uiState.playerCount).map { idx ->
                renderConnectDotsToBitmap(puzzle, laneStates[idx], sizePx = 640)
            }
        }
        onDispose { onRegisterSnapshotProvider(null) }
    }

    Box(modifier = Modifier.fillMaxSize()) {
        MultiplayerSplitStage(
            game = uiState.activeGame,
            sessionSubtitle = "${puzzle.title} • ${if (isAlphabetMode) "Class 3–5 (A→Z)" else "Class 1–2 (1→${puzzle.dots.size})"}",
            playerCount = uiState.playerCount,
            playerNames = uiState.playerNames,
            timerRemainingSeconds = uiState.timerRemainingSeconds,
            isTimerRunning = uiState.isTimerRunning,
            isBoardLocked = uiState.isBoardLocked,
            onPlayerCountChange = onPlayerCountChange,
            onEditPlayerName = onEditPlayerName,
            onTimerClick = onTimerClick,
            onNavigateBack = onNavigateBack,
            teacherActions = {
                FilledTonalButton(
                    onClick = { isAlphabetMode = !isAlphabetMode },
                    modifier = Modifier.testTag("dots_mode_toggle")
                ) {
                    Icon(imageVector = Icons.Rounded.SortByAlpha, contentDescription = null, modifier = Modifier.size(16.dp))
                    Spacer(modifier = Modifier.width(4.dp))
                    Text(if (isAlphabetMode) "A → Z" else "1 → 12")
                }

                FilledTonalButton(
                    onClick = {
                        puzzleIndex = (puzzleIndex + 1) % DotPuzzleCatalog.all.size
                        resetAllLanes()
                    },
                    modifier = Modifier.testTag("dots_next_puzzle_button")
                ) {
                    Text(puzzle.title)
                }

                Button(
                    onClick = {
                        val bitmaps = (0 until uiState.playerCount).map { idx ->
                            renderConnectDotsToBitmap(puzzle, laneStates[idx], sizePx = 768)
                        }
                        onSaveArtworks("Connect Dots — ${puzzle.title}", bitmaps)
                    },
                    colors = ButtonDefaults.buttonColors(
                        containerColor = MaterialTheme.colorScheme.tertiary,
                        contentColor = MaterialTheme.colorScheme.onTertiary
                    )
                ) {
                    Icon(imageVector = Icons.Rounded.SaveAlt, contentDescription = null, modifier = Modifier.size(17.dp))
                    Spacer(modifier = Modifier.width(4.dp))
                    Text("Save")
                }

                IconButton(onClick = { resetAllLanes() }) {
                    Icon(
                        imageVector = Icons.Rounded.RestartAlt,
                        contentDescription = "Reset All",
                        tint = MaterialTheme.colorScheme.error
                    )
                }
            }
        ) { playerIndex, laneTheme, laneModifier ->
            val state = laneStates[playerIndex]
            ConnectDotsLane(
                playerIndex = playerIndex,
                isSinglePlayer = uiState.playerCount == 1,
                laneTheme = laneTheme,
                puzzle = puzzle,
                isAlphabetMode = isAlphabetMode,
                state = state,
                isBoardLocked = uiState.isBoardLocked,
                onTapCanvas = { nx, ny ->
                    if (uiState.isBoardLocked) return@ConnectDotsLane
                    if (!state.shapeRevealed) {
                        val targetIdx = state.connectedCount
                        if (targetIdx < puzzle.dots.size) {
                            val (tx, ty) = puzzle.dots[targetIdx]
                            if (hypot(nx - tx, ny - ty) <= 0.12f) {
                                onPlayTapPop()
                                val nextCount = targetIdx + 1
                                val revealed = nextCount >= puzzle.dots.size
                                laneStates[playerIndex] = state.copy(
                                    connectedCount = nextCount,
                                    shapeRevealed = revealed
                                )
                            } else {
                                onPlayGentleNudge()
                            }
                        }
                    } else if (state.isFillTool) {
                        onPlayTapPop()
                        laneStates[playerIndex] = state.copy(
                            bodyFillColor = DefaultFivePresets[state.selectedPresetIndex]
                        )
                    }
                },
                onStartBrush = { pt ->
                    if (state.shapeRevealed && !state.isFillTool && !uiState.isBoardLocked) {
                        val stroke = FreehandDotStroke(
                            points = listOf(pt),
                            color = DefaultFivePresets[state.selectedPresetIndex],
                            isRainbow = state.isRainbowBrush
                        )
                        laneStates[playerIndex] = state.copy(brushStrokes = state.brushStrokes + stroke)
                    }
                },
                onAppendBrush = { pt ->
                    val current = laneStates[playerIndex]
                    if (current.shapeRevealed && !current.isFillTool && current.brushStrokes.isNotEmpty() && !uiState.isBoardLocked) {
                        val last = current.brushStrokes.last()
                        laneStates[playerIndex] = current.copy(
                            brushStrokes = current.brushStrokes.dropLast(1) + last.copy(points = last.points + pt)
                        )
                    }
                },
                onSelectPreset = { slot ->
                    laneStates[playerIndex] = state.copy(selectedPresetIndex = slot, isRainbowBrush = false)
                },
                onSelectFillTool = {
                    laneStates[playerIndex] = state.copy(isFillTool = true, isRainbowBrush = false)
                },
                onSelectRainbowBrush = {
                    laneStates[playerIndex] = state.copy(isFillTool = false, isRainbowBrush = true)
                },
                onUndo = {
                    if (state.brushStrokes.isNotEmpty()) {
                        laneStates[playerIndex] = state.copy(brushStrokes = state.brushStrokes.dropLast(1))
                    } else if (state.bodyFillColor != null) {
                        laneStates[playerIndex] = state.copy(bodyFillColor = null)
                    }
                },
                onClear = {
                    laneStates[playerIndex] = ConnectDotsLaneState()
                },
                onDone = {
                    onTriggerWinner(playerIndex, puzzle.title)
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
                    puzzleIndex = (puzzleIndex + 1) % DotPuzzleCatalog.all.size
                    resetAllLanes()
                }
            )
        }
    }
}

@Composable
private fun ConnectDotsLane(
    playerIndex: Int,
    isSinglePlayer: Boolean,
    laneTheme: PlayerLaneTheme,
    puzzle: DotPuzzle,
    isAlphabetMode: Boolean,
    state: ConnectDotsLaneState,
    isBoardLocked: Boolean,
    onTapCanvas: (Float, Float) -> Unit,
    onStartBrush: (Pair<Float, Float>) -> Unit,
    onAppendBrush: (Pair<Float, Float>) -> Unit,
    onSelectPreset: (Int) -> Unit,
    onSelectFillTool: () -> Unit,
    onSelectRainbowBrush: () -> Unit,
    onUndo: () -> Unit,
    onClear: () -> Unit,
    onDone: () -> Unit,
    modifier: Modifier = Modifier
) {
    val isDark = LocalIsDarkStudio.current
    fun dotLabel(idx: Int): String = if (isAlphabetMode) ('A' + idx).toString() else "${idx + 1}"

    Column(
        modifier = modifier
            .fillMaxSize()
            .background(if (isSinglePlayer) MaterialTheme.colorScheme.background else laneTheme.surfaceTint(isDark))
            .padding(if (isSinglePlayer) 8.dp else 4.dp),
        horizontalAlignment = Alignment.CenterHorizontally,
        verticalArrangement = Arrangement.spacedBy(5.dp)
    ) {
        // Phase Status Header
        val statusText = if (!state.shapeRevealed) {
            "Tap dot ${dotLabel(state.connectedCount.coerceAtMost(puzzle.dots.lastIndex))} (${state.connectedCount}/${puzzle.dots.size})"
        } else {
            "Revealed! Tap to Color or Paint!"
        }
        Surface(
            shape = RoundedCornerShape(10.dp),
            color = if (state.shapeRevealed) MaterialTheme.colorScheme.tertiaryContainer
            else MaterialTheme.colorScheme.primaryContainer
        ) {
            Text(
                text = statusText,
                style = MaterialTheme.typography.labelLarge,
                color = if (state.shapeRevealed) MaterialTheme.colorScheme.onTertiaryContainer
                else MaterialTheme.colorScheme.onPrimaryContainer,
                modifier = Modifier.padding(horizontal = 10.dp, vertical = 3.dp)
            )
        }

        // Dot-to-Dot + Color Canvas
        ZoomableGameCanvasBox(
            resetKey = puzzle.id,
            accentColor = laneTheme.accent,
            isBoardLocked = isBoardLocked,
            tagPrefix = "dots_$playerIndex",
            modifier = Modifier
                .fillMaxWidth()
                .weight(1f)
        ) {
            Box(
                modifier = Modifier
                    .fillMaxHeight()
                    .aspectRatio(1f, matchHeightConstraintsFirst = true)
                    .clip(RoundedCornerShape(16.dp))
                    .background(Color.White)
                    .border(1.5.dp, MaterialTheme.colorScheme.outlineVariant, RoundedCornerShape(16.dp))
                    .pointerInput(puzzle.id, state.shapeRevealed, state.connectedCount, state.isFillTool, state.selectedPresetIndex, isBoardLocked) {
                        detectTapGestures { offset ->
                            if (!isBoardLocked && size.width > 0 && size.height > 0) {
                                onTapCanvas(offset.x / size.width, offset.y / size.height)
                            }
                        }
                    }
                    .pointerInput(puzzle.id, state.shapeRevealed, state.isFillTool, state.isRainbowBrush, isBoardLocked) {
                        detectDragGestures(
                            onDragStart = { pos ->
                                if (state.shapeRevealed && !state.isFillTool && !isBoardLocked && size.width > 0 && size.height > 0) {
                                    onStartBrush(pos.x / size.width to pos.y / size.height)
                                }
                            },
                            onDrag = { change, _ ->
                                change.consume()
                                if (state.shapeRevealed && !state.isFillTool && !isBoardLocked && size.width > 0 && size.height > 0) {
                                    onAppendBrush(change.position.x / size.width to change.position.y / size.height)
                                }
                            }
                        )
                    }
                    .testTag("dots_canvas_$playerIndex")
            ) {
                Canvas(modifier = Modifier.fillMaxSize()) {
                    val w = size.width
                    val h = size.height
                    val outlinePath = Path()
                    val count = state.connectedCount.coerceAtMost(puzzle.dots.size)
                    if (count > 0) {
                        outlinePath.moveTo(puzzle.dots[0].first * w, puzzle.dots[0].second * h)
                        for (i in 1 until count) {
                            outlinePath.lineTo(puzzle.dots[i].first * w, puzzle.dots[i].second * h)
                        }
                        if (state.shapeRevealed) {
                            outlinePath.close()
                        }
                    }

                    // Body Fill once revealed
                    if (state.shapeRevealed) {
                        drawPath(
                            path = outlinePath,
                            color = state.bodyFillColor ?: Color(0xFFF1F5F9),
                            style = Fill
                        )
                    }

                    // Freehand brush / rainbow strokes
                    state.brushStrokes.forEach { stroke ->
                        val strokeW = (w * 0.028f).coerceAtLeast(6f)
                        val pts = stroke.points.map { Offset(it.first * w, it.second * h) }
                        if (stroke.isRainbow) {
                            for (i in 1 until pts.size) {
                                val hue = ((i * 18) % 360).toFloat()
                                drawLine(
                                    color = Color(AndroidColor.HSVToColor(floatArrayOf(hue, 0.88f, 0.96f))),
                                    start = pts[i - 1],
                                    end = pts[i],
                                    strokeWidth = strokeW,
                                    cap = StrokeCap.Round
                                )
                            }
                        } else if (pts.size >= 2) {
                            val p = Path().apply {
                                moveTo(pts[0].x, pts[0].y)
                                for (i in 1 until pts.size) lineTo(pts[i].x, pts[i].y)
                            }
                            drawPath(p, color = stroke.color, style = Stroke(strokeW, cap = StrokeCap.Round, join = StrokeJoin.Round))
                        }
                    }

                    // Crisp outline
                    if (count >= 2) {
                        drawPath(
                            path = outlinePath,
                            color = Color(0xFF1E293B),
                            style = Stroke(width = (w * 0.012f).coerceIn(3f, 6f), cap = StrokeCap.Round, join = StrokeJoin.Round)
                        )
                    }

                    // Cute eye once revealed
                    if (state.shapeRevealed && puzzle.eyePos != null) {
                        drawCircle(
                            color = Color(0xFF1E293B),
                            radius = (w * 0.025f).coerceAtLeast(5f),
                            center = Offset(puzzle.eyePos.first * w, puzzle.eyePos.second * h)
                        )
                        drawCircle(
                            color = Color.White,
                            radius = (w * 0.009f).coerceAtLeast(2f),
                            center = Offset((puzzle.eyePos.first - 0.007f) * w, (puzzle.eyePos.second - 0.007f) * h)
                        )
                    }

                    // Numbered / Lettered Dots during Phase 1
                    if (!state.shapeRevealed) {
                        val labelPaint = AndroidPaint(AndroidPaint.ANTI_ALIAS_FLAG).apply {
                            textAlign = AndroidPaint.Align.CENTER
                            textSize = (w * 0.042f).coerceIn(16f, 30f)
                            typeface = Typeface.create(Typeface.DEFAULT, Typeface.BOLD)
                        }
                        puzzle.dots.forEachIndexed { idx, (dx, dy) ->
                            val cx = dx * w
                            val cy = dy * h
                            val isConnected = idx < state.connectedCount
                            val isNextTarget = idx == state.connectedCount
                            val r = (w * if (isNextTarget) 0.042f else 0.032f).coerceIn(10f, 24f)

                            if (isNextTarget) {
                                drawCircle(
                                    color = Color(0xFFF97316).copy(alpha = 0.28f),
                                    radius = r * 1.55f,
                                    center = Offset(cx, cy)
                                )
                            }
                            drawCircle(
                                color = when {
                                    isNextTarget -> Color(0xFFF97316)
                                    isConnected -> Color(0xFF10B981)
                                    else -> Color(0xFF2563EB)
                                },
                                radius = r,
                                center = Offset(cx, cy)
                            )
                            drawIntoCanvas { canvas ->
                                labelPaint.color = AndroidColor.WHITE
                                canvas.nativeCanvas.drawText(
                                    dotLabel(idx),
                                    cx,
                                    cy + labelPaint.textSize * 0.36f,
                                    labelPaint
                                )
                            }
                        }
                    }
                }
            }
        }

        // Bottom Coloring Toolbar (active once shape is revealed, or quick Clear during Phase 1)
        ResizableBottomToolbarContainer(
            tag = "dots_toolbar_resize_$playerIndex",
            compact = !isSinglePlayer
        ) {
        Surface(
            shape = RoundedCornerShape(16.dp),
            color = MaterialTheme.colorScheme.surface,
            border = BorderStroke(1.dp, MaterialTheme.colorScheme.outlineVariant),
            modifier = Modifier.fillMaxWidth()
        ) {
            Row(
                modifier = Modifier
                    .fillMaxWidth()
                    .padding(horizontal = 6.dp, vertical = 5.dp),
                verticalAlignment = Alignment.CenterVertically,
                horizontalArrangement = Arrangement.SpaceEvenly
            ) {
                DefaultFivePresets.forEachIndexed { idx, col ->
                    val selected = state.selectedPresetIndex == idx && !state.isRainbowBrush
                    Box(
                        modifier = Modifier
                            .size(if (isSinglePlayer) 40.dp else 30.dp)
                            .clip(CircleShape)
                            .background(col.copy(alpha = if (state.shapeRevealed) 1f else 0.4f))
                            .border(
                                width = if (selected && state.shapeRevealed) 3.dp else 1.5.dp,
                                color = if (selected && state.shapeRevealed) MaterialTheme.colorScheme.onSurface else Color.White,
                                shape = CircleShape
                            )
                            .clickable(enabled = !isBoardLocked && state.shapeRevealed) { onSelectPreset(idx) },
                        contentAlignment = Alignment.Center
                    ) {
                        Text(
                            text = "${idx + 1}",
                            style = MaterialTheme.typography.labelSmall,
                            fontWeight = FontWeight.ExtraBold,
                            color = contrastLabelColor(col)
                        )
                    }
                }

                IconButton(
                    onClick = onSelectFillTool,
                    enabled = !isBoardLocked && state.shapeRevealed,
                    modifier = Modifier
                        .size(34.dp)
                        .clip(RoundedCornerShape(8.dp))
                        .background(if (state.isFillTool && state.shapeRevealed) MaterialTheme.colorScheme.primaryContainer else Color.Transparent)
                ) {
                    Icon(imageVector = Icons.Rounded.FormatColorFill, contentDescription = "Fill", modifier = Modifier.size(18.dp))
                }

                IconButton(
                    onClick = onSelectRainbowBrush,
                    enabled = !isBoardLocked && state.shapeRevealed,
                    modifier = Modifier
                        .size(34.dp)
                        .clip(RoundedCornerShape(8.dp))
                        .background(if (state.isRainbowBrush && state.shapeRevealed) MaterialTheme.colorScheme.primaryContainer else Color.Transparent)
                ) {
                    Icon(imageVector = Icons.Rounded.AutoAwesome, contentDescription = "Rainbow", modifier = Modifier.size(18.dp))
                }

                IconButton(onClick = onUndo, enabled = !isBoardLocked && state.shapeRevealed, modifier = Modifier.size(34.dp)) {
                    Icon(imageVector = Icons.AutoMirrored.Rounded.Undo, contentDescription = "Undo", modifier = Modifier.size(18.dp))
                }

                IconButton(onClick = onClear, enabled = !isBoardLocked, modifier = Modifier.size(34.dp)) {
                    Icon(imageVector = Icons.Rounded.DeleteOutline, contentDescription = "Restart", tint = MaterialTheme.colorScheme.error, modifier = Modifier.size(18.dp))
                }

                if (state.shapeRevealed) {
                    IconButton(
                        onClick = onDone,
                        enabled = !isBoardLocked,
                        modifier = Modifier
                            .size(34.dp)
                            .clip(RoundedCornerShape(8.dp))
                            .background(MaterialTheme.colorScheme.tertiaryContainer)
                            .testTag("dots_done_$playerIndex")
                    ) {
                        Icon(
                            imageVector = Icons.Rounded.CheckCircle,
                            contentDescription = "Done",
                            tint = MaterialTheme.colorScheme.tertiary,
                            modifier = Modifier.size(19.dp)
                        )
                    }
                }
            }
        }
        }
    }
}

private fun renderConnectDotsToBitmap(
    puzzle: DotPuzzle,
    state: ConnectDotsLaneState,
    sizePx: Int = 768
): Bitmap {
    val bmp = Bitmap.createBitmap(sizePx, sizePx, Bitmap.Config.ARGB_8888)
    val canvas = AndroidCanvas(bmp)
    canvas.drawColor(AndroidColor.WHITE)

    val w = sizePx.toFloat()
    val h = sizePx.toFloat()
    val path = AndroidPath()
    val count = state.connectedCount.coerceAtMost(puzzle.dots.size)
    if (count > 0) {
        path.moveTo(puzzle.dots[0].first * w, puzzle.dots[0].second * h)
        for (i in 1 until count) {
            path.lineTo(puzzle.dots[i].first * w, puzzle.dots[i].second * h)
        }
        if (state.shapeRevealed) path.close()
    }

    if (state.shapeRevealed) {
        val fillPaint = AndroidPaint(AndroidPaint.ANTI_ALIAS_FLAG).apply {
            style = AndroidPaint.Style.FILL
            color = state.bodyFillColor?.toArgb() ?: AndroidColor.rgb(241, 245, 249)
        }
        canvas.drawPath(path, fillPaint)
    }

    val brushPaint = AndroidPaint(AndroidPaint.ANTI_ALIAS_FLAG).apply {
        style = AndroidPaint.Style.STROKE
        strokeCap = AndroidPaint.Cap.ROUND
        strokeJoin = AndroidPaint.Join.ROUND
        strokeWidth = w * 0.028f
    }
    state.brushStrokes.forEach { stroke ->
        val pts = stroke.points.map { (it.first * w) to (it.second * h) }
        if (stroke.isRainbow) {
            for (i in 1 until pts.size) {
                brushPaint.color = AndroidColor.HSVToColor(floatArrayOf(((i * 18) % 360).toFloat(), 0.88f, 0.96f))
                canvas.drawLine(pts[i - 1].first, pts[i - 1].second, pts[i].first, pts[i].second, brushPaint)
            }
        } else if (pts.size >= 2) {
            brushPaint.color = stroke.color.toArgb()
            val p = AndroidPath().apply {
                moveTo(pts[0].first, pts[0].second)
                for (i in 1 until pts.size) lineTo(pts[i].first, pts[i].second)
            }
            canvas.drawPath(p, brushPaint)
        }
    }

    val strokePaint = AndroidPaint(AndroidPaint.ANTI_ALIAS_FLAG).apply {
        style = AndroidPaint.Style.STROKE
        strokeWidth = w * 0.012f
        color = AndroidColor.rgb(30, 41, 59)
        strokeCap = AndroidPaint.Cap.ROUND
        strokeJoin = AndroidPaint.Join.ROUND
    }
    if (count >= 2) canvas.drawPath(path, strokePaint)

    if (state.shapeRevealed && puzzle.eyePos != null) {
        val eyePaint = AndroidPaint(AndroidPaint.ANTI_ALIAS_FLAG).apply { color = AndroidColor.rgb(30, 41, 59) }
        canvas.drawCircle(puzzle.eyePos.first * w, puzzle.eyePos.second * h, w * 0.025f, eyePaint)
    }
    return bmp
}
