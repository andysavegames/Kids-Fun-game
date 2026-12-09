package com.example.game.mazerunner

import android.graphics.Bitmap
import android.graphics.Canvas as AndroidCanvas
import android.graphics.Color as AndroidColor
import android.graphics.Paint as AndroidPaint
import androidx.activity.compose.BackHandler
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.gestures.awaitEachGesture
import androidx.compose.foundation.gestures.awaitFirstDown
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
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.rounded.Undo
import androidx.compose.material.icons.rounded.DeleteOutline
import androidx.compose.material.icons.rounded.Lightbulb
import androidx.compose.material.icons.rounded.RestartAlt
import androidx.compose.material.icons.rounded.SaveAlt
import androidx.compose.material.icons.rounded.Shuffle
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
import androidx.compose.runtime.mutableLongStateOf
import androidx.compose.runtime.mutableStateListOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberUpdatedState
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.Path
import androidx.compose.ui.graphics.StrokeCap
import androidx.compose.ui.graphics.StrokeJoin
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.graphics.toArgb
import androidx.compose.ui.input.pointer.pointerInput
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.example.multiplayer.MultiplayerSplitStage
import com.example.ui.components.WinnerCelebrationOverlay
import com.example.ui.theme.LocalIsDarkStudio
import com.example.ui.theme.PlayerLaneTheme
import com.example.viewmodel.DrawableUiState
import kotlin.math.abs
import kotlin.math.cos
import kotlin.math.sin
import kotlin.random.Random

private enum class MazeDifficulty(
    val label: String,
    val gridSize: Int,
    val floorColor: Color,
    val wallColor: Color
) {
    EASY("Easy 7×7", 7, Color(0xFFF0FDF4), Color(0xFF15803D)),
    MEDIUM("Medium 9×9", 9, Color(0xFFEFF6FF), Color(0xFF1D4ED8)),
    CHALLENGE("Pro 11×11", 11, Color(0xFFFAF5FF), Color(0xFF6D28D9))
}

private data class MazeCell(val row: Int, val col: Int)

private data class MazeBoard(
    val size: Int,
    // walls[r][c] bitmask: 1=Top, 2=Right, 4=Bottom, 8=Left
    val walls: Array<IntArray>,
    val distToGoal: Array<IntArray>,
    val maxDist: Int
) {
    val start: MazeCell = MazeCell(0, 0)
    val goal: MazeCell = MazeCell(size - 1, size - 1)

    fun canMove(from: MazeCell, to: MazeCell): Boolean {
        val dr = to.row - from.row
        val dc = to.col - from.col
        if (abs(dr) + abs(dc) != 1) return false
        val mask = walls[from.row][from.col]
        return when {
            dr == -1 -> (mask and 1) == 0 // Top open
            dc == 1 -> (mask and 2) == 0  // Right open
            dr == 1 -> (mask and 4) == 0  // Bottom open
            dc == -1 -> (mask and 8) == 0 // Left open
            else -> false
        }
    }

    fun nextHintCells(from: MazeCell, steps: Int = 2): List<MazeCell> {
        val result = mutableListOf<MazeCell>()
        var cur = from
        repeat(steps) {
            if (cur == goal) return@repeat
            val neighbors = listOf(
                MazeCell(cur.row - 1, cur.col),
                MazeCell(cur.row, cur.col + 1),
                MazeCell(cur.row + 1, cur.col),
                MazeCell(cur.row, cur.col - 1)
            ).filter { n ->
                n.row in 0 until size && n.col in 0 until size && canMove(cur, n)
            }
            val best = neighbors.minByOrNull { distToGoal[it.row][it.col] } ?: return@repeat
            result.add(best)
            cur = best
        }
        return result
    }
}

