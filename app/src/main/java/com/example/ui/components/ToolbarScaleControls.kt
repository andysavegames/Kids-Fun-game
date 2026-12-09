package com.example.ui.components

import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.background
import androidx.compose.foundation.gestures.detectVerticalDragGestures
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.Height
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.CompositionLocalProvider
import androidx.compose.runtime.compositionLocalOf
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableFloatStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberUpdatedState
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.input.pointer.pointerInput
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.Density
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.example.R
import com.example.settings.DEFAULT_TOOLBAR_SCALE
import com.example.settings.MAX_TOOLBAR_SCALE
import com.example.settings.MIN_TOOLBAR_SCALE
import kotlin.math.roundToInt

/**
 * Shared toolbar sizing & in-game vertical drag-to-resize controls provided at app root.
 * Controls the height and scale of player drawing and color toolbars inside games.
 */
data class ToolbarScaleControls(
    val scale: Float = DEFAULT_TOOLBAR_SCALE,
    val dragResizeEnabled: Boolean = false,
    val onScaleChange: (Float) -> Unit = {},
    val onToggleDragResize: () -> Unit = {}
)

val LocalToolbarScaleControls = compositionLocalOf { ToolbarScaleControls() }

/**
 * Tactile vertical drag handle bar displayed on player toolbars when the Home screen
 * "Resize Toolbar" toggle (or Settings switch) is turned ON.
 *
 * Dragging vertically adjusts toolbar height & scale smoothly in real time and persists
 * to DataStore on release/update.
 *
 * @param dragUpIncreases When true (bottom toolbars), dragging UP grows the toolbar height & scale.
 *                        When false (top-anchored handles), dragging DOWN grows the toolbar scale.
 */
@Composable
fun ToolbarVerticalDragHandleBar(
    tag: String,
    dragUpIncreases: Boolean = true,
    compact: Boolean = false,
    modifier: Modifier = Modifier
) {
    val controls = LocalToolbarScaleControls.current
    if (!controls.dragResizeEnabled) return

    var liveScale by remember(controls.scale) { mutableFloatStateOf(controls.scale) }
    val currentOnScaleChange by rememberUpdatedState(controls.onScaleChange)
    val density = LocalDensity.current

    val scalePercent = (liveScale * 100f).roundToInt()

    Surface(
        shape = RoundedCornerShape(10.dp),
        color = MaterialTheme.colorScheme.primaryContainer.copy(alpha = 0.96f),
        border = BorderStroke(1.5.dp, MaterialTheme.colorScheme.primary.copy(alpha = 0.7f)),
        shadowElevation = 2.dp,
        modifier = modifier
            .fillMaxWidth()
            .pointerInput(dragUpIncreases) {
                detectVerticalDragGestures(
                    onDragEnd = {
                        currentOnScaleChange(liveScale.coerceIn(MIN_TOOLBAR_SCALE, MAX_TOOLBAR_SCALE))
                    },
                    onVerticalDrag = { change, dragAmountPx ->
                        change.consume()
                        val deltaDp = dragAmountPx / density.density
                        // ~160dp vertical drag spans the full 0.75..1.45 scale range
                        val direction = if (dragUpIncreases) -1f else 1f
                        val next = (liveScale + direction * (deltaDp / 190f))
                            .coerceIn(MIN_TOOLBAR_SCALE, MAX_TOOLBAR_SCALE)
                        liveScale = next
                        currentOnScaleChange(next)
                    }
                )
            }
            .testTag(tag)
    ) {
        Row(
            modifier = Modifier
                .fillMaxWidth()
                .padding(horizontal = if (compact) 6.dp else 10.dp, vertical = if (compact) 3.dp else 5.dp),
            verticalAlignment = Alignment.CenterVertically,
            horizontalArrangement = Arrangement.Center
        ) {
            Icon(
                imageVector = Icons.Rounded.Height,
                contentDescription = stringResource(R.string.toolbar_drag_handle_hint),
                tint = MaterialTheme.colorScheme.onPrimaryContainer,
                modifier = Modifier.size(if (compact) 14.dp else 16.dp)
            )
            Box(
                modifier = Modifier
                    .padding(horizontal = if (compact) 6.dp else 10.dp)
                    .width(if (compact) 28.dp else 44.dp)
                    .height(4.dp)
                    .clip(RoundedCornerShape(50))
                    .background(MaterialTheme.colorScheme.primary)
            )
            Text(
                text = if (compact) "$scalePercent%" else "Drag to Resize • $scalePercent%",
                fontSize = if (compact) 10.sp else 11.sp,
                fontWeight = FontWeight.ExtraBold,
                color = MaterialTheme.colorScheme.onPrimaryContainer,
                maxLines = 1
            )
        }
    }
}

/**
 * Wraps any bottom player drawing/color toolbar inside games so that:
 * 1. Its height, swatches, buttons, and labels smoothly scale according to `toolbarScale`.
 * 2. When `dragResizeEnabled` is ON, a visible vertical drag handle appears along its top edge
 *    so dragging up or down adjusts toolbar height & scale live.
 */
@Composable
fun ResizableBottomToolbarContainer(
    tag: String,
    compact: Boolean = false,
    modifier: Modifier = Modifier,
    content: @Composable () -> Unit
) {
    val controls = LocalToolbarScaleControls.current
    val baseDensity = LocalDensity.current
    val scaledDensity = remember(baseDensity, controls.scale) {
        Density(
            density = (baseDensity.density * controls.scale).coerceAtLeast(0.35f),
            fontScale = baseDensity.fontScale
        )
    }

    Column(
        modifier = modifier.fillMaxWidth(),
        verticalArrangement = Arrangement.spacedBy(3.dp)
    ) {
        if (controls.dragResizeEnabled) {
            ToolbarVerticalDragHandleBar(
                tag = tag,
                dragUpIncreases = true,
                compact = compact
            )
        }
        CompositionLocalProvider(LocalDensity provides scaledDensity) {
            content()
        }
    }
}
