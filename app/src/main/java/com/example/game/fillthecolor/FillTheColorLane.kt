package com.example.game.fillthecolor

import android.graphics.Paint
import android.graphics.Rect
import androidx.compose.animation.core.animateFloatAsState
import androidx.compose.animation.core.spring
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.BoxWithConstraints
import androidx.compose.foundation.layout.Column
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
import androidx.compose.material.icons.automirrored.rounded.Redo
import androidx.compose.material.icons.automirrored.rounded.Undo
import androidx.compose.material.icons.rounded.Add
import androidx.compose.material.icons.rounded.AutoAwesome
import androidx.compose.material.icons.rounded.AutoFixNormal
import androidx.compose.material.icons.rounded.Brush
import androidx.compose.material.icons.rounded.CheckCircle
import androidx.compose.material.icons.rounded.CleaningServices
import androidx.compose.material.icons.rounded.ColorLens
import androidx.compose.material.icons.rounded.DeleteOutline
import androidx.compose.material.icons.rounded.EmojiEvents
import androidx.compose.material.icons.rounded.FormatColorFill
import androidx.compose.material.icons.rounded.Lock
import androidx.compose.material.icons.rounded.LockOpen
import androidx.compose.material.icons.rounded.OpenWith
import androidx.compose.material.icons.rounded.Remove
import androidx.compose.material3.CircularProgressIndicator
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableFloatStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberUpdatedState
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.clipToBounds
import androidx.compose.ui.draw.scale
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.drawscope.drawIntoCanvas
import androidx.compose.ui.graphics.nativeCanvas
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.input.pointer.PointerId
import androidx.compose.ui.input.pointer.pointerInput
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.IntSize
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.example.R
import com.example.engine.PreparedLineArt
import com.example.ui.components.InlineCustomColorPickerOverlay
import com.example.ui.components.contrastLabelColor
import com.example.ui.theme.LocalIsDarkStudio
import com.example.ui.theme.PlayerLaneTheme
import kotlin.math.min
import kotlin.math.roundToInt

/**
 * Interactive "Fill the Color" workspace for a player lane.
 * - Single Player (isSinglePlayer = true): Spacious landscape side-by-side studio layout
 *   with a huge full-height drawing sheet on the left and a right-hand vertical tool dock.
 * - Multiplayer (2–4 players): Maximized vertical drawing canvas with a sleek child-reach
 *   bottom dock featuring Tools + 5 numbered preset colors (1–5) + Custom Color Picker button.
 */
@Composable
fun FillTheColorLane(
    playerIndex: Int,
    isSinglePlayer: Boolean,
    laneTheme: PlayerLaneTheme,
    playerState: FillTheColorPlayerState,
    laneSession: LaneCanvasSession,
    preparedLineArt: PreparedLineArt?,
    templateKey: String,
    isLoadingTemplate: Boolean,
    isBoardLocked: Boolean = false,
    onSelectTool: (DrawingTool) -> Unit,
    onSelectPreset: (Int) -> Unit,
    onApplyCustomColor: (Color) -> Unit,
    onAssignCustomColorToPreset: (Int, Color) -> Unit,
    onTapFill: (Float, Float) -> Unit,
    onBeginStroke: () -> Unit,
    onDrawSegment: (Float, Float, Float, Float) -> Unit,
    onEndStroke: () -> Unit,
    onUndo: () -> Unit,
    onRedo: () -> Unit,
    onClearLane: () -> Unit,
    onMarkDone: () -> Unit,
    onToggleBackgroundLock: () -> Unit,
    modifier: Modifier = Modifier
) {
    var showCustomColorPicker by remember(playerIndex) { mutableStateOf(false) }

    Box(modifier = modifier.fillMaxSize()) {
        if (isSinglePlayer) {
            // Dedicated Spacious Single-Player Landscape Layout (Big Drawing + Balanced Side Dock)
            BoxWithConstraints(
                modifier = Modifier
                    .fillMaxSize()
                    .background(MaterialTheme.colorScheme.surfaceContainerLow)
            ) {
                val sideDockWidth = if (maxWidth >= 900.dp) 256.dp else 216.dp

                Row(
                    modifier = Modifier
                        .fillMaxSize()
                        .padding(10.dp),
                    horizontalArrangement = Arrangement.spacedBy(12.dp)
                ) {
                    // Full-Height Maximized Drawing Sheet
                    Surface(
                        shape = RoundedCornerShape(18.dp),
                        color = Color.White,
                        shadowElevation = 3.dp,
                        border = BorderStroke(1.dp, MaterialTheme.colorScheme.outlineVariant),
                        modifier = Modifier
                            .weight(1f)
                            .fillMaxHeight()
                    ) {
                        DrawingCanvasArea(
                            playerIndex = playerIndex,
                            laneTheme = laneTheme,
                            playerState = playerState,
                            laneSession = laneSession,
                            preparedLineArt = preparedLineArt,
                            templateKey = templateKey,
                            isLoadingTemplate = isLoadingTemplate,
                            isBoardLocked = isBoardLocked,
                            onTapFill = onTapFill,
                            onBeginStroke = onBeginStroke,
                            onDrawSegment = onDrawSegment,
                            onEndStroke = onEndStroke,
                            onToggleBackgroundLock = onToggleBackgroundLock,
                            modifier = Modifier
                                .fillMaxSize()
                                .padding(8.dp)
                        )
                    }

                    // Balanced Vertical Studio Dock (Tools + 5 Numbered Presets + Custom Color Picker + BG Lock + Done!)
                    SinglePlayerSideDock(
                        playerIndex = playerIndex,
                        accent = MaterialTheme.colorScheme.primary,
                        playerState = playerState,
                        onSelectTool = onSelectTool,
                        onSelectPreset = onSelectPreset,
                        onOpenCustomColorPicker = { showCustomColorPicker = true },
                        onToggleBackgroundLock = onToggleBackgroundLock,
                        onUndo = onUndo,
                        onRedo = onRedo,
                        onClearLane = onClearLane,
                        onMarkDone = onMarkDone,
                        modifier = Modifier
                            .width(sideDockWidth)
                            .fillMaxHeight()
                    )
                }
            }
        } else {
            // Multiplayer (2-4 Players) Vertical Lane: Big Canvas + Sleek 2-Row Child-Reach Bottom Dock
            Column(
                modifier = Modifier
                    .fillMaxSize()
                    .background(Color.White)
            ) {
                Box(
                    modifier = Modifier
                        .fillMaxWidth()
                        .weight(1f)
                        .background(MaterialTheme.colorScheme.surfaceContainerLow)
                        .padding(4.dp),
                    contentAlignment = Alignment.Center
                ) {
                    DrawingCanvasArea(
                        playerIndex = playerIndex,
                        laneTheme = laneTheme,
                        playerState = playerState,
                        laneSession = laneSession,
                        preparedLineArt = preparedLineArt,
                        templateKey = templateKey,
                        isLoadingTemplate = isLoadingTemplate,
                        isBoardLocked = isBoardLocked,
                        onTapFill = onTapFill,
                        onBeginStroke = onBeginStroke,
                        onDrawSegment = onDrawSegment,
                        onEndStroke = onEndStroke,
                        onToggleBackgroundLock = onToggleBackgroundLock,
                        modifier = Modifier
                            .fillMaxSize()
                            .clip(RoundedCornerShape(12.dp))
                            .background(Color.White)
                    )
                }

                MultiplayerBottomDock(
                    playerIndex = playerIndex,
                    laneTheme = laneTheme,
                    playerState = playerState,
                    onSelectTool = onSelectTool,
                    onSelectPreset = onSelectPreset,
                    onOpenCustomColorPicker = { showCustomColorPicker = true },
                    onUndo = onUndo,
                    onRedo = onRedo,
                    onClearLane = onClearLane,
                    onMarkDone = onMarkDone
                )
            }
        }

        // Separate, independent Custom Color Picker Window strictly scoped inside THIS player's field
        if (showCustomColorPicker && !isBoardLocked) {
            InlineCustomColorPickerOverlay(
                playerIndex = playerIndex,
                initialColor = playerState.activeColor,
                currentPresets = playerState.presetColors,
                onUseColorNow = onApplyCustomColor,
                onAssignToPreset = onAssignCustomColorToPreset,
                onDismiss = { showCustomColorPicker = false }
            )
        }
    }
}

