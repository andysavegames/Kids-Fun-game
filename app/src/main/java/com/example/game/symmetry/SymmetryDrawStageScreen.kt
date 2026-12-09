package com.example.game.symmetry

import android.graphics.Bitmap
import android.graphics.Canvas as AndroidCanvas
import android.graphics.Color as AndroidColor
import android.graphics.DashPathEffect
import android.graphics.Paint as AndroidPaint
import android.graphics.Path as AndroidPath
import androidx.activity.compose.BackHandler
import com.example.ui.components.ResizableBottomToolbarContainer
import com.example.ui.components.ZoomableGameCanvasBox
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
import androidx.compose.material.icons.rounded.CheckCircle
import androidx.compose.material.icons.rounded.CleaningServices
import androidx.compose.material.icons.rounded.ColorLens
import androidx.compose.material.icons.rounded.DeleteOutline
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
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.Path
import androidx.compose.ui.graphics.PathEffect
import androidx.compose.ui.graphics.StrokeCap
import androidx.compose.ui.graphics.StrokeJoin
import androidx.compose.ui.graphics.drawscope.DrawScope
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.graphics.toArgb
import androidx.compose.ui.input.pointer.pointerInput
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import com.example.multiplayer.MultiplayerSplitStage
import com.example.ui.components.InlineCustomColorPickerOverlay
import com.example.ui.components.WinnerCelebrationOverlay
import com.example.ui.components.contrastLabelColor
import com.example.ui.theme.DefaultFivePresets
import com.example.ui.theme.LocalIsDarkStudio
import com.example.ui.theme.PlayerLaneTheme
import com.example.viewmodel.DrawableUiState

private enum class SymmetryTemplate(val title: String) {
    BUTTERFLY("Butterfly"),
    MASK("Carnival Mask"),
    ROBOT("Friendly Robot"),
    FREE_MIRROR("Free Mirror")
}

private data class SymmetryStroke(
    val points: List<Pair<Float, Float>>,
    val color: Color,
    val isRainbow: Boolean,
    val isEraser: Boolean,
    val strokeRatio: Float = 0.022f
)

private data class SymmetryLaneState(
    val strokes: List<SymmetryStroke> = emptyList(),
    val presets: List<Color> = DefaultFivePresets,
    val selectedPresetIndex: Int? = 0,
    val activeColor: Color = DefaultFivePresets[0],
    val isRainbow: Boolean = false,
    val isEraser: Boolean = false
)

/**
 * Game 3: Mirror / Symmetry Draw (1–4 Player Vertical Split-Screen Ready).
 * Left side shows a crisp half-outline (Butterfly, Mask, Robot, or Free Mirror).
 * Drawing on either side automatically mirrors cleanly across the vertical axis in real time!
 */
