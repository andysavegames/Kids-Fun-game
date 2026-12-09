package com.example.game.pixelart

import android.graphics.Bitmap
import android.graphics.Canvas as AndroidCanvas
import android.graphics.Color as AndroidColor
import android.graphics.Paint as AndroidPaint
import android.graphics.RectF
import androidx.activity.compose.BackHandler
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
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
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.rounded.Undo
import androidx.compose.material.icons.rounded.AutoFixNormal
import androidx.compose.material.icons.rounded.CheckCircle
import androidx.compose.material.icons.rounded.DeleteOutline
import androidx.compose.material.icons.rounded.GridOn
import androidx.compose.material.icons.rounded.RestartAlt
import androidx.compose.material.icons.rounded.SaveAlt
import androidx.compose.material.icons.rounded.Visibility
import androidx.compose.material.icons.rounded.VisibilityOff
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
import androidx.compose.runtime.rememberUpdatedState
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.geometry.CornerRadius
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.graphics.drawscope.drawIntoCanvas
import androidx.compose.ui.graphics.nativeCanvas
import androidx.compose.ui.graphics.toArgb
import androidx.compose.ui.input.pointer.pointerInput
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.example.multiplayer.MultiplayerSplitStage
import com.example.ui.components.WinnerCelebrationOverlay
import com.example.ui.components.ResizableBottomToolbarContainer
import com.example.ui.components.ZoomableGameCanvasBox
import com.example.ui.components.contrastLabelColor
import com.example.ui.theme.LocalIsDarkStudio
import com.example.ui.theme.PlayerLaneTheme
import com.example.viewmodel.DrawableUiState

private data class PixelArtPattern(
    val id: String,
    val title: String,
    val gridSize: Int,
    val palette: List<Color>, // 5 numbered colors (1..5)
    val rows: List<String> // '.' = blank, '1'..'5' = palette index + 1
) {
    val targetCount: Int = rows.sumOf { row -> row.count { it in '1'..'5' } }.coerceAtLeast(1)

    fun targetColorIndex(row: Int, col: Int): Int? {
        val ch = rows.getOrNull(row)?.getOrNull(col) ?: return null
        return if (ch in '1'..'5') ch - '1' else null
    }
}