private fun generateSolvableMaze(size: Int, seed: Long): MazeBoard {
    val rng = Random(seed)
    val walls = Array(size) { IntArray(size) { 15 } } // all 4 walls closed initially
    val visited = Array(size) { BooleanArray(size) }

    val stack = ArrayDeque<MazeCell>()
    visited[0][0] = true
    stack.addLast(MazeCell(0, 0))

    val dirs = listOf(
        Triple(-1, 0, 1 to 4), // Top <-> Bottom
        Triple(0, 1, 2 to 8),  // Right <-> Left
        Triple(1, 0, 4 to 1),  // Bottom <-> Top
        Triple(0, -1, 8 to 2)  // Left <-> Right
    )

    while (stack.isNotEmpty()) {
        val cur = stack.last()
        val unvisited = dirs.mapNotNull { (dr, dc, bits) ->
            val nr = cur.row + dr
            val nc = cur.col + dc
            if (nr in 0 until size && nc in 0 until size && !visited[nr][nc]) {
                Triple(MazeCell(nr, nc), bits.first, bits.second)
            } else null
        }
        if (unvisited.isEmpty()) {
            stack.removeLast()
        } else {
            val (next, curBit, nextBit) = unvisited[rng.nextInt(unvisited.size)]
            walls[cur.row][cur.col] = walls[cur.row][cur.col] and curBit.inv()
            walls[next.row][next.col] = walls[next.row][next.col] and nextBit.inv()
            visited[next.row][next.col] = true
            stack.addLast(next)
        }
    }

    // Compute exact BFS shortest distances from goal for progress % & smart hints
    val dist = Array(size) { IntArray(size) { Int.MAX_VALUE } }
    val queue = ArrayDeque<MazeCell>()
    val goal = MazeCell(size - 1, size - 1)
    dist[goal.row][goal.col] = 0
    queue.addLast(goal)
    while (queue.isNotEmpty()) {
        val c = queue.removeFirst()
        val d = dist[c.row][c.col]
        val mask = walls[c.row][c.col]
        val moves = listOf(
            Triple(-1, 0, 1),
            Triple(0, 1, 2),
            Triple(1, 0, 4),
            Triple(0, -1, 8)
        )
        for ((dr, dc, bit) in moves) {
            if ((mask and bit) == 0) {
                val nr = c.row + dr
                val nc = c.col + dc
                if (nr in 0 until size && nc in 0 until size && dist[nr][nc] == Int.MAX_VALUE) {
                    dist[nr][nc] = d + 1
                    queue.addLast(MazeCell(nr, nc))
                }
            }
        }
    }
    val startDist = dist[0][0].coerceAtLeast(1)
    return MazeBoard(size = size, walls = walls, distToGoal = dist, maxDist = startDist)
}

private data class MazeLaneState(
    val trail: List<MazeCell> = listOf(MazeCell(0, 0)),
    val hintCells: List<MazeCell> = emptyList(),
    val hasReachedGoal: Boolean = false
)

/**
 * Game 9: Maze Runner (Puzzle — Full 1P and 2P–4P Vertical Split-Screen).
 * All active players race simultaneously through identical guaranteed-solvable labyrinths!
 */
