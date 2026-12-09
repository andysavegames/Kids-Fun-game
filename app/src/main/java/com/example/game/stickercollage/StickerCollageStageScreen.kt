package com.example.game.stickercollage

import android.graphics.Bitmap
import android.graphics.Canvas as AndroidCanvas
import android.graphics.Color as AndroidColor
import android.graphics.Paint as AndroidPaint
import android.graphics.Path as AndroidPath
import android.graphics.RectF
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
import androidx.compose.material.icons.rounded.Brush
import androidx.compose.material.icons.rounded.CheckCircle
import androidx.compose.material.icons.rounded.DeleteOutline
import androidx.compose.material.icons.rounded.EmojiEmotions
import androidx.compose.material.icons.rounded.RestartAlt
import androidx.compose.material.icons.rounded.SaveAlt
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.DisposableEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateListOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.Path
import androidx.compose.ui.graphics.StrokeCap
import androidx.compose.ui.graphics.StrokeJoin
import androidx.compose.ui.graphics.drawscope.DrawScope
import androidx.compose.ui.graphics.drawscope.Fill
import androidx.compose.ui.graphics.drawscope.Stroke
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
import kotlin.math.PI
import kotlin.math.cos
import kotlin.math.sin

private enum class CollageScene(val title: String) {
    JUNGLE("Jungle"),
    SPACE("Outer Space"),
    FARM("Sunny Farm")
}

private enum class StampType(val label: String, val badge: String) {
    TREE("Tree", "🌲"),
    STAR("Star", "⭐"),
    SUN("Sun", "☀"),
    CLOUD("Cloud", "☁"),
    FLOWER("Flower", "✿"),
    ANIMAL("Bear", "🐻"),
    ROCKET("Rocket", "🚀"),
    BARN("Barn", "🏠")
}

private data class PlacedStamp(
    val type: StampType,
    val nx: Float,
    val ny: Float,
    val scale: Float = 1f
)

private data class CollageStroke(
    val points: List<Pair<Float, Float>>,
    val color: Color,
    val isRainbow: Boolean
)

private enum class CollageActionKind { STAMP, STROKE }

private data class StickerLaneState(
    val isStampMode: Boolean = true,
    val selectedStamp: StampType = StampType.TREE,
    val selectedPresetIndex: Int = 0,
    val isRainbow: Boolean = false,
    val stamps: List<PlacedStamp> = emptyList(),
    val strokes: List<CollageStroke> = emptyList(),
    val history: List<CollageActionKind> = emptyList()
)

/**
 * Game 7: Sticker & Stamp Collage (1–4 Player Vertical Split-Screen Ready).
 * - Classroom scenes: Jungle, Outer Space, and Sunny Farm.
 * - Kids combine freehand / Rainbow Brush painting with crisp tappable vector stamps!
 */