private val PixelArtPatterns: List<PixelArtPattern> = listOf(
    PixelArtPattern(
        id = "heart",
        title = "Happy Heart",
        gridSize = 8,
        palette = listOf(
            Color(0xFFEF4444), // 1 Red
            Color(0xFFF472B6), // 2 Pink
            Color(0xFFFDE047), // 3 Yellow shine
            Color(0xFFFB7185), // 4 Coral
            Color(0xFF991B1B)  // 5 Deep Red
        ),
        rows = listOf(
            "........",
            ".11..11.",
            "13211221",
            "12111141",
            "11111141",
            ".111145.",
            "..1145..",
            "...55..."
        )
    ),
    PixelArtPattern(
        id = "robot",
        title = "Friendly Robot",
        gridSize = 8,
        palette = listOf(
            Color(0xFF3B82F6), // 1 Blue body
            Color(0xFF38BDF8), // 2 Light blue screen
            Color(0xFFFACC15), // 3 Yellow eyes/antenna
            Color(0xFFEF4444), // 4 Red button
            Color(0xFF475569)  // 5 Slate limbs
        ),
        rows = listOf(
            "...33...",
            "..1111..",
            ".132231.",
            ".122221.",
            "..5115..",
            ".514415.",
            "..1111..",
            "..5..5.."
        )
    ),
    PixelArtPattern(
        id = "rocket",
        title = "Space Rocket",
        gridSize = 8,
        palette = listOf(
            Color(0xFFEF4444), // 1 Red nose & fins
            Color(0xFFE2E8F0), // 2 Silver hull
            Color(0xFF38BDF8), // 3 Blue window
            Color(0xFFF97316), // 4 Orange flame
            Color(0xFFFACC15)  // 5 Yellow flame core
        ),
        rows = listOf(
            "...11...",
            "..1111..",
            "..2332..",
            "..2332..",
            ".122221.",
            "11222211",
            "..4554..",
            "...44..."
        )
    ),
    PixelArtPattern(
        id = "cat",
        title = "Cute Cat",
        gridSize = 8,
        palette = listOf(
            Color(0xFFF97316), // 1 Orange fur
            Color(0xFFFED7AA), // 2 Cream belly/muzzle
            Color(0xFF1E293B), // 3 Dark eyes
            Color(0xFFEC4899), // 4 Pink nose/ears
            Color(0xFFEA580C)  // 5 Stripes
        ),
        rows = listOf(
            ".1....1.",
            ".14..41.",
            ".111111.",
            ".131131.",
            ".124421.",
            "..5115..",
            "..1221..",
            "..1..1.."
        )
    ),
    PixelArtPattern(
        id = "star",
        title = "Smiling Star",
        gridSize = 8,
        palette = listOf(
            Color(0xFFFACC15), // 1 Gold
            Color(0xFFFEF08A), // 2 Bright shine
            Color(0xFFF59E0B), // 3 Amber edge
            Color(0xFF1E293B), // 4 Eyes
            Color(0xFFFB7185)  // 5 Rosy cheeks
        ),
        rows = listOf(
            "...11...",
            "...21...",
            "11111113",
            ".141143.",
            "..5115..",
            ".111113.",
            "113..333",
            "........"
        )
    ),
    PixelArtPattern(
        id = "trophy",
        title = "Golden Trophy",
        gridSize = 8,
        palette = listOf(
            Color(0xFFF59E0B), // 1 Gold
            Color(0xFFFEF08A), // 2 Highlight
            Color(0xFFD97706), // 3 Bronze shade
            Color(0xFF78350F), // 4 Wood base
            Color(0xFFEF4444)  // 5 Gem star
        ),
        rows = listOf(
            ".111111.",
            "12155131",
            "1.1113.1",
            "..1133..",
            "...13...",
            "...13...",
            "..4444..",
            ".444444."
        )
    ),
    PixelArtPattern(
        id = "rainbow",
        title = "Rainbow Cloud",
        gridSize = 8,
        palette = listOf(
            Color(0xFFEF4444), // 1 Red arc
            Color(0xFFFACC15), // 2 Yellow arc
            Color(0xFF22C55E), // 3 Green arc
            Color(0xFF3B82F6), // 4 Blue arc
            Color(0xFFE2E8F0)  // 5 Fluffy cloud
        ),
        rows = listOf(
            "..1111..",
            ".122221.",
            "12333321",
            "12344321",
            "55544555",
            "55555555",
            ".555555.",
            "........"
        )
    ),
    PixelArtPattern(
        id = "dino",
        title = "Baby Dino",
        gridSize = 10,
        palette = listOf(
            Color(0xFF22C55E), // 1 Green skin
            Color(0xFF86EFAC), // 2 Light belly
            Color(0xFFF97316), // 3 Orange spikes
            Color(0xFF1E293B), // 4 Eye
            Color(0xFF15803D)  // 5 Dark green shade
        ),
        rows = listOf(
            "....31111.",
            "...3114111",
            "....111111",
            "...31111..",
            "..311221..",
            ".3111221..",
            "11111225..",
            ".111155...",
            "..15..15..",
            "..55..55.."
        )
    )
)

private data class PixelLaneState(
    val paintedCells: Map<Int, Int> = emptyMap(), // cellIndex -> paletteIndex (0..4)
    val undoHistory: List<Map<Int, Int>> = emptyList(),
    val selectedColorIndex: Int = 0,
    val isEraser: Boolean = false,
    val hasWon: Boolean = false
)

/**
 * Game 8: Pixel Art Grid (Art & Math — Full 1P and 2P–4P Vertical Split-Screen).
 * Students paint pixel-by-pixel by tapping or dragging across an 8x8 or 10x10 grid in Guided or Free mode.
 */
