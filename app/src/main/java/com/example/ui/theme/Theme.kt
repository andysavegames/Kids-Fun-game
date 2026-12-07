package com.example.ui.theme

import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Shapes
import androidx.compose.material3.lightColorScheme
import androidx.compose.runtime.Composable
import androidx.compose.ui.unit.dp

private val DrawableLightColorScheme = lightColorScheme(
    primary = StudioCobalt,
    onPrimary = CrispPaperWhite,
    primaryContainer = StudioCobaltContainer,
    onPrimaryContainer = OnStudioCobaltContainer,
    secondary = CrayonTangerine,
    onSecondary = CrispPaperWhite,
    secondaryContainer = CrayonTangerineContainer,
    onSecondaryContainer = OnCrayonTangerineContainer,
    tertiary = MeadowEmerald,
    onTertiary = CrispPaperWhite,
    tertiaryContainer = MeadowEmeraldContainer,
    onTertiaryContainer = OnMeadowEmeraldContainer,
    background = SketchbookCream,
    onBackground = InkCharcoal,
    surface = CrispPaperWhite,
    onSurface = InkCharcoal,
    surfaceVariant = SoftSandTray,
    onSurfaceVariant = SlateMuted,
    surfaceContainerLowest = CrispPaperWhite,
    surfaceContainerLow = SketchbookCream,
    surfaceContainer = SoftSandTray,
    surfaceContainerHigh = WarmSandHigh,
    outline = DividerSand,
    outlineVariant = WarmSandHigh,
    error = CoralDanger,
    onError = CrispPaperWhite
)

private val DrawableShapes = Shapes(
    small = RoundedCornerShape(12.dp),
    medium = RoundedCornerShape(18.dp),
    large = RoundedCornerShape(24.dp),
    extraLarge = RoundedCornerShape(32.dp)
)

@Composable
fun DrawableTheme(
    content: @Composable () -> Unit
) {
    MaterialTheme(
        colorScheme = DrawableLightColorScheme,
        typography = DrawableTypography,
        shapes = DrawableShapes,
        content = content
    )
}