@Composable
fun StickerCollageStageScreen(
    uiState: DrawableUiState,
    onNavigateBack: () -> Unit,
    onPlayerCountChange: (Int) -> Unit,
    onEditPlayerName: (Int) -> Unit,
    onTimerClick: () -> Unit,
    onPlayTapPop: () -> Unit,
    onTriggerWinner: (playerIndex: Int, title: String) -> Unit,
    onSaveArtworks: (title: String, bitmaps: List<Bitmap>) -> Unit,
    onDismissWinnerCelebration: () -> Unit,
    onRegisterSnapshotProvider: ((() -> List<Bitmap>)?) -> Unit
) {
    BackHandler(onBack = onNavigateBack)

    var scene by remember { mutableStateOf(CollageScene.JUNGLE) }
    val laneStates = remember {
        mutableStateListOf(
            StickerLaneState(),
            StickerLaneState(),
            StickerLaneState(),
            StickerLaneState()
        )
    }

    fun resetAllLanes() {
        for (i in 0 until 4) {
            laneStates[i] = StickerLaneState()
        }
        onDismissWinnerCelebration()
    }

    DisposableEffect(scene, uiState.playerCount) {
        onRegisterSnapshotProvider {
            (0 until uiState.playerCount).map { idx ->
                renderCollageToBitmap(scene, laneStates[idx], sizePx = 640)
            }
        }
        onDispose { onRegisterSnapshotProvider(null) }
    }

    Box(modifier = Modifier.fillMaxSize()) {
        MultiplayerSplitStage(
            game = uiState.activeGame,
            sessionSubtitle = "${scene.title} • Stamps & Free Draw",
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
                CollageScene.entries.forEach { s ->
                    val active = scene == s
                    Surface(
                        shape = RoundedCornerShape(10.dp),
                        color = if (active) MaterialTheme.colorScheme.primary else MaterialTheme.colorScheme.surfaceVariant,
                        modifier = Modifier
                            .clip(RoundedCornerShape(10.dp))
                            .clickable {
                                scene = s
                                resetAllLanes()
                            }
                    ) {
                        Text(
                            text = s.title,
                            style = MaterialTheme.typography.labelLarge,
                            color = if (active) MaterialTheme.colorScheme.onPrimary else MaterialTheme.colorScheme.onSurfaceVariant,
                            modifier = Modifier.padding(horizontal = 10.dp, vertical = 7.dp)
                        )
                    }
                }

                Button(
                    onClick = {
                        val bitmaps = (0 until uiState.playerCount).map { idx ->
                            renderCollageToBitmap(scene, laneStates[idx], sizePx = 768)
                        }
                        onSaveArtworks("Collage — ${scene.title}", bitmaps)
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
            StickerCollageLane(
                playerIndex = playerIndex,
                isSinglePlayer = uiState.playerCount == 1,
                laneTheme = laneTheme,
                scene = scene,
                state = state,
                isBoardLocked = uiState.isBoardLocked,
                onPlaceStamp = { nx, ny ->
                    if (!uiState.isBoardLocked && state.isStampMode) {
                        onPlayTapPop()
                        laneStates[playerIndex] = state.copy(
                            stamps = state.stamps + PlacedStamp(state.selectedStamp, nx, ny),
                            history = state.history + CollageActionKind.STAMP
                        )
                    }
                },
                onStartStroke = { pt ->
                    if (!uiState.isBoardLocked && !state.isStampMode) {
                        val stroke = CollageStroke(
                            points = listOf(pt),
                            color = DefaultFivePresets[state.selectedPresetIndex],
                            isRainbow = state.isRainbow
                        )
                        laneStates[playerIndex] = state.copy(
                            strokes = state.strokes + stroke,
                            history = state.history + CollageActionKind.STROKE
                        )
                    }
                },
                onAppendStroke = { pt ->
                    val cur = laneStates[playerIndex]
                    if (!uiState.isBoardLocked && !cur.isStampMode && cur.strokes.isNotEmpty()) {
                        val last = cur.strokes.last()
                        laneStates[playerIndex] = cur.copy(
                            strokes = cur.strokes.dropLast(1) + last.copy(points = last.points + pt)
                        )
                    }
                },
                onSwitchMode = { stampMode ->
                    laneStates[playerIndex] = state.copy(isStampMode = stampMode)
                },
                onSelectStamp = { stamp ->
                    laneStates[playerIndex] = state.copy(selectedStamp = stamp, isStampMode = true)
                },
                onSelectPreset = { slot ->
                    laneStates[playerIndex] = state.copy(selectedPresetIndex = slot, isRainbow = false, isStampMode = false)
                },
                onSelectRainbow = {
                    laneStates[playerIndex] = state.copy(isRainbow = true, isStampMode = false)
                },
                onUndo = {
                    val lastKind = state.history.lastOrNull() ?: return@StickerCollageLane
                    laneStates[playerIndex] = when (lastKind) {
                        CollageActionKind.STAMP -> state.copy(
                            stamps = state.stamps.dropLast(1),
                            history = state.history.dropLast(1)
                        )
                        CollageActionKind.STROKE -> state.copy(
                            strokes = state.strokes.dropLast(1),
                            history = state.history.dropLast(1)
                        )
                    }
                },
                onClear = {
                    laneStates[playerIndex] = state.copy(
                        stamps = emptyList(),
                        strokes = emptyList(),
                        history = emptyList()
                    )
                },
                onDone = {
                    onTriggerWinner(playerIndex, scene.title)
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
                    val nextIdx = (CollageScene.entries.indexOf(scene) + 1) % CollageScene.entries.size
                    scene = CollageScene.entries[nextIdx]
                    resetAllLanes()
                }
            )
        }
    }
}

@Composable
private fun StickerCollageLane(
    playerIndex: Int,
    isSinglePlayer: Boolean,
    laneTheme: PlayerLaneTheme,
    scene: CollageScene,
    state: StickerLaneState,
    isBoardLocked: Boolean,
    onPlaceStamp: (Float, Float) -> Unit,
    onStartStroke: (Pair<Float, Float>) -> Unit,
    onAppendStroke: (Pair<Float, Float>) -> Unit,
    onSwitchMode: (Boolean) -> Unit,
    onSelectStamp: (StampType) -> Unit,
    onSelectPreset: (Int) -> Unit,
    onSelectRainbow: () -> Unit,
    onUndo: () -> Unit,
    onClear: () -> Unit,
    onDone: () -> Unit,
    modifier: Modifier = Modifier
) {
    val isDark = LocalIsDarkStudio.current
    val visibleStamps = remember { StampType.entries.take(6) }

    Column(
        modifier = modifier
            .fillMaxSize()
            .background(if (isSinglePlayer) MaterialTheme.colorScheme.background else laneTheme.surfaceTint(isDark))
            .padding(if (isSinglePlayer) 8.dp else 4.dp),
        horizontalAlignment = Alignment.CenterHorizontally,
        verticalArrangement = Arrangement.spacedBy(5.dp)
    ) {
        // Scene Canvas
        ZoomableGameCanvasBox(
            resetKey = scene,
            accentColor = laneTheme.accent,
            isBoardLocked = isBoardLocked,
            tagPrefix = "sticker_$playerIndex",
            modifier = Modifier
                .fillMaxWidth()
                .weight(1f)
        ) {
            Box(
                modifier = Modifier
                    .fillMaxHeight()
                    .aspectRatio(1f, matchHeightConstraintsFirst = true)
                    .clip(RoundedCornerShape(16.dp))
                    .border(1.5.dp, MaterialTheme.colorScheme.outlineVariant, RoundedCornerShape(16.dp))
                    .pointerInput(scene, state.isStampMode, state.selectedStamp, isBoardLocked) {
                        detectTapGestures { offset ->
                            if (!isBoardLocked && state.isStampMode && size.width > 0 && size.height > 0) {
                                onPlaceStamp(offset.x / size.width, offset.y / size.height)
                            }
                        }
                    }
                    .pointerInput(scene, state.isStampMode, state.selectedPresetIndex, state.isRainbow, isBoardLocked) {
                        detectDragGestures(
                            onDragStart = { pos ->
                                if (!isBoardLocked && !state.isStampMode && size.width > 0 && size.height > 0) {
                                    onStartStroke(pos.x / size.width to pos.y / size.height)
                                }
                            },
                            onDrag = { change, _ ->
                                change.consume()
                                if (!isBoardLocked && !state.isStampMode && size.width > 0 && size.height > 0) {
                                    onAppendStroke(change.position.x / size.width to change.position.y / size.height)
                                }
                            }
                        )
                    }
                    .testTag("sticker_canvas_$playerIndex")
            ) {
                Canvas(modifier = Modifier.fillMaxSize()) {
                    drawCollageSceneBackground(scene)

                    // Draw student strokes
                    val w = size.width
                    val h = size.height
                    val strokeW = (w * 0.024f).coerceIn(5f, 14f)
                    state.strokes.forEach { stroke ->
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

                    // Draw placed crisp vector stamps
                    state.stamps.forEach { stamp ->
                        drawVectorStamp(stamp.type, Offset(stamp.nx * w, stamp.ny * h), (w * 0.085f) * stamp.scale)
                    }
                }
            }
        }

        // Studio Dock (Stamps Row OR Colors Row + Mode Switch / Undo / Clear / Done)
        ResizableBottomToolbarContainer(
            tag = "sticker_toolbar_resize_$playerIndex",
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
                if (state.isStampMode) {
                    Row(
                        modifier = Modifier.fillMaxWidth(),
                        horizontalArrangement = Arrangement.SpaceEvenly,
                        verticalAlignment = Alignment.CenterVertically
                    ) {
                        visibleStamps.forEach { stamp ->
                            val selected = state.selectedStamp == stamp
                            Surface(
                                shape = RoundedCornerShape(10.dp),
                                color = if (selected) MaterialTheme.colorScheme.primaryContainer else MaterialTheme.colorScheme.surfaceVariant,
                                border = if (selected) BorderStroke(2.dp, MaterialTheme.colorScheme.primary) else null,
                                modifier = Modifier
                                    .clip(RoundedCornerShape(10.dp))
                                    .clickable(enabled = !isBoardLocked) { onSelectStamp(stamp) }
                            ) {
                                Text(
                                    text = stamp.label,
                                    style = MaterialTheme.typography.labelSmall,
                                    fontWeight = FontWeight.Bold,
                                    color = if (selected) MaterialTheme.colorScheme.onPrimaryContainer else MaterialTheme.colorScheme.onSurfaceVariant,
                                    modifier = Modifier.padding(horizontal = 6.dp, vertical = 6.dp)
                                )
                            }
                        }
                    }
                } else {
                    Row(
                        modifier = Modifier.fillMaxWidth(),
                        horizontalArrangement = Arrangement.SpaceEvenly,
                        verticalAlignment = Alignment.CenterVertically
                    ) {
                        DefaultFivePresets.forEachIndexed { idx, col ->
                            val selected = !state.isRainbow && state.selectedPresetIndex == idx
                            Box(
                                modifier = Modifier
                                    .size(if (isSinglePlayer) 38.dp else 30.dp)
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
                                    style = MaterialTheme.typography.labelSmall,
                                    fontWeight = FontWeight.ExtraBold,
                                    color = contrastLabelColor(col)
                                )
                            }
                        }
                        IconButton(
                            onClick = onSelectRainbow,
                            enabled = !isBoardLocked,
                            modifier = Modifier
                                .size(34.dp)
                                .clip(RoundedCornerShape(8.dp))
                                .background(if (state.isRainbow) MaterialTheme.colorScheme.primaryContainer else Color.Transparent)
                        ) {
                            Icon(imageVector = Icons.Rounded.AutoAwesome, contentDescription = "Rainbow", modifier = Modifier.size(18.dp))
                        }
                    }
                }

                // Bottom Utility Strip: Stamp Mode vs Draw Mode + Undo + Clear + Done
                Row(
                    modifier = Modifier.fillMaxWidth(),
                    horizontalArrangement = Arrangement.SpaceEvenly,
                    verticalAlignment = Alignment.CenterVertically
                ) {
                    Surface(
                        shape = RoundedCornerShape(10.dp),
                        color = if (state.isStampMode) MaterialTheme.colorScheme.primary else MaterialTheme.colorScheme.surfaceVariant,
                        modifier = Modifier
                            .clip(RoundedCornerShape(10.dp))
                            .clickable(enabled = !isBoardLocked) { onSwitchMode(true) }
                    ) {
                        Row(
                            modifier = Modifier.padding(horizontal = 8.dp, vertical = 5.dp),
                            verticalAlignment = Alignment.CenterVertically,
                            horizontalArrangement = Arrangement.spacedBy(3.dp)
                        ) {
                            Icon(
                                imageVector = Icons.Rounded.EmojiEmotions,
                                contentDescription = null,
                                tint = if (state.isStampMode) Color.White else MaterialTheme.colorScheme.onSurfaceVariant,
                                modifier = Modifier.size(16.dp)
                            )
                            Text(
                                text = "Stamps",
                                style = MaterialTheme.typography.labelSmall,
                                color = if (state.isStampMode) Color.White else MaterialTheme.colorScheme.onSurfaceVariant
                            )
                        }
                    }

                    Surface(
                        shape = RoundedCornerShape(10.dp),
                        color = if (!state.isStampMode) MaterialTheme.colorScheme.primary else MaterialTheme.colorScheme.surfaceVariant,
                        modifier = Modifier
                            .clip(RoundedCornerShape(10.dp))
                            .clickable(enabled = !isBoardLocked) { onSwitchMode(false) }
                    ) {
                        Row(
                            modifier = Modifier.padding(horizontal = 8.dp, vertical = 5.dp),
                            verticalAlignment = Alignment.CenterVertically,
                            horizontalArrangement = Arrangement.spacedBy(3.dp)
                        ) {
                            Icon(
                                imageVector = Icons.Rounded.Brush,
                                contentDescription = null,
                                tint = if (!state.isStampMode) Color.White else MaterialTheme.colorScheme.onSurfaceVariant,
                                modifier = Modifier.size(16.dp)
                            )
                            Text(
                                text = "Draw",
                                style = MaterialTheme.typography.labelSmall,
                                color = if (!state.isStampMode) Color.White else MaterialTheme.colorScheme.onSurfaceVariant
                            )
                        }
                    }

                    IconButton(onClick = onUndo, enabled = !isBoardLocked && state.history.isNotEmpty(), modifier = Modifier.size(34.dp)) {
                        Icon(imageVector = Icons.AutoMirrored.Rounded.Undo, contentDescription = "Undo", modifier = Modifier.size(18.dp))
                    }

                    IconButton(onClick = onClear, enabled = !isBoardLocked && state.history.isNotEmpty(), modifier = Modifier.size(34.dp)) {
                        Icon(imageVector = Icons.Rounded.DeleteOutline, contentDescription = "Clear", tint = MaterialTheme.colorScheme.error, modifier = Modifier.size(18.dp))
                    }

                    IconButton(
                        onClick = onDone,
                        enabled = !isBoardLocked && state.history.isNotEmpty(),
                        modifier = Modifier
                            .size(34.dp)
                            .clip(RoundedCornerShape(8.dp))
                            .background(MaterialTheme.colorScheme.tertiaryContainer)
                    ) {
                        Icon(imageVector = Icons.Rounded.CheckCircle, contentDescription = "Done", tint = MaterialTheme.colorScheme.tertiary, modifier = Modifier.size(19.dp))
                    }
                }
            }
        }
        }
    }
}