@Composable
private fun DrawingCanvasArea(
    playerIndex: Int,
    laneTheme: PlayerLaneTheme,
    playerState: FillTheColorPlayerState,
    laneSession: LaneCanvasSession,
    preparedLineArt: PreparedLineArt?,
    templateKey: String,
    isLoadingTemplate: Boolean,
    isBoardLocked: Boolean,
    onTapFill: (Float, Float) -> Unit,
    onBeginStroke: () -> Unit,
    onDrawSegment: (Float, Float, Float, Float) -> Unit,
    onEndStroke: () -> Unit,
    onToggleBackgroundLock: () -> Unit,
    modifier: Modifier = Modifier
) {
    val currentTool by rememberUpdatedState(playerState.tool)
    val currentLocked by rememberUpdatedState(isBoardLocked)
    val currentTapFill by rememberUpdatedState(onTapFill)
    val currentBeginStroke by rememberUpdatedState(onBeginStroke)
    val currentDrawSegment by rememberUpdatedState(onDrawSegment)
    val currentEndStroke by rememberUpdatedState(onEndStroke)
    val currentArt by rememberUpdatedState(preparedLineArt)

    var zoomScale by remember(templateKey) { mutableFloatStateOf(1.0f) }
    var panOffset by remember(templateKey) { mutableStateOf(Offset.Zero) }
    var isPanMode by remember(templateKey) { mutableStateOf(false) }
    val currentZoom by rememberUpdatedState(zoomScale)
    val currentPan by rememberUpdatedState(panOffset)
    val currentPanMode by rememberUpdatedState(isPanMode)

    LaunchedEffect(zoomScale) {
        if (zoomScale <= 1.01f) {
            panOffset = Offset.Zero
            isPanMode = false
        }
    }

    LaunchedEffect(playerState.tool) {
        isPanMode = false
    }

    val bitmapPaint = remember {
        Paint(Paint.ANTI_ALIAS_FLAG or Paint.FILTER_BITMAP_FLAG)
    }

    Box(modifier = modifier.clipToBounds(), contentAlignment = Alignment.Center) {
        if (isLoadingTemplate || preparedLineArt == null) {
            CircularProgressIndicator(
                color = laneTheme.accent,
                strokeWidth = 3.dp,
                modifier = Modifier.size(36.dp)
            )
        } else {
            val revision = playerState.canvasRevision
            Canvas(
                modifier = Modifier
                    .fillMaxSize()
                    .clipToBounds()
                    .testTag("player_canvas_$playerIndex")
                    .pointerInput(playerIndex, templateKey) {
                        awaitPointerEventScope {
                            val activePointers = mutableMapOf<PointerId, Offset>()
                            var panPointerId: PointerId? = null
                            var lastPanPos: Offset? = null

                            while (true) {
                                val event = awaitPointerEvent()
                                if (currentLocked) continue
                                val art = currentArt ?: continue

                                // Dedicated Pan Icon Mode: 1-finger drag moves zoomed drawing smoothly
                                if (currentPanMode && currentZoom > 1.01f) {
                                    if (activePointers.isNotEmpty()) {
                                        activePointers.clear()
                                        currentEndStroke()
                                    }
                                    for (change in event.changes) {
                                        if (change.pressed && !change.previousPressed) {
                                            if (panPointerId == null) {
                                                panPointerId = change.id
                                                lastPanPos = change.position
                                            }
                                            change.consume()
                                        } else if (change.pressed && change.id == panPointerId) {
                                            val prev = lastPanPos
                                            if (prev != null) {
                                                val delta = change.position - prev
                                                panOffset = clampPanOffset(
                                                    candidate = currentPan + delta,
                                                    containerSize = size,
                                                    bitmapWidth = art.width,
                                                    bitmapHeight = art.height,
                                                    zoomScale = currentZoom
                                                )
                                            }
                                            lastPanPos = change.position
                                            change.consume()
                                        } else if (!change.pressed && change.id == panPointerId) {
                                            panPointerId = null
                                            lastPanPos = null
                                            change.consume()
                                        }
                                    }
                                    continue
                                } else {
                                    panPointerId = null
                                    lastPanPos = null
                                }

                                val dstRect = computeTransformedRect(
                                    containerSize = size,
                                    bitmapWidth = art.width,
                                    bitmapHeight = art.height,
                                    zoomScale = currentZoom,
                                    panOffset = currentPan
                                )
                                if (dstRect.width() <= 0 || dstRect.height() <= 0) continue

                                for (change in event.changes) {
                                    val pos = change.position
                                    if (change.pressed && !change.previousPressed) {
                                        val norm = toNormalizedPoint(pos, dstRect)
                                        if (norm != null) {
                                            if (currentTool == DrawingTool.FILL || currentTool == DrawingTool.ERASE_OBJECT) {
                                                currentTapFill(norm.x, norm.y)
                                            } else {
                                                if (activePointers.isEmpty()) {
                                                    currentBeginStroke()
                                                }
                                                activePointers[change.id] = pos
                                                currentDrawSegment(norm.x, norm.y, norm.x, norm.y)
                                            }
                                            change.consume()
                                        }
                                    } else if (change.pressed && change.previousPressed) {
                                        val prev = activePointers[change.id]
                                        if (prev != null && currentTool != DrawingTool.FILL && currentTool != DrawingTool.ERASE_OBJECT) {
                                            if ((pos - prev).getDistanceSquared() >= 2f) {
                                                val n1 = toClampedNormalizedPoint(prev, dstRect)
                                                val n2 = toClampedNormalizedPoint(pos, dstRect)
                                                currentDrawSegment(n1.x, n1.y, n2.x, n2.y)
                                                activePointers[change.id] = pos
                                            }
                                            change.consume()
                                        }
                                    } else if (!change.pressed) {
                                        val removed = activePointers.remove(change.id)
                                        if (removed != null && activePointers.isEmpty()) {
                                            currentEndStroke()
                                        }
                                    }
                                }
                            }
                        }
                    }
            ) {
                @Suppress("UNUSED_VARIABLE")
                val revTrigger = revision
                val dstRect = computeTransformedRect(
                    containerSize = IntSize(size.width.roundToInt(), size.height.roundToInt()),
                    bitmapWidth = preparedLineArt.width,
                    bitmapHeight = preparedLineArt.height,
                    zoomScale = zoomScale,
                    panOffset = panOffset
                )
                val colorBmp = laneSession.getBitmapForDisplay()
                val outlineBmp = preparedLineArt.outlineOverlay

                if (!colorBmp.isRecycled && !outlineBmp.isRecycled) {
                    val srcRect = Rect(0, 0, colorBmp.width, colorBmp.height)
                    drawIntoCanvas { canvas ->
                        canvas.nativeCanvas.drawBitmap(colorBmp, srcRect, dstRect, bitmapPaint)
                        canvas.nativeCanvas.drawBitmap(outlineBmp, srcRect, dstRect, bitmapPaint)
                    }
                }
            }

            // Floating - / 1x / + Zoom & Pan Icon Control Pill (Bottom-Left of Canvas for child reach!)
            Row(
                modifier = Modifier
                    .align(Alignment.BottomStart)
                    .padding(6.dp),
                verticalAlignment = Alignment.CenterVertically,
                horizontalArrangement = Arrangement.spacedBy(4.dp)
            ) {
                Surface(
                    shape = RoundedCornerShape(50),
                    color = MaterialTheme.colorScheme.surface.copy(alpha = 0.95f),
                    shadowElevation = 3.dp,
                    border = BorderStroke(1.dp, MaterialTheme.colorScheme.outlineVariant)
                ) {
                    Row(
                        modifier = Modifier.padding(horizontal = 3.dp, vertical = 2.dp),
                        verticalAlignment = Alignment.CenterVertically,
                        horizontalArrangement = Arrangement.spacedBy(2.dp)
                    ) {
                        val canZoomOut = zoomScale > MIN_ZOOM_SCALE + 0.01f
                        val canZoomIn = zoomScale < MAX_ZOOM_SCALE - 0.01f

                        Box(
                            modifier = Modifier
                                .size(30.dp)
                                .clip(CircleShape)
                                .background(
                                    if (canZoomOut) MaterialTheme.colorScheme.primaryContainer
                                    else Color.Transparent
                                )
                                .clickable(enabled = canZoomOut && !isBoardLocked) {
                                    val next = (zoomScale - ZOOM_STEP).coerceAtLeast(MIN_ZOOM_SCALE)
                                    zoomScale = next
                                    if (next <= MIN_ZOOM_SCALE + 0.01f) {
                                        panOffset = Offset.Zero
                                        isPanMode = false
                                    }
                                }
                                .testTag("lane_${playerIndex}_zoom_out"),
                            contentAlignment = Alignment.Center
                        ) {
                            Icon(
                                imageVector = Icons.Rounded.Remove,
                                contentDescription = "Zoom Out",
                                tint = if (canZoomOut) MaterialTheme.colorScheme.onPrimaryContainer
                                else MaterialTheme.colorScheme.onSurface.copy(alpha = 0.3f),
                                modifier = Modifier.size(17.dp)
                            )
                        }

                        Text(
                            text = if (zoomScale == 1f) "1x" else String.format("%.1fx", zoomScale),
                            style = MaterialTheme.typography.labelMedium,
                            fontWeight = FontWeight.ExtraBold,
                            color = if (zoomScale > 1.01f) MaterialTheme.colorScheme.primary
                            else MaterialTheme.colorScheme.onSurface,
                            modifier = Modifier
                                .clip(RoundedCornerShape(8.dp))
                                .clickable(enabled = zoomScale > 1.01f && !isBoardLocked) {
                                    zoomScale = MIN_ZOOM_SCALE
                                    panOffset = Offset.Zero
                                    isPanMode = false
                                }
                                .padding(horizontal = 5.dp, vertical = 3.dp)
                                .testTag("lane_${playerIndex}_zoom_reset")
                        )

                        Box(
                            modifier = Modifier
                                .size(30.dp)
                                .clip(CircleShape)
                                .background(
                                    if (canZoomIn) MaterialTheme.colorScheme.primaryContainer
                                    else Color.Transparent
                                )
                                .clickable(enabled = canZoomIn && !isBoardLocked) {
                                    zoomScale = (zoomScale + ZOOM_STEP).coerceAtMost(MAX_ZOOM_SCALE)
                                }
                                .testTag("lane_${playerIndex}_zoom_in"),
                            contentAlignment = Alignment.Center
                        ) {
                            Icon(
                                imageVector = Icons.Rounded.Add,
                                contentDescription = "Zoom In",
                                tint = if (canZoomIn) MaterialTheme.colorScheme.onPrimaryContainer
                                else MaterialTheme.colorScheme.onSurface.copy(alpha = 0.3f),
                                modifier = Modifier.size(17.dp)
                            )
                        }

                        // Dedicated Pan / Move Icon Toggle (replaces 2-finger pan)
                        val canPan = zoomScale > MIN_ZOOM_SCALE + 0.01f
                        Box(
                            modifier = Modifier
                                .size(30.dp)
                                .clip(CircleShape)
                                .background(
                                    when {
                                        isPanMode && canPan -> laneTheme.accent
                                        canPan -> MaterialTheme.colorScheme.secondaryContainer
                                        else -> Color.Transparent
                                    }
                                )
                                .clickable(enabled = canPan && !isBoardLocked) {
                                    isPanMode = !isPanMode
                                }
                                .testTag("lane_${playerIndex}_pan_toggle"),
                            contentAlignment = Alignment.Center
                        ) {
                            Icon(
                                imageVector = Icons.Rounded.OpenWith,
                                contentDescription = "Move Drawing",
                                tint = when {
                                    isPanMode && canPan -> Color.White
                                    canPan -> MaterialTheme.colorScheme.onSecondaryContainer
                                    else -> MaterialTheme.colorScheme.onSurface.copy(alpha = 0.3f)
                                },
                                modifier = Modifier.size(17.dp)
                            )
                        }
                    }
                }

                if (isPanMode && zoomScale > 1.05f) {
                    Surface(
                        shape = RoundedCornerShape(50),
                        color = laneTheme.accent
                    ) {
                        Text(
                            text = "Move On",
                            style = MaterialTheme.typography.labelSmall,
                            fontWeight = FontWeight.Bold,
                            color = Color.White,
                            modifier = Modifier.padding(horizontal = 7.dp, vertical = 3.dp)
                        )
                    }
                }
            }

            // Per-Lane BG Lock / BG Unlock Toggle Pill (Bottom-Right of Canvas)
            Surface(
                shape = RoundedCornerShape(50),
                color = if (playerState.isBackgroundUnlocked) Color(0xFF16A34A)
                else MaterialTheme.colorScheme.surface.copy(alpha = 0.95f),
                shadowElevation = 3.dp,
                border = BorderStroke(
                    1.dp,
                    if (playerState.isBackgroundUnlocked) Color(0xFF15803D)
                    else MaterialTheme.colorScheme.outlineVariant
                ),
                modifier = Modifier
                    .align(Alignment.BottomEnd)
                    .padding(6.dp)
                    .clip(RoundedCornerShape(50))
                    .clickable(enabled = !isBoardLocked, onClick = onToggleBackgroundLock)
                    .testTag("lane_${playerIndex}_bg_lock_toggle")
            ) {
                Row(
                    modifier = Modifier.padding(horizontal = 8.dp, vertical = 5.dp),
                    verticalAlignment = Alignment.CenterVertically,
                    horizontalArrangement = Arrangement.spacedBy(4.dp)
                ) {
                    Icon(
                        imageVector = if (playerState.isBackgroundUnlocked) Icons.Rounded.LockOpen
                        else Icons.Rounded.Lock,
                        contentDescription = if (playerState.isBackgroundUnlocked) "BG Unlocked" else "BG Locked",
                        tint = if (playerState.isBackgroundUnlocked) Color.White
                        else MaterialTheme.colorScheme.onSurfaceVariant,
                        modifier = Modifier.size(15.dp)
                    )
                    Text(
                        text = if (playerState.isBackgroundUnlocked) "BG On" else "BG Lock",
                        style = MaterialTheme.typography.labelSmall,
                        fontWeight = FontWeight.ExtraBold,
                        color = if (playerState.isBackgroundUnlocked) Color.White
                        else MaterialTheme.colorScheme.onSurfaceVariant
                    )
                }
            }

            // Live Progress Badge (Top-Right of Canvas)
            Row(
                modifier = Modifier
                    .align(Alignment.TopEnd)
                    .padding(6.dp),
                verticalAlignment = Alignment.CenterVertically,
                horizontalArrangement = Arrangement.spacedBy(5.dp)
            ) {
                Surface(
                    shape = RoundedCornerShape(50),
                    color = MaterialTheme.colorScheme.surface.copy(alpha = 0.92f),
                    shadowElevation = 2.dp,
                    border = BorderStroke(1.dp, laneTheme.accent.copy(alpha = 0.45f)),
                    modifier = Modifier.testTag("lane_${playerIndex}_progress_badge")
                ) {
                    Text(
                        text = "${playerState.completionPercent}%",
                        style = MaterialTheme.typography.labelMedium,
                        fontWeight = FontWeight.ExtraBold,
                        color = laneTheme.accent,
                        modifier = Modifier.padding(horizontal = 8.dp, vertical = 4.dp)
                    )
                }

                playerState.finishRank?.let { rank ->
                    val badgeBg = when (rank) {
                        1 -> Color(0xFF16A34A)
                        2 -> Color(0xFF0EA5E9)
                        else -> Color(0xFF64748B)
                    }
                    Surface(
                        shape = RoundedCornerShape(50),
                        color = badgeBg,
                        shadowElevation = 3.dp
                    ) {
                        Row(
                            modifier = Modifier.padding(horizontal = 8.dp, vertical = 4.dp),
                            verticalAlignment = Alignment.CenterVertically,
                            horizontalArrangement = Arrangement.spacedBy(4.dp)
                        ) {
                            Icon(
                                imageVector = Icons.Rounded.CheckCircle,
                                contentDescription = null,
                                tint = Color.White,
                                modifier = Modifier.size(14.dp)
                            )
                            Text(
                                text = "Done",
                                style = MaterialTheme.typography.labelSmall,
                                fontWeight = FontWeight.ExtraBold,
                                color = Color.White
                            )
                        }
                    }
                }
            }
        }
    }
}