@Composable
fun PixelArtStageScreen(
    uiState: DrawableUiState,
    onNavigateBack: () -> Unit,
    onPlayerCountChange: (Int) -> Unit,
    onEditPlayerName: (Int) -> Unit,
    onTimerClick: () -> Unit,
    onPlayTapPop: () -> Unit,
    onTriggerWinner: (playerIndex: Int, title: String) -> Unit,
    onSaveArtworks: (title: String, bitmaps: List<Bitmap>) -> Unit,
    onDismissWinnerCelebration: () -> Unit,
    onRegisterSnapshotProvider: ((() -> List<Bitmap>)?) -> Unit,
    onRegisterProgressProvider: ((() -> List<Int>)?) -> Unit
) {
    BackHandler(onBack = onNavigateBack)

    var patternIndex by remember { mutableIntStateOf(0) }
    var isGuidedMode by remember { mutableStateOf(true) }
    val pattern = PixelArtPatterns[patternIndex % PixelArtPatterns.size]

    val laneStates = remember {
        mutableStateListOf(
            PixelLaneState(),
            PixelLaneState(),
            PixelLaneState(),
            PixelLaneState()
        )
    }

    fun computeProgress(state: PixelLaneState): Int {
        if (!isGuidedMode) {
            val total = pattern.gridSize * pattern.gridSize
            return ((state.paintedCells.size * 100f) / total).toInt().coerceIn(0, 100)
        }
        var matched = 0
        for (r in 0 until pattern.gridSize) {
            for (c in 0 until pattern.gridSize) {
                val target = pattern.targetColorIndex(r, c)
                if (target != null && state.paintedCells[r * pattern.gridSize + c] == target) {
                    matched++
                }
            }
        }
        return ((matched * 100f) / pattern.targetCount).toInt().coerceIn(0, 100)
    }

    fun resetAllLanes() {
        for (i in 0 until 4) {
            laneStates[i] = PixelLaneState()
        }
        onDismissWinnerCelebration()
    }

    DisposableEffect(pattern, isGuidedMode, uiState.playerCount) {
        onRegisterSnapshotProvider {
            (0 until uiState.playerCount).map { idx ->
                renderPixelArtToBitmap(pattern, laneStates[idx].paintedCells, sizePx = 640)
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
            sessionSubtitle = "${pattern.title} • ${if (isGuidedMode) "Guided Numbers" else "Free Pixel Studio"}",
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
                    onClick = { isGuidedMode = !isGuidedMode },
                    modifier = Modifier.testTag("pixel_art_mode_toggle")
                ) {
                    Icon(
                        imageVector = if (isGuidedMode) Icons.Rounded.Visibility else Icons.Rounded.VisibilityOff,
                        contentDescription = null,
                        modifier = Modifier.size(16.dp)
                    )
                    Spacer(modifier = Modifier.width(4.dp))
                    Text(if (isGuidedMode) "Guided" else "Free")
                }

                FilledTonalButton(
                    onClick = {
                        patternIndex = (patternIndex + 1) % PixelArtPatterns.size
                        resetAllLanes()
                    },
                    modifier = Modifier.testTag("pixel_art_next_pattern")
                ) {
                    Icon(imageVector = Icons.Rounded.GridOn, contentDescription = null, modifier = Modifier.size(16.dp))
                    Spacer(modifier = Modifier.width(4.dp))
                    Text(pattern.title)
                }

                Button(
                    onClick = {
                        val bitmaps = (0 until uiState.playerCount).map { idx ->
                            renderPixelArtToBitmap(pattern, laneStates[idx].paintedCells, sizePx = 768)
                        }
                        onSaveArtworks("Pixel Art — ${pattern.title}", bitmaps)
                    },
                    colors = ButtonDefaults.buttonColors(
                        containerColor = MaterialTheme.colorScheme.tertiary,
                        contentColor = MaterialTheme.colorScheme.onTertiary
                    ),
                    modifier = Modifier.testTag("pixel_art_save_button")
                ) {
                    Icon(imageVector = Icons.Rounded.SaveAlt, contentDescription = null, modifier = Modifier.size(17.dp))
                    Spacer(modifier = Modifier.width(4.dp))
                    Text("Save")
                }

                IconButton(
                    onClick = { resetAllLanes() },
                    modifier = Modifier.testTag("pixel_art_reset_all")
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

            PixelArtLane(
                playerIndex = playerIndex,
                isSinglePlayer = uiState.playerCount == 1,
                laneTheme = laneTheme,
                pattern = pattern,
                isGuidedMode = isGuidedMode,
                state = state,
                progressPercent = progress,
                isBoardLocked = uiState.isBoardLocked,
                onPaintCell = { cellIdx, pushUndo ->
                    val current = laneStates[playerIndex]
                    val nextValue = if (current.isEraser) null else current.selectedColorIndex
                    if (current.paintedCells[cellIdx] == nextValue) return@PixelArtLane

                    val updatedMap = current.paintedCells.toMutableMap()
                    if (nextValue == null) updatedMap.remove(cellIdx) else updatedMap[cellIdx] = nextValue
                    val nextUndo = if (pushUndo) {
                        (current.undoHistory + listOf(current.paintedCells)).takeLast(18)
                    } else current.undoHistory

                    val updatedState = current.copy(
                        paintedCells = updatedMap,
                        undoHistory = nextUndo
                    )
                    laneStates[playerIndex] = updatedState
                    onPlayTapPop()

                    if (isGuidedMode && !updatedState.hasWon && computeProgress(updatedState) >= 100) {
                        laneStates[playerIndex] = updatedState.copy(hasWon = true)
                        onTriggerWinner(playerIndex, "Pixel Art: ${pattern.title}")
                    }
                },
                onSelectColor = { colorIdx ->
                    laneStates[playerIndex] = laneStates[playerIndex].copy(
                        selectedColorIndex = colorIdx,
                        isEraser = false
                    )
                },
                onToggleEraser = {
                    val cur = laneStates[playerIndex]
                    laneStates[playerIndex] = cur.copy(isEraser = !cur.isEraser)
                },
                onUndo = {
                    val cur = laneStates[playerIndex]
                    if (cur.undoHistory.isNotEmpty()) {
                        laneStates[playerIndex] = cur.copy(
                            paintedCells = cur.undoHistory.last(),
                            undoHistory = cur.undoHistory.dropLast(1)
                        )
                    }
                },
                onClear = {
                    val cur = laneStates[playerIndex]
                    laneStates[playerIndex] = cur.copy(
                        paintedCells = emptyMap(),
                        undoHistory = (cur.undoHistory + listOf(cur.paintedCells)).takeLast(18),
                        hasWon = false
                    )
                },
                onMarkDone = {
                    if (!laneStates[playerIndex].hasWon) {
                        laneStates[playerIndex] = laneStates[playerIndex].copy(hasWon = true)
                        onTriggerWinner(playerIndex, "Pixel Art: ${pattern.title}")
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
                    patternIndex = (patternIndex + 1) % PixelArtPatterns.size
                    resetAllLanes()
                }
            )
        }
    }
}

@Composable
private fun PixelArtLane(
    playerIndex: Int,
    isSinglePlayer: Boolean,
    laneTheme: PlayerLaneTheme,
    pattern: PixelArtPattern,
    isGuidedMode: Boolean,
    state: PixelLaneState,
    progressPercent: Int,
    isBoardLocked: Boolean,
    onPaintCell: (cellIdx: Int, pushUndo: Boolean) -> Unit,
    onSelectColor: (Int) -> Unit,
    onToggleEraser: () -> Unit,
    onUndo: () -> Unit,
    onClear: () -> Unit,
    onMarkDone: () -> Unit,
    modifier: Modifier = Modifier
) {
    val isDark = LocalIsDarkStudio.current
    val currentOnPaint by rememberUpdatedState(onPaintCell)
    val currentLocked by rememberUpdatedState(isBoardLocked)
    val hintTextPaint = remember {
        AndroidPaint(AndroidPaint.ANTI_ALIAS_FLAG).apply {
            textAlign = AndroidPaint.Align.CENTER
            isFakeBoldText = true
        }
    }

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
                .weight(1f)
        ) {
            ZoomableGameCanvasBox(
                resetKey = pattern.id,
                accentColor = laneTheme.accent,
                isBoardLocked = isBoardLocked,
                tagPrefix = "pixel_$playerIndex",
                modifier = Modifier.fillMaxSize()
            ) {
                Canvas(
                    modifier = Modifier
                        .fillMaxHeight()
                        .aspectRatio(1f, matchHeightConstraintsFirst = true)
                        .clip(RoundedCornerShape(14.dp))
                        .background(Color.White)
                        .border(1.5.dp, MaterialTheme.colorScheme.outlineVariant, RoundedCornerShape(14.dp))
                        .pointerInput(pattern.id, state.selectedColorIndex, state.isEraser) {
                            awaitEachGesture {
                                val down = awaitFirstDown(requireUnconsumed = false)
                                if (currentLocked) return@awaitEachGesture
                                val n = pattern.gridSize
                                var lastCell = -1
                                fun paintAt(pos: Offset, isFirst: Boolean) {
                                    if (size.width <= 0 || size.height <= 0) return
                                    val col = ((pos.x / size.width) * n).toInt().coerceIn(0, n - 1)
                                    val row = ((pos.y / size.height) * n).toInt().coerceIn(0, n - 1)
                                    val idx = row * n + col
                                    if (idx != lastCell) {
                                        lastCell = idx
                                        currentOnPaint(idx, isFirst)
                                    }
                                }
                                paintAt(down.position, isFirst = true)
                                down.consume()
                                while (true) {
                                    val event = awaitPointerEvent()
                                    val active = event.changes.firstOrNull { it.id == down.id } ?: break
                                    if (!active.pressed) break
                                    paintAt(active.position, isFirst = false)
                                    active.consume()
                                }
                            }
                        }
                        .testTag("pixel_grid_canvas_$playerIndex")
                ) {
                    val n = pattern.gridSize
                    val pad = 6.dp.toPx()
                    val boardSize = (size.minDimension - pad * 2f).coerceAtLeast(1f)
                    val cellSize = boardSize / n
                    val originX = (size.width - boardSize) / 2f
                    val originY = (size.height - boardSize) / 2f
                    val gap = (cellSize * 0.08f).coerceIn(1.5f, 4f)
                    val corner = (cellSize * 0.18f).coerceIn(3f, 9f)

                    for (r in 0 until n) {
                        for (c in 0 until n) {
                            val idx = r * n + c
                            val left = originX + c * cellSize + gap / 2f
                            val top = originY + r * cellSize + gap / 2f
                            val side = cellSize - gap
                            val paintedIdx = state.paintedCells[idx]
                            val targetIdx = pattern.targetColorIndex(r, c)

                            val fillColor = when {
                                paintedIdx != null -> pattern.palette[paintedIdx % pattern.palette.size]
                                isGuidedMode && targetIdx != null ->
                                    pattern.palette[targetIdx].copy(alpha = 0.14f)
                                else -> Color(0xFFF8FAFC)
                            }

                            drawRoundRect(
                                color = fillColor,
                                topLeft = Offset(left, top),
                                size = Size(side, side),
                                cornerRadius = CornerRadius(corner, corner)
                            )

                            val borderColor = when {
                                paintedIdx != null -> Color.White.copy(alpha = 0.35f)
                                isGuidedMode && targetIdx != null && targetIdx == state.selectedColorIndex && !state.isEraser ->
                                    pattern.palette[targetIdx].copy(alpha = 0.75f)
                                else -> Color(0xFFCBD5E1)
                            }
                            drawRoundRect(
                                color = borderColor,
                                topLeft = Offset(left, top),
                                size = Size(side, side),
                                cornerRadius = CornerRadius(corner, corner),
                                style = Stroke(
                                    width = if (isGuidedMode && targetIdx == state.selectedColorIndex && paintedIdx == null && !state.isEraser) 2.2f else 1f
                                )
                            )

                            if (isGuidedMode && targetIdx != null && paintedIdx == null) {
                                hintTextPaint.textSize = (side * 0.44f).coerceIn(10f, 26f)
                                hintTextPaint.color = pattern.palette[targetIdx].toArgb()
                                drawIntoCanvas { canvas ->
                                    canvas.nativeCanvas.drawText(
                                        "${targetIdx + 1}",
                                        left + side / 2f,
                                        top + side / 2f - (hintTextPaint.descent() + hintTextPaint.ascent()) / 2f,
                                        hintTextPaint
                                    )
                                }
                            }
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
                    text = "$progressPercent%",
                    fontSize = 11.sp,
                    fontWeight = FontWeight.ExtraBold,
                    color = laneTheme.accent,
                    modifier = Modifier.padding(horizontal = 8.dp, vertical = 3.dp)
                )
            }
        }

        // Compact Palette + Tools Bar
        ResizableBottomToolbarContainer(
            tag = "pixel_toolbar_resize_$playerIndex",
            compact = !isSinglePlayer
        ) {
        Surface(
            shape = RoundedCornerShape(14.dp),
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
                val dotSize = if (isSinglePlayer) 38.dp else 28.dp
                pattern.palette.forEachIndexed { idx, col ->
                    val selected = !state.isEraser && state.selectedColorIndex == idx
                    Box(
                        modifier = Modifier
                            .size(dotSize)
                            .clip(CircleShape)
                            .background(col)
                            .border(
                                width = if (selected) 3.dp else 1.5.dp,
                                color = if (selected) MaterialTheme.colorScheme.onSurface else Color.White,
                                shape = CircleShape
                            )
                            .clickable(enabled = !isBoardLocked) { onSelectColor(idx) }
                            .testTag("pixel_${playerIndex}_color_${idx + 1}"),
                        contentAlignment = Alignment.Center
                    ) {
                        Text(
                            text = "${idx + 1}",
                            fontSize = if (isSinglePlayer) 13.sp else 11.sp,
                            fontWeight = FontWeight.ExtraBold,
                            color = contrastLabelColor(col)
                        )
                    }
                }

                IconButton(
                    onClick = onToggleEraser,
                    enabled = !isBoardLocked,
                    modifier = Modifier
                        .size(if (isSinglePlayer) 38.dp else 30.dp)
                        .clip(RoundedCornerShape(10.dp))
                        .background(if (state.isEraser) laneTheme.accent else Color.Transparent)
                        .testTag("pixel_${playerIndex}_eraser")
                ) {
                    Icon(
                        imageVector = Icons.Rounded.AutoFixNormal,
                        contentDescription = "Eraser",
                        tint = if (state.isEraser) Color.White else MaterialTheme.colorScheme.onSurfaceVariant,
                        modifier = Modifier.size(18.dp)
                    )
                }

                IconButton(
                    onClick = onUndo,
                    enabled = !isBoardLocked && state.undoHistory.isNotEmpty(),
                    modifier = Modifier.size(if (isSinglePlayer) 36.dp else 28.dp)
                ) {
                    Icon(
                        imageVector = Icons.AutoMirrored.Rounded.Undo,
                        contentDescription = "Undo",
                        modifier = Modifier.size(18.dp)
                    )
                }

                IconButton(
                    onClick = onClear,
                    enabled = !isBoardLocked && state.paintedCells.isNotEmpty(),
                    modifier = Modifier.size(if (isSinglePlayer) 36.dp else 28.dp)
                ) {
                    Icon(
                        imageVector = Icons.Rounded.DeleteOutline,
                        contentDescription = "Clear",
                        tint = MaterialTheme.colorScheme.error,
                        modifier = Modifier.size(18.dp)
                    )
                }

                if (!isGuidedMode) {
                    IconButton(
                        onClick = onMarkDone,
                        enabled = !isBoardLocked && state.paintedCells.isNotEmpty(),
                        modifier = Modifier
                            .size(if (isSinglePlayer) 38.dp else 30.dp)
                            .clip(RoundedCornerShape(10.dp))
                            .background(Color(0xFF16A34A))
                            .testTag("pixel_${playerIndex}_done")
                    ) {
                        Icon(
                            imageVector = Icons.Rounded.CheckCircle,
                            contentDescription = "Finish Pixel Art",
                            tint = Color.White,
                            modifier = Modifier.size(18.dp)
                        )
                    }
                }
            }
        }
        }
    }
}

private fun renderPixelArtToBitmap(
    pattern: PixelArtPattern,
    paintedCells: Map<Int, Int>,
    sizePx: Int
): Bitmap {
    val bmp = Bitmap.createBitmap(sizePx, sizePx, Bitmap.Config.ARGB_8888)
    val canvas = AndroidCanvas(bmp)
    canvas.drawColor(AndroidColor.WHITE)

    val pad = sizePx * 0.05f
    val boardSize = sizePx - pad * 2f
    val n = pattern.gridSize
    val cellSize = boardSize / n
    val gap = cellSize * 0.07f
    val corner = cellSize * 0.16f

    val fillPaint = AndroidPaint(AndroidPaint.ANTI_ALIAS_FLAG).apply {
        style = AndroidPaint.Style.FILL
    }
    val borderPaint = AndroidPaint(AndroidPaint.ANTI_ALIAS_FLAG).apply {
        style = AndroidPaint.Style.STROKE
        strokeWidth = 2f
        color = AndroidColor.parseColor("#CBD5E1")
    }

    for (r in 0 until n) {
        for (c in 0 until n) {
            val idx = r * n + c
            val left = pad + c * cellSize + gap / 2f
            val top = pad + r * cellSize + gap / 2f
            val side = cellSize - gap
            val rect = RectF(left, top, left + side, top + side)

            val colorIdx = paintedCells[idx]
            fillPaint.color = if (colorIdx != null) {
                pattern.palette[colorIdx % pattern.palette.size].toArgb()
            } else {
                AndroidColor.parseColor("#F8FAFC")
            }
            canvas.drawRoundRect(rect, corner, corner, fillPaint)
            canvas.drawRoundRect(rect, corner, corner, borderPaint)
        }
    }
    return bmp
}
