package com.example.ui.components

import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.BoxScope
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.Add
import androidx.compose.material.icons.rounded.OpenWith
import androidx.compose.material.icons.rounded.Pinch
import androidx.compose.material.icons.rounded.Remove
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

private const val GAME_MIN_ZOOM = 1.0f
private const val GAME_MAX_ZOOM = 4.0f
private const val GAME_ZOOM_STEP = 0.5f

data class CanvasGestureControls(
    val twoFingerPanZoomEnabled: Boolean = true,
    val onToggleTwoFingerPanZoom: () -> Unit = {}
)

val LocalCanvasGestureControls = compositionLocalOf { CanvasGestureControls() }

/**
 * Reusable zoomable & pannable container for Drawable's classroom art games.
 * - Supports toggleable two-finger pan + pinch-to-zoom together strictly isolated to this lane.
 * - Single-finger taps and strokes pass untouched to the child game canvas.
 * - Also includes compact `-` / `1x` / `+` / `2F On|Off` (and 1-finger Move fallback when 2F is off)
 *   controls anchored at the bottom-left for effortless smart-board reach.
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
            isPanMode = false
        }
    }

    LaunchedEffect(gestureControls.twoFingerPanZoomEnabled) {
        if (gestureControls.twoFingerPanZoomEnabled) {
            isPanMode = false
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

        // Dedicated 1-Finger Pan Overlay (fallback when 2-Finger mode is OFF and Move icon is toggled ON)
        if (isPanMode && zoomScale > GAME_MIN_ZOOM + 0.01f) {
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
                                        if (prev != null) {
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

        // Bottom-Left Zoom (- / 1x / +) + Two-Finger Pan/Zoom Toggle Pill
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
                    val canZoomOut = zoomScale > GAME_MIN_ZOOM + 0.01f
                    val canZoomIn = zoomScale < GAME_MAX_ZOOM - 0.01f
                    val canPan = zoomScale > GAME_MIN_ZOOM + 0.01f

                    Box(
                        modifier = Modifier
                            .size(28.dp)
                            .clip(CircleShape)
                            .background(
                                if (canZoomOut) MaterialTheme.colorScheme.primaryContainer
                                else Color.Transparent
                            )
                            .clickable(enabled = canZoomOut && !isBoardLocked) {
                                val next = (zoomScale - GAME_ZOOM_STEP).coerceAtLeast(GAME_MIN_ZOOM)
                                zoomScale = next
                                panOffset = clampPan(panOffset, next, boxSize)
                                if (next <= GAME_MIN_ZOOM + 0.01f) {
                                    panOffset = Offset.Zero
                                    isPanMode = false
                                }
                            }
                            .testTag("${tagPrefix}_zoom_out"),
                        contentAlignment = Alignment.Center
                    ) {
                        Icon(
                            imageVector = Icons.Rounded.Remove,
                            contentDescription = "Zoom Out",
                            tint = if (canZoomOut) MaterialTheme.colorScheme.onPrimaryContainer
                            else MaterialTheme.colorScheme.onSurface.copy(alpha = 0.3f),
                            modifier = Modifier.size(15.dp)
                        )
                    }

                    Text(
                        text = if (zoomScale <= 1.01f) "1x" else String.format("%.1fx", zoomScale),
                        style = MaterialTheme.typography.labelSmall,
                        fontWeight = FontWeight.ExtraBold,
                        color = if (zoomScale > 1.01f) MaterialTheme.colorScheme.primary
                        else MaterialTheme.colorScheme.onSurface,
                        modifier = Modifier
                            .clip(RoundedCornerShape(8.dp))
                            .clickable(enabled = zoomScale > 1.01f && !isBoardLocked) {
                                zoomScale = GAME_MIN_ZOOM
                                panOffset = Offset.Zero
                                isPanMode = false
                            }
                            .padding(horizontal = 4.dp, vertical = 3.dp)
                            .testTag("${tagPrefix}_zoom_reset")
                    )

                    Box(
                        modifier = Modifier
                            .size(28.dp)
                            .clip(CircleShape)
                            .background(
                                if (canZoomIn) MaterialTheme.colorScheme.primaryContainer
                                else Color.Transparent
                            )
                            .clickable(enabled = canZoomIn && !isBoardLocked) {
                                zoomScale = (zoomScale + GAME_ZOOM_STEP).coerceAtMost(GAME_MAX_ZOOM)
                            }
                            .testTag("${tagPrefix}_zoom_in"),
                        contentAlignment = Alignment.Center
                    ) {
                        Icon(
                            imageVector = Icons.Rounded.Add,
                            contentDescription = "Zoom In",
                            tint = if (canZoomIn) MaterialTheme.colorScheme.onPrimaryContainer
                            else MaterialTheme.colorScheme.onSurface.copy(alpha = 0.3f),
                            modifier = Modifier.size(15.dp)
                        )
                    }

                    // Toggle Two-Finger Pan & Pinch-Zoom ON / OFF
                    val twoFingerOn = gestureControls.twoFingerPanZoomEnabled
                    Row(
                        modifier = Modifier
                            .clip(RoundedCornerShape(50))
                            .background(
                                if (twoFingerOn) accentColor
                                else MaterialTheme.colorScheme.surfaceVariant
                            )
                            .clickable(enabled = !isBoardLocked) {
                                gestureControls.onToggleTwoFingerPanZoom()
                            }
                            .padding(horizontal = 6.dp, vertical = 4.dp)
                            .testTag("${tagPrefix}_two_finger_toggle"),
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
                            fontSize = 10.sp,
                            fontWeight = FontWeight.ExtraBold,
                            color = if (twoFingerOn) Color.White
                            else MaterialTheme.colorScheme.onSurfaceVariant
                        )
                    }

                    // 1-Finger Move fallback button shown when 2-Finger gestures are OFF & zoomed in
                    if (!twoFingerOn && canPan) {
                        Box(
                            modifier = Modifier
                                .size(28.dp)
                                .clip(CircleShape)
                                .background(
                                    if (isPanMode) accentColor
                                    else MaterialTheme.colorScheme.secondaryContainer
                                )
                                .clickable(enabled = !isBoardLocked) {
                                    isPanMode = !isPanMode
                                }
                                .testTag("${tagPrefix}_pan_toggle"),
                            contentAlignment = Alignment.Center
                        ) {
                            Icon(
                                imageVector = Icons.Rounded.OpenWith,
                                contentDescription = "Move Drawing",
                                tint = if (isPanMode) Color.White
                                else MaterialTheme.colorScheme.onSecondaryContainer,
                                modifier = Modifier.size(15.dp)
                            )
                        }
                    }
                }
            }
        }
    }
}