@Composable
private fun SinglePlayerSideDock(
    playerIndex: Int,
    accent: Color,
    playerState: FillTheColorPlayerState,
    onSelectTool: (DrawingTool) -> Unit,
    onSelectPreset: (Int) -> Unit,
    onOpenCustomColorPicker: () -> Unit,
    onToggleBackgroundLock: () -> Unit,
    onUndo: () -> Unit,
    onRedo: () -> Unit,
    onClearLane: () -> Unit,
    onMarkDone: () -> Unit,
    modifier: Modifier = Modifier
) {
    Surface(
        shape = RoundedCornerShape(18.dp),
        color = MaterialTheme.colorScheme.surface,
        shadowElevation = 2.dp,
        border = BorderStroke(1.dp, MaterialTheme.colorScheme.outlineVariant),
        modifier = modifier
    ) {
        Column(
            modifier = Modifier
                .fillMaxSize()
                .padding(12.dp),
            verticalArrangement = Arrangement.SpaceBetween
        ) {
            // Section 1: Tools
            Column(verticalArrangement = Arrangement.spacedBy(8.dp)) {
                Text(
                    text = "Tools",
                    style = MaterialTheme.typography.titleSmall,
                    color = MaterialTheme.colorScheme.onSurfaceVariant
                )

                Row(
                    modifier = Modifier.fillMaxWidth(),
                    horizontalArrangement = Arrangement.spacedBy(8.dp)
                ) {
                    LabeledToolButton(
                        icon = Icons.Rounded.FormatColorFill,
                        label = stringResource(R.string.tool_fill),
                        isSelected = playerState.tool == DrawingTool.FILL,
                        accent = accent,
                        testTag = "lane_${playerIndex}_tool_fill",
                        onClick = { onSelectTool(DrawingTool.FILL) },
                        modifier = Modifier.weight(1f)
                    )
                    LabeledToolButton(
                        icon = Icons.Rounded.Brush,
                        label = "${stringResource(R.string.tool_brush)} ${playerState.brushSize.label}",
                        isSelected = playerState.tool == DrawingTool.BRUSH,
                        accent = accent,
                        testTag = "lane_${playerIndex}_tool_brush",
                        onClick = { onSelectTool(DrawingTool.BRUSH) },
                        modifier = Modifier.weight(1f)
                    )
                }

                Row(
                    modifier = Modifier.fillMaxWidth(),
                    horizontalArrangement = Arrangement.spacedBy(8.dp)
                ) {
                    LabeledToolButton(
                        icon = Icons.Rounded.AutoAwesome,
                        label = "Rainbow",
                        isSelected = playerState.tool == DrawingTool.RAINBOW_BRUSH,
                        accent = Color(0xFF9333EA),
                        testTag = "lane_${playerIndex}_tool_rainbow",
                        onClick = { onSelectTool(DrawingTool.RAINBOW_BRUSH) },
                        modifier = Modifier.weight(1f)
                    )
                    LabeledToolButton(
                        icon = Icons.Rounded.AutoFixNormal,
                        label = stringResource(R.string.tool_eraser),
                        isSelected = playerState.tool == DrawingTool.ERASER,
                        accent = accent,
                        testTag = "lane_${playerIndex}_tool_eraser",
                        onClick = { onSelectTool(DrawingTool.ERASER) },
                        modifier = Modifier.weight(1f)
                    )
                }

                LabeledToolButton(
                    icon = Icons.Rounded.CleaningServices,
                    label = "Erase Object",
                    isSelected = playerState.tool == DrawingTool.ERASE_OBJECT,
                    accent = Color(0xFFDC2626),
                    testTag = "lane_${playerIndex}_tool_erase_object",
                    onClick = { onSelectTool(DrawingTool.ERASE_OBJECT) },
                    modifier = Modifier.fillMaxWidth()
                )

                Row(
                    modifier = Modifier.fillMaxWidth(),
                    horizontalArrangement = Arrangement.spacedBy(6.dp)
                ) {
                    ActionIconButton(
                        icon = Icons.AutoMirrored.Rounded.Undo,
                        contentDesc = stringResource(R.string.tool_undo),
                        enabled = playerState.canUndo,
                        heightDp = 44.dp,
                        testTag = "lane_${playerIndex}_undo",
                        onClick = onUndo,
                        modifier = Modifier.weight(1f)
                    )
                    ActionIconButton(
                        icon = Icons.AutoMirrored.Rounded.Redo,
                        contentDesc = stringResource(R.string.tool_redo),
                        enabled = playerState.canRedo,
                        heightDp = 44.dp,
                        testTag = "lane_${playerIndex}_redo",
                        onClick = onRedo,
                        modifier = Modifier.weight(1f)
                    )
                    ActionIconButton(
                        icon = Icons.Rounded.DeleteOutline,
                        contentDesc = stringResource(R.string.tool_clear),
                        enabled = true,
                        heightDp = 44.dp,
                        testTag = "lane_${playerIndex}_clear",
                        onClick = onClearLane,
                        modifier = Modifier.weight(1f)
                    )
                }
            }

            // Section 2: 5 Numbered Preset Colors (1–5) + Custom Color Picker
            Column(verticalArrangement = Arrangement.spacedBy(10.dp)) {
                Row(
                    modifier = Modifier.fillMaxWidth(),
                    verticalAlignment = Alignment.CenterVertically,
                    horizontalArrangement = Arrangement.SpaceBetween
                ) {
                    Text(
                        text = "Presets 1–5",
                        style = MaterialTheme.typography.titleSmall,
                        color = MaterialTheme.colorScheme.onSurfaceVariant
                    )
                    // Live Active Color Chip
                    Row(
                        verticalAlignment = Alignment.CenterVertically,
                        horizontalArrangement = Arrangement.spacedBy(6.dp)
                    ) {
                        Box(
                            modifier = Modifier
                                .size(22.dp)
                                .clip(CircleShape)
                                .background(playerState.activeColor)
                                .border(1.5.dp, MaterialTheme.colorScheme.onSurface, CircleShape)
                        )
                        Text(
                            text = playerState.selectedPresetIndex?.let { "#${it + 1}" } ?: "Custom",
                            style = MaterialTheme.typography.labelMedium,
                            color = MaterialTheme.colorScheme.onSurface
                        )
                    }
                }

                // Row of presets 1, 2, 3
                Row(
                    modifier = Modifier.fillMaxWidth(),
                    horizontalArrangement = Arrangement.SpaceEvenly
                ) {
                    for (slotIdx in 0..2) {
                        NumberedPresetSwatch(
                            number = slotIdx + 1,
                            color = playerState.presetColors[slotIdx],
                            isSelected = playerState.selectedPresetIndex == slotIdx &&
                                playerState.tool != DrawingTool.ERASER &&
                                playerState.tool != DrawingTool.ERASE_OBJECT,
                            sizeDp = 50.dp,
                            testTag = "lane_${playerIndex}_preset_${slotIdx + 1}",
                            onClick = { onSelectPreset(slotIdx) }
                        )
                    }
                }

                // Row of presets 4, 5 + Custom Picker Wheel
                Row(
                    modifier = Modifier.fillMaxWidth(),
                    horizontalArrangement = Arrangement.SpaceEvenly,
                    verticalAlignment = Alignment.CenterVertically
                ) {
                    for (slotIdx in 3..4) {
                        NumberedPresetSwatch(
                            number = slotIdx + 1,
                            color = playerState.presetColors[slotIdx],
                            isSelected = playerState.selectedPresetIndex == slotIdx &&
                                playerState.tool != DrawingTool.ERASER &&
                                playerState.tool != DrawingTool.ERASE_OBJECT,
                            sizeDp = 50.dp,
                            testTag = "lane_${playerIndex}_preset_${slotIdx + 1}",
                            onClick = { onSelectPreset(slotIdx) }
                        )
                    }
                    CustomColorWheelButton(
                        activeColor = playerState.activeColor,
                        isCustomSelected = playerState.selectedPresetIndex == null &&
                            playerState.tool != DrawingTool.ERASER &&
                            playerState.tool != DrawingTool.ERASE_OBJECT,
                        sizeDp = 50.dp,
                        testTag = "lane_${playerIndex}_custom_color_button",
                        onClick = onOpenCustomColorPicker
                    )
                }

                // Prominent Custom Color Picker Pill for effortless single-player tapping
                Surface(
                    shape = RoundedCornerShape(14.dp),
                    color = MaterialTheme.colorScheme.surfaceContainer,
                    border = BorderStroke(1.5.dp, MaterialTheme.colorScheme.outline),
                    modifier = Modifier
                        .fillMaxWidth()
                        .height(44.dp)
                        .clip(RoundedCornerShape(14.dp))
                        .clickable(onClick = onOpenCustomColorPicker)
                        .testTag("lane_${playerIndex}_custom_color_pill")
                ) {
                    Row(
                        modifier = Modifier.fillMaxSize(),
                        verticalAlignment = Alignment.CenterVertically,
                        horizontalArrangement = Arrangement.Center
                    ) {
                        Icon(
                            imageVector = Icons.Rounded.ColorLens,
                            contentDescription = null,
                            tint = MaterialTheme.colorScheme.primary,
                            modifier = Modifier.size(20.dp)
                        )
                        Spacer(modifier = Modifier.width(6.dp))
                        Text(
                            text = stringResource(R.string.tool_custom_color),
                            style = MaterialTheme.typography.titleSmall,
                            color = MaterialTheme.colorScheme.onSurface
                        )
                    }
                }

                // Clear Background Color Lock / Unlock Toggle Button
                Surface(
                    shape = RoundedCornerShape(14.dp),
                    color = if (playerState.isBackgroundUnlocked) Color(0xFF16A34A)
                    else MaterialTheme.colorScheme.surfaceContainer,
                    border = BorderStroke(
                        1.5.dp,
                        if (playerState.isBackgroundUnlocked) Color(0xFF15803D)
                        else MaterialTheme.colorScheme.outline
                    ),
                    modifier = Modifier
                        .fillMaxWidth()
                        .height(42.dp)
                        .clip(RoundedCornerShape(14.dp))
                        .clickable(onClick = onToggleBackgroundLock)
                        .testTag("lane_${playerIndex}_dock_bg_lock_button")
                ) {
                    Row(
                        modifier = Modifier.fillMaxSize(),
                        verticalAlignment = Alignment.CenterVertically,
                        horizontalArrangement = Arrangement.Center
                    ) {
                        Icon(
                            imageVector = if (playerState.isBackgroundUnlocked) Icons.Rounded.LockOpen
                            else Icons.Rounded.Lock,
                            contentDescription = if (playerState.isBackgroundUnlocked) "Background Unlocked" else "Background Locked",
                            tint = if (playerState.isBackgroundUnlocked) Color.White
                            else MaterialTheme.colorScheme.onSurface,
                            modifier = Modifier.size(18.dp)
                        )
                        Spacer(modifier = Modifier.width(6.dp))
                        Text(
                            text = if (playerState.isBackgroundUnlocked) "BG Unlocked" else "BG Locked",
                            style = MaterialTheme.typography.titleSmall,
                            fontWeight = FontWeight.Bold,
                            color = if (playerState.isBackgroundUnlocked) Color.White
                            else MaterialTheme.colorScheme.onSurface
                        )
                    }
                }

                // Done / Complete Drawing Celebration Button
                val canMarkDone = (playerState.canUndo || playerState.completionPercent > 0) &&
                    playerState.finishRank == null
                Surface(
                    shape = RoundedCornerShape(14.dp),
                    color = if (playerState.finishRank != null) Color(0xFF16A34A)
                    else if (canMarkDone) MaterialTheme.colorScheme.tertiary
                    else MaterialTheme.colorScheme.surfaceVariant,
                    modifier = Modifier
                        .fillMaxWidth()
                        .height(46.dp)
                        .clip(RoundedCornerShape(14.dp))
                        .clickable(enabled = canMarkDone, onClick = onMarkDone)
                        .testTag("lane_${playerIndex}_done")
                ) {
                    Row(
                        modifier = Modifier.fillMaxSize(),
                        verticalAlignment = Alignment.CenterVertically,
                        horizontalArrangement = Arrangement.Center
                    ) {
                        Icon(
                            imageVector = if (playerState.finishRank != null) Icons.Rounded.EmojiEvents
                            else Icons.Rounded.CheckCircle,
                            contentDescription = stringResource(R.string.tool_done),
                            tint = if (canMarkDone || playerState.finishRank != null) Color.White
                            else MaterialTheme.colorScheme.onSurfaceVariant,
                            modifier = Modifier.size(20.dp)
                        )
                        Spacer(modifier = Modifier.width(6.dp))
                        Text(
                            text = if (playerState.finishRank != null) "Completed!"
                            else stringResource(R.string.tool_done),
                            style = MaterialTheme.typography.titleSmall,
                            color = if (canMarkDone || playerState.finishRank != null) Color.White
                            else MaterialTheme.colorScheme.onSurfaceVariant
                        )
                    }
                }
            }
        }
    }
}