@Composable
fun SymmetryDrawStageScreen(
    uiState: DrawableUiState,
    onNavigateBack: () -> Unit,
    onPlayerCountChange: (Int) -> Unit,
    onEditPlayerName: (Int) -> Unit,
    onTimerClick: () -> Unit,
    onTriggerWinner: (playerIndex: Int, title: String) -> Unit,
    onSaveArtworks: (title: String, bitmaps: List<Bitmap>) -> Unit,
    onDismissWinnerCelebration: () -> Unit,
    onRegisterSnapshotProvider: ((() -> List<Bitmap>)?) -> Unit
) {
    BackHandler(onBack = onNavigateBack)

    var templateIndex by remember { mutableIntStateOf(0) }
    val template = SymmetryTemplate.entries[templateIndex % SymmetryTemplate.entries.size]

    val laneStates = remember {
        mutableStateListOf(
            SymmetryLaneState(),
            SymmetryLaneState(),
            SymmetryLaneState(),
            SymmetryLaneState()
        )
    }

    fun resetAllLanes() {
        for (i in 0 until 4) {
            laneStates[i] = SymmetryLaneState()
        }
        onDismissWinnerCelebration()
    }

    DisposableEffect(template, uiState.playerCount) {
        onRegisterSnapshotProvider {
            (0 until uiState.playerCount).map { idx ->
                renderSymmetryToBitmap(template, laneStates[idx].strokes, sizePx = 640)
            }
        }
        onDispose { onRegisterSnapshotProvider(null) }
    }

    Box(modifier = Modifier.fillMaxSize()) {
        MultiplayerSplitStage(
            game = uiState.activeGame,
            sessionSubtitle = "${template.title} • Live Mirror Axis",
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
                        templateIndex = (templateIndex + 1) % SymmetryTemplate.entries.size
                        resetAllLanes()
                    },
                    modifier = Modifier.testTag("symmetry_template_button")
                ) {
                    Text(template.title)
                }

                Button(
                    onClick = {
                        val bitmaps = (0 until uiState.playerCount).map { idx ->
                            renderSymmetryToBitmap(template, laneStates[idx].strokes, sizePx = 768)
                        }
                        onSaveArtworks("Mirror Draw — ${template.title}", bitmaps)
                    },
                    colors = ButtonDefaults.buttonColors(
                        containerColor = MaterialTheme.colorScheme.tertiary,
                        contentColor = MaterialTheme.colorScheme.onTertiary
                    ),
                    modifier = Modifier.testTag("symmetry_save_button")
                ) {
                    Icon(imageVector = Icons.Rounded.SaveAlt, contentDescription = null, modifier = Modifier.size(17.dp))
                    Spacer(modifier = Modifier.width(4.dp))
                    Text("Save")
                }

                IconButton(
                    onClick = { resetAllLanes() },
                    modifier = Modifier.testTag("symmetry_reset_all_button")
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
            SymmetryLane(
                playerIndex = playerIndex,
                isSinglePlayer = uiState.playerCount == 1,
                laneTheme = laneTheme,
                template = template,
                state = state,
                isBoardLocked = uiState.isBoardLocked,
                onStartStroke = { pt ->
                    val newStroke = SymmetryStroke(
                        points = listOf(pt),
                        color = state.activeColor,
                        isRainbow = state.isRainbow,
                        isEraser = state.isEraser,
                        strokeRatio = if (state.isEraser) 0.045f else 0.022f
                    )
                    laneStates[playerIndex] = state.copy(strokes = state.strokes + newStroke)
                },
                onAppendPoint = { pt ->
                    val current = laneStates[playerIndex]
                    if (current.strokes.isNotEmpty()) {
                        val last = current.strokes.last()
                        val updatedLast = last.copy(points = last.points + pt)
                        laneStates[playerIndex] = current.copy(
                            strokes = current.strokes.dropLast(1) + updatedLast
                        )
                    }
                },
                onSelectPreset = { slot ->
                    laneStates[playerIndex] = state.copy(
                        selectedPresetIndex = slot,
                        activeColor = state.presets[slot],
                        isRainbow = false,
                        isEraser = false
                    )
                },
                onToggleRainbow = {
                    laneStates[playerIndex] = state.copy(isRainbow = true, isEraser = false)
                },
                onToggleEraser = {
                    laneStates[playerIndex] = state.copy(isEraser = true, isRainbow = false)
                },
                onApplyCustomColor = { picked ->
                    val cur = laneStates[playerIndex]
                    laneStates[playerIndex] = cur.copy(
                        activeColor = picked,
                        selectedPresetIndex = null,
                        isRainbow = false,
                        isEraser = false
                    )
                },
                onAssignCustomPreset = { slot, picked ->
                    val cur = laneStates[playerIndex]
                    val newPresets = cur.presets.toMutableList().apply { this[slot] = picked }
                    laneStates[playerIndex] = cur.copy(
                        presets = newPresets,
                        selectedPresetIndex = slot,
                        activeColor = picked,
                        isRainbow = false,
                        isEraser = false
                    )
                },
                onUndo = {
                    if (state.strokes.isNotEmpty()) {
                        laneStates[playerIndex] = state.copy(strokes = state.strokes.dropLast(1))
                    }
                },
                onClear = {
                    laneStates[playerIndex] = state.copy(strokes = emptyList())
                },
                onMarkDone = {
                    onTriggerWinner(playerIndex, template.title)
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
                    templateIndex = (templateIndex + 1) % SymmetryTemplate.entries.size
                    resetAllLanes()
                }
            )
        }
    }
}