@Composable
fun MazeRunnerStageScreen(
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

    var difficultyIndex by remember { mutableIntStateOf(0) }
    var mazeSeed by remember { mutableLongStateOf(104729L) }
    val difficulty = MazeDifficulty.entries[difficultyIndex % MazeDifficulty.entries.size]
    val maze = remember(difficulty, mazeSeed) {
        generateSolvableMaze(difficulty.gridSize, mazeSeed)
    }

    val laneStates = remember {
        mutableStateListOf(
            MazeLaneState(),
            MazeLaneState(),
            MazeLaneState(),
            MazeLaneState()
        )
    }

    fun computeProgress(state: MazeLaneState): Int {
        if (state.hasReachedGoal) return 100
        val tip = state.trail.lastOrNull() ?: return 0
        val rem = maze.distToGoal[tip.row][tip.col]
        val ratio = 1f - (rem.toFloat() / maze.maxDist.toFloat())
        return (ratio * 100f).toInt().coerceIn(0, 99)
    }

    fun resetAllTrails() {
        for (i in 0 until 4) {
            laneStates[i] = MazeLaneState()
        }
        onDismissWinnerCelebration()
    }

    DisposableEffect(maze, difficulty, uiState.playerCount) {
        onRegisterSnapshotProvider {
            (0 until uiState.playerCount).map { idx ->
                renderMazeToBitmap(maze, difficulty, laneStates[idx].trail, sizePx = 640)
            }
        }
        onRegisterProgressProvider {
            (0 until uiState.playerCount).map { idx -> computeProgress(laneStates[idx]) }
        }
        onDispose {
            onRegisterSnapshotProvider(null)
            onRegisterProgressProvider(null)
        }
    }

    Box(modifier = Modifier.fillMaxSize()) {
        MultiplayerSplitStage(
            game = uiState.activeGame,
            sessionSubtitle = "${difficulty.label} • Trace Start → Star Goal",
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
                    onClick = {
                        difficultyIndex = (difficultyIndex + 1) % MazeDifficulty.entries.size
                        mazeSeed += 7919L
                        resetAllTrails()
                    },
                    modifier = Modifier.testTag("maze_difficulty_button")
                ) {
                    Text(difficulty.label)
                }

                FilledTonalButton(
                    onClick = {
                        mazeSeed = System.currentTimeMillis()
                        resetAllTrails()
                    },
                    modifier = Modifier.testTag("maze_new_button")
                ) {
                    Icon(imageVector = Icons.Rounded.Shuffle, contentDescription = null, modifier = Modifier.size(16.dp))
                    Spacer(modifier = Modifier.width(4.dp))
                    Text("New Maze")
                }

                Button(
                    onClick = {
                        val bitmaps = (0 until uiState.playerCount).map { idx ->
                            renderMazeToBitmap(maze, difficulty, laneStates[idx].trail, sizePx = 768)
                        }
                        onSaveArtworks("Maze Runner — ${difficulty.label}", bitmaps)
                    },
                    colors = ButtonDefaults.buttonColors(
                        containerColor = MaterialTheme.colorScheme.tertiary,
                        contentColor = MaterialTheme.colorScheme.onTertiary
                    ),
                    modifier = Modifier.testTag("maze_save_button")
                ) {
                    Icon(imageVector = Icons.Rounded.SaveAlt, contentDescription = null, modifier = Modifier.size(17.dp))
                    Spacer(modifier = Modifier.width(4.dp))
                    Text("Save")
                }

                IconButton(
                    onClick = { resetAllTrails() },
                    modifier = Modifier.testTag("maze_reset_all_button")
                ) {
                    Icon(
                        imageVector = Icons.Rounded.RestartAlt,
                        contentDescription = "Reset All",
                        tint = MaterialTheme.colorScheme.error
                    )
                }
            }
        ) { playerIndex, laneTheme, laneModifier ->
            val state = laneStates[playerIndex]
            val progress = computeProgress(state)

            MazeRunnerLane(
                playerIndex = playerIndex,
                isSinglePlayer = uiState.playerCount == 1,
                laneTheme = laneTheme,
                maze = maze,
                difficulty = difficulty,
                state = state,
                progressPercent = progress,
                isBoardLocked = uiState.isBoardLocked,
                onStepToCell = { targetCell ->
                    val current = laneStates[playerIndex]
                    if (current.hasReachedGoal) return@MazeRunnerLane true
                    val trail = current.trail
                    val tip = trail.last()
                    if (targetCell == tip) return@MazeRunnerLane true

                    // Backtrack smoothly if dragging back onto an earlier cell in the trail
                    val existingIdx = trail.indexOf(targetCell)
                    if (existingIdx >= 0 && existingIdx == trail.lastIndex - 1) {
                        laneStates[playerIndex] = current.copy(
                            trail = trail.dropLast(1),
                            hintCells = emptyList()
                        )
                        return@MazeRunnerLane true
                    }

                    // Step forward if adjacent with open corridor
                    if (maze.canMove(tip, targetCell)) {
                        val nextTrail = if (existingIdx >= 0) {
                            trail.subList(0, existingIdx + 1)
                        } else {
                            trail + targetCell
                        }
                        val won = targetCell == maze.goal
                        laneStates[playerIndex] = current.copy(
                            trail = nextTrail,
                            hintCells = emptyList(),
                            hasReachedGoal = won
                        )
                        if (won) {
                            onPlayTapPop()
                            onTriggerWinner(playerIndex, "Maze Runner (${difficulty.label})")
                        }
                        return@MazeRunnerLane true
                    }
                    false
                },
                onWallBump = onPlayGentleNudge,
                onShowHint = {
                    val cur = laneStates[playerIndex]
                    val tip = cur.trail.lastOrNull() ?: maze.start
                    laneStates[playerIndex] = cur.copy(hintCells = maze.nextHintCells(tip, steps = 2))
                },
                onUndoStep = {
                    val cur = laneStates[playerIndex]
                    if (cur.trail.size > 1) {
                        laneStates[playerIndex] = cur.copy(
                            trail = cur.trail.dropLast(1),
                            hintCells = emptyList(),
                            hasReachedGoal = false
                        )
                    }
                },
                onClearTrail = {
                    laneStates[playerIndex] = MazeLaneState()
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
                    mazeSeed = System.currentTimeMillis()
                    resetAllTrails()
                }
            )
        }
    }
}

