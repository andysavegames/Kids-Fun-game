package com.example.ui.components

import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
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
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.Add
import androidx.compose.material.icons.rounded.Height
import androidx.compose.material.icons.rounded.Remove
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
import com.example.settings.DEFAULT_TOOLBAR_HEIGHT_FRACTION
import com.example.settings.DEFAULT_TOOLBAR_SCALE
import com.example.settings.MAX_TOOLBAR_HEIGHT_FRACTION
import com.example.settings.MIN_TOOLBAR_HEIGHT_FRACTION
import kotlin.math.roundToInt

private const val TOOLBAR_HEIGHT_STEP = 0.06f

/**
 * Shared toolbar vertical height & scale controls provided at app root.
 * Controls:
 * - Vertical rail height fraction (`0.55f..1.00f`) on vertical side toolbars (Fill the Color)
 *   and vertical density/height on bottom game toolbars.
 * - Optional tactile on-canvas vertical drag & +/- stepper bar.
 */
data class ToolbarScaleControls(
    val scale: Float = DEFAULT_TOOLBAR_SCALE,
    val verticalHeightFraction: Float = DEFAULT_TOOLBAR_HEIGHT_FRACTION,
    val dragResizeEnabled: Boolean = false,
    val onScaleChange: (Float) -> Unit = {},
    val onVerticalHeightChange: (Float) -> Unit = {},
    val onToggleDragResize: () -> Unit = {}
)

val LocalToolbarScaleControls = compositionLocalOf { ToolbarScaleControls() }

