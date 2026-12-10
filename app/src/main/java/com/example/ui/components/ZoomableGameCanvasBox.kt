package com.example.ui.components

import androidx.compose.animation.AnimatedContent
import androidx.compose.animation.SizeTransform
import androidx.compose.animation.core.tween
import androidx.compose.animation.fadeIn
import androidx.compose.animation.fadeOut
import androidx.compose.animation.scaleIn
import androidx.compose.animation.scaleOut
import androidx.compose.animation.togetherWith
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.BoxScope
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.Add
import androidx.compose.material.icons.rounded.KeyboardArrowDown
import androidx.compose.material.icons.rounded.OpenWith
import androidx.compose.material.icons.rounded.Remove
import androidx.compose.material.icons.rounded.ZoomIn
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.compositionLocalOf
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
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.input.pointer.PointerEventPass
import androidx.compose.ui.input.pointer.PointerId
import androidx.compose.ui.input.pointer.pointerInput
import androidx.compose.ui.layout.onSizeChanged
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.IntSize
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.example.R
import kotlin.math.roundToInt

private const val GAME_MIN_ZOOM = 1.0f
private const val GAME_MAX_ZOOM = 4.0f
private const val GAME_ZOOM_STEP = 0.5f

data class CanvasGestureControls(
    val twoFingerPanZoomEnabled: Boolean = true,
    val zoomControlsMinimizedByDefault: Boolean = true,
    val onToggleTwoFingerPanZoom: () -> Unit = {},
    val onToggleZoomMinimizedByDefault: () -> Unit = {}
)

val LocalCanvasGestureControls = compositionLocalOf { CanvasGestureControls() }

/**
 * Reusable zoomable & pannable container for Drawable's classroom art games.
 * - Strictly per-player isolated pan & zoom state: toggling Pan or expanding Zoom in one player's
 *   lane NEVER affects any other player in multiplayer split-screen mode.
 * - Supports two-finger pan + pinch-to-zoom together strictly inside this lane when enabled in Settings.
 * - Anchors a collapsible zoom control at the bottom-left: compact floating Zoom icon when minimized,
 *   expanding smoothly into Minimize -> Pan -> + -> Zoom % -> - when tapped.
 */
