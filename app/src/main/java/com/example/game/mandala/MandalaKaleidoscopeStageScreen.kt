package com.example.game.mandala

import android.graphics.Bitmap
import android.graphics.Canvas as AndroidCanvas
import android.graphics.Color as AndroidColor
import android.graphics.Paint as AndroidPaint
import android.graphics.Path as AndroidPath
import androidx.activity.compose.BackHandler
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.gestures.detectDragGestures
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
import androidx.compose.material.icons.rounded.AutoFixNormal
import androidx.compose.material.icons.rounded.Brush
import androidx.compose.material.icons.rounded.CheckCircle
import androidx.compose.material.icons.rounded.ColorLens
import androidx.compose.material.icons.rounded.DarkMode
import androidx.compose.material.icons.rounded.DeleteOutline
import androidx.compose.material.icons.rounded.FilterVintage
import androidx.compose.material.icons.rounded.LightMode
import androidx.compose.material.icons.rounded.RestartAlt
import androidx.compose.material.icons.rounded.SaveAlt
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
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.Path
import androidx.compose.ui.graphics.StrokeCap
import androidx.compose.ui.graphics.StrokeJoin
import androidx.compose.ui.graphics.drawscope.DrawScope
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.graphics.toArgb
import androidx.compose.ui.input.pointer.pointerInput
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.example.multiplayer.MultiplayerSplitStage
import com.example.ui.components.InlineCustomColorPickerOverlay
import com.example.ui.components.WinnerCelebrationOverlay
import com.example.ui.components.ResizableBottomToolbarContainer
import com.example.ui.components.ZoomableGameCanvasBox
import com.example.ui.components.contrastLabelColor
import com.example.ui.theme.LocalIsDarkStudio
import com.example.ui.theme.PlayerLaneTheme
import com.example.viewmodel.DrawableUiState
import kotlin.math.PI
import kotlin.math.cos
import kotlin.math.sin

private val MandalaPresets = listOf(
    Color(0xFF38BDF8), // Electric Cyan
    Color(0xFFF43F5E), // Neon Rose
    Color(0xFFFACC15), // Bright Gold
    Color(0xFF34D399), // Mint Glow
    Color(0xFFA855F7)  // Vibrant Violet
)

private enum class MandalaStrokeSize(val label: String, val ratio: Float) {
    FINE("S", 0.011f),
    MEDIUM("M", 0.020f),
    BOLD("L", 0.032f);

    fun next(): MandalaStrokeSize = when (this) {
        FINE -> MEDIUM
        MEDIUM -> BOLD
        BOLD -> FINE
    }
}

private data class MandalaStroke(
    val points: List<Pair<Float, Float>>, // normalized (0..1, 0..1)
    val color: Color,
    val isRainbow: Boolean,
    val isEraser: Boolean,
    val strokeRatio: Float,
    val foldCount: Int
)

private data class MandalaLaneState(
    val strokes: List<MandalaStroke> = emptyList(),
    val presets: List<Color> = MandalaPresets,
    val selectedPresetIndex: Int? = 0,
    val activeColor: Color = MandalaPresets[0],
    val isRainbow: Boolean = true,
    val isEraser: Boolean = false,
    val strokeSize: MandalaStrokeSize = MandalaStrokeSize.MEDIUM
)

/**
 * Game 10: Mandala Kaleidoscope (Art & Math — Full 1P and 2P–4P Vertical Split-Screen).
 * Every finger stroke mirrors radially across 6, 8, or 12 kaleidoscope sectors with glowing trails!
 */