@Composable
private fun MultiplayerBottomDock(
    playerIndex: Int,
    laneTheme: PlayerLaneTheme,
    playerState: FillTheColorPlayerState,
    onSelectTool: (DrawingTool) -> Unit,
    onSelectPreset: (Int) -> Unit,
    onOpenCustomColorPicker: () -> Unit,
    onUndo: () -> Unit,
    onRedo: () -> Unit,
    onClearLane: () -> Unit,
    onMarkDone: () -> Unit
) {
    val isDark = LocalIsDarkStudio.current
    BoxWithConstraints(
        modifier = Modifier
            .fillMaxWidth()
            .background(laneTheme.surfaceTint(isDark))
            .padding(horizontal = 5.dp, vertical = 5.dp)
    ) {
        val isCompactLane = maxWidth < 260.dp
        val toolHeight = if (isCompactLane) 38.dp else 44.dp
        val swatchSize = if (isCompactLane) 30.dp else 40.dp

        Column(
            modifier = Modifier.fillMaxWidth(),
            verticalArrangement = Arrangement.spacedBy(5.dp)
        ) {
            // Row 1: Fill, Brush (S/M/L), Rainbow Brush, Eraser, Undo, Clear, Done
            Row(
                modifier = Modifier.fillMaxWidth(),
                horizontalArrangement = Arrangement.spacedBy(3.dp),
                verticalAlignment = Alignment.CenterVertically
            ) {
                ToolToggleButton(
                    icon = Icons.Rounded.FormatColorFill,
                    contentDesc = stringResource(R.string.tool_fill),
                    isSelected = playerState.tool == DrawingTool.FILL,
                    accent = laneTheme.accent,
                    badge = null,
                    heightDp = toolHeight,
                    testTag = "lane_${playerIndex}_tool_fill",
                    onClick = { onSelectTool(DrawingTool.FILL) },
                    modifier = Modifier.weight(1f)
                )
                ToolToggleButton(
                    icon = Icons.Rounded.Brush,
                    contentDesc = stringResource(R.string.tool_brush),
                    isSelected = playerState.tool == DrawingTool.BRUSH,
                    accent = laneTheme.accent,
                    badge = playerState.brushSize.label,
                    heightDp = toolHeight,
                    testTag = "lane_${playerIndex}_tool_brush",
                    onClick = { onSelectTool(DrawingTool.BRUSH) },
                    modifier = Modifier.weight(1f)
                )
                ToolToggleButton(
                    icon = Icons.Rounded.AutoAwesome,
                    contentDesc = "Rainbow Brush",
                    isSelected = playerState.tool == DrawingTool.RAINBOW_BRUSH,
                    accent = Color(0xFF9333EA),
                    badge = null,
                    heightDp = toolHeight,
                    testTag = "lane_${playerIndex}_tool_rainbow",
                    onClick = { onSelectTool(DrawingTool.RAINBOW_BRUSH) },
                    modifier = Modifier.weight(1f)
                )
                ToolToggleButton(
                    icon = Icons.Rounded.AutoFixNormal,
                    contentDesc = stringResource(R.string.tool_eraser),
                    isSelected = playerState.tool == DrawingTool.ERASER,
                    accent = laneTheme.accent,
                    badge = null,
                    heightDp = toolHeight,
                    testTag = "lane_${playerIndex}_tool_eraser",
                    onClick = { onSelectTool(DrawingTool.ERASER) },
                    modifier = Modifier.weight(1f)
                )
                ToolToggleButton(
                    icon = Icons.Rounded.CleaningServices,
                    contentDesc = "Erase Object",
                    isSelected = playerState.tool == DrawingTool.ERASE_OBJECT,
                    accent = Color(0xFFDC2626),
                    badge = "Obj",
                    heightDp = toolHeight,
                    testTag = "lane_${playerIndex}_tool_erase_object",
                    onClick = { onSelectTool(DrawingTool.ERASE_OBJECT) },
                    modifier = Modifier.weight(1f)
                )
                ActionIconButton(
                    icon = Icons.AutoMirrored.Rounded.Undo,
                    contentDesc = stringResource(R.string.tool_undo),
                    enabled = playerState.canUndo,
                    heightDp = toolHeight,
                    testTag = "lane_${playerIndex}_undo",
                    onClick = onUndo,
                    modifier = Modifier.weight(1f)
                )
                ActionIconButton(
                    icon = Icons.AutoMirrored.Rounded.Redo,
                    contentDesc = stringResource(R.string.tool_redo),
                    enabled = playerState.canRedo,
                    heightDp = toolHeight,
                    testTag = "lane_${playerIndex}_redo",
                    onClick = onRedo,
                    modifier = Modifier.weight(1f)
                )
                ActionIconButton(
                    icon = Icons.Rounded.DeleteOutline,
                    contentDesc = stringResource(R.string.tool_clear),
                    enabled = true,
                    heightDp = toolHeight,
                    testTag = "lane_${playerIndex}_clear",
                    onClick = onClearLane,
                    modifier = Modifier.weight(1f)
                )
                val canMarkDone = (playerState.canUndo || playerState.completionPercent > 0) &&
                    playerState.finishRank == null
                Surface(
                    shape = RoundedCornerShape(12.dp),
                    color = when {
                        playerState.finishRank == 1 -> Color(0xFFF59E0B)
                        playerState.finishRank != null -> Color(0xFF16A34A)
                        canMarkDone -> Color(0xFF16A34A)
                        else -> Color.White.copy(alpha = 0.55f)
                    },
                    modifier = Modifier
                        .weight(1f)
                        .height(toolHeight)
                        .border(
                            width = 1.dp,
                            color = if (canMarkDone || playerState.finishRank != null) Color.Transparent
                            else MaterialTheme.colorScheme.outlineVariant,
                            shape = RoundedCornerShape(12.dp)
                        )
                        .clip(RoundedCornerShape(12.dp))
                        .clickable(enabled = canMarkDone, onClick = onMarkDone)
                        .testTag("lane_${playerIndex}_done")
                ) {
                    Box(contentAlignment = Alignment.Center, modifier = Modifier.fillMaxSize()) {
                        Icon(
                            imageVector = if (playerState.finishRank != null) Icons.Rounded.EmojiEvents
                            else Icons.Rounded.CheckCircle,
                            contentDescription = stringResource(R.string.tool_done),
                            tint = if (canMarkDone || playerState.finishRank != null) Color.White
                            else MaterialTheme.colorScheme.onSurface.copy(alpha = 0.3f),
                            modifier = Modifier.size(20.dp)
                        )
                    }
                }
            }

            // Row 2: ONLY 5 Numbered Preset Colors (1–5) + 1 Custom Color Picker Button
            Row(
                modifier = Modifier.fillMaxWidth(),
                horizontalArrangement = Arrangement.SpaceEvenly,
                verticalAlignment = Alignment.CenterVertically
            ) {
                playerState.presetColors.forEachIndexed { slotIdx, presetColor ->
                    Box(
                        modifier = Modifier.weight(1f),
                        contentAlignment = Alignment.Center
                    ) {
                        NumberedPresetSwatch(
                            number = slotIdx + 1,
                            color = presetColor,
                            isSelected = playerState.selectedPresetIndex == slotIdx &&
                                playerState.tool != DrawingTool.ERASER &&
                                playerState.tool != DrawingTool.ERASE_OBJECT,
                            sizeDp = swatchSize,
                            testTag = "lane_${playerIndex}_preset_${slotIdx + 1}",
                            onClick = { onSelectPreset(slotIdx) }
                        )
                    }
                }
                Box(
                    modifier = Modifier.weight(1f),
                    contentAlignment = Alignment.Center
                ) {
                    CustomColorWheelButton(
                        activeColor = playerState.activeColor,
                        isCustomSelected = playerState.selectedPresetIndex == null &&
                            playerState.tool != DrawingTool.ERASER &&
                            playerState.tool != DrawingTool.ERASE_OBJECT,
                        sizeDp = swatchSize,
                        testTag = "lane_${playerIndex}_custom_color_button",
                        onClick = onOpenCustomColorPicker
                    )
                }
            }
        }
    }
}