@Composable
fun ZoomableGameCanvasBox(
    resetKey: Any?,
    accentColor: Color,
    isBoardLocked: Boolean,
    tagPrefix: String,
    modifier: Modifier = Modifier,
    content: @Composable BoxScope.() -> Unit
) {
    val gestureControls = LocalCanvasGestureControls.current
    var zoomScale by remember(resetKey) { mutableFloatStateOf(GAME_MIN_ZOOM) }
    var panOffset by remember(resetKey) { mutableStateOf(Offset.Zero) }
    // Strictly local to this player lane so toggling Pan never affects other players
    var isPanMode by remember(resetKey) { mutableStateOf(false) }
    var boxSize by remember { mutableStateOf(IntSize.Zero) }

    val currentZoom by rememberUpdatedState(zoomScale)
    val currentPan by rememberUpdatedState(panOffset)
    val currentLocked by rememberUpdatedState(isBoardLocked)
    val currentBoxSize by rememberUpdatedState(boxSize)
    val currentTwoFingerEnabled by rememberUpdatedState(gestureControls.twoFingerPanZoomEnabled)

    LaunchedEffect(zoomScale) {
        if (zoomScale <= GAME_MIN_ZOOM + 0.01f) {
            panOffset = Offset.Zero
        }
    }

    fun clampPan(candidate: Offset, zoom: Float, container: IntSize): Offset {
        if (zoom <= 1.01f || container.width <= 0 || container.height <= 0) return Offset.Zero
        val maxX = ((container.width * (zoom - 1f)) / 2f).coerceAtLeast(container.width * 0.2f)
        val maxY = ((container.height * (zoom - 1f)) / 2f).coerceAtLeast(container.height * 0.2f)
        return Offset(
            x = candidate.x.coerceIn(-maxX, maxX),
            y = candidate.y.coerceIn(-maxY, maxY)
        )
    }

    Box(
        modifier = modifier
            .clipToBounds()
            .onSizeChanged { boxSize = it }
            .pointerInput(resetKey) {
                awaitPointerEventScope {
                    var isMultiTouchActive = false
                    var prevCentroid: Offset? = null
                    var prevSpan: Float? = null

                    while (true) {
                        val event = awaitPointerEvent(PointerEventPass.Initial)
                        if (currentLocked || !currentTwoFingerEnabled) {
                            isMultiTouchActive = false
                            prevCentroid = null
                            prevSpan = null
                            continue
                        }
                        val pressed = event.changes.filter { it.pressed }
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
                                val newZoom = (oldZoom * zoomFactor).coerceIn(GAME_MIN_ZOOM, GAME_MAX_ZOOM)
                                val actualRatio = if (oldZoom > 0f) newZoom / oldZoom else 1f
                                val panDelta = centroid - lastCentroid
                                val center = Offset(
                                    currentBoxSize.width / 2f,
                                    currentBoxSize.height / 2f
                                )
                                val relCentroid = centroid - center
                                val candidatePan =
                                    (currentPan - relCentroid) * actualRatio + relCentroid + panDelta
                                zoomScale = newZoom
                                panOffset = if (newZoom <= GAME_MIN_ZOOM + 0.01f) {
                                    Offset.Zero
                                } else {
                                    clampPan(candidatePan, newZoom, currentBoxSize)
                                }
                            }
                            prevCentroid = centroid
                            prevSpan = span
                            event.changes.forEach { it.consume() }
                        } else if (isMultiTouchActive) {
                            prevCentroid = null
                            prevSpan = null
                            event.changes.forEach { it.consume() }
                            if (pressed.isEmpty()) {
                                isMultiTouchActive = false
                            }
                        }
                    }
                }
            },
        contentAlignment = Alignment.Center
    ) {
        // Transformed Game Content (renders AND hit-tests in zoomed local space automatically)
        Box(
            modifier = Modifier
                .fillMaxSize()
                .graphicsLayer {
                    scaleX = zoomScale
                    scaleY = zoomScale
                    translationX = panOffset.x
                    translationY = panOffset.y
                },
            contentAlignment = Alignment.Center,
            content = content
        )

        // Strictly Per-Lane 1-Finger Pan Overlay when this player turns Pan ON
        if (isPanMode) {
            Box(
                modifier = Modifier
                    .fillMaxSize()
                    .pointerInput(resetKey, isPanMode) {
                        awaitPointerEventScope {
                            var activePointer: PointerId? = null
                            var lastPos: Offset? = null
                            while (true) {
                                val event = awaitPointerEvent()
                                if (currentLocked) continue
                                for (change in event.changes) {
                                    if (change.pressed && !change.previousPressed) {
                                        if (activePointer == null) {
                                            activePointer = change.id
                                            lastPos = change.position
                                        }
                                        change.consume()
                                    } else if (change.pressed && change.id == activePointer) {
                                        val prev = lastPos
                                        if (prev != null && currentZoom > GAME_MIN_ZOOM + 0.01f) {
                                            panOffset = clampPan(
                                                candidate = currentPan + (change.position - prev),
                                                zoom = currentZoom,
                                                container = currentBoxSize
                                            )
                                        }
                                        lastPos = change.position
                                        change.consume()
                                    } else if (!change.pressed && change.id == activePointer) {
                                        activePointer = null
                                        lastPos = null
                                        change.consume()
                                    }
                                }
                            }
                        }
                    }
            )
        }

        // Collapsible Bottom-Left Zoom Section (minimizes to a single floating icon button)
        CollapsibleCanvasZoomControls(
            resetKey = resetKey,
            zoomScale = zoomScale,
            minZoom = GAME_MIN_ZOOM,
            maxZoom = GAME_MAX_ZOOM,
            isPanMode = isPanMode,
            accentColor = accentColor,
            isBoardLocked = isBoardLocked,
            compact = false,
            tagPrefix = tagPrefix,
            zoomMinimizedByDefault = gestureControls.zoomControlsMinimizedByDefault,
            onTogglePanMode = {
                val nextPan = !isPanMode
                isPanMode = nextPan
                if (nextPan && zoomScale <= GAME_MIN_ZOOM + 0.01f) {
                    zoomScale = (GAME_MIN_ZOOM + GAME_ZOOM_STEP).coerceAtMost(GAME_MAX_ZOOM)
                }
            },
            onZoomIn = {
                zoomScale = (zoomScale + GAME_ZOOM_STEP).coerceAtMost(GAME_MAX_ZOOM)
            },
            onZoomOut = {
                val next = (zoomScale - GAME_ZOOM_STEP).coerceAtLeast(GAME_MIN_ZOOM)
                zoomScale = next
                panOffset = clampPan(panOffset, next, boxSize)
                if (next <= GAME_MIN_ZOOM + 0.01f) {
                    panOffset = Offset.Zero
                    isPanMode = false
                }
            },
            onResetZoom = {
                zoomScale = GAME_MIN_ZOOM
                panOffset = Offset.Zero
                isPanMode = false
            },
            modifier = Modifier
                .align(Alignment.BottomStart)
                .padding(5.dp)
        )
    }
}