private fun DrawScope.drawCollageSceneBackground(scene: CollageScene) {
    val w = size.width
    val h = size.height
    when (scene) {
        CollageScene.JUNGLE -> {
            drawRect(Color(0xFFBAE6FD), size = Size(w, h * 0.62f))
            drawRect(Color(0xFF86EFAC), topLeft = Offset(0f, h * 0.58f), size = Size(w, h * 0.42f))
            drawOval(Color(0xFF4ADE80), topLeft = Offset(-w * 0.2f, h * 0.52f), size = Size(w * 0.85f, h * 0.35f))
            drawOval(Color(0xFF22C55E), topLeft = Offset(w * 0.35f, h * 0.54f), size = Size(w * 0.85f, h * 0.35f))
        }
        CollageScene.SPACE -> {
            drawRect(Color(0xFF0F172A), size = Size(w, h))
            drawCircle(Color(0xFF1E293B), radius = w * 0.45f, center = Offset(w * 0.85f, h * 0.18f))
            drawCircle(Color(0xFF312E81), radius = w * 0.35f, center = Offset(w * 0.18f, h * 0.82f))
            // Subtle distant stars
            listOf(0.14f to 0.16f, 0.34f to 0.24f, 0.72f to 0.34f, 0.54f to 0.12f, 0.84f to 0.76f, 0.22f to 0.54f).forEach { (sx, sy) ->
                drawCircle(Color(0xFFFEF08A), radius = (w * 0.008f).coerceAtLeast(2.5f), center = Offset(sx * w, sy * h))
            }
        }
        CollageScene.FARM -> {
            drawRect(Color(0xFFDBEAFE), size = Size(w, h * 0.60f))
            drawRect(Color(0xFFFDE68A), topLeft = Offset(0f, h * 0.58f), size = Size(w, h * 0.42f))
            drawOval(Color(0xFFA3E635), topLeft = Offset(-w * 0.15f, h * 0.54f), size = Size(w * 1.3f, h * 0.46f))
            // White fence line
            for (i in 1..6) {
                val x = (i / 7f) * w
                drawRect(Color.White, topLeft = Offset(x, h * 0.56f), size = Size(w * 0.018f, h * 0.09f))
            }
            drawRect(Color.White, topLeft = Offset(0f, h * 0.59f), size = Size(w, h * 0.015f))
        }
    }
}