@Composable
private fun NumberedPresetSwatch(
    number: Int,
    color: Color,
    isSelected: Boolean,
    sizeDp: Dp,
    testTag: String,
    onClick: () -> Unit
) {
    val scale by animateFloatAsState(
        targetValue = if (isSelected) 1.12f else 1f,
        animationSpec = spring(dampingRatio = 0.55f, stiffness = 450f),
        label = "presetScale"
    )
    val labelText = "Preset $number"

    Box(
        modifier = Modifier
            .size(sizeDp + 6.dp)
            .clickable(onClick = onClick)
            .semantics { contentDescription = labelText }
            .testTag(testTag),
        contentAlignment = Alignment.Center
    ) {
        Box(
            modifier = Modifier
                .size(sizeDp)
                .scale(scale)
                .clip(CircleShape)
                .background(color)
                .border(
                    width = if (isSelected) 3.dp else 1.5.dp,
                    color = if (isSelected) MaterialTheme.colorScheme.onSurface else Color.White,
                    shape = CircleShape
                ),
            contentAlignment = Alignment.Center
        ) {
            Text(
                text = "$number",
                fontSize = if (sizeDp >= 44.dp) 16.sp else 13.sp,
                fontWeight = FontWeight.ExtraBold,
                color = contrastLabelColor(color)
            )
        }
    }
}