/**
 * Shared collapsible bottom-left Zoom control for all zoomable Drawable games.
 * - Minimized state: compact floating Zoom icon at the bottom-left (shows active % or Pan tint when active).
 * - Expanded state: sleek vertical pill ordered top-to-bottom:
 *   Minimize (v) -> Pan -> + -> Zoom % (tap to reset) -> -.
 * - Strictly per-player isolated: expanding or minimizing affects ONLY this player's lane.
 */
@Composable
fun CollapsibleCanvasZoomControls(
    resetKey: Any?,
    zoomScale: Float,
    minZoom: Float,
    maxZoom: Float,
    isPanMode: Boolean,
    accentColor: Color,
    isBoardLocked: Boolean,
    compact: Boolean,
    tagPrefix: String,
    zoomMinimizedByDefault: Boolean,
    onTogglePanMode: () -> Unit,
    onZoomIn: () -> Unit,
    onZoomOut: () -> Unit,
    onResetZoom: () -> Unit,
    modifier: Modifier = Modifier
) {
    var isExpanded by remember(resetKey) { mutableStateOf(!zoomMinimizedByDefault) }

    LaunchedEffect(zoomMinimizedByDefault) {
        isExpanded = !zoomMinimizedByDefault
    }

    val zoomPercent = (zoomScale * 100f).roundToInt()
    val isZoomed = zoomScale > minZoom + 0.01f
    val canZoomOut = isZoomed
    val canZoomIn = zoomScale < maxZoom - 0.01f
    val pillBtnSize = if (compact) 26.dp else 30.dp
    val iconSize = if (compact) 14.dp else 16.dp

    AnimatedContent(
        targetState = isExpanded,
        transitionSpec = {
            (fadeIn(animationSpec = tween(160)) + scaleIn(initialScale = 0.88f, animationSpec = tween(160)))
                .togetherWith(
                    fadeOut(animationSpec = tween(120)) + scaleOut(targetScale = 0.88f, animationSpec = tween(120))
                )
                .using(SizeTransform(clip = false))
        },
        contentAlignment = Alignment.BottomStart,
        modifier = modifier,
        label = "collapsible_zoom_controls"
    ) { expanded ->
        if (!expanded) {
            // Minimized State: Single compact floating Zoom icon button at bottom-left
            val chipBg = when {
                isPanMode -> accentColor
                isZoomed -> MaterialTheme.colorScheme.primaryContainer
                else -> MaterialTheme.colorScheme.surface.copy(alpha = 0.94f)
            }
            val chipFg = when {
                isPanMode -> Color.White
                isZoomed -> MaterialTheme.colorScheme.onPrimaryContainer
                else -> MaterialTheme.colorScheme.onSurface
            }
            Surface(
                shape = RoundedCornerShape(50),
                color = chipBg,
                shadowElevation = 3.dp,
                border = BorderStroke(
                    width = 1.dp,
                    color = if (isPanMode) accentColor else MaterialTheme.colorScheme.outlineVariant
                ),
                modifier = Modifier
                    .clip(RoundedCornerShape(50))
                    .clickable(enabled = !isBoardLocked) { isExpanded = true }
                    .testTag("${tagPrefix}_zoom_expand")
            ) {
                Row(
                    modifier = Modifier.padding(
                        horizontal = if (isZoomed) 9.dp else (if (compact) 7.dp else 9.dp),
                        vertical = if (compact) 7.dp else 9.dp
                    ),
                    verticalAlignment = Alignment.CenterVertically,
                    horizontalArrangement = Arrangement.spacedBy(4.dp)
                ) {
                    Icon(
                        imageVector = if (isPanMode) Icons.Rounded.OpenWith else Icons.Rounded.ZoomIn,
                        contentDescription = stringResource(R.string.canvas_zoom_expand),
                        tint = chipFg,
                        modifier = Modifier.size(if (compact) 16.dp else 18.dp)
                    )
                    if (isZoomed) {
                        Text(
                            text = "$zoomPercent%",
                            fontSize = if (compact) 9.sp else 10.sp,
                            fontWeight = FontWeight.ExtraBold,
                            color = chipFg
                        )
                    }
                }
            }
        } else {
            // Expanded State: Minimize (top) -> Pan -> + -> Zoom % -> - (bottom)
            Surface(
                shape = RoundedCornerShape(18.dp),
                color = MaterialTheme.colorScheme.surface.copy(alpha = 0.95f),
                shadowElevation = 3.dp,
                border = BorderStroke(1.dp, MaterialTheme.colorScheme.outlineVariant)
            ) {
                Column(
                    modifier = Modifier.padding(horizontal = 3.dp, vertical = 4.dp),
                    horizontalAlignment = Alignment.CenterHorizontally,
                    verticalArrangement = Arrangement.spacedBy(3.dp)
                ) {
                    // 0. Minimize Zoom Controls button (Top)
                    Box(
                        modifier = Modifier
                            .size(pillBtnSize)
                            .clip(CircleShape)
                            .background(MaterialTheme.colorScheme.surfaceVariant)
                            .clickable(enabled = !isBoardLocked) { isExpanded = false }
                            .testTag("${tagPrefix}_zoom_minimize"),
                        contentAlignment = Alignment.Center
                    ) {
                        Icon(
                            imageVector = Icons.Rounded.KeyboardArrowDown,
                            contentDescription = stringResource(R.string.canvas_zoom_minimize),
                            tint = MaterialTheme.colorScheme.onSurfaceVariant,
                            modifier = Modifier.size(iconSize)
                        )
                    }

                    // 1. Pan Toggle — strictly isolated to THIS player lane
                    Box(
                        modifier = Modifier
                            .size(pillBtnSize)
                            .clip(CircleShape)
                            .background(
                                if (isPanMode) accentColor
                                else MaterialTheme.colorScheme.secondaryContainer
                            )
                            .clickable(enabled = !isBoardLocked, onClick = onTogglePanMode)
                            .testTag("${tagPrefix}_pan_toggle"),
                        contentAlignment = Alignment.Center
                    ) {
                        Icon(
                            imageVector = Icons.Rounded.OpenWith,
                            contentDescription = stringResource(R.string.canvas_pan_mode),
                            tint = if (isPanMode) Color.White
                            else MaterialTheme.colorScheme.onSecondaryContainer,
                            modifier = Modifier.size(iconSize)
                        )
                    }

                    // 2. Zoom In (+)
                    Box(
                        modifier = Modifier
                            .size(pillBtnSize)
                            .clip(CircleShape)
                            .background(
                                if (canZoomIn) MaterialTheme.colorScheme.primaryContainer
                                else Color.Transparent
                            )
                            .clickable(enabled = canZoomIn && !isBoardLocked, onClick = onZoomIn)
                            .testTag("${tagPrefix}_zoom_in"),
                        contentAlignment = Alignment.Center
                    ) {
                        Icon(
                            imageVector = Icons.Rounded.Add,
                            contentDescription = stringResource(R.string.canvas_zoom_in),
                            tint = if (canZoomIn) MaterialTheme.colorScheme.onPrimaryContainer
                            else MaterialTheme.colorScheme.onSurface.copy(alpha = 0.3f),
                            modifier = Modifier.size(iconSize)
                        )
                    }

                    // 3. Zoom Percent (tap to reset to 100%)
                    Text(
                        text = "$zoomPercent%",
                        fontSize = if (compact) 9.sp else 10.sp,
                        fontWeight = FontWeight.ExtraBold,
                        color = if (isZoomed) MaterialTheme.colorScheme.primary
                        else MaterialTheme.colorScheme.onSurface,
                        modifier = Modifier
                            .clip(RoundedCornerShape(8.dp))
                            .clickable(enabled = (isZoomed || isPanMode) && !isBoardLocked, onClick = onResetZoom)
                            .padding(horizontal = 3.dp, vertical = 2.dp)
                            .testTag("${tagPrefix}_zoom_reset")
                    )

                    // 4. Zoom Out (-) (Bottom)
                    Box(
                        modifier = Modifier
                            .size(pillBtnSize)
                            .clip(CircleShape)
                            .background(
                                if (canZoomOut) MaterialTheme.colorScheme.primaryContainer
                                else Color.Transparent
                            )
                            .clickable(enabled = canZoomOut && !isBoardLocked, onClick = onZoomOut)
                            .testTag("${tagPrefix}_zoom_out"),
                        contentAlignment = Alignment.Center
                    ) {
                        Icon(
                            imageVector = Icons.Rounded.Remove,
                            contentDescription = stringResource(R.string.canvas_zoom_out),
                            tint = if (canZoomOut) MaterialTheme.colorScheme.onPrimaryContainer
                            else MaterialTheme.colorScheme.onSurface.copy(alpha = 0.3f),
                            modifier = Modifier.size(iconSize)
                        )
                    }
                }
            }
        }
    }
}

