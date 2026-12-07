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
import androidx.compose.material.icons.rounded.Remove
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
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.input.pointer.PointerId
import androidx.compose.ui.input.pointer.pointerInput
import androidx.compose.ui.layout.onSizeChanged
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.IntSize
import androidx.compose.ui.unit.dp

private const val GAME_MIN_ZOOM = 1.0f
private const val GAME_MAX_ZOOM = 3.5f
private const val GAME_ZOOM_STEP = 0.5f

/**
 * Reusable zoomable & pannable container for Drawable's classroom art games.
 * - Uses `graphicsLayer` so Compose automatically transforms both drawing and pointer
 *   coordinates for the child game canvas.
 * - Keeps `-` / `1x` / `+` / `Pan` controls anchored at the bottom-left for effortless
 *   smart-board child reach.
 * - Isolates pointer input strictly inside this lane so 2–4 split-screen players never interfere.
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
    var zoomScale by remember(resetKey) { mutableFloatStateOf(GAME_MIN_ZOOM) }
    var panOffset by remember(resetKey) { mutableStateOf(Offset.Zero) }
    var isPanMode by remember(resetKey) { mutableStateOf(false) }
    var boxSize by remember { mutableStateOf(IntSize.Zero) }

    val currentZoom by rememberUpdatedState(zoomScale)
    val currentPan by rememberUpdatedState(panOffset)
    val currentLocked by rememberUpdatedState(isBoardLocked)
    val currentBoxSize by rememberUpdatedState(boxSize)

    LaunchedEffect(zoomScale) {
        if (zoomScale <= GAME_MIN_ZOOM + 0.01f) {
            panOffset = Offset.Zero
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
            .onSizeChanged { boxSize = it },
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

        // Dedicated Pan Overlay (active only when Pan icon is toggled ON while zoomed in)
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

        // Bottom-Left Zoom (- / 1x / +) & Move/Pan Pill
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
                    val canZoomOut = zoomScale > GAME_MIN_ZOOM + 0.01f
                    val canZoomIn = zoomScale < GAME_MAX_ZOOM - 0.01f
                    val canPan = zoomScale > GAME_MIN_ZOOM + 0.01f

                    Box(
                        modifier = Modifier
                            .size(30.dp)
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
                            modifier = Modifier.size(16.dp)
                        )
                    }

                    Text(
                        text = if (zoomScale <= 1.01f) "1x" else String.format("%.1fx", zoomScale),
                        style = MaterialTheme.typography.labelMedium,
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
                            .padding(horizontal = 5.dp, vertical = 3.dp)
                            .testTag("${tagPrefix}_zoom_reset")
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
                            modifier = Modifier.size(16.dp)
                        )
                    }

                    Box(
                        modifier = Modifier
                            .size(30.dp)
                            .clip(CircleShape)
                            .background(
                                when {
                                    isPanMode && canPan -> accentColor
                                    canPan -> MaterialTheme.colorScheme.secondaryContainer
                                    else -> Color.Transparent
                                }
                            )
                            .clickable(enabled = canPan && !isBoardLocked) {
                                isPanMode = !isPanMode
                            }
                            .testTag("${tagPrefix}_pan_toggle"),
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
                            modifier = Modifier.size(16.dp)
                        )
                    }
                }
            }

            if (isPanMode && zoomScale > 1.05f) {
                Surface(
                    shape = RoundedCornerShape(50),
                    color = accentColor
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
    }
}