@Composable
private fun CustomColorWheelButton(
    activeColor: Color,
    isCustomSelected: Boolean,
    sizeDp: Dp,
    testTag: String,
    onClick: () -> Unit
) {
    val scale by animateFloatAsState(
        targetValue = if (isCustomSelected) 1.12f else 1f,
        animationSpec = spring(dampingRatio = 0.55f, stiffness = 450f),
        label = "customScale"
    )
    val rainbowRing = remember {
        Brush.sweepGradient(
            colors = listOf(
                Color(0xFFEF4444),
                Color(0xFFFACC15),
                Color(0xFF22C55E),
                Color(0xFF38BDF8),
                Color(0xFF9333EA),
                Color(0xFFEC4899),
                Color(0xFFEF4444)
            )
        )
    }

    Box(
        modifier = Modifier
            .size(sizeDp + 6.dp)
            .clickable(onClick = onClick)
            .semantics { contentDescription = "Custom Color Picker" }
            .testTag(testTag),
        contentAlignment = Alignment.Center
    ) {
        Box(
            modifier = Modifier
                .size(sizeDp)
                .scale(scale)
                .clip(CircleShape)
                .background(rainbowRing)
                .padding(3.dp)
                .clip(CircleShape)
                .background(if (isCustomSelected) activeColor else Color.White),
            contentAlignment = Alignment.Center
        ) {
            Icon(
                imageVector = Icons.Rounded.ColorLens,
                contentDescription = null,
                tint = if (isCustomSelected) contrastLabelColor(activeColor)
                else MaterialTheme.colorScheme.onSurface,
                modifier = Modifier.size(if (sizeDp >= 44.dp) 22.dp else 18.dp)
            )
        }
    }
}

