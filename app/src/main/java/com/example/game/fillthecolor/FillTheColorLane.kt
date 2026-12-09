package com.example.game.fillthecolor

import android.graphics.Paint
import android.graphics.Rect
import androidx.compose.animation.AnimatedVisibility
import androidx.compose.animation.core.animateFloatAsState
import androidx.compose.animation.core.spring
import androidx.compose.animation.expandVertically
import androidx.compose.animation.fadeIn
import androidx.compose.animation.fadeOut
import androidx.compose.animation.shrinkVertically
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.gestures.detectTapGestures
import androidx.compose.foundation.gestures.detectVerticalDragGestures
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
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.rounded.Redo
import androidx.compose.material.icons.automirrored.rounded.Undo
import androidx.compose.material.icons.rounded.Add
import androidx.compose.material.icons.rounded.AutoAwesome
import androidx.compose.material.icons.rounded.AutoFixNormal
import androidx.compose.material.icons.rounded.Brush
import androidx.compose.material.icons.rounded.Check
import androidx.compose.material.icons.rounded.CheckCircle
import androidx.compose.material.icons.rounded.CleaningServices
import androidx.compose.material.icons.rounded.ColorLens
import androidx.compose.material.icons.rounded.DeleteOutline
import androidx.compose.material.icons.rounded.EmojiEvents
import androidx.compose.material.icons.rounded.FormatColorFill
import androidx.compose.material.icons.rounded.KeyboardArrowUp
import androidx.compose.material.icons.rounded.Lock
import androidx.compose.material.icons.rounded.LockOpen
import androidx.compose.material.icons.rounded.OpenWith
import androidx.compose.material.icons.rounded.Pinch
import androidx.compose.material.icons.rounded.Remove
import androidx.compose.material3.CircularProgressIndicator
import androidx.compose.material3.HorizontalDivider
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
import androidx.compose.ui.graphics.StrokeCap
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.graphics.drawscope.drawIntoCanvas
import androidx.compose.ui.graphics.nativeCanvas
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.input.pointer.PointerId
import androidx.compose.ui.input.pointer.pointerInput
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.IntOffset
import androidx.compose.ui.unit.IntSize
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.compose.ui.window.Popup
import androidx.compose.ui.window.PopupProperties
import com.example.R
import com.example.engine.PreparedLineArt
import com.example.ui.components.InlineCustomColorPickerOverlay
import com.example.ui.components.LocalCanvasGestureControls
import com.example.ui.components.contrastLabelColor
import com.example.ui.theme.LocalIsDarkStudio
import com.example.ui.theme.PlayerLaneTheme
import kotlin.math.min
import kotlin.math.roundToInt