private fun DrawScope.drawVectorStamp(type: StampType, center: Offset, r: Float) {
    val outline = Stroke(width = (r * 0.09f).coerceAtLeast(2f))
    when (type) {
        StampType.TREE -> {
            drawRect(Color(0xFF92400E), topLeft = Offset(center.x - r * 0.22f, center.y + r * 0.15f), size = Size(r * 0.44f, r * 0.75f))
            drawCircle(Color(0xFF16A34A), radius = r * 0.68f, center = Offset(center.x, center.y - r * 0.18f))
            drawCircle(Color(0xFF22C55E), radius = r * 0.48f, center = Offset(center.x - r * 0.28f, center.y + r * 0.04f))
            drawCircle(Color(0xFF22C55E), radius = r * 0.48f, center = Offset(center.x + r * 0.28f, center.y + r * 0.04f))
        }
        StampType.STAR -> {
            val p = Path()
            for (i in 0..10) {
                val rad = if (i % 2 == 0) r else r * 0.45f
                val a = -PI / 2.0 + i * PI / 5.0
                val x = center.x + (rad * cos(a)).toFloat()
                val y = center.y + (rad * sin(a)).toFloat()
                if (i == 0) p.moveTo(x, y) else p.lineTo(x, y)
            }
            p.close()
            drawPath(p, Color(0xFFFACC15), style = Fill)
            drawPath(p, Color(0xFFD97706), style = outline)
        }
        StampType.SUN -> {
            for (i in 0 until 8) {
                val a = i * PI / 4.0
                drawLine(
                    Color(0xFFF97316),
                    start = Offset(center.x + (r * 0.65f * cos(a)).toFloat(), center.y + (r * 0.65f * sin(a)).toFloat()),
                    end = Offset(center.x + (r * 1.05f * cos(a)).toFloat(), center.y + (r * 1.05f * sin(a)).toFloat()),
                    strokeWidth = r * 0.14f,
                    cap = StrokeCap.Round
                )
            }
            drawCircle(Color(0xFFFACC15), radius = r * 0.62f, center = center)
        }
        StampType.CLOUD -> {
            drawCircle(Color.White, radius = r * 0.48f, center = Offset(center.x - r * 0.42f, center.y + r * 0.1f))
            drawCircle(Color.White, radius = r * 0.60f, center = Offset(center.x, center.y - r * 0.12f))
            drawCircle(Color.White, radius = r * 0.46f, center = Offset(center.x + r * 0.44f, center.y + r * 0.1f))
            drawRect(Color.White, topLeft = Offset(center.x - r * 0.55f, center.y + r * 0.08f), size = Size(r * 1.1f, r * 0.48f))
        }
        StampType.FLOWER -> {
            for (i in 0 until 6) {
                val a = i * PI / 3.0
                drawCircle(
                    Color(0xFFEC4899),
                    radius = r * 0.36f,
                    center = Offset(center.x + (r * 0.52f * cos(a)).toFloat(), center.y + (r * 0.52f * sin(a)).toFloat())
                )
            }
            drawCircle(Color(0xFFFACC15), radius = r * 0.35f, center = center)
        }
        StampType.ANIMAL -> {
            // Cute smiling bear head
            drawCircle(Color(0xFFB45309), radius = r * 0.32f, center = Offset(center.x - r * 0.52f, center.y - r * 0.52f))
            drawCircle(Color(0xFFB45309), radius = r * 0.32f, center = Offset(center.x + r * 0.52f, center.y - r * 0.52f))
            drawCircle(Color(0xFFD97706), radius = r * 0.72f, center = center)
            drawCircle(Color(0xFFFDE68A), radius = r * 0.34f, center = Offset(center.x, center.y + r * 0.18f))
            drawCircle(Color(0xFF1E293B), radius = r * 0.10f, center = Offset(center.x - r * 0.24f, center.y - r * 0.16f))
            drawCircle(Color(0xFF1E293B), radius = r * 0.10f, center = Offset(center.x + r * 0.24f, center.y - r * 0.16f))
            drawCircle(Color(0xFF1E293B), radius = r * 0.12f, center = Offset(center.x, center.y + r * 0.08f))
        }
        StampType.ROCKET -> {
            val nose = Path().apply {
                moveTo(center.x, center.y - r)
                lineTo(center.x - r * 0.42f, center.y - r * 0.3f)
                lineTo(center.x + r * 0.42f, center.y - r * 0.3f)
                close()
            }
            drawPath(nose, Color(0xFFEF4444))
            drawRect(Color.White, topLeft = Offset(center.x - r * 0.42f, center.y - r * 0.3f), size = Size(r * 0.84f, r * 0.9f))
            drawCircle(Color(0xFF38BDF8), radius = r * 0.22f, center = Offset(center.x, center.y + r * 0.1f))
            val flame = Path().apply {
                moveTo(center.x - r * 0.25f, center.y + r * 0.6f)
                lineTo(center.x + r * 0.25f, center.y + r * 0.6f)
                lineTo(center.x, center.y + r * 1.05f)
                close()
            }
            drawPath(flame, Color(0xFFF97316))
        }
        StampType.BARN -> {
            val roof = Path().apply {
                moveTo(center.x, center.y - r * 0.85f)
                lineTo(center.x - r * 0.82f, center.y - r * 0.15f)
                lineTo(center.x + r * 0.82f, center.y - r * 0.15f)
                close()
            }
            drawPath(roof, Color(0xFF991B1B))
            drawRect(Color(0xFFDC2626), topLeft = Offset(center.x - r * 0.7f, center.y - r * 0.15f), size = Size(r * 1.4f, r * 0.95f))
            drawRect(Color.White, topLeft = Offset(center.x - r * 0.26f, center.y + r * 0.22f), size = Size(r * 0.52f, r * 0.58f))
        }
    }
}