@Composable
private fun LabeledToolButton(
    icon: ImageVector,
    label: String,
    isSelected: Boolean,
    accent: Color,
    testTag: String,
    onClick: () -> Unit,
    modifier: Modifier = Modifier
) {
    Surface(
        shape = RoundedCornerShape(14.dp),
        color = if (isSelected) accent else MaterialTheme.colorScheme.surfaceContainerLow,
        shadowElevation = if (isSelected) 2.dp else 0.dp,
        border = BorderStroke(
            width = 1.dp,
            color = if (isSelected) accent else MaterialTheme.colorScheme.outlineVariant
        ),
        modifier = modifier
            .height(50.dp)
            .clip(RoundedCornerShape(14.dp))
            .clickable(onClick = onClick)
            .testTag(testTag)
    ) {
        Row(
            modifier = Modifier
                .fillMaxSize()
                .padding(horizontal = 8.dp),
            verticalAlignment = Alignment.CenterVertically,
            horizontalArrangement = Arrangement.Center
        ) {
            Icon(
                imageVector = icon,
                contentDescription = label,
                tint = if (isSelected) Color.White else MaterialTheme.colorScheme.onSurface,
                modifier = Modifier.size(19.dp)
            )
            Spacer(modifier = Modifier.width(5.dp))
            Text(
                text = label,
                style = MaterialTheme.typography.labelLarge,
                color = if (isSelected) Color.White else MaterialTheme.colorScheme.onSurface,
                maxLines = 1
            )
        }
    }
}