@Composable
private fun SymmetryLane(
    playerIndex: Int,
    isSinglePlayer: Boolean,
    laneTheme: PlayerLaneTheme,
    template: SymmetryTemplate,
    state: SymmetryLaneState,
    isBoardLocked: Boolean,
    onStartStroke: (Pair<Float, Float>) -> Unit,
    onAppendPoint: (Pair<Float, Float>) -> Unit,
    onSelectPreset: (Int) -> Unit,
    onToggleRainbow: () -> Unit,
    onToggleEraser: () -> Unit,
    onApplyCustomColor: (Color) -> Unit,
    onAssignCustomPreset: (Int, Color) -> Unit,
    onUndo: () -> Unit,
    onClear: () -> Unit,
    onMarkDone: () -> Unit,
    modifier: Modifier = Modifier
) {
    val isDark = LocalIsDarkStudio.current
    var showCustomPicker by remember(playerIndex) { mutableStateOf(false) }
    val onOpenCustomPicker: () -> Unit = { showCustomPicker = true }
    val rainbowBrush = remember {
        Brush.sweepGradient(
            listOf(
                Color(0xFFEF4444), Color(0xFFF97316), Color(0xFFFACC15),
                Color(0xFF22C55E), Color(0xFF38BDF8), Color(0xFFA855F7), Color(0xFFEF4444)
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
        // Mirror Drawing Canvas
        ZoomableGameCanvasBox(
            resetKey = template,
            accentColor = laneTheme.accent,
            isBoardLocked = isBoardLocked,
            tagPrefix = "sym_$playerIndex",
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
                    .pointerInput(isBoardLocked, state.activeColor, state.isRainbow, state.isEraser) {
                        detectDragGestures(
                            onDragStart = { pos ->
                                if (!isBoardLocked && size.width > 0 && size.height > 0) {
                                    onStartStroke(
                                        (pos.x / size.width).coerceIn(0f, 1f) to
                                            (pos.y / size.height).coerceIn(0f, 1f)
                                    )
                                }
                            },
                            onDrag = { change, _ ->
                                change.consume()
                                if (!isBoardLocked && size.width > 0 && size.height > 0) {
                                    onAppendPoint(
                                        (change.position.x / size.width).coerceIn(0f, 1f) to
                                            (change.position.y / size.height).coerceIn(0f, 1f)
                                    )
                                }
                            }
                        )
                    }
                    .testTag("symmetry_canvas_$playerIndex")
            ) {
                Canvas(modifier = Modifier.fillMaxSize()) {
                    // Subtle tint on right half to show mirror zone
                    drawRect(
                        color = Color(0xFFF8FAFC),
                        topLeft = Offset(size.width / 2f, 0f),
                        size = androidx.compose.ui.geometry.Size(size.width / 2f, size.height)
                    )

                    // Draw mirrored strokes (original + horizontal mirror across x = 0.5)
                    state.strokes.forEach { stroke ->
                        drawSymmetryStroke(stroke, mirrored = false)
                        drawSymmetryStroke(stroke, mirrored = true)
                    }

                    // Draw crisp half-template outline on the left + faint dotted mirror hint on right
                    drawSymmetryGuideOutline(template)

                    // Center vertical dashed mirror axis
                    drawLine(
                        color = Color(0xFF2563EB).copy(alpha = 0.7f),
                        start = Offset(size.width / 2f, 0f),
                        end = Offset(size.width / 2f, size.height),
                        strokeWidth = 3f,
                        pathEffect = PathEffect.dashPathEffect(floatArrayOf(12f, 8f), 0f)
                    )
                }
            }
        }

        // Studio Dock: 5 Presets + Custom Picker + Rainbow + Eraser + Undo + Clear + Done
        ResizableBottomToolbarContainer(
            tag = "symmetry_toolbar_resize_$playerIndex",
            compact = !isSinglePlayer
        ) {
        Surface(
            shape = RoundedCornerShape(16.dp),
            color = MaterialTheme.colorScheme.surface,
            border = BorderStroke(1.dp, MaterialTheme.colorScheme.outlineVariant),
            modifier = Modifier.fillMaxWidth()
        ) {
            Column(
                modifier = Modifier.padding(horizontal = 6.dp, vertical = 5.dp),
                verticalArrangement = Arrangement.spacedBy(4.dp)
            ) {
                Row(
                    modifier = Modifier.fillMaxWidth(),
                    horizontalArrangement = Arrangement.SpaceEvenly,
                    verticalAlignment = Alignment.CenterVertically
                ) {
                    state.presets.forEachIndexed { idx, col ->
                        val active = !state.isRainbow && !state.isEraser && state.selectedPresetIndex == idx
                        Box(
                            modifier = Modifier
                                .size(if (isSinglePlayer) 42.dp else 32.dp)
                                .clip(CircleShape)
                                .background(col)
                                .border(
                                    width = if (active) 3.dp else 1.5.dp,
                                    color = if (active) MaterialTheme.colorScheme.onSurface else Color.White,
                                    shape = CircleShape
                                )
                                .clickable(enabled = !isBoardLocked) { onSelectPreset(idx) },
                            contentAlignment = Alignment.Center
                        ) {
                            Text(
                                text = "${idx + 1}",
                                style = MaterialTheme.typography.labelMedium,
                                fontWeight = FontWeight.ExtraBold,
                                color = contrastLabelColor(col)
                            )
                        }
                    }

                    // Custom color picker dot
                    Box(
                        modifier = Modifier
                            .size(if (isSinglePlayer) 42.dp else 32.dp)
                            .clip(CircleShape)
                            .background(rainbowBrush)
                            .clickable(enabled = !isBoardLocked, onClick = onOpenCustomPicker),
                        contentAlignment = Alignment.Center
                    ) {
                        Icon(
                            imageVector = Icons.Rounded.ColorLens,
                            contentDescription = "Custom Color",
                            tint = Color.White,
                            modifier = Modifier.size(18.dp)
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
                            .size(36.dp)
                            .clip(RoundedCornerShape(10.dp))
                            .background(if (state.isRainbow) MaterialTheme.colorScheme.primaryContainer else Color.Transparent)
                    ) {
                        Icon(
                            imageVector = Icons.Rounded.AutoAwesome,
                            contentDescription = "Rainbow Brush",
                            tint = if (state.isRainbow) MaterialTheme.colorScheme.primary else MaterialTheme.colorScheme.onSurfaceVariant,
                            modifier = Modifier.size(19.dp)
                        )
                    }

                    IconButton(
                        onClick = onToggleEraser,
                        enabled = !isBoardLocked,
                        modifier = Modifier
                            .size(36.dp)
                            .clip(RoundedCornerShape(10.dp))
                            .background(if (state.isEraser) MaterialTheme.colorScheme.primaryContainer else Color.Transparent)
                    ) {
                        Icon(
                            imageVector = Icons.Rounded.CleaningServices,
                            contentDescription = "Eraser",
                            tint = if (state.isEraser) MaterialTheme.colorScheme.primary else MaterialTheme.colorScheme.onSurfaceVariant,
                            modifier = Modifier.size(19.dp)
                        )
                    }

                    IconButton(
                        onClick = onUndo,
                        enabled = !isBoardLocked && state.strokes.isNotEmpty(),
                        modifier = Modifier.size(36.dp)
                    ) {
                        Icon(
                            imageVector = Icons.AutoMirrored.Rounded.Undo,
                            contentDescription = "Undo",
                            modifier = Modifier.size(19.dp)
                        )
                    }

                    IconButton(
                        onClick = onClear,
                        enabled = !isBoardLocked && state.strokes.isNotEmpty(),
                        modifier = Modifier.size(36.dp)
                    ) {
                        Icon(
                            imageVector = Icons.Rounded.DeleteOutline,
                            contentDescription = "Clear",
                            tint = MaterialTheme.colorScheme.error,
                            modifier = Modifier.size(19.dp)
                        )
                    }

                    IconButton(
                        onClick = onMarkDone,
                        enabled = !isBoardLocked && state.strokes.isNotEmpty(),
                        modifier = Modifier
                            .size(36.dp)
                            .clip(RoundedCornerShape(10.dp))
                            .background(MaterialTheme.colorScheme.tertiaryContainer)
                            .testTag("symmetry_done_$playerIndex")
                    ) {
                        Icon(
                            imageVector = Icons.Rounded.CheckCircle,
                            contentDescription = "Finish Mirror Drawing",
                            tint = MaterialTheme.colorScheme.tertiary,
                            modifier = Modifier.size(20.dp)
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

private fun DrawScope.drawSymmetryStroke(stroke: SymmetryStroke, mirrored: Boolean) {
    if (stroke.points.isEmpty()) return
    val w = size.width
    val h = size.height
    val widthPx = (stroke.strokeRatio * w).coerceAtLeast(4f)
    val pts = stroke.points.map { (nx, ny) ->
        Offset(if (mirrored) (1f - nx) * w else nx * w, ny * h)
    }

    if (stroke.isRainbow && !stroke.isEraser) {
        if (pts.size == 1) {
            drawCircle(color = Color(0xFFEF4444), radius = widthPx / 2f, center = pts[0])
            return
        }
        for (i in 1 until pts.size) {
            val hue = ((i * 14) % 360).toFloat()
            val col = Color(AndroidColor.HSVToColor(floatArrayOf(hue, 0.88f, 0.96f)))
            drawLine(
                color = col,
                start = pts[i - 1],
                end = pts[i],
                strokeWidth = widthPx,
                cap = StrokeCap.Round
            )
        }
    } else {
        val col = if (stroke.isEraser) Color.White else stroke.color
        if (pts.size == 1) {
            drawCircle(color = col, radius = widthPx / 2f, center = pts[0])
        } else {
            val path = Path().apply {
                moveTo(pts[0].x, pts[0].y)
                for (i in 1 until pts.size) lineTo(pts[i].x, pts[i].y)
            }
            drawPath(
                path = path,
                color = col,
                style = Stroke(width = widthPx, cap = StrokeCap.Round, join = StrokeJoin.Round)
            )
        }
    }
}

private fun templateHalfPaths(template: SymmetryTemplate): List<List<Pair<Float, Float>>> = when (template) {
    SymmetryTemplate.BUTTERFLY -> listOf(
        // Upper left wing
        listOf(0.50f to 0.36f, 0.34f to 0.14f, 0.12f to 0.18f, 0.10f to 0.42f, 0.30f to 0.52f, 0.50f to 0.52f),
        // Lower left wing
        listOf(0.50f to 0.52f, 0.24f to 0.56f, 0.16f to 0.78f, 0.34f to 0.86f, 0.50f to 0.70f),
        // Antenna + body half
        listOf(0.50f to 0.26f, 0.41f to 0.10f),
        listOf(0.50f to 0.26f, 0.46f to 0.36f, 0.46f to 0.74f, 0.50f to 0.80f)
    )
    SymmetryTemplate.MASK -> listOf(
        // Mask outer left half
        listOf(0.50f to 0.24f, 0.24f to 0.20f, 0.10f to 0.36f, 0.14f to 0.62f, 0.32f to 0.76f, 0.50f to 0.64f),
        // Eye cutout
        listOf(0.24f to 0.44f, 0.32f to 0.37f, 0.42f to 0.44f, 0.32f to 0.51f, 0.24f to 0.44f),
        // Feather swirl
        listOf(0.22f to 0.22f, 0.14f to 0.10f, 0.32f to 0.12f)
    )
    SymmetryTemplate.ROBOT -> listOf(
        // Head half
        listOf(0.50f to 0.16f, 0.28f to 0.16f, 0.28f to 0.40f, 0.50f to 0.40f),
        // Ear + antenna
        listOf(0.28f to 0.24f, 0.20f to 0.24f, 0.20f to 0.34f, 0.28f to 0.34f),
        listOf(0.38f to 0.16f, 0.34f to 0.07f),
        // Eye square
        listOf(0.34f to 0.24f, 0.44f to 0.24f, 0.44f to 0.32f, 0.34f to 0.32f, 0.34f to 0.24f),
        // Torso + arm + leg
        listOf(0.50f to 0.44f, 0.24f to 0.44f, 0.24f to 0.74f, 0.50f to 0.74f),
        listOf(0.24f to 0.50f, 0.12f to 0.62f, 0.18f to 0.68f),
        listOf(0.32f to 0.74f, 0.32f to 0.90f, 0.44f to 0.90f, 0.44f to 0.74f)
    )
    SymmetryTemplate.FREE_MIRROR -> emptyList()
}

private fun DrawScope.drawSymmetryGuideOutline(template: SymmetryTemplate) {
    val paths = templateHalfPaths(template)
    val w = size.width
    val h = size.height
    val solidStroke = Stroke(width = (w * 0.011f).coerceIn(3f, 6f), cap = StrokeCap.Round, join = StrokeJoin.Round)
    val dottedStroke = Stroke(
        width = (w * 0.007f).coerceIn(2f, 4f),
        cap = StrokeCap.Round,
        pathEffect = PathEffect.dashPathEffect(floatArrayOf(10f, 10f), 0f)
    )

    paths.forEach { pts ->
        if (pts.size >= 2) {
            val leftPath = Path().apply {
                moveTo(pts[0].first * w, pts[0].second * h)
                for (i in 1 until pts.size) lineTo(pts[i].first * w, pts[i].second * h)
            }
            drawPath(leftPath, color = Color(0xFF1E293B), style = solidStroke)

            val rightHint = Path().apply {
                moveTo((1f - pts[0].first) * w, pts[0].second * h)
                for (i in 1 until pts.size) lineTo((1f - pts[i].first) * w, pts[i].second * h)
            }
            drawPath(rightHint, color = Color(0xFF94A3B8).copy(alpha = 0.55f), style = dottedStroke)
        }
    }
}

private fun renderSymmetryToBitmap(
    template: SymmetryTemplate,
    strokes: List<SymmetryStroke>,
    sizePx: Int = 768
): Bitmap {
    val bmp = Bitmap.createBitmap(sizePx, sizePx, Bitmap.Config.ARGB_8888)
    val canvas = AndroidCanvas(bmp)
    canvas.drawColor(AndroidColor.WHITE)

    val w = sizePx.toFloat()
    val h = sizePx.toFloat()
    val paint = AndroidPaint(AndroidPaint.ANTI_ALIAS_FLAG).apply {
        style = AndroidPaint.Style.STROKE
        strokeCap = AndroidPaint.Cap.ROUND
        strokeJoin = AndroidPaint.Join.ROUND
    }

    // Strokes (original + mirror)
    strokes.forEach { stroke ->
        paint.strokeWidth = stroke.strokeRatio * w
        listOf(false, true).forEach { mirrored ->
            val pts = stroke.points.map { (nx, ny) ->
                (if (mirrored) (1f - nx) * w else nx * w) to (ny * h)
            }
            if (stroke.isRainbow && !stroke.isEraser) {
                for (i in 1 until pts.size) {
                    val hue = ((i * 14) % 360).toFloat()
                    paint.color = AndroidColor.HSVToColor(floatArrayOf(hue, 0.88f, 0.96f))
                    canvas.drawLine(pts[i - 1].first, pts[i - 1].second, pts[i].first, pts[i].second, paint)
                }
            } else {
                paint.color = if (stroke.isEraser) AndroidColor.WHITE else stroke.color.toArgb()
                if (pts.size == 1) {
                    canvas.drawPoint(pts[0].first, pts[0].second, paint)
                } else if (pts.size > 1) {
                    val path = AndroidPath().apply {
                        moveTo(pts[0].first, pts[0].second)
                        for (i in 1 until pts.size) lineTo(pts[i].first, pts[i].second)
                    }
                    canvas.drawPath(path, paint)
                }
            }
        }
    }

    // Guide outline on both sides for finished look
    paint.color = AndroidColor.rgb(30, 41, 59)
    paint.strokeWidth = w * 0.01f
    templateHalfPaths(template).forEach { pts ->
        if (pts.size >= 2) {
            listOf(false, true).forEach { mirrored ->
                val path = AndroidPath().apply {
                    moveTo((if (mirrored) 1f - pts[0].first else pts[0].first) * w, pts[0].second * h)
                    for (i in 1 until pts.size) {
                        lineTo((if (mirrored) 1f - pts[i].first else pts[i].first) * w, pts[i].second * h)
                    }
                }
                canvas.drawPath(path, paint)
            }
        }
    }

    // Subtle mirror axis
    paint.color = AndroidColor.argb(120, 37, 99, 235)
    paint.strokeWidth = 3f
    paint.pathEffect = DashPathEffect(floatArrayOf(12f, 8f), 0f)
    canvas.drawLine(w / 2f, 0f, w / 2f, h, paint)
    return bmp
}