/**
 * Tactile vertical resize handle bar with both smooth vertical drag AND quick - / + step buttons
 * displayed on player toolbars when the "Resize Toolbar" toggle is turned ON.
 *
 * @param dragUpIncreases When true (bottom-anchored toolbars), dragging UP grows vertical height.
 *                        When false (top-anchored handles), dragging DOWN grows vertical height.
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

    var liveFraction by remember(controls.verticalHeightFraction) {
        mutableFloatStateOf(controls.verticalHeightFraction)
    }
    val currentOnHeightChange by rememberUpdatedState(controls.onVerticalHeightChange)
    val density = LocalDensity.current

    val heightPercent = (liveFraction * 100f).roundToInt()
    val canShrink = liveFraction > MIN_TOOLBAR_HEIGHT_FRACTION + 0.01f
    val canGrow = liveFraction < MAX_TOOLBAR_HEIGHT_FRACTION - 0.01f

    Surface(
        shape = RoundedCornerShape(12.dp),
        color = MaterialTheme.colorScheme.primaryContainer.copy(alpha = 0.96f),
        border = BorderStroke(1.5.dp, MaterialTheme.colorScheme.primary.copy(alpha = 0.7f)),
        shadowElevation = 2.dp,
        modifier = modifier
            .fillMaxWidth()
            .pointerInput(dragUpIncreases) {
                detectVerticalDragGestures(
                    onDragEnd = {
                        currentOnHeightChange(
                            liveFraction.coerceIn(
                                MIN_TOOLBAR_HEIGHT_FRACTION,
                                MAX_TOOLBAR_HEIGHT_FRACTION
                            )
                        )
                    },
                    onVerticalDrag = { change, dragAmountPx ->
                        change.consume()
                        val deltaDp = dragAmountPx / density.density
                        val direction = if (dragUpIncreases) -1f else 1f
                        val next = (liveFraction + direction * (deltaDp / 260f))
                            .coerceIn(MIN_TOOLBAR_HEIGHT_FRACTION, MAX_TOOLBAR_HEIGHT_FRACTION)
                        liveFraction = next
                        currentOnHeightChange(next)
                    }
                )
            }
            .testTag(tag)
    ) {
        Row(
            modifier = Modifier
                .fillMaxWidth()
                .padding(
                    horizontal = if (compact) 4.dp else 8.dp,
                    vertical = if (compact) 2.dp else 4.dp
                ),
            verticalAlignment = Alignment.CenterVertically,
            horizontalArrangement = Arrangement.SpaceBetween
        ) {
            // Quick Decrease Vertical Height (-)
            Box(
                modifier = Modifier
                    .size(if (compact) 22.dp else 26.dp)
                    .clip(CircleShape)
                    .background(
                        if (canShrink) MaterialTheme.colorScheme.surface
                        else MaterialTheme.colorScheme.surface.copy(alpha = 0.35f)
                    )
                    .clickable(enabled = canShrink) {
                        val next = (liveFraction - TOOLBAR_HEIGHT_STEP)
                            .coerceIn(MIN_TOOLBAR_HEIGHT_FRACTION, MAX_TOOLBAR_HEIGHT_FRACTION)
                        liveFraction = next
                        currentOnHeightChange(next)
                    }
                    .testTag("${tag}_decrease"),
                contentAlignment = Alignment.Center
            ) {
                Icon(
                    imageVector = Icons.Rounded.Remove,
                    contentDescription = stringResource(R.string.toolbar_height_decrease),
                    tint = MaterialTheme.colorScheme.primary,
                    modifier = Modifier.size(if (compact) 13.dp else 16.dp)
                )
            }

            // Center drag grip & live height readout
            Row(
                verticalAlignment = Alignment.CenterVertically,
                horizontalArrangement = Arrangement.Center,
                modifier = Modifier.weight(1f)
            ) {
                Icon(
                    imageVector = Icons.Rounded.Height,
                    contentDescription = stringResource(R.string.toolbar_drag_handle_hint),
                    tint = MaterialTheme.colorScheme.onPrimaryContainer,
                    modifier = Modifier.size(if (compact) 13.dp else 15.dp)
                )
                Box(
                    modifier = Modifier
                        .padding(horizontal = if (compact) 4.dp else 8.dp)
                        .width(if (compact) 22.dp else 36.dp)
                        .height(4.dp)
                        .clip(RoundedCornerShape(50))
                        .background(MaterialTheme.colorScheme.primary)
                )
                Text(
                    text = if (compact) "$heightPercent%" else "Height • $heightPercent%",
                    fontSize = if (compact) 10.sp else 11.sp,
                    fontWeight = FontWeight.ExtraBold,
                    color = MaterialTheme.colorScheme.onPrimaryContainer,
                    maxLines = 1
                )
            }

            // Quick Increase Vertical Height (+)
            Box(
                modifier = Modifier
                    .size(if (compact) 22.dp else 26.dp)
                    .clip(CircleShape)
                    .background(
                        if (canGrow) MaterialTheme.colorScheme.surface
                        else MaterialTheme.colorScheme.surface.copy(alpha = 0.35f)
                    )
                    .clickable(enabled = canGrow) {
                        val next = (liveFraction + TOOLBAR_HEIGHT_STEP)
                            .coerceIn(MIN_TOOLBAR_HEIGHT_FRACTION, MAX_TOOLBAR_HEIGHT_FRACTION)
                        liveFraction = next
                        currentOnHeightChange(next)
                    }
                    .testTag("${tag}_increase"),
                contentAlignment = Alignment.Center
            ) {
                Icon(
                    imageVector = Icons.Rounded.Add,
                    contentDescription = stringResource(R.string.toolbar_height_increase),
                    tint = MaterialTheme.colorScheme.primary,
                    modifier = Modifier.size(if (compact) 13.dp else 16.dp)
                )
            }
        }
    }
}

/**
 * Wraps any bottom player drawing/color toolbar inside games so that:
 * 1. Its vertical height & swatch scale adapt cleanly to `verticalHeightFraction` and `scale`.
 * 2. When `dragResizeEnabled` is ON, a tactile drag + +/- stepper handle appears along its top edge.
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
    // Map verticalHeightFraction (0.55..1.00) cleanly to bottom toolbar height scale (0.76..1.18)
    val heightMultiplier = remember(controls.verticalHeightFraction, controls.scale) {
        val verticalFactor = 0.76f + ((controls.verticalHeightFraction - MIN_TOOLBAR_HEIGHT_FRACTION) /
            (MAX_TOOLBAR_HEIGHT_FRACTION - MIN_TOOLBAR_HEIGHT_FRACTION)) * 0.42f
        (verticalFactor * (0.65f + controls.scale * 0.35f)).coerceIn(0.68f, 1.38f)
    }
    val scaledDensity = remember(baseDensity, heightMultiplier) {
        Density(
            density = (baseDensity.density * heightMultiplier).coerceAtLeast(0.35f),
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