@Composable
fun MandalaKaleidoscopeStageScreen(
    uiState: DrawableUiState,
    onNavigateBack: () -> Unit,
    onPlayerCountChange: (Int) -> Unit,
    onEditPlayerName: (Int) -> Unit,
    onTimerClick: () -> Unit,
    onTriggerWinner: (playerIndex: Int, title: String) -> Unit,
    onSaveArtworks: (title: String, bitmaps: List<Bitmap>) -> Unit,
    onDismissWinnerCelebration: () -> Unit,
    onRegisterSnapshotProvider: ((() -> List<Bitmap>)?) -> Unit,
    onRegisterProgressProvider: ((() -> List<Int>)?) -> Unit
) {
    BackHandler(onBack = onNavigateBack)

    val foldOptions = remember { listOf(6, 8, 12) }
    var foldOptionIndex by remember { mutableIntStateOf(1) } // 8-way default
    var isMidnightCanvas by remember { mutableStateOf(true) }
    val foldCount = foldOptions[foldOptionIndex % foldOptions.size]

    val laneStates = remember {
        mutableStateListOf(
            MandalaLaneState(),
            MandalaLaneState(),
            MandalaLaneState(),
            MandalaLaneState()
        )
    }

    fun resetAllLanes() {
        for (i in 0 until 4) {
            laneStates[i] = MandalaLaneState()
        }
        onDismissWinnerCelebration()
    }

    DisposableEffect(foldCount, isMidnightCanvas, uiState.playerCount) {
        onRegisterSnapshotProvider {
            (0 until uiState.playerCount).map { idx ->
                renderMandalaToBitmap(
                    strokes = laneStates[idx].strokes,
                    isMidnightCanvas = isMidnightCanvas,
                    sizePx = 720
                )
            }
        }
        onRegisterProgressProvider {
            (0 until uiState.playerCount).map { idx ->
                (laneStates[idx].strokes.size * 12).coerceIn(0, 100)
            }
        }
        onDispose {
            onRegisterSnapshotProvider(null)
            onRegisterProgressProvider(null)
        }
    }

    Box(modifier = Modifier.fillMaxSize()) {
        MultiplayerSplitStage(
            game = uiState.activeGame,
            sessionSubtitle = "${foldCount}-Way Radial Kaleidoscope • ${if (isMidnightCanvas) "Neon Glow" else "Paper Studio"}",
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
                    onClick = { foldOptionIndex = (foldOptionIndex + 1) % foldOptions.size },
                    modifier = Modifier.testTag("mandala_fold_button")
                ) {
                    Icon(imageVector = Icons.Rounded.FilterVintage, contentDescription = null, modifier = Modifier.size(16.dp))
                    Spacer(modifier = Modifier.width(4.dp))
                    Text("${foldCount}× Symmetry")
                }

                FilledTonalButton(
                    onClick = { isMidnightCanvas = !isMidnightCanvas },
                    modifier = Modifier.testTag("mandala_bg_toggle")
                ) {
                    Icon(
                        imageVector = if (isMidnightCanvas) Icons.Rounded.DarkMode else Icons.Rounded.LightMode,
                        contentDescription = null,
                        modifier = Modifier.size(16.dp)
                    )
                    Spacer(modifier = Modifier.width(4.dp))
                    Text(if (isMidnightCanvas) "Glow" else "Paper")
                }

                Button(
                    onClick = {
                        val bitmaps = (0 until uiState.playerCount).map { idx ->
                            renderMandalaToBitmap(
                                strokes = laneStates[idx].strokes,
                                isMidnightCanvas = isMidnightCanvas,
                                sizePx = 768
                            )
                        }
                        onSaveArtworks("Mandala ${foldCount}x", bitmaps)
                    },
                    colors = ButtonDefaults.buttonColors(
                        containerColor = MaterialTheme.colorScheme.tertiary,
                        contentColor = MaterialTheme.colorScheme.onTertiary
                    ),
                    modifier = Modifier.testTag("mandala_save_button")
                ) {
                    Icon(imageVector = Icons.Rounded.SaveAlt, contentDescription = null, modifier = Modifier.size(17.dp))
                    Spacer(modifier = Modifier.width(4.dp))
                    Text("Save")
                }

                IconButton(
                    onClick = { resetAllLanes() },
                    modifier = Modifier.testTag("mandala_reset_all")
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
            MandalaLane(
                playerIndex = playerIndex,
                isSinglePlayer = uiState.playerCount == 1,
                laneTheme = laneTheme,
                foldCount = foldCount,
                isMidnightCanvas = isMidnightCanvas,
                state = state,
                isBoardLocked = uiState.isBoardLocked,
                onStartStroke = { pt ->
                    val cur = laneStates[playerIndex]
                    val stroke = MandalaStroke(
                        points = listOf(pt),
                        color = cur.activeColor,
                        isRainbow = cur.isRainbow,
                        isEraser = cur.isEraser,
                        strokeRatio = if (cur.isEraser) cur.strokeSize.ratio * 1.6f else cur.strokeSize.ratio,
                        foldCount = foldCount
                    )
                    laneStates[playerIndex] = cur.copy(strokes = cur.strokes + stroke)
                },
                onAppendPoint = { pt ->
                    val cur = laneStates[playerIndex]
                    if (cur.strokes.isNotEmpty()) {
                        val last = cur.strokes.last()
                        val updated = last.copy(points = last.points + pt)
                        laneStates[playerIndex] = cur.copy(strokes = cur.strokes.dropLast(1) + updated)
                    }
                },
                onSelectPreset = { slot ->
                    val cur = laneStates[playerIndex]
                    laneStates[playerIndex] = cur.copy(
                        selectedPresetIndex = slot,
                        activeColor = cur.presets[slot],
                        isRainbow = false,
                        isEraser = false
                    )
                },
                onApplyCustomColor = { col ->
                    laneStates[playerIndex] = laneStates[playerIndex].copy(
                        selectedPresetIndex = null,
                        activeColor = col,
                        isRainbow = false,
                        isEraser = false
                    )
                },
                onAssignCustomPreset = { slot, col ->
                    val cur = laneStates[playerIndex]
                    val updatedPresets = cur.presets.toMutableList().apply { this[slot] = col }
                    laneStates[playerIndex] = cur.copy(
                        presets = updatedPresets,
                        selectedPresetIndex = slot,
                        activeColor = col,
                        isRainbow = false,
                        isEraser = false
                    )
                },
                onToggleRainbow = {
                    val cur = laneStates[playerIndex]
                    laneStates[playerIndex] = cur.copy(isRainbow = !cur.isRainbow, isEraser = false)
                },
                onCycleBrushSize = {
                    val cur = laneStates[playerIndex]
                    laneStates[playerIndex] = cur.copy(strokeSize = cur.strokeSize.next())
                },
                onToggleEraser = {
                    val cur = laneStates[playerIndex]
                    laneStates[playerIndex] = cur.copy(isEraser = !cur.isEraser)
                },
                onUndo = {
                    val cur = laneStates[playerIndex]
                    if (cur.strokes.isNotEmpty()) {
                        laneStates[playerIndex] = cur.copy(strokes = cur.strokes.dropLast(1))
                    }
                },
                onClear = {
                    laneStates[playerIndex] = laneStates[playerIndex].copy(strokes = emptyList())
                },
                onMarkDone = {
                    onTriggerWinner(playerIndex, "Mandala Kaleidoscope (${foldCount}×)")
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
                onPlayNewRound = { resetAllLanes() }
            )
        }
    }
}

@Composable
private fun MandalaLane(
    playerIndex: Int,
    isSinglePlayer: Boolean,
    laneTheme: PlayerLaneTheme,
    foldCount: Int,
    isMidnightCanvas: Boolean,
    state: MandalaLaneState,
    isBoardLocked: Boolean,
    onStartStroke: (Pair<Float, Float>) -> Unit,
    onAppendPoint: (Pair<Float, Float>) -> Unit,
    onSelectPreset: (Int) -> Unit,
    onApplyCustomColor: (Color) -> Unit,
    onAssignCustomPreset: (Int, Color) -> Unit,
    onToggleRainbow: () -> Unit,
    onCycleBrushSize: () -> Unit,
    onToggleEraser: () -> Unit,
    onUndo: () -> Unit,
    onClear: () -> Unit,
    onMarkDone: () -> Unit,
    modifier: Modifier = Modifier
) {
    val isDark = LocalIsDarkStudio.current
    var showCustomPicker by remember(playerIndex) { mutableStateOf(false) }
    val currentStart by rememberUpdatedState(onStartStroke)
    val currentAppend by rememberUpdatedState(onAppendPoint)
    val currentLocked by rememberUpdatedState(isBoardLocked)

    val rainbowRing = remember {
        Brush.sweepGradient(
            listOf(
                Color(0xFFEF4444), Color(0xFFFACC15), Color(0xFF22C55E),
                Color(0xFF38BDF8), Color(0xFF9333EA), Color(0xFFEC4899), Color(0xFFEF4444)
            )
        )
    }

    Box(modifier = modifier.fillMaxSize()) {
        Column(
            modifier = Modifier
                .fillMaxSize()
                .background(if (isSinglePlayer) MaterialTheme.colorScheme.background else laneTheme.surfaceTint(isDark))
                .padding(if (isSinglePlayer) 8.dp else 4.dp),
            horizontalAlignment = Alignment.CenterHorizontally,
            verticalArrangement = Arrangement.spacedBy(5.dp)
        ) {
            ZoomableGameCanvasBox(
                resetKey = foldCount,
                accentColor = laneTheme.accent,
                isBoardLocked = isBoardLocked,
                tagPrefix = "mandala_$playerIndex",
                modifier = Modifier
                    .fillMaxWidth()
                    .weight(1f)
            ) {
                val canvasBg = if (isMidnightCanvas) Color(0xFF0B1120) else Color.White
                Box(
                    modifier = Modifier
                        .fillMaxHeight()
                        .aspectRatio(1f, matchHeightConstraintsFirst = true)
                        .clip(RoundedCornerShape(16.dp))
                        .background(canvasBg)
                        .border(
                            1.5.dp,
                            if (isMidnightCanvas) laneTheme.accent.copy(alpha = 0.55f)
                            else MaterialTheme.colorScheme.outlineVariant,
                            RoundedCornerShape(16.dp)
                        )
                        .pointerInput(foldCount, state.activeColor, state.isRainbow, state.isEraser, state.strokeSize) {
                            detectDragGestures(
                                onDragStart = { pos ->
                                    if (!currentLocked && size.width > 0 && size.height > 0) {
                                        currentStart(
                                            (pos.x / size.width).coerceIn(0f, 1f) to
                                                (pos.y / size.height).coerceIn(0f, 1f)
                                        )
                                    }
                                },
                                onDrag = { change, _ ->
                                    change.consume()
                                    if (!currentLocked && size.width > 0 && size.height > 0) {
                                        currentAppend(
                                            (change.position.x / size.width).coerceIn(0f, 1f) to
                                                (change.position.y / size.height).coerceIn(0f, 1f)
                                        )
                                    }
                                }
                            )
                        }
                        .testTag("mandala_canvas_$playerIndex")
                ) {
                    Canvas(modifier = Modifier.fillMaxSize()) {
                        val cx = size.width / 2f
                        val cy = size.height / 2f
                        val radius = size.minDimension * 0.47f
                        val guideColor = if (isMidnightCanvas) {
                            Color.White.copy(alpha = 0.12f)
                        } else {
                            Color(0xFF94A3B8).copy(alpha = 0.25f)
                        }

                        // Concentric mandala rings & radial symmetry spokes
                        for (ring in 1..3) {
                            drawCircle(
                                color = guideColor,
                                radius = radius * (ring / 3f),
                                center = Offset(cx, cy),
                                style = Stroke(width = 1.5f)
                            )
                        }
                        for (i in 0 until foldCount) {
                            val angle = (2.0 * PI * i) / foldCount
                            drawLine(
                                color = guideColor,
                                start = Offset(cx, cy),
                                end = Offset(
                                    cx + (radius * cos(angle)).toFloat(),
                                    cy + (radius * sin(angle)).toFloat()
                                ),
                                strokeWidth = 1.5f
                            )
                        }

                        // Draw all strokes mirrored & rotated across kaleidoscope sectors
                        state.strokes.forEach { stroke ->
                            drawMandalaStroke(
                                stroke = stroke,
                                canvasBg = canvasBg,
                                isGlow = isMidnightCanvas
                            )
                        }
                    }
                }
            }

            // Compact Color + Kaleidoscope Controls Dock
            ResizableBottomToolbarContainer(
                tag = "mandala_toolbar_resize_$playerIndex",
                compact = !isSinglePlayer
            ) {
            Surface(
                shape = RoundedCornerShape(14.dp),
                color = MaterialTheme.colorScheme.surface,
                border = BorderStroke(1.dp, MaterialTheme.colorScheme.outlineVariant),
                modifier = Modifier.fillMaxWidth()
            ) {
                Column(
                    modifier = Modifier.padding(horizontal = 6.dp, vertical = 4.dp),
                    verticalArrangement = Arrangement.spacedBy(4.dp)
                ) {
                    Row(
                        modifier = Modifier.fillMaxWidth(),
                        horizontalArrangement = Arrangement.SpaceEvenly,
                        verticalAlignment = Alignment.CenterVertically
                    ) {
                        val swatchSize = if (isSinglePlayer) 36.dp else 28.dp
                        state.presets.forEachIndexed { idx, col ->
                            val selected = !state.isRainbow && !state.isEraser && state.selectedPresetIndex == idx
                            Box(
                                modifier = Modifier
                                    .size(swatchSize)
                                    .clip(CircleShape)
                                    .background(col)
                                    .border(
                                        width = if (selected) 3.dp else 1.5.dp,
                                        color = if (selected) MaterialTheme.colorScheme.onSurface else Color.White,
                                        shape = CircleShape
                                    )
                                    .clickable(enabled = !isBoardLocked) { onSelectPreset(idx) },
                                contentAlignment = Alignment.Center
                            ) {
                                Text(
                                    text = "${idx + 1}",
                                    fontSize = 11.sp,
                                    fontWeight = FontWeight.ExtraBold,
                                    color = contrastLabelColor(col)
                                )
                            }
                        }

                        Box(
                            modifier = Modifier
                                .size(swatchSize)
                                .clip(CircleShape)
                                .background(rainbowRing)
                                .clickable(enabled = !isBoardLocked) { showCustomPicker = true },
                            contentAlignment = Alignment.Center
                        ) {
                            Icon(
                                imageVector = Icons.Rounded.ColorLens,
                                contentDescription = "Custom Color",
                                tint = Color.White,
                                modifier = Modifier.size(16.dp)
                            )
                        }
                    }

                    Row(
                        modifier = Modifier.fillMaxWidth(),
                        horizontalArrangement = Arrangement.SpaceEvenly,
                        verticalAlignment = Alignment.CenterVertically
                    ) {
                        IconButton(
                            onClick = onToggleRainbow,
                            enabled = !isBoardLocked,
                            modifier = Modifier
                                .size(34.dp)
                                .clip(RoundedCornerShape(10.dp))
                                .background(if (state.isRainbow) Color(0xFF9333EA) else Color.Transparent)
                        ) {
                            Icon(
                                imageVector = Icons.Rounded.AutoAwesome,
                                contentDescription = "Rainbow Neon",
                                tint = if (state.isRainbow) Color.White else MaterialTheme.colorScheme.onSurfaceVariant,
                                modifier = Modifier.size(18.dp)
                            )
                        }

                        Surface(
                            shape = RoundedCornerShape(10.dp),
                            color = MaterialTheme.colorScheme.surfaceContainerLow,
                            border = BorderStroke(1.dp, MaterialTheme.colorScheme.outlineVariant),
                            modifier = Modifier
                                .clip(RoundedCornerShape(10.dp))
                                .clickable(enabled = !isBoardLocked, onClick = onCycleBrushSize)
                        ) {
                            Row(
                                modifier = Modifier.padding(horizontal = 7.dp, vertical = 5.dp),
                                verticalAlignment = Alignment.CenterVertically,
                                horizontalArrangement = Arrangement.spacedBy(3.dp)
                            ) {
                                Icon(
                                    imageVector = Icons.Rounded.Brush,
                                    contentDescription = "Brush Size",
                                    tint = laneTheme.accent,
                                    modifier = Modifier.size(15.dp)
                                )
                                Text(
                                    text = state.strokeSize.label,
                                    fontSize = 11.sp,
                                    fontWeight = FontWeight.ExtraBold,
                                    color = MaterialTheme.colorScheme.onSurface
                                )
                            }
                        }

                        IconButton(
                            onClick = onToggleEraser,
                            enabled = !isBoardLocked,
                            modifier = Modifier
                                .size(34.dp)
                                .clip(RoundedCornerShape(10.dp))
                                .background(if (state.isEraser) laneTheme.accent else Color.Transparent)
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
                            enabled = !isBoardLocked && state.strokes.isNotEmpty(),
                            modifier = Modifier.size(34.dp)
                        ) {
                            Icon(
                                imageVector = Icons.AutoMirrored.Rounded.Undo,
                                contentDescription = "Undo",
                                modifier = Modifier.size(18.dp)
                            )
                        }

                        IconButton(
                            onClick = onClear,
                            enabled = !isBoardLocked && state.strokes.isNotEmpty(),
                            modifier = Modifier.size(34.dp)
                        ) {
                            Icon(
                                imageVector = Icons.Rounded.DeleteOutline,
                                contentDescription = "Clear",
                                tint = MaterialTheme.colorScheme.error,
                                modifier = Modifier.size(18.dp)
                            )
                        }

                        IconButton(
                            onClick = onMarkDone,
                            enabled = !isBoardLocked && state.strokes.isNotEmpty(),
                            modifier = Modifier
                                .size(34.dp)
                                .clip(RoundedCornerShape(10.dp))
                                .background(Color(0xFF16A34A))
                                .testTag("mandala_done_$playerIndex")
                        ) {
                            Icon(
                                imageVector = Icons.Rounded.CheckCircle,
                                contentDescription = "Finish Mandala",
                                tint = Color.White,
                                modifier = Modifier.size(18.dp)
                            )
                        }
                    }
                }
            }
            }
        }

        if (showCustomPicker && !isBoardLocked) {
            InlineCustomColorPickerOverlay(
                playerIndex = playerIndex,
                initialColor = state.activeColor,
                currentPresets = state.presets,
                onUseColorNow = onApplyCustomColor,
                onAssignToPreset = onAssignCustomPreset,
                onDismiss = { showCustomPicker = false }
            )
        }
    }
}

private fun DrawScope.drawMandalaStroke(
    stroke: MandalaStroke,
    canvasBg: Color,
    isGlow: Boolean
) {
    if (stroke.points.isEmpty()) return
    val w = size.width
    val h = size.height
    val cx = w / 2f
    val cy = h / 2f
    val widthPx = (stroke.strokeRatio * size.minDimension).coerceAtLeast(3.5f)
    val folds = stroke.foldCount.coerceAtLeast(2)

    fun transform(nx: Float, ny: Float, angleRad: Double, mirrorY: Boolean): Offset {
        val dx = nx * w - cx
        val dy = (ny * h - cy).let { if (mirrorY) -it else it }
        val cosA = cos(angleRad).toFloat()
        val sinA = sin(angleRad).toFloat()
        return Offset(
            x = cx + dx * cosA - dy * sinA,
            y = cy + dx * sinA + dy * cosA
        )
    }

    for (sector in 0 until folds) {
        val angle = (2.0 * PI * sector) / folds
        for (mirrorY in listOf(false, true)) {
            if (stroke.isRainbow && !stroke.isEraser) {
                if (stroke.points.size == 1) {
                    val p = transform(stroke.points[0].first, stroke.points[0].second, angle, mirrorY)
                    val hue = ((sector * 360f) / folds) % 360f
                    val col = Color(AndroidColor.HSVToColor(floatArrayOf(hue, 0.9f, 1f)))
                    drawCircle(color = col, radius = widthPx / 2f, center = p)
                } else {
                    for (i in 1 until stroke.points.size) {
                        val p1 = transform(stroke.points[i - 1].first, stroke.points[i - 1].second, angle, mirrorY)
                        val p2 = transform(stroke.points[i].first, stroke.points[i].second, angle, mirrorY)
                        val hue = ((i * 9 + sector * 22) % 360).toFloat()
                        val col = Color(AndroidColor.HSVToColor(floatArrayOf(hue, 0.88f, 1f)))
                        if (isGlow) {
                            drawLine(
                                color = col.copy(alpha = 0.25f),
                                start = p1,
                                end = p2,
                                strokeWidth = widthPx * 2.1f,
                                cap = StrokeCap.Round
                            )
                        }
                        drawLine(
                            color = col,
                            start = p1,
                            end = p2,
                            strokeWidth = widthPx,
                            cap = StrokeCap.Round
                        )
                    }
                }
            } else {
                val drawCol = if (stroke.isEraser) canvasBg else stroke.color
                if (stroke.points.size == 1) {
                    val p = transform(stroke.points[0].first, stroke.points[0].second, angle, mirrorY)
                    drawCircle(color = drawCol, radius = widthPx / 2f, center = p)
                } else {
                    val path = Path().apply {
                        val p0 = transform(stroke.points[0].first, stroke.points[0].second, angle, mirrorY)
                        moveTo(p0.x, p0.y)
                        for (i in 1 until stroke.points.size) {
                            val pi = transform(stroke.points[i].first, stroke.points[i].second, angle, mirrorY)
                            lineTo(pi.x, pi.y)
                        }
                    }
                    if (isGlow && !stroke.isEraser) {
                        drawPath(
                            path = path,
                            color = drawCol.copy(alpha = 0.24f),
                            style = Stroke(width = widthPx * 2.2f, cap = StrokeCap.Round, join = StrokeJoin.Round)
                        )
                    }
                    drawPath(
                        path = path,
                        color = drawCol,
                        style = Stroke(width = widthPx, cap = StrokeCap.Round, join = StrokeJoin.Round)
                    )
                }
            }
        }
    }
}

private fun renderMandalaToBitmap(
    strokes: List<MandalaStroke>,
    isMidnightCanvas: Boolean,
    sizePx: Int
): Bitmap {
    val bmp = Bitmap.createBitmap(sizePx, sizePx, Bitmap.Config.ARGB_8888)
    val canvas = AndroidCanvas(bmp)
    val bgInt = if (isMidnightCanvas) AndroidColor.parseColor("#0B1120") else AndroidColor.WHITE
    canvas.drawColor(bgInt)

    val cx = sizePx / 2f
    val cy = sizePx / 2f
    val paint = AndroidPaint(AndroidPaint.ANTI_ALIAS_FLAG).apply {
        style = AndroidPaint.Style.STROKE
        strokeCap = AndroidPaint.Cap.ROUND
        strokeJoin = AndroidPaint.Join.ROUND
    }

    fun transform(nx: Float, ny: Float, angleRad: Double, mirrorY: Boolean): Pair<Float, Float> {
        val dx = nx * sizePx - cx
        val dy = (ny * sizePx - cy).let { if (mirrorY) -it else it }
        val cosA = cos(angleRad).toFloat()
        val sinA = sin(angleRad).toFloat()
        return (cx + dx * cosA - dy * sinA) to (cy + dx * sinA + dy * cosA)
    }

    strokes.forEach { stroke ->
        if (stroke.points.isEmpty()) return@forEach
        val widthPx = (stroke.strokeRatio * sizePx).coerceAtLeast(4f)
        val folds = stroke.foldCount.coerceAtLeast(2)
        for (sector in 0 until folds) {
            val angle = (2.0 * PI * sector) / folds
            for (mirrorY in listOf(false, true)) {
                if (stroke.isRainbow && !stroke.isEraser) {
                    paint.strokeWidth = widthPx
                    for (i in 1 until stroke.points.size) {
                        val (x1, y1) = transform(stroke.points[i - 1].first, stroke.points[i - 1].second, angle, mirrorY)
                        val (x2, y2) = transform(stroke.points[i].first, stroke.points[i].second, angle, mirrorY)
                        val hue = ((i * 9 + sector * 22) % 360).toFloat()
                        paint.color = AndroidColor.HSVToColor(floatArrayOf(hue, 0.88f, 1f))
                        canvas.drawLine(x1, y1, x2, y2, paint)
                    }
                } else {
                    paint.strokeWidth = widthPx
                    paint.color = if (stroke.isEraser) bgInt else stroke.color.toArgb()
                    val path = AndroidPath()
                    val (x0, y0) = transform(stroke.points[0].first, stroke.points[0].second, angle, mirrorY)
                    path.moveTo(x0, y0)
                    for (i in 1 until stroke.points.size) {
                        val (xi, yi) = transform(stroke.points[i].first, stroke.points[i].second, angle, mirrorY)
                        path.lineTo(xi, yi)
                    }
                    canvas.drawPath(path, paint)
                }
            }
        }
    }
    return bmp
}