@Composable
private fun MazeRunnerLane(
    playerIndex: Int,
    isSinglePlayer: Boolean,
    laneTheme: PlayerLaneTheme,
    maze: MazeBoard,
    difficulty: MazeDifficulty,
    state: MazeLaneState,
    progressPercent: Int,
    isBoardLocked: Boolean,
    onStepToCell: (MazeCell) -> Boolean,
    onWallBump: () -> Unit,
    onShowHint: () -> Unit,
    onUndoStep: () -> Unit,
    onClearTrail: () -> Unit,
    modifier: Modifier = Modifier
) {
    val isDark = LocalIsDarkStudio.current
    val currentStep by rememberUpdatedState(onStepToCell)
    val currentBump by rememberUpdatedState(onWallBump)
    val currentLocked by rememberUpdatedState(isBoardLocked)
    var lastBumpTimeMs by remember { mutableLongStateOf(0L) }

    Column(
        modifier = modifier
            .fillMaxSize()
            .background(if (isSinglePlayer) MaterialTheme.colorScheme.background else laneTheme.surfaceTint(isDark))
            .padding(if (isSinglePlayer) 8.dp else 4.dp),
        horizontalAlignment = Alignment.CenterHorizontally,
        verticalArrangement = Arrangement.spacedBy(5.dp)
    ) {
        Box(
            modifier = Modifier
                .fillMaxWidth()
                .weight(1f),
            contentAlignment = Alignment.Center
        ) {
            Canvas(
                modifier = Modifier
                    .fillMaxHeight()
                    .aspectRatio(1f, matchHeightConstraintsFirst = true)
                    .clip(RoundedCornerShape(16.dp))
                    .background(difficulty.floorColor)
                    .border(2.dp, difficulty.wallColor.copy(alpha = 0.4f), RoundedCornerShape(16.dp))
                    .pointerInput(maze) {
                        awaitEachGesture {
                            val down = awaitFirstDown(requireUnconsumed = false)
                            if (currentLocked) return@awaitEachGesture
                            val n = maze.size

                            fun cellFromOffset(pos: Offset): MazeCell? {
                                if (size.width <= 0 || size.height <= 0) return null
                                val pad = size.width * 0.04f
                                val board = (size.width - pad * 2f).coerceAtLeast(1f)
                                val col = (((pos.x - pad) / board) * n).toInt().coerceIn(0, n - 1)
                                val row = (((pos.y - pad) / board) * n).toInt().coerceIn(0, n - 1)
                                return MazeCell(row, col)
                            }

                            var lastAttempted: MazeCell? = null
                            fun handlePointer(pos: Offset) {
                                val cell = cellFromOffset(pos) ?: return
                                if (cell == lastAttempted) return
                                lastAttempted = cell
                                val moved = currentStep(cell)
                                if (!moved) {
                                    val now = System.currentTimeMillis()
                                    if (now - lastBumpTimeMs > 450L) {
                                        lastBumpTimeMs = now
                                        currentBump()
                                    }
                                }
                            }

                            handlePointer(down.position)
                            down.consume()
                            while (true) {
                                val event = awaitPointerEvent()
                                val active = event.changes.firstOrNull { it.id == down.id } ?: break
                                if (!active.pressed) break
                                handlePointer(active.position)
                                active.consume()
                            }
                        }
                    }
                    .testTag("maze_canvas_$playerIndex")
            ) {
                val n = maze.size
                val pad = size.minDimension * 0.04f
                val board = (size.minDimension - pad * 2f).coerceAtLeast(1f)
                val cellSize = board / n
                val ox = (size.width - board) / 2f
                val oy = (size.height - board) / 2f

                fun cellCenter(c: MazeCell) = Offset(
                    x = ox + (c.col + 0.5f) * cellSize,
                    y = oy + (c.row + 0.5f) * cellSize
                )

                // Soft hint breadcrumb glow
                state.hintCells.forEach { hc ->
                    drawCircle(
                        color = Color(0xFFF59E0B).copy(alpha = 0.45f),
                        radius = cellSize * 0.28f,
                        center = cellCenter(hc)
                    )
                }

                // Glowing player path ribbon
                if (state.trail.size >= 2) {
                    val path = Path().apply {
                        val first = cellCenter(state.trail.first())
                        moveTo(first.x, first.y)
                        for (i in 1 until state.trail.size) {
                            val pt = cellCenter(state.trail[i])
                            lineTo(pt.x, pt.y)
                        }
                    }
                    drawPath(
                        path = path,
                        color = laneTheme.accent.copy(alpha = 0.28f),
                        style = Stroke(
                            width = cellSize * 0.48f,
                            cap = StrokeCap.Round,
                            join = StrokeJoin.Round
                        )
                    )
                    drawPath(
                        path = path,
                        color = laneTheme.accent,
                        style = Stroke(
                            width = cellSize * 0.28f,
                            cap = StrokeCap.Round,
                            join = StrokeJoin.Round
                        )
                    )
                }

                // Start green pad
                val startCenter = cellCenter(maze.start)
                drawCircle(
                    color = Color(0xFF16A34A),
                    radius = cellSize * 0.30f,
                    center = startCenter
                )
                drawCircle(
                    color = Color.White,
                    radius = cellSize * 0.13f,
                    center = startCenter
                )

                // Goal golden star
                val goalCenter = cellCenter(maze.goal)
                drawStarShape(
                    center = goalCenter,
                    outerRadius = cellSize * 0.36f,
                    innerRadius = cellSize * 0.17f,
                    fillColor = Color(0xFFF59E0B),
                    strokeColor = Color(0xFFB45309)
                )

                // Active runner dot at current trail tip
                val tipCenter = cellCenter(state.trail.last())
                drawCircle(
                    color = Color.White,
                    radius = cellSize * 0.28f,
                    center = tipCenter
                )
                drawCircle(
                    color = laneTheme.accent,
                    radius = cellSize * 0.21f,
                    center = tipCenter
                )

                // Maze Walls
                val wallWidth = (cellSize * 0.12f).coerceIn(3f, 7f)
                for (r in 0 until n) {
                    for (c in 0 until n) {
                        val left = ox + c * cellSize
                        val top = oy + r * cellSize
                        val right = left + cellSize
                        val bottom = top + cellSize
                        val mask = maze.walls[r][c]
                        if ((mask and 1) != 0) {
                            drawLine(difficulty.wallColor, Offset(left, top), Offset(right, top), wallWidth, StrokeCap.Round)
                        }
                        if ((mask and 2) != 0) {
                            drawLine(difficulty.wallColor, Offset(right, top), Offset(right, bottom), wallWidth, StrokeCap.Round)
                        }
                        if ((mask and 4) != 0) {
                            drawLine(difficulty.wallColor, Offset(left, bottom), Offset(right, bottom), wallWidth, StrokeCap.Round)
                        }
                        if ((mask and 8) != 0) {
                            drawLine(difficulty.wallColor, Offset(left, top), Offset(left, bottom), wallWidth, StrokeCap.Round)
                        }
                    }
                }
            }

            // Live Progress Badge
            Surface(
                shape = RoundedCornerShape(50),
                color = MaterialTheme.colorScheme.surface.copy(alpha = 0.94f),
                shadowElevation = 2.dp,
                border = BorderStroke(1.dp, laneTheme.accent.copy(alpha = 0.5f)),
                modifier = Modifier
                    .align(Alignment.TopEnd)
                    .padding(5.dp)
            ) {
                Text(
                    text = if (state.hasReachedGoal) "Goal!" else "$progressPercent%",
                    fontSize = 11.sp,
                    fontWeight = FontWeight.ExtraBold,
                    color = if (state.hasReachedGoal) Color(0xFF16A34A) else laneTheme.accent,
                    modifier = Modifier.padding(horizontal = 8.dp, vertical = 3.dp)
                )
            }
        }

        // Compact Controls Row: Hint, Undo Step, Clear Trail
        Surface(
            shape = RoundedCornerShape(14.dp),
            color = MaterialTheme.colorScheme.surface,
            border = BorderStroke(1.dp, MaterialTheme.colorScheme.outlineVariant),
            modifier = Modifier.fillMaxWidth()
        ) {
            Row(
                modifier = Modifier
                    .fillMaxWidth()
                    .padding(horizontal = 8.dp, vertical = 4.dp),
                verticalAlignment = Alignment.CenterVertically,
                horizontalArrangement = Arrangement.SpaceEvenly
            ) {
                FilledTonalButton(
                    onClick = onShowHint,
                    enabled = !isBoardLocked && !state.hasReachedGoal,
                    contentPadding = androidx.compose.foundation.layout.PaddingValues(horizontal = 10.dp, vertical = 4.dp),
                    modifier = Modifier.testTag("maze_${playerIndex}_hint")
                ) {
                    Icon(
                        imageVector = Icons.Rounded.Lightbulb,
                        contentDescription = "Hint",
                        tint = Color(0xFFD97706),
                        modifier = Modifier.size(16.dp)
                    )
                    Spacer(modifier = Modifier.width(4.dp))
                    Text("Hint", fontSize = 12.sp)
                }

                IconButton(
                    onClick = onUndoStep,
                    enabled = !isBoardLocked && state.trail.size > 1,
                    modifier = Modifier.size(34.dp)
                ) {
                    Icon(
                        imageVector = Icons.AutoMirrored.Rounded.Undo,
                        contentDescription = "Step Back",
                        modifier = Modifier.size(18.dp)
                    )
                }

                IconButton(
                    onClick = onClearTrail,
                    enabled = !isBoardLocked && state.trail.size > 1,
                    modifier = Modifier.size(34.dp)
                ) {
                    Icon(
                        imageVector = Icons.Rounded.DeleteOutline,
                        contentDescription = "Restart Path",
                        tint = MaterialTheme.colorScheme.error,
                        modifier = Modifier.size(18.dp)
                    )
                }
            }
        }
    }
}