@Composable
private fun ToolToggleButton(
    icon: ImageVector,
    contentDesc: String,
    isSelected: Boolean,
    accent: Color,
    badge: String?,
    heightDp: Dp,
    testTag: String,
    onClick: () -> Unit,
    modifier: Modifier = Modifier
) {
    Surface(
        shape = RoundedCornerShape(12.dp),
        color = if (isSelected) accent else Color.White,
        shadowElevation = if (isSelected) 2.dp else 0.dp,
        modifier = modifier
            .height(heightDp)
            .border(
                width = 1.dp,
                color = if (isSelected) accent else MaterialTheme.colorScheme.outlineVariant,
                shape = RoundedCornerShape(12.dp)
            )
            .clip(RoundedCornerShape(12.dp))
            .clickable(onClick = onClick)
            .testTag(testTag)
    ) {
        Box(contentAlignment = Alignment.Center, modifier = Modifier.fillMaxSize()) {
            Icon(
                imageVector = icon,
                contentDescription = contentDesc,
                tint = if (isSelected) Color.White else MaterialTheme.colorScheme.onSurface,
                modifier = Modifier.size(20.dp)
            )
            if (badge != null) {
                Text(
                    text = badge,
                    fontSize = 9.sp,
                    fontWeight = FontWeight.ExtraBold,
                    color = if (isSelected) Color.White else accent,
                    modifier = Modifier
                        .align(Alignment.TopEnd)
                        .padding(end = 4.dp, top = 1.dp)
                )
            }
        }
    }
}

@Composable
private fun ActionIconButton(
    icon: ImageVector,
    contentDesc: String,
    enabled: Boolean,
    heightDp: Dp,
    testTag: String,
    onClick: () -> Unit,
    modifier: Modifier = Modifier
) {
    Surface(
        shape = RoundedCornerShape(12.dp),
        color = if (enabled) Color.White else Color.White.copy(alpha = 0.5f),
        modifier = modifier
            .height(heightDp)
            .border(
                width = 1.dp,
                color = MaterialTheme.colorScheme.outlineVariant,
                shape = RoundedCornerShape(12.dp)
            )
            .clip(RoundedCornerShape(12.dp))
            .clickable(enabled = enabled, onClick = onClick)
            .testTag(testTag)
    ) {
        Box(contentAlignment = Alignment.Center, modifier = Modifier.fillMaxSize()) {
            Icon(
                imageVector = icon,
                contentDescription = contentDesc,
                tint = if (enabled) MaterialTheme.colorScheme.onSurface
                else MaterialTheme.colorScheme.onSurface.copy(alpha = 0.3f),
                modifier = Modifier.size(20.dp)
            )
        }
    }
}

private const val MIN_ZOOM_SCALE = 1.0f
private const val MAX_ZOOM_SCALE = 3.5f
private const val ZOOM_STEP = 0.5f

private fun clampPanOffset(
    candidate: Offset,
    containerSize: IntSize,
    bitmapWidth: Int,
    bitmapHeight: Int,
    zoomScale: Float
): Offset {
    if (zoomScale <= 1.01f || containerSize.width <= 0 || containerSize.height <= 0 || bitmapWidth <= 0 || bitmapHeight <= 0) {
        return Offset.Zero
    }
    val baseScale = min(
        containerSize.width.toFloat() / bitmapWidth.toFloat(),
        containerSize.height.toFloat() / bitmapHeight.toFloat()
    )
    val scaledW = bitmapWidth * baseScale * zoomScale
    val scaledH = bitmapHeight * baseScale * zoomScale
    val maxPanX = ((scaledW - containerSize.width) / 2f).coerceAtLeast(scaledW * 0.15f)
    val maxPanY = ((scaledH - containerSize.height) / 2f).coerceAtLeast(scaledH * 0.15f)
    return Offset(
        x = candidate.x.coerceIn(-maxPanX, maxPanX),
        y = candidate.y.coerceIn(-maxPanY, maxPanY)
    )
}

private fun computeTransformedRect(
    containerSize: IntSize,
    bitmapWidth: Int,
    bitmapHeight: Int,
    zoomScale: Float,
    panOffset: Offset
): Rect {
    if (containerSize.width <= 0 || containerSize.height <= 0 || bitmapWidth <= 0 || bitmapHeight <= 0) {
        return Rect(0, 0, 0, 0)
    }
    val baseScale = min(
        containerSize.width.toFloat() / bitmapWidth.toFloat(),
        containerSize.height.toFloat() / bitmapHeight.toFloat()
    )
    val clampedPan = clampPanOffset(panOffset, containerSize, bitmapWidth, bitmapHeight, zoomScale)
    val dstW = (bitmapWidth * baseScale * zoomScale).roundToInt()
    val dstH = (bitmapHeight * baseScale * zoomScale).roundToInt()
    val left = ((containerSize.width - dstW) / 2f + clampedPan.x).roundToInt()
    val top = ((containerSize.height - dstH) / 2f + clampedPan.y).roundToInt()
    return Rect(left, top, left + dstW, top + dstH)
}

private fun toNormalizedPoint(pos: Offset, dstRect: Rect): Offset? {
    if (pos.x < dstRect.left || pos.x > dstRect.right || pos.y < dstRect.top || pos.y > dstRect.bottom) {
        return null
    }
    val nx = ((pos.x - dstRect.left) / dstRect.width().toFloat()).coerceIn(0f, 1f)
    val ny = ((pos.y - dstRect.top) / dstRect.height().toFloat()).coerceIn(0f, 1f)
    return Offset(nx, ny)
}

private fun toClampedNormalizedPoint(pos: Offset, dstRect: Rect): Offset {
    val nx = ((pos.x - dstRect.left) / dstRect.width().toFloat()).coerceIn(0f, 1f)
    val ny = ((pos.y - dstRect.top) / dstRect.height().toFloat()).coerceIn(0f, 1f)
    return Offset(nx, ny)
}