private fun renderCollageToBitmap(
    scene: CollageScene,
    state: StickerLaneState,
    sizePx: Int = 768
): Bitmap {
    val bmp = Bitmap.createBitmap(sizePx, sizePx, Bitmap.Config.ARGB_8888)
    val canvas = AndroidCanvas(bmp)
    val w = sizePx.toFloat()
    val h = sizePx.toFloat()
    val fill = AndroidPaint(AndroidPaint.ANTI_ALIAS_FLAG).apply { style = AndroidPaint.Style.FILL }

    when (scene) {
        CollageScene.JUNGLE -> {
            fill.color = AndroidColor.rgb(186, 230, 253); canvas.drawRect(0f, 0f, w, h * 0.62f, fill)
            fill.color = AndroidColor.rgb(134, 239, 172); canvas.drawRect(0f, h * 0.58f, w, h, fill)
        }
        CollageScene.SPACE -> {
            canvas.drawColor(AndroidColor.rgb(15, 23, 42))
            fill.color = AndroidColor.rgb(254, 240, 138)
            listOf(0.14f to 0.16f, 0.34f to 0.24f, 0.72f to 0.34f, 0.84f to 0.76f).forEach { (sx, sy) ->
                canvas.drawCircle(sx * w, sy * h, w * 0.008f, fill)
            }
        }
        CollageScene.FARM -> {
            fill.color = AndroidColor.rgb(219, 234, 254); canvas.drawRect(0f, 0f, w, h * 0.60f, fill)
            fill.color = AndroidColor.rgb(163, 230, 53); canvas.drawRect(0f, h * 0.58f, w, h, fill)
        }
    }

    // Strokes
    val strokePaint = AndroidPaint(AndroidPaint.ANTI_ALIAS_FLAG).apply {
        style = AndroidPaint.Style.STROKE
        strokeWidth = w * 0.024f
        strokeCap = AndroidPaint.Cap.ROUND
        strokeJoin = AndroidPaint.Join.ROUND
    }
    state.strokes.forEach { stroke ->
        val pts = stroke.points.map { (it.first * w) to (it.second * h) }
        if (stroke.isRainbow) {
            for (i in 1 until pts.size) {
                strokePaint.color = AndroidColor.HSVToColor(floatArrayOf(((i * 18) % 360).toFloat(), 0.88f, 0.96f))
                canvas.drawLine(pts[i - 1].first, pts[i - 1].second, pts[i].first, pts[i].second, strokePaint)
            }
        } else if (pts.size >= 2) {
            strokePaint.color = stroke.color.toArgb()
            val p = AndroidPath().apply {
                moveTo(pts[0].first, pts[0].second)
                for (i in 1 until pts.size) lineTo(pts[i].first, pts[i].second)
            }
            canvas.drawPath(p, strokePaint)
        }
    }

    // Stamps
    state.stamps.forEach { stamp ->
        val cx = stamp.nx * w
        val cy = stamp.ny * h
        val r = w * 0.085f * stamp.scale
        when (stamp.type) {
            StampType.TREE -> {
                fill.color = AndroidColor.rgb(146, 64, 14)
                canvas.drawRect(cx - r * 0.22f, cy + r * 0.15f, cx + r * 0.22f, cy + r * 0.9f, fill)
                fill.color = AndroidColor.rgb(22, 163, 74)
                canvas.drawCircle(cx, cy - r * 0.18f, r * 0.68f, fill)
            }
            StampType.STAR -> {
                val p = AndroidPath()
                for (i in 0..10) {
                    val rad = if (i % 2 == 0) r else r * 0.45f
                    val a = -PI / 2.0 + i * PI / 5.0
                    val x = cx + (rad * cos(a)).toFloat()
                    val y = cy + (rad * sin(a)).toFloat()
                    if (i == 0) p.moveTo(x, y) else p.lineTo(x, y)
                }
                p.close()
                fill.color = AndroidColor.rgb(250, 204, 21)
                canvas.drawPath(p, fill)
            }
            StampType.SUN -> {
                fill.color = AndroidColor.rgb(250, 204, 21)
                canvas.drawCircle(cx, cy, r * 0.65f, fill)
            }
            StampType.CLOUD -> {
                fill.color = AndroidColor.WHITE
                canvas.drawOval(RectF(cx - r * 0.9f, cy - r * 0.45f, cx + r * 0.9f, cy + r * 0.45f), fill)
                canvas.drawCircle(cx, cy - r * 0.18f, r * 0.55f, fill)
            }
            StampType.FLOWER -> {
                fill.color = AndroidColor.rgb(236, 72, 153)
                for (i in 0 until 6) {
                    val a = i * PI / 3.0
                    canvas.drawCircle(cx + (r * 0.52f * cos(a)).toFloat(), cy + (r * 0.52f * sin(a)).toFloat(), r * 0.36f, fill)
                }
                fill.color = AndroidColor.rgb(250, 204, 21)
                canvas.drawCircle(cx, cy, r * 0.35f, fill)
            }
            StampType.ANIMAL -> {
                fill.color = AndroidColor.rgb(180, 83, 9)
                canvas.drawCircle(cx - r * 0.52f, cy - r * 0.52f, r * 0.32f, fill)
                canvas.drawCircle(cx + r * 0.52f, cy - r * 0.52f, r * 0.32f, fill)
                fill.color = AndroidColor.rgb(217, 119, 6)
                canvas.drawCircle(cx, cy, r * 0.72f, fill)
            }
            StampType.ROCKET -> {
                fill.color = AndroidColor.WHITE
                canvas.drawRect(cx - r * 0.42f, cy - r * 0.3f, cx + r * 0.42f, cy + r * 0.6f, fill)
                fill.color = AndroidColor.rgb(239, 68, 68)
                val nose = AndroidPath().apply {
                    moveTo(cx, cy - r); lineTo(cx - r * 0.42f, cy - r * 0.3f); lineTo(cx + r * 0.42f, cy - r * 0.3f); close()
                }
                canvas.drawPath(nose, fill)
            }
            StampType.BARN -> {
                fill.color = AndroidColor.rgb(220, 38, 38)
                canvas.drawRect(cx - r * 0.7f, cy - r * 0.15f, cx + r * 0.7f, cy + r * 0.8f, fill)
                fill.color = AndroidColor.WHITE
                canvas.drawRect(cx - r * 0.26f, cy + r * 0.22f, cx + r * 0.26f, cy + r * 0.8f, fill)
            }
        }
    }
    return bmp
}