private fun androidx.compose.ui.graphics.drawscope.DrawScope.drawStarShape(
    center: Offset,
    outerRadius: Float,
    innerRadius: Float,
    fillColor: Color,
    strokeColor: Color
) {
    val path = Path()
    for (i in 0 until 10) {
        val angle = Math.toRadians((-90.0 + i * 36.0))
        val r = if (i % 2 == 0) outerRadius else innerRadius
        val px = center.x + (r * cos(angle)).toFloat()
        val py = center.y + (r * sin(angle)).toFloat()
        if (i == 0) path.moveTo(px, py) else path.lineTo(px, py)
    }
    path.close()
    drawPath(path = path, color = fillColor)
    drawPath(path = path, color = strokeColor, style = Stroke(width = 2.5f))
}

private fun renderMazeToBitmap(
    maze: MazeBoard,
    difficulty: MazeDifficulty,
    trail: List<MazeCell>,
    sizePx: Int
): Bitmap {
    val bmp = Bitmap.createBitmap(sizePx, sizePx, Bitmap.Config.ARGB_8888)
    val canvas = AndroidCanvas(bmp)
    canvas.drawColor(difficulty.floorColor.toArgb())

    val n = maze.size
    val pad = sizePx * 0.05f
    val board = sizePx - pad * 2f
    val cellSize = board / n

    fun cx(col: Int) = pad + (col + 0.5f) * cellSize
    fun cy(row: Int) = pad + (row + 0.5f) * cellSize

    if (trail.size >= 2) {
        val trailPaint = AndroidPaint(AndroidPaint.ANTI_ALIAS_FLAG).apply {
            style = AndroidPaint.Style.STROKE
            color = AndroidColor.parseColor("#2563EB")
            strokeWidth = cellSize * 0.28f
            strokeCap = AndroidPaint.Cap.ROUND
            strokeJoin = AndroidPaint.Join.ROUND
        }
        val path = android.graphics.Path().apply {
            moveTo(cx(trail.first().col), cy(trail.first().row))
            for (i in 1 until trail.size) {
                lineTo(cx(trail[i].col), cy(trail[i].row))
            }
        }
        canvas.drawPath(path, trailPaint)
    }

    val startPaint = AndroidPaint(AndroidPaint.ANTI_ALIAS_FLAG).apply {
        color = AndroidColor.parseColor("#16A34A")
    }
    canvas.drawCircle(cx(0), cy(0), cellSize * 0.28f, startPaint)

    val goalPaint = AndroidPaint(AndroidPaint.ANTI_ALIAS_FLAG).apply {
        color = AndroidColor.parseColor("#F59E0B")
    }
    canvas.drawCircle(cx(n - 1), cy(n - 1), cellSize * 0.30f, goalPaint)

    val wallPaint = AndroidPaint(AndroidPaint.ANTI_ALIAS_FLAG).apply {
        style = AndroidPaint.Style.STROKE
        color = difficulty.wallColor.toArgb()
        strokeWidth = (cellSize * 0.12f).coerceIn(4f, 9f)
        strokeCap = AndroidPaint.Cap.ROUND
    }
    for (r in 0 until n) {
        for (c in 0 until n) {
            val l = pad + c * cellSize
            val t = pad + r * cellSize
            val ri = l + cellSize
            val b = t + cellSize
            val mask = maze.walls[r][c]
            if ((mask and 1) != 0) canvas.drawLine(l, t, ri, t, wallPaint)
            if ((mask and 2) != 0) canvas.drawLine(ri, t, ri, b, wallPaint)
            if ((mask and 4) != 0) canvas.drawLine(l, b, ri, b, wallPaint)
            if ((mask and 8) != 0) canvas.drawLine(l, t, l, b, wallPaint)
        }
    }
    return bmp
}
