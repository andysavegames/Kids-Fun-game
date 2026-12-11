package com.example.ui.components

import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.Add
import androidx.compose.material.icons.rounded.Remove
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.runtime.Composable
import androidx.compose.runtime.CompositionLocalProvider
import androidx.compose.runtime.compositionLocalOf
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.unit.Density
import androidx.compose.ui.unit.dp
import com.example.R
import com.example.settings.DEFAULT_TOOLBAR_HEIGHT_FRACTION
import com.example.settings.DEFAULT_TOOLBAR_SCALE
import com.example.settings.MAX_TOOLBAR_HEIGHT_FRACTION
import com.example.settings.MIN_TOOLBAR_HEIGHT_FRACTION

private const val TOOLBAR_HEIGHT_STEP = 0.06f

/**
 * Shared toolbar vertical height & scale controls provided at app root.
 * Controls:
 * - Vertical rail height fraction (`0.55f..1.00f`) on vertical side toolbars (Fill the Color)
 *   and vertical density/height on bottom game toolbars.
 * - Optional tap-only `-` / `+` toolbar size stepper bar controlled from Settings & Quick Settings.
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
 * Clean tap-only `-` and `+` toolbar size bar displayed on player toolbars when enabled
 * via Settings or In-Game Quick Settings (no drag gesture and no percentage readout).
 */
@Composable
fun ToolbarVerticalDragHandleBar(
    tag: String,
    @Suppress("UNUSED_PARAMETER") dragUpIncreases: Boolean = true,
    compact: Boolean = false,
    modifier: Modifier = Modifier
) {
    val controls = LocalToolbarScaleControls.current
    if (!controls.dragResizeEnabled) return

    val currentFraction = controls.verticalHeightFraction
    val canShrink = currentFraction > MIN_TOOLBAR_HEIGHT_FRACTION + 0.01f
    val canGrow = currentFraction < MAX_TOOLBAR_HEIGHT_FRACTION - 0.01f
    val buttonSize = if (compact) 26.dp else 30.dp
    val iconSize = if (compact) 15.dp else 18.dp

    Box(
        modifier = modifier
            .fillMaxWidth()
            .testTag(tag),
        contentAlignment = Alignment.Center
    ) {
        Surface(
            shape = RoundedCornerShape(999.dp),
            color = MaterialTheme.colorScheme.primaryContainer.copy(alpha = 0.96f),
            border = BorderStroke(1.2.dp, MaterialTheme.colorScheme.primary.copy(alpha = 0.55f)),
            shadowElevation = 2.dp
        ) {
            Row(
                modifier = Modifier.padding(
                    horizontal = if (compact) 6.dp else 8.dp,
                    vertical = if (compact) 3.dp else 4.dp
                ),
                verticalAlignment = Alignment.CenterVertically,
                horizontalArrangement = Arrangement.spacedBy(if (compact) 10.dp else 14.dp)
            ) {
                // Decrease Toolbar Size (-)
                Box(
                    modifier = Modifier
                        .size(buttonSize)
                        .clip(CircleShape)
                        .background(
                            if (canShrink) MaterialTheme.colorScheme.surface
                            else MaterialTheme.colorScheme.surface.copy(alpha = 0.35f)
                        )
                        .clickable(enabled = canShrink) {
                            val next = (currentFraction - TOOLBAR_HEIGHT_STEP)
                                .coerceIn(MIN_TOOLBAR_HEIGHT_FRACTION, MAX_TOOLBAR_HEIGHT_FRACTION)
                            controls.onVerticalHeightChange(next)
                        }
                        .testTag("${tag}_decrease"),
                    contentAlignment = Alignment.Center
                ) {
                    Icon(
                        imageVector = Icons.Rounded.Remove,
                        contentDescription = stringResource(R.string.toolbar_height_decrease),
                        tint = if (canShrink) MaterialTheme.colorScheme.primary
                        else MaterialTheme.colorScheme.onSurfaceVariant.copy(alpha = 0.45f),
                        modifier = Modifier.size(iconSize)
                    )
                }

                // Increase Toolbar Size (+)
                Box(
                    modifier = Modifier
                        .size(buttonSize)
                        .clip(CircleShape)
                        .background(
                            if (canGrow) MaterialTheme.colorScheme.surface
                            else MaterialTheme.colorScheme.surface.copy(alpha = 0.35f)
                        )
                        .clickable(enabled = canGrow) {
                            val next = (currentFraction + TOOLBAR_HEIGHT_STEP)
                                .coerceIn(MIN_TOOLBAR_HEIGHT_FRACTION, MAX_TOOLBAR_HEIGHT_FRACTION)
                            controls.onVerticalHeightChange(next)
                        }
                        .testTag("${tag}_increase"),
                    contentAlignment = Alignment.Center
                ) {
                    Icon(
                        imageVector = Icons.Rounded.Add,
                        contentDescription = stringResource(R.string.toolbar_height_increase),
                        tint = if (canGrow) MaterialTheme.colorScheme.primary
                        else MaterialTheme.colorScheme.onSurfaceVariant.copy(alpha = 0.45f),
                        modifier = Modifier.size(iconSize)
                    )
                }
            }
        }
    }
}

/**
 * Wraps any bottom player drawing/color toolbar inside games so that:
 * 1. Its vertical height & swatch scale adapt cleanly to `verticalHeightFraction` and `scale`.
 * 2. When toolbar size controls are enabled, a clean `-` / `+` pill appears along its top edge.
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