/**
 * Interactive "Fill the Color" workspace for a player lane across BOTH Single Player and 2P–4P split screen:
 * - Left Vertical Rail: ALL colors (5 numbered presets + Custom Color Picker wheel button).
 * - Center Sheet: Maximized canvas with single-finger tap-to-fill, toggleable two-finger pan & pinch-to-zoom,
 *   compact zoom/2F pill, BG lock pill, and live completion badge.
 * - Right Vertical Rail: ALL tools (Fill, Brush S/M/L, Rainbow, merged Eraser with drop-up menu & double-tap
 *   toggle between Erase Object and Normal Eraser, Undo, Redo, Clear, and Done).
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
    onBrushStrokeChange: (Float) -> Unit,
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
    val isDark = LocalIsDarkStudio.current
    var showCustomColorPicker by remember(playerIndex) { mutableStateOf(false) }
    var preferredEraserTool by remember(playerIndex) { mutableStateOf(DrawingTool.ERASE_OBJECT) }
    var showEraserDropUp by remember(playerIndex) { mutableStateOf(false) }

    LaunchedEffect(playerState.tool) {
        if (playerState.tool == DrawingTool.ERASER || playerState.tool == DrawingTool.ERASE_OBJECT) {
            preferredEraserTool = playerState.tool
        } else {
            showEraserDropUp = false
        }
    }

    LaunchedEffect(isBoardLocked) {
        if (isBoardLocked) {
            showCustomColorPicker = false
            showEraserDropUp = false
        }
    }

    Box(modifier = modifier.fillMaxSize()) {
        BoxWithConstraints(
            modifier = Modifier
                .fillMaxSize()
                .background(
                    if (isSinglePlayer) MaterialTheme.colorScheme.surfaceContainerLow
                    else laneTheme.surfaceTint(isDark)
                )
        ) {
            val isWide = isSinglePlayer || maxWidth >= 600.dp
            val isMedium = !isWide && maxWidth >= 340.dp

            val outerPadding = when {
                isWide -> 8.dp
                isMedium -> 4.dp
                else -> 3.dp
            }
            val railGap = when {
                isWide -> 8.dp
                isMedium -> 4.dp
                else -> 3.dp
            }
            val leftRailWidth = when {
                isWide -> 70.dp
                isMedium -> 50.dp
                else -> 42.dp
            }
            val rightRailWidth = when {
                isWide -> 78.dp
                isMedium -> 54.dp
                else -> 44.dp
            }
            val swatchSize = when {
                isWide -> 44.dp
                isMedium -> 34.dp
                else -> 28.dp
            }
            val toolHeight = when {
                isWide -> 48.dp
                isMedium -> 40.dp
                else -> 35.dp
            }
            val railAccent = if (isSinglePlayer) MaterialTheme.colorScheme.primary else laneTheme.accent

            Row(
                modifier = Modifier
                    .fillMaxSize()
                    .padding(outerPadding),
                horizontalArrangement = Arrangement.spacedBy(railGap),
                verticalAlignment = Alignment.CenterVertically
            ) {
                // LEFT VERTICAL TOOLBAR: All Colors (Presets 1–5 + Custom Color Picker)
                LeftColorVerticalRail(
                    playerIndex = playerIndex,
                    playerState = playerState,
                    isWide = isWide,
                    swatchSize = swatchSize,
                    isBoardLocked = isBoardLocked,
                    onSelectPreset = { slot ->
                        showEraserDropUp = false
                        onSelectPreset(slot)
                    },
                    onOpenCustomColorPicker = {
                        showEraserDropUp = false
                        showCustomColorPicker = true
                    },
                    modifier = Modifier
                        .width(leftRailWidth)
                        .fillMaxHeight()
                )

                // CENTER MAXIMIZED DRAWING CANVAS
                Surface(
                    shape = RoundedCornerShape(if (isWide) 18.dp else 12.dp),
                    color = Color.White,
                    shadowElevation = if (isWide) 3.dp else 1.dp,
                    border = BorderStroke(1.dp, MaterialTheme.colorScheme.outlineVariant),
                    modifier = Modifier
                        .weight(1f)
                        .fillMaxHeight()
                ) {
                    DrawingCanvasArea(
                        playerIndex = playerIndex,
                        isCompactLane = !isWide && !isMedium,
                        laneTheme = laneTheme,
                        playerState = playerState,
                        laneSession = laneSession,
                        preparedLineArt = preparedLineArt,
                        templateKey = templateKey,
                        isLoadingTemplate = isLoadingTemplate,
                        isBoardLocked = isBoardLocked,
                        onCanvasTouchStart = {
                            if (showEraserDropUp) showEraserDropUp = false
                        },
                        onTapFill = onTapFill,
                        onBeginStroke = onBeginStroke,
                        onDrawSegment = onDrawSegment,
                        onEndStroke = onEndStroke,
                        onToggleBackgroundLock = onToggleBackgroundLock,
                        modifier = Modifier
                            .fillMaxSize()
                            .padding(if (isWide) 6.dp else 3.dp)
                    )
                }

                // RIGHT VERTICAL TOOLBAR: All Tools (Fill, Brush, Rainbow, Merged Eraser, Undo, Redo, Clear, Done)
                RightToolVerticalRail(
                    playerIndex = playerIndex,
                    accent = railAccent,
                    playerState = playerState,
                    preferredEraserTool = preferredEraserTool,
                    showEraserDropUp = showEraserDropUp,
                    isWide = isWide,
                    toolHeight = toolHeight,
                    isBoardLocked = isBoardLocked,
                    onSelectTool = { tool ->
                        showEraserDropUp = false
                        onSelectTool(tool)
                    },
                    onBrushStrokeChange = onBrushStrokeChange,
                    onEraserSingleTap = {
                        val isEraserActive = playerState.tool == DrawingTool.ERASER ||
                            playerState.tool == DrawingTool.ERASE_OBJECT
                        if (!isEraserActive) {
                            onSelectTool(preferredEraserTool)
                            showEraserDropUp = true
                        } else {
                            showEraserDropUp = !showEraserDropUp
                        }
                    },
                    onEraserDoubleTap = {
                        val nextEraser = if (preferredEraserTool == DrawingTool.ERASE_OBJECT) {
                            DrawingTool.ERASER
                        } else {
                            DrawingTool.ERASE_OBJECT
                        }
                        preferredEraserTool = nextEraser
                        showEraserDropUp = false
                        onSelectTool(nextEraser)
                    },
                    onPickEraserFromMenu = { chosen ->
                        preferredEraserTool = chosen
                        showEraserDropUp = false
                        onSelectTool(chosen)
                    },
                    onDismissEraserMenu = { showEraserDropUp = false },
                    onUndo = {
                        showEraserDropUp = false
                        onUndo()
                    },
                    onRedo = {
                        showEraserDropUp = false
                        onRedo()
                    },
                    onClearLane = {
                        showEraserDropUp = false
                        onClearLane()
                    },
                    onMarkDone = {
                        showEraserDropUp = false
                        onMarkDone()
                    },
                    modifier = Modifier
                        .width(rightRailWidth)
                        .fillMaxHeight()
                )
            }
        }

        // Compact, independent Custom Color Picker Popover scoped strictly inside THIS player's lane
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
private fun LeftColorVerticalRail(
    playerIndex: Int,
    playerState: FillTheColorPlayerState,
    isWide: Boolean,
    swatchSize: Dp,
    isBoardLocked: Boolean,
    onSelectPreset: (Int) -> Unit,
    onOpenCustomColorPicker: () -> Unit,
    modifier: Modifier = Modifier
) {
    val colorToolsActive = playerState.tool != DrawingTool.ERASER &&
        playerState.tool != DrawingTool.ERASE_OBJECT &&
        playerState.tool != DrawingTool.RAINBOW_BRUSH

    Surface(
        shape = RoundedCornerShape(if (isWide) 18.dp else 12.dp),
        color = MaterialTheme.colorScheme.surface,
        shadowElevation = if (isWide) 2.dp else 1.dp,
        border = BorderStroke(1.dp, MaterialTheme.colorScheme.outlineVariant),
        modifier = modifier.testTag("lane_${playerIndex}_left_color_rail")
    ) {
        Column(
            modifier = Modifier
                .fillMaxSize()
                .verticalScroll(rememberScrollState())
                .padding(vertical = if (isWide) 10.dp else 6.dp, horizontal = 4.dp),
            horizontalAlignment = Alignment.CenterHorizontally,
            verticalArrangement = Arrangement.SpaceEvenly
        ) {
            if (isWide) {
                Text(
                    text = "Colors",
                    fontSize = 10.sp,
                    fontWeight = FontWeight.ExtraBold,
                    color = MaterialTheme.colorScheme.onSurfaceVariant,
                    maxLines = 1
                )
            }

            playerState.presetColors.forEachIndexed { slotIdx, presetColor ->
                NumberedPresetSwatch(
                    number = slotIdx + 1,
                    color = presetColor,
                    isSelected = playerState.selectedPresetIndex == slotIdx && colorToolsActive,
                    sizeDp = swatchSize,
                    enabled = !isBoardLocked,
                    testTag = "lane_${playerIndex}_preset_${slotIdx + 1}",
                    onClick = { onSelectPreset(slotIdx) }
                )
            }

            HorizontalDivider(
                modifier = Modifier.padding(horizontal = 6.dp, vertical = 2.dp),
                color = MaterialTheme.colorScheme.outlineVariant
            )

            CustomColorWheelButton(
                activeColor = playerState.activeColor,
                isCustomSelected = playerState.selectedPresetIndex == null && colorToolsActive,
                sizeDp = swatchSize,
                enabled = !isBoardLocked,
                testTag = "lane_${playerIndex}_custom_color_button",
                onClick = onOpenCustomColorPicker
            )
        }
    }
}

@Composable
private fun RightToolVerticalRail(
    playerIndex: Int,
    accent: Color,
    playerState: FillTheColorPlayerState,
    preferredEraserTool: DrawingTool,
    showEraserDropUp: Boolean,
    isWide: Boolean,
    toolHeight: Dp,
    isBoardLocked: Boolean,
    onSelectTool: (DrawingTool) -> Unit,
    onBrushStrokeChange: (Float) -> Unit,
    onEraserSingleTap: () -> Unit,
    onEraserDoubleTap: () -> Unit,
    onPickEraserFromMenu: (DrawingTool) -> Unit,
    onDismissEraserMenu: () -> Unit,
    onUndo: () -> Unit,
    onRedo: () -> Unit,
    onClearLane: () -> Unit,
    onMarkDone: () -> Unit,
    modifier: Modifier = Modifier
) {
    val isEraserActive = playerState.tool == DrawingTool.ERASER ||
        playerState.tool == DrawingTool.ERASE_OBJECT
    val activeEraserMode = if (isEraserActive) playerState.tool else preferredEraserTool
    val isEraseObject = activeEraserMode == DrawingTool.ERASE_OBJECT
    val canMarkDone = (playerState.canUndo || playerState.completionPercent > 0) &&
        playerState.finishRank == null && !isBoardLocked

    Surface(
        shape = RoundedCornerShape(if (isWide) 18.dp else 12.dp),
        color = MaterialTheme.colorScheme.surface,
        shadowElevation = if (isWide) 2.dp else 1.dp,
        border = BorderStroke(1.dp, MaterialTheme.colorScheme.outlineVariant),
        modifier = modifier.testTag("lane_${playerIndex}_right_tool_rail")
    ) {
        Column(
            modifier = Modifier
                .fillMaxSize()
                .verticalScroll(rememberScrollState())
                .padding(
                    vertical = if (isWide) 8.dp else 5.dp,
                    horizontal = if (isWide) 6.dp else 4.dp
                ),
            horizontalAlignment = Alignment.CenterHorizontally,
            verticalArrangement = Arrangement.SpaceEvenly
        ) {
            // 1. Fill Tool
            VerticalToolButton(
                icon = Icons.Rounded.FormatColorFill,
                label = if (isWide) stringResource(R.string.tool_fill) else null,
                contentDesc = stringResource(R.string.tool_fill),
                isSelected = playerState.tool == DrawingTool.FILL,
                accent = accent,
                badge = null,
                heightDp = toolHeight,
                enabled = !isBoardLocked,
                testTag = "lane_${playerIndex}_tool_fill",
                onClick = { onSelectTool(DrawingTool.FILL) }
            )

            // 2. Brush Tool + Dynamic Brush Stroke Thickness Slider (when Brush is active)
            VerticalToolButton(
                icon = Icons.Rounded.Brush,
                label = if (isWide) stringResource(R.string.tool_brush) else null,
                contentDesc = stringResource(R.string.tool_brush),
                isSelected = playerState.tool == DrawingTool.BRUSH,
                accent = accent,
                badge = "${playerState.brushStrokePx.roundToInt()}",
                heightDp = toolHeight,
                enabled = !isBoardLocked,
                testTag = "lane_${playerIndex}_tool_brush",
                onClick = { onSelectTool(DrawingTool.BRUSH) }
            )

            AnimatedVisibility(
                visible = playerState.tool == DrawingTool.BRUSH,
                enter = fadeIn() + expandVertically(),
                exit = fadeOut() + shrinkVertically()
            ) {
                VerticalBrushThicknessSlider(
                    playerIndex = playerIndex,
                    strokePx = playerState.brushStrokePx,
                    activeColor = playerState.activeColor,
                    accent = accent,
                    isWide = isWide,
                    enabled = !isBoardLocked,
                    onStrokeChange = onBrushStrokeChange
                )
            }

            // 3. Rainbow Brush Tool
            VerticalToolButton(
                icon = Icons.Rounded.AutoAwesome,
                label = if (isWide) "Magic" else null,
                contentDesc = "Rainbow Brush",
                isSelected = playerState.tool == DrawingTool.RAINBOW_BRUSH,
                accent = Color(0xFF9333EA),
                badge = null,
                heightDp = toolHeight,
                enabled = !isBoardLocked,
                testTag = "lane_${playerIndex}_tool_rainbow",
                onClick = { onSelectTool(DrawingTool.RAINBOW_BRUSH) }
            )

            // 4. Merged Eraser Tool (Drop-Up Menu + Double-Tap Toggle between Erase Object & Normal Eraser)
            MergedEraserToolButton(
                playerIndex = playerIndex,
                isEraserActive = isEraserActive,
                isEraseObject = isEraseObject,
                showDropUp = showEraserDropUp,
                accent = accent,
                isWide = isWide,
                heightDp = toolHeight,
                enabled = !isBoardLocked,
                onSingleTap = onEraserSingleTap,
                onDoubleTap = onEraserDoubleTap,
                onSelectMode = onPickEraserFromMenu,
                onDismissMenu = onDismissEraserMenu
            )

            HorizontalDivider(
                modifier = Modifier.padding(horizontal = 4.dp, vertical = 2.dp),
                color = MaterialTheme.colorScheme.outlineVariant
            )

            // 5. Undo
            VerticalActionButton(
                icon = Icons.AutoMirrored.Rounded.Undo,
                contentDesc = stringResource(R.string.tool_undo),
                enabled = playerState.canUndo && !isBoardLocked,
                heightDp = (toolHeight - 6.dp).coerceAtLeast(30.dp),
                testTag = "lane_${playerIndex}_undo",
                onClick = onUndo
            )

            // 6. Redo
            VerticalActionButton(
                icon = Icons.AutoMirrored.Rounded.Redo,
                contentDesc = stringResource(R.string.tool_redo),
                enabled = playerState.canRedo && !isBoardLocked,
                heightDp = (toolHeight - 6.dp).coerceAtLeast(30.dp),
                testTag = "lane_${playerIndex}_redo",
                onClick = onRedo
            )

            // 7. Clear
            VerticalActionButton(
                icon = Icons.Rounded.DeleteOutline,
                contentDesc = stringResource(R.string.tool_clear),
                enabled = !isBoardLocked,
                tintOverride = MaterialTheme.colorScheme.error,
                heightDp = (toolHeight - 6.dp).coerceAtLeast(30.dp),
                testTag = "lane_${playerIndex}_clear",
                onClick = onClearLane
            )

            // 8. Done / Trophy
            Surface(
                shape = RoundedCornerShape(12.dp),
                color = when {
                    playerState.finishRank == 1 -> Color(0xFFF59E0B)
                    playerState.finishRank != null -> Color(0xFF16A34A)
                    canMarkDone -> Color(0xFF16A34A)
                    else -> MaterialTheme.colorScheme.surfaceContainerLow
                },
                border = BorderStroke(
                    width = 1.dp,
                    color = if (canMarkDone || playerState.finishRank != null) Color.Transparent
                    else MaterialTheme.colorScheme.outlineVariant
                ),
                modifier = Modifier
                    .fillMaxWidth()
                    .height((toolHeight - 4.dp).coerceAtLeast(32.dp))
                    .clip(RoundedCornerShape(12.dp))
                    .clickable(enabled = canMarkDone, onClick = onMarkDone)
                    .testTag("lane_${playerIndex}_done")
            ) {
                Column(
                    modifier = Modifier.fillMaxSize(),
                    verticalArrangement = Arrangement.Center,
                    horizontalAlignment = Alignment.CenterHorizontally
                ) {
                    Icon(
                        imageVector = if (playerState.finishRank != null) Icons.Rounded.EmojiEvents
                        else Icons.Rounded.CheckCircle,
                        contentDescription = stringResource(R.string.tool_done),
                        tint = if (canMarkDone || playerState.finishRank != null) Color.White
                        else MaterialTheme.colorScheme.onSurface.copy(alpha = 0.32f),
                        modifier = Modifier.size(if (isWide) 19.dp else 17.dp)
                    )
                    if (isWide) {
                        Text(
                            text = if (playerState.finishRank != null) "Won" else "Done",
                            fontSize = 9.sp,
                            fontWeight = FontWeight.ExtraBold,
                            color = if (canMarkDone || playerState.finishRank != null) Color.White
                            else MaterialTheme.colorScheme.onSurface.copy(alpha = 0.4f),
                            maxLines = 1
                        )
                    }
                }
            }
        }
    }
}

@Composable
private fun VerticalBrushThicknessSlider(
    playerIndex: Int,
    strokePx: Float,
    activeColor: Color,
    accent: Color,
    isWide: Boolean,
    enabled: Boolean,
    onStrokeChange: (Float) -> Unit
) {
    val currentEnabled by rememberUpdatedState(enabled)
    val currentOnChange by rememberUpdatedState(onStrokeChange)
    val sliderDesc = stringResource(R.string.brush_thickness_slider_desc)

    val fraction = ((strokePx - MIN_BRUSH_STROKE_PX) / (MAX_BRUSH_STROKE_PX - MIN_BRUSH_STROKE_PX))
        .coerceIn(0f, 1f)
    val previewDotDp = (5f + fraction * if (isWide) 15f else 11f).dp
    val trackHeight = if (isWide) 78.dp else 62.dp
    val trackBgColor = MaterialTheme.colorScheme.outlineVariant

    fun updateFromY(y: Float, heightPx: Float) {
        if (!currentEnabled || heightPx <= 0f) return
        val pad = 8f
        val usable = (heightPx - pad * 2f).coerceAtLeast(1f)
        val normalizedFromBottom = (1f - ((y - pad) / usable)).coerceIn(0f, 1f)
        val nextStroke = MIN_BRUSH_STROKE_PX +
            normalizedFromBottom * (MAX_BRUSH_STROKE_PX - MIN_BRUSH_STROKE_PX)
        currentOnChange(nextStroke)
    }

    Surface(
        shape = RoundedCornerShape(12.dp),
        color = accent.copy(alpha = 0.08f),
        border = BorderStroke(1.dp, accent.copy(alpha = 0.45f)),
        modifier = Modifier
            .fillMaxWidth()
            .padding(vertical = 2.dp)
            .semantics { contentDescription = sliderDesc }
            .testTag("lane_${playerIndex}_brush_size_slider")
    ) {
        Column(
            modifier = Modifier
                .fillMaxWidth()
                .padding(vertical = 5.dp, horizontal = 3.dp),
            horizontalAlignment = Alignment.CenterHorizontally,
            verticalArrangement = Arrangement.spacedBy(3.dp)
        ) {
            // Live brush stroke preview dot
            Box(
                modifier = Modifier.size(if (isWide) 22.dp else 18.dp),
                contentAlignment = Alignment.Center
            ) {
                Box(
                    modifier = Modifier
                        .size(previewDotDp)
                        .clip(CircleShape)
                        .background(activeColor)
                        .border(
                            width = 1.dp,
                            color = MaterialTheme.colorScheme.onSurface.copy(alpha = 0.45f),
                            shape = CircleShape
                        )
                )
            }

            // Interactive vertical track (drag UP = thicker, DOWN = thinner)
            Canvas(
                modifier = Modifier
                    .fillMaxWidth()
                    .height(trackHeight)
                    .pointerInput(playerIndex) {
                        detectTapGestures { offset ->
                            updateFromY(offset.y, size.height.toFloat())
                        }
                    }
                    .pointerInput(playerIndex) {
                        detectVerticalDragGestures(
                            onDragStart = { offset ->
                                updateFromY(offset.y, size.height.toFloat())
                            },
                            onVerticalDrag = { change, _ ->
                                change.consume()
                                updateFromY(change.position.y, size.height.toFloat())
                            }
                        )
                    }
            ) {
                val centerX = size.width / 2f
                val pad = 8.dp.toPx()
                val topY = pad
                val bottomY = (size.height - pad).coerceAtLeast(topY + 1f)
                val thumbY = bottomY - fraction * (bottomY - topY)
                val trackWidth = if (isWide) 6.dp.toPx() else 5.dp.toPx()

                // Inactive track
                drawLine(
                    color = trackBgColor,
                    start = Offset(centerX, topY),
                    end = Offset(centerX, bottomY),
                    strokeWidth = trackWidth,
                    cap = StrokeCap.Round
                )

                // Active filled segment (bottom to thumb)
                drawLine(
                    color = accent,
                    start = Offset(centerX, bottomY),
                    end = Offset(centerX, thumbY),
                    strokeWidth = trackWidth,
                    cap = StrokeCap.Round
                )

                // Tactile thumb knob
                val thumbRadius = if (isWide) 8.dp.toPx() else 6.5.dp.toPx()
                drawCircle(
                    color = Color.White,
                    radius = thumbRadius,
                    center = Offset(centerX, thumbY)
                )
                drawCircle(
                    color = accent,
                    radius = thumbRadius,
                    center = Offset(centerX, thumbY),
                    style = Stroke(width = 2.2.dp.toPx())
                )
            }

            Text(
                text = "${strokePx.roundToInt()}px",
                fontSize = if (isWide) 9.sp else 8.sp,
                fontWeight = FontWeight.ExtraBold,
                color = accent,
                maxLines = 1
            )
        }
    }
}

@Composable
private fun MergedEraserToolButton(
    playerIndex: Int,
    isEraserActive: Boolean,
    isEraseObject: Boolean,
    showDropUp: Boolean,
    accent: Color,
    isWide: Boolean,
    heightDp: Dp,
    enabled: Boolean,
    onSingleTap: () -> Unit,
    onDoubleTap: () -> Unit,
    onSelectMode: (DrawingTool) -> Unit,
    onDismissMenu: () -> Unit
) {
    val activeBg = if (isEraseObject) Color(0xFFDC2626) else accent
    val density = LocalDensity.current
    val popupOffsetPx = remember(density) {
        with(density) {
            IntOffset(
                x = (-4).dp.roundToPx(),
                y = (-112).dp.roundToPx()
            )
        }
    }

    val currentSingleTap by rememberUpdatedState(onSingleTap)
    val currentDoubleTap by rememberUpdatedState(onDoubleTap)
    val currentEnabled by rememberUpdatedState(enabled)

    Box(modifier = Modifier.fillMaxWidth()) {
        Surface(
            shape = RoundedCornerShape(12.dp),
            color = if (isEraserActive) activeBg else MaterialTheme.colorScheme.surfaceContainerLow,
            shadowElevation = if (isEraserActive) 2.dp else 0.dp,
            border = BorderStroke(
                width = 1.dp,
                color = if (isEraserActive) activeBg else MaterialTheme.colorScheme.outlineVariant
            ),
            modifier = Modifier
                .fillMaxWidth()
                .height(heightDp)
                .clip(RoundedCornerShape(12.dp))
                .pointerInput(playerIndex) {
                    detectTapGestures(
                        onTap = { if (currentEnabled) currentSingleTap() },
                        onDoubleTap = { if (currentEnabled) currentDoubleTap() }
                    )
                }
                .semantics {
                    contentDescription = if (isEraseObject) "Erase Object" else "Normal Eraser"
                }
                .testTag("lane_${playerIndex}_tool_eraser")
        ) {
            Box(modifier = Modifier.fillMaxSize()) {
                // Tiny upward chevron indicating drop-up menu
                Icon(
                    imageVector = Icons.Rounded.KeyboardArrowUp,
                    contentDescription = null,
                    tint = if (isEraserActive) Color.White.copy(alpha = 0.85f)
                    else MaterialTheme.colorScheme.onSurfaceVariant,
                    modifier = Modifier
                        .align(Alignment.TopStart)
                        .padding(start = 2.dp, top = 1.dp)
                        .size(12.dp)
                )

                // Active Mode Micro-Badge ("Obj" vs "Tip")
                Text(
                    text = if (isEraseObject) "Obj" else "Tip",
                    fontSize = 8.sp,
                    fontWeight = FontWeight.ExtraBold,
                    color = if (isEraserActive) Color.White
                    else if (isEraseObject) Color(0xFFDC2626) else accent,
                    modifier = Modifier
                        .align(Alignment.TopEnd)
                        .padding(end = 3.dp, top = 1.dp)
                )

                Column(
                    modifier = Modifier.align(Alignment.Center),
                    horizontalAlignment = Alignment.CenterHorizontally,
                    verticalArrangement = Arrangement.Center
                ) {
                    Icon(
                        imageVector = if (isEraseObject) Icons.Rounded.CleaningServices
                        else Icons.Rounded.AutoFixNormal,
                        contentDescription = null,
                        tint = if (isEraserActive) Color.White else MaterialTheme.colorScheme.onSurface,
                        modifier = Modifier.size(if (isWide) 19.dp else 17.dp)
                    )
                    if (isWide) {
                        Text(
                            text = if (isEraseObject) "Object" else "Eraser",
                            fontSize = 9.sp,
                            fontWeight = FontWeight.Bold,
                            color = if (isEraserActive) Color.White else MaterialTheme.colorScheme.onSurface,
                            maxLines = 1
                        )
                    }
                }
            }
        }

        // Drop-Up Popover Menu for choosing Erase Object vs Normal Eraser
        if (showDropUp && enabled) {
            Popup(
                alignment = Alignment.TopEnd,
                offset = popupOffsetPx,
                onDismissRequest = onDismissMenu,
                properties = PopupProperties(focusable = true)
            ) {
                Surface(
                    shape = RoundedCornerShape(14.dp),
                    color = MaterialTheme.colorScheme.surface,
                    shadowElevation = 10.dp,
                    border = BorderStroke(1.2.dp, MaterialTheme.colorScheme.outlineVariant),
                    modifier = Modifier
                        .width(164.dp)
                        .testTag("lane_${playerIndex}_eraser_dropup_menu")
                ) {
                    Column(
                        modifier = Modifier.padding(6.dp),
                        verticalArrangement = Arrangement.spacedBy(4.dp)
                    ) {
                        EraserDropUpOptionRow(
                            icon = Icons.Rounded.CleaningServices,
                            label = stringResource(R.string.tool_erase_object),
                            isSelected = isEraseObject && isEraserActive,
                            accent = Color(0xFFDC2626),
                            testTag = "lane_${playerIndex}_tool_erase_object",
                            onClick = { onSelectMode(DrawingTool.ERASE_OBJECT) }
                        )
                        EraserDropUpOptionRow(
                            icon = Icons.Rounded.AutoFixNormal,
                            label = stringResource(R.string.tool_normal_eraser),
                            isSelected = !isEraseObject && isEraserActive,
                            accent = accent,
                            testTag = "lane_${playerIndex}_tool_normal_eraser",
                            onClick = { onSelectMode(DrawingTool.ERASER) }
                        )
                        Text(
                            text = stringResource(R.string.tool_eraser_double_tap_hint),
                            fontSize = 9.sp,
                            color = MaterialTheme.colorScheme.onSurfaceVariant,
                            modifier = Modifier.padding(horizontal = 6.dp, vertical = 2.dp)
                        )
                    }
                }
            }
        }
    }
}

@Composable
private fun EraserDropUpOptionRow(
    icon: ImageVector,
    label: String,
    isSelected: Boolean,
    accent: Color,
    testTag: String,
    onClick: () -> Unit
) {
    Surface(
        shape = RoundedCornerShape(10.dp),
        color = if (isSelected) accent else MaterialTheme.colorScheme.surfaceContainerLow,
        modifier = Modifier
            .fillMaxWidth()
            .clip(RoundedCornerShape(10.dp))
            .clickable(onClick = onClick)
            .testTag(testTag)
    ) {
        Row(
            modifier = Modifier
                .fillMaxWidth()
                .padding(horizontal = 9.dp, vertical = 8.dp),
            verticalAlignment = Alignment.CenterVertically,
            horizontalArrangement = Arrangement.spacedBy(8.dp)
        ) {
            Icon(
                imageVector = icon,
                contentDescription = null,
                tint = if (isSelected) Color.White else accent,
                modifier = Modifier.size(17.dp)
            )
            Text(
                text = label,
                style = MaterialTheme.typography.labelMedium,
                fontWeight = FontWeight.Bold,
                color = if (isSelected) Color.White else MaterialTheme.colorScheme.onSurface,
                modifier = Modifier.weight(1f),
                maxLines = 1
            )
            if (isSelected) {
                Icon(
                    imageVector = Icons.Rounded.Check,
                    contentDescription = null,
                    tint = Color.White,
                    modifier = Modifier.size(15.dp)
                )
            }
        }
    }
}

@Composable
private fun DrawingCanvasArea(
    playerIndex: Int,
    isCompactLane: Boolean,
    laneTheme: PlayerLaneTheme,
    playerState: FillTheColorPlayerState,
    laneSession: LaneCanvasSession,
    preparedLineArt: PreparedLineArt?,
    templateKey: String,
    isLoadingTemplate: Boolean,
    isBoardLocked: Boolean,
    onCanvasTouchStart: () -> Unit,
    onTapFill: (Float, Float) -> Unit,
    onBeginStroke: () -> Unit,
    onDrawSegment: (Float, Float, Float, Float) -> Unit,
    onEndStroke: () -> Unit,
    onToggleBackgroundLock: () -> Unit,
    modifier: Modifier = Modifier
) {
    val gestureControls = LocalCanvasGestureControls.current
    val currentTool by rememberUpdatedState(playerState.tool)
    val currentLocked by rememberUpdatedState(isBoardLocked)
    val currentCanvasTouchStart by rememberUpdatedState(onCanvasTouchStart)
    val currentTapFill by rememberUpdatedState(onTapFill)
    val currentBeginStroke by rememberUpdatedState(onBeginStroke)
    val currentDrawSegment by rememberUpdatedState(onDrawSegment)
    val currentEndStroke by rememberUpdatedState(onEndStroke)
    val currentArt by rememberUpdatedState(preparedLineArt)
    val currentTwoFingerEnabled by rememberUpdatedState(gestureControls.twoFingerPanZoomEnabled)

    var zoomScale by remember(templateKey) { mutableFloatStateOf(MIN_ZOOM_SCALE) }
    var panOffset by remember(templateKey) { mutableStateOf(Offset.Zero) }
    var isPanMode by remember(templateKey) { mutableStateOf(false) }
    val currentZoom by rememberUpdatedState(zoomScale)
    val currentPan by rememberUpdatedState(panOffset)
    val currentPanMode by rememberUpdatedState(isPanMode)

    LaunchedEffect(zoomScale) {
        if (zoomScale <= MIN_ZOOM_SCALE + 0.01f) {
            panOffset = Offset.Zero
            isPanMode = false
        }
    }

    LaunchedEffect(gestureControls.twoFingerPanZoomEnabled) {
        if (gestureControls.twoFingerPanZoomEnabled) {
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
                        val tapSlopPx = (viewConfiguration.touchSlop * 1.4f).coerceAtLeast(22f)
                        val tapSlopSq = tapSlopPx * tapSlopPx
                        val brushCommitSlopSq = 6f * 6f

                        awaitPointerEventScope {
                            val activeBrushPointers = mutableMapOf<PointerId, Offset>()
                            var strokeStarted = false
                            var pendingBrushId: PointerId? = null
                            var pendingBrushStartPos: Offset? = null

                            var pendingTapId: PointerId? = null
                            var pendingTapDownPos: Offset? = null
                            var pendingTapInvalidated = false

                            var isMultiTouchActive = false
                            var prevCentroid: Offset? = null
                            var prevSpan: Float? = null

                            var panPointerId: PointerId? = null
                            var lastPanPos: Offset? = null

                            while (true) {
                                val event = awaitPointerEvent()
                                if (currentLocked) continue
                                val art = currentArt ?: continue

                                val pressed = event.changes.filter { it.pressed }
                                if (pressed.isNotEmpty()) {
                                    currentCanvasTouchStart()
                                }

                                // 1. Two-Finger Pan & Pinch-to-Zoom Together (when enabled)
                                if (currentTwoFingerEnabled && (pressed.size >= 2 || isMultiTouchActive)) {
                                    // Cancel any pending single-finger fill or uncommitted brush dot
                                    pendingTapId = null
                                    pendingTapDownPos = null
                                    pendingTapInvalidated = true
                                    pendingBrushId = null
                                    pendingBrushStartPos = null
                                    if (strokeStarted) {
                                        activeBrushPointers.clear()
                                        strokeStarted = false
                                        currentEndStroke()
                                    }

                                    if (pressed.size >= 2) {
                                        isMultiTouchActive = true
                                        val p1 = pressed[0].position
                                        val p2 = pressed[1].position
                                        val centroid = Offset((p1.x + p2.x) / 2f, (p1.y + p2.y) / 2f)
                                        val span = (p1 - p2).getDistance().coerceAtLeast(1f)

                                        val lastCentroid = prevCentroid
                                        val lastSpan = prevSpan
                                        if (lastCentroid != null && lastSpan != null && lastSpan > 10f) {
                                            val zoomFactor = (span / lastSpan).coerceIn(0.85f, 1.18f)
                                            val oldZoom = currentZoom
                                            val newZoom = (oldZoom * zoomFactor).coerceIn(MIN_ZOOM_SCALE, MAX_ZOOM_SCALE)
                                            val actualRatio = if (oldZoom > 0f) newZoom / oldZoom else 1f
                                            val panDelta = centroid - lastCentroid
                                            val center = Offset(size.width / 2f, size.height / 2f)
                                            val relCentroid = centroid - center
                                            val candidatePan =
                                                (currentPan - relCentroid) * actualRatio + relCentroid + panDelta

                                            zoomScale = newZoom
                                            panOffset = if (newZoom <= MIN_ZOOM_SCALE + 0.01f) {
                                                Offset.Zero
                                            } else {
                                                clampPanOffset(
                                                    candidate = candidatePan,
                                                    containerSize = size,
                                                    bitmapWidth = art.width,
                                                    bitmapHeight = art.height,
                                                    zoomScale = newZoom
                                                )
                                            }
                                        }
                                        prevCentroid = centroid
                                        prevSpan = span
                                        event.changes.forEach { it.consume() }
                                    } else {
                                        // One or zero fingers left after a 2-finger gesture: drain cleanly
                                        prevCentroid = null
                                        prevSpan = null
                                        event.changes.forEach { it.consume() }
                                        if (pressed.isEmpty()) {
                                            isMultiTouchActive = false
                                        }
                                    }
                                    continue
                                }

                                // 2. Dedicated 1-Finger Move Fallback (when 2-Finger mode is OFF & Move icon is active)
                                if (currentPanMode && currentZoom > 1.01f) {
                                    if (strokeStarted) {
                                        activeBrushPointers.clear()
                                        strokeStarted = false
                                        currentEndStroke()
                                    }
                                    pendingTapId = null
                                    pendingTapDownPos = null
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

                                // 3. Single-Finger Tap-to-Fill / Erase Object OR Brush/Eraser Stroke
                                val isTapTool = currentTool == DrawingTool.FILL ||
                                    currentTool == DrawingTool.ERASE_OBJECT

                                for (change in event.changes) {
                                    val pos = change.position
                                    if (isTapTool) {
                                        if (change.pressed && !change.previousPressed) {
                                            if (pendingTapId == null) {
                                                pendingTapId = change.id
                                                pendingTapDownPos = pos
                                                pendingTapInvalidated = false
                                            }
                                            change.consume()
                                        } else if (change.pressed && change.id == pendingTapId) {
                                            val down = pendingTapDownPos
                                            if (down != null && (pos - down).getDistanceSquared() > tapSlopSq) {
                                                pendingTapInvalidated = true
                                            }
                                            change.consume()
                                        } else if (!change.pressed && change.id == pendingTapId) {
                                            val down = pendingTapDownPos
                                            if (!pendingTapInvalidated && down != null) {
                                                val norm = toNormalizedPoint(pos, dstRect)
                                                    ?: toNormalizedPoint(down, dstRect)
                                                if (norm != null) {
                                                    currentTapFill(norm.x, norm.y)
                                                }
                                            }
                                            pendingTapId = null
                                            pendingTapDownPos = null
                                            pendingTapInvalidated = false
                                            change.consume()
                                        }
                                    } else {
                                        // Brush / Rainbow / Normal Eraser
                                        if (change.pressed && !change.previousPressed) {
                                            val norm = toNormalizedPoint(pos, dstRect)
                                            if (norm != null) {
                                                if (currentTwoFingerEnabled && !strokeStarted && pendingBrushId == null) {
                                                    // Buffer initial touch briefly so landing a 2nd finger for pinch/pan leaves no stray dot
                                                    pendingBrushId = change.id
                                                    pendingBrushStartPos = pos
                                                } else {
                                                    if (!strokeStarted) {
                                                        currentBeginStroke()
                                                        strokeStarted = true
                                                    }
                                                    activeBrushPointers[change.id] = pos
                                                    currentDrawSegment(norm.x, norm.y, norm.x, norm.y)
                                                }
                                                change.consume()
                                            }
                                        } else if (change.pressed && change.previousPressed) {
                                            if (change.id == pendingBrushId && pendingBrushStartPos != null) {
                                                val start = pendingBrushStartPos!!
                                                if ((pos - start).getDistanceSquared() >= brushCommitSlopSq) {
                                                    if (!strokeStarted) {
                                                        currentBeginStroke()
                                                        strokeStarted = true
                                                    }
                                                    val n1 = toClampedNormalizedPoint(start, dstRect)
                                                    val n2 = toClampedNormalizedPoint(pos, dstRect)
                                                    currentDrawSegment(n1.x, n1.y, n2.x, n2.y)
                                                    activeBrushPointers[change.id] = pos
                                                    pendingBrushId = null
                                                    pendingBrushStartPos = null
                                                }
                                                change.consume()
                                            } else {
                                                val prev = activeBrushPointers[change.id]
                                                if (prev != null) {
                                                    if ((pos - prev).getDistanceSquared() >= 2f) {
                                                        val n1 = toClampedNormalizedPoint(prev, dstRect)
                                                        val n2 = toClampedNormalizedPoint(pos, dstRect)
                                                        currentDrawSegment(n1.x, n1.y, n2.x, n2.y)
                                                        activeBrushPointers[change.id] = pos
                                                    }
                                                    change.consume()
                                                }
                                            }
                                        } else if (!change.pressed) {
                                            if (change.id == pendingBrushId && pendingBrushStartPos != null) {
                                                // Quick single-finger dot with brush/eraser
                                                val start = pendingBrushStartPos!!
                                                val norm = toNormalizedPoint(start, dstRect)
                                                if (norm != null) {
                                                    currentBeginStroke()
                                                    currentDrawSegment(norm.x, norm.y, norm.x, norm.y)
                                                    currentEndStroke()
                                                }
                                                pendingBrushId = null
                                                pendingBrushStartPos = null
                                            }
                                            val removed = activeBrushPointers.remove(change.id)
                                            if (removed != null && activeBrushPointers.isEmpty() && strokeStarted) {
                                                strokeStarted = false
                                                currentEndStroke()
                                            }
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

            // Bottom-Left Floating Zoom (- / 1x / +) + Two-Finger Pan/Zoom ON/OFF Pill
            val pillBtnSize = if (isCompactLane) 24.dp else 28.dp
            Row(
                modifier = Modifier
                    .align(Alignment.BottomStart)
                    .padding(5.dp),
                verticalAlignment = Alignment.CenterVertically,
                horizontalArrangement = Arrangement.spacedBy(4.dp)
            ) {
                Surface(
                    shape = RoundedCornerShape(50),
                    color = MaterialTheme.colorScheme.surface.copy(alpha = 0.94f),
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
                        val canPan = zoomScale > MIN_ZOOM_SCALE + 0.01f
                        val twoFingerOn = gestureControls.twoFingerPanZoomEnabled

                        Box(
                            modifier = Modifier
                                .size(pillBtnSize)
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
                                modifier = Modifier.size(if (isCompactLane) 14.dp else 16.dp)
                            )
                        }

                        Text(
                            text = if (zoomScale <= 1.01f) "1x" else String.format("%.1fx", zoomScale),
                            fontSize = if (isCompactLane) 10.sp else 11.sp,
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
                                .padding(horizontal = if (isCompactLane) 3.dp else 5.dp, vertical = 2.dp)
                                .testTag("lane_${playerIndex}_zoom_reset")
                        )

                        Box(
                            modifier = Modifier
                                .size(pillBtnSize)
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
                                modifier = Modifier.size(if (isCompactLane) 14.dp else 16.dp)
                            )
                        }

                        // Instant Two-Finger Pan & Pinch-Zoom ON / OFF Toggle
                        Row(
                            modifier = Modifier
                                .clip(RoundedCornerShape(50))
                                .background(
                                    if (twoFingerOn) laneTheme.accent
                                    else MaterialTheme.colorScheme.surfaceVariant
                                )
                                .clickable(enabled = !isBoardLocked) {
                                    gestureControls.onToggleTwoFingerPanZoom()
                                }
                                .padding(
                                    horizontal = if (isCompactLane) 5.dp else 7.dp,
                                    vertical = 4.dp
                                )
                                .testTag("lane_${playerIndex}_two_finger_toggle"),
                            verticalAlignment = Alignment.CenterVertically,
                            horizontalArrangement = Arrangement.spacedBy(2.dp)
                        ) {
                            Icon(
                                imageVector = Icons.Rounded.Pinch,
                                contentDescription = stringResource(
                                    if (twoFingerOn) R.string.canvas_two_finger_on
                                    else R.string.canvas_two_finger_off
                                ),
                                tint = if (twoFingerOn) Color.White
                                else MaterialTheme.colorScheme.onSurfaceVariant,
                                modifier = Modifier.size(13.dp)
                            )
                            Text(
                                text = if (twoFingerOn) "2F" else "Off",
                                fontSize = 9.sp,
                                fontWeight = FontWeight.ExtraBold,
                                color = if (twoFingerOn) Color.White
                                else MaterialTheme.colorScheme.onSurfaceVariant
                            )
                        }

                        // 1-Finger Move Fallback when 2-Finger gestures are OFF & zoomed in
                        if (!twoFingerOn && canPan) {
                            Box(
                                modifier = Modifier
                                    .size(pillBtnSize)
                                    .clip(CircleShape)
                                    .background(
                                        if (isPanMode) laneTheme.accent
                                        else MaterialTheme.colorScheme.secondaryContainer
                                    )
                                    .clickable(enabled = !isBoardLocked) {
                                        isPanMode = !isPanMode
                                    }
                                    .testTag("lane_${playerIndex}_pan_toggle"),
                                contentAlignment = Alignment.Center
                            ) {
                                Icon(
                                    imageVector = Icons.Rounded.OpenWith,
                                    contentDescription = "Move Drawing",
                                    tint = if (isPanMode) Color.White
                                    else MaterialTheme.colorScheme.onSecondaryContainer,
                                    modifier = Modifier.size(14.dp)
                                )
                            }
                        }
                    }
                }
            }

            // Per-Lane BG Lock / BG Unlock Toggle Pill (Bottom-Right of Canvas)
            Surface(
                shape = RoundedCornerShape(50),
                color = if (playerState.isBackgroundUnlocked) Color(0xFF16A34A)
                else MaterialTheme.colorScheme.surface.copy(alpha = 0.94f),
                shadowElevation = 3.dp,
                border = BorderStroke(
                    1.dp,
                    if (playerState.isBackgroundUnlocked) Color(0xFF15803D)
                    else MaterialTheme.colorScheme.outlineVariant
                ),
                modifier = Modifier
                    .align(Alignment.BottomEnd)
                    .padding(5.dp)
                    .clip(RoundedCornerShape(50))
                    .clickable(enabled = !isBoardLocked, onClick = onToggleBackgroundLock)
                    .testTag("lane_${playerIndex}_bg_lock_toggle")
            ) {
                Row(
                    modifier = Modifier.padding(
                        horizontal = if (isCompactLane) 6.dp else 8.dp,
                        vertical = 4.dp
                    ),
                    verticalAlignment = Alignment.CenterVertically,
                    horizontalArrangement = Arrangement.spacedBy(3.dp)
                ) {
                    Icon(
                        imageVector = if (playerState.isBackgroundUnlocked) Icons.Rounded.LockOpen
                        else Icons.Rounded.Lock,
                        contentDescription = if (playerState.isBackgroundUnlocked) "BG Unlocked" else "BG Locked",
                        tint = if (playerState.isBackgroundUnlocked) Color.White
                        else MaterialTheme.colorScheme.onSurfaceVariant,
                        modifier = Modifier.size(14.dp)
                    )
                    if (!isCompactLane) {
                        Text(
                            text = if (playerState.isBackgroundUnlocked) "BG On" else "BG Lock",
                            fontSize = 10.sp,
                            fontWeight = FontWeight.ExtraBold,
                            color = if (playerState.isBackgroundUnlocked) Color.White
                            else MaterialTheme.colorScheme.onSurfaceVariant
                        )
                    }
                }
            }

            // Live Progress Badge (Top-Right of Canvas)
            Row(
                modifier = Modifier
                    .align(Alignment.TopEnd)
                    .padding(5.dp),
                verticalAlignment = Alignment.CenterVertically,
                horizontalArrangement = Arrangement.spacedBy(4.dp)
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
                        fontSize = 11.sp,
                        fontWeight = FontWeight.ExtraBold,
                        color = laneTheme.accent,
                        modifier = Modifier.padding(horizontal = 7.dp, vertical = 3.dp)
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
                            modifier = Modifier.padding(horizontal = 7.dp, vertical = 3.dp),
                            verticalAlignment = Alignment.CenterVertically,
                            horizontalArrangement = Arrangement.spacedBy(3.dp)
                        ) {
                            Icon(
                                imageVector = Icons.Rounded.CheckCircle,
                                contentDescription = null,
                                tint = Color.White,
                                modifier = Modifier.size(13.dp)
                            )
                            Text(
                                text = "Done",
                                fontSize = 10.sp,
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
private fun NumberedPresetSwatch(
    number: Int,
    color: Color,
    isSelected: Boolean,
    sizeDp: Dp,
    enabled: Boolean,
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
            .clickable(enabled = enabled, onClick = onClick)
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
                fontSize = if (sizeDp >= 40.dp) 15.sp else 12.sp,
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
    enabled: Boolean,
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
            .clickable(enabled = enabled, onClick = onClick)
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
                modifier = Modifier.size(if (sizeDp >= 40.dp) 20.dp else 16.dp)
            )
        }
    }
}

@Composable
private fun VerticalToolButton(
    icon: ImageVector,
    label: String?,
    contentDesc: String,
    isSelected: Boolean,
    accent: Color,
    badge: String?,
    heightDp: Dp,
    enabled: Boolean,
    testTag: String,
    onClick: () -> Unit
) {
    Surface(
        shape = RoundedCornerShape(12.dp),
        color = if (isSelected) accent else MaterialTheme.colorScheme.surfaceContainerLow,
        shadowElevation = if (isSelected) 2.dp else 0.dp,
        border = BorderStroke(
            width = 1.dp,
            color = if (isSelected) accent else MaterialTheme.colorScheme.outlineVariant
        ),
        modifier = Modifier
            .fillMaxWidth()
            .height(heightDp)
            .clip(RoundedCornerShape(12.dp))
            .clickable(enabled = enabled, onClick = onClick)
            .testTag(testTag)
    ) {
        Box(modifier = Modifier.fillMaxSize()) {
            Column(
                modifier = Modifier.align(Alignment.Center),
                horizontalAlignment = Alignment.CenterHorizontally,
                verticalArrangement = Arrangement.Center
            ) {
                Icon(
                    imageVector = icon,
                    contentDescription = contentDesc,
                    tint = if (isSelected) Color.White else MaterialTheme.colorScheme.onSurface,
                    modifier = Modifier.size(if (label != null) 19.dp else 18.dp)
                )
                if (label != null) {
                    Text(
                        text = label,
                        fontSize = 9.sp,
                        fontWeight = FontWeight.Bold,
                        color = if (isSelected) Color.White else MaterialTheme.colorScheme.onSurface,
                        maxLines = 1
                    )
                }
            }
            if (badge != null) {
                Text(
                    text = badge,
                    fontSize = 8.sp,
                    fontWeight = FontWeight.ExtraBold,
                    color = if (isSelected) Color.White else accent,
                    modifier = Modifier
                        .align(Alignment.TopEnd)
                        .padding(end = 3.dp, top = 1.dp)
                )
            }
        }
    }
}

@Composable
private fun VerticalActionButton(
    icon: ImageVector,
    contentDesc: String,
    enabled: Boolean,
    heightDp: Dp,
    testTag: String,
    tintOverride: Color? = null,
    onClick: () -> Unit
) {
    Surface(
        shape = RoundedCornerShape(11.dp),
        color = if (enabled) MaterialTheme.colorScheme.surfaceContainerLow
        else MaterialTheme.colorScheme.surfaceContainerLow.copy(alpha = 0.5f),
        border = BorderStroke(1.dp, MaterialTheme.colorScheme.outlineVariant),
        modifier = Modifier
            .fillMaxWidth()
            .height(heightDp)
            .clip(RoundedCornerShape(11.dp))
            .clickable(enabled = enabled, onClick = onClick)
            .testTag(testTag)
    ) {
        Box(contentAlignment = Alignment.Center, modifier = Modifier.fillMaxSize()) {
            Icon(
                imageVector = icon,
                contentDescription = contentDesc,
                tint = when {
                    !enabled -> MaterialTheme.colorScheme.onSurface.copy(alpha = 0.28f)
                    tintOverride != null -> tintOverride
                    else -> MaterialTheme.colorScheme.onSurface
                },
                modifier = Modifier.size(18.dp)
            )
        }
    }
}

private const val MIN_ZOOM_SCALE = 1.0f
private const val MAX_ZOOM_SCALE = 4.0f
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
