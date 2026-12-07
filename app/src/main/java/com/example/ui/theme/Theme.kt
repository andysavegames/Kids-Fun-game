package com.example.ui.theme

import androidx.compose.foundation.isSystemInDarkTheme
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Shapes
import androidx.compose.material3.darkColorScheme
import androidx.compose.material3.lightColorScheme
import androidx.compose.runtime.Composable
import androidx.compose.runtime.CompositionLocalProvider
import androidx.compose.runtime.staticCompositionLocalOf
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.unit.dp
import com.example.settings.AppThemeMode

val LocalIsDarkStudio = staticCompositionLocalOf { false }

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

private val DrawableDarkColorScheme = darkColorScheme(
    primary = DarkCobaltPrimary,
    onPrimary = DarkStudioBg,
    primaryContainer = DarkCobaltContainer,
    onPrimaryContainer = DarkOnCobaltContainer,
    secondary = DarkTangerineSecondary,
    onSecondary = DarkStudioBg,
    secondaryContainer = DarkTangerineContainer,
    onSecondaryContainer = DarkOnTangerineContainer,
    tertiary = DarkEmeraldTertiary,
    onTertiary = DarkStudioBg,
    tertiaryContainer = DarkEmeraldContainer,
    onTertiaryContainer = DarkOnEmeraldContainer,
    background = DarkStudioBg,
    onBackground = DarkStudioOnSurface,
    surface = DarkStudioSurface,
    onSurface = DarkStudioOnSurface,
    surfaceVariant = DarkStudioSurfaceHigh,
    onSurfaceVariant = DarkStudioOnSurfaceMuted,
    surfaceContainerLowest = DarkStudioBg,
    surfaceContainerLow = DarkStudioSurfaceLow,
    surfaceContainer = DarkStudioSurface,
    surfaceContainerHigh = DarkStudioSurfaceHigh,
    outline = DarkStudioOutline,
    outlineVariant = DarkStudioOutline,
    error = Color(0xFFF87171),
    onError = DarkStudioBg
)

private val DrawableShapes = Shapes(
    small = RoundedCornerShape(12.dp),
    medium = RoundedCornerShape(18.dp),
    large = RoundedCornerShape(24.dp),
    extraLarge = RoundedCornerShape(32.dp)
)

@Composable
fun DrawableTheme(
    themeMode: AppThemeMode = AppThemeMode.LIGHT,
    content: @Composable () -> Unit
) {
    val isDark = when (themeMode) {
        AppThemeMode.LIGHT -> false
        AppThemeMode.DARK -> true
        AppThemeMode.SYSTEM -> isSystemInDarkTheme()
    }
    CompositionLocalProvider(LocalIsDarkStudio provides isDark) {
        MaterialTheme(
            colorScheme = if (isDark) DrawableDarkColorScheme else DrawableLightColorScheme,
            typography = DrawableTypography,
            shapes = DrawableShapes,
            content = content
        )
    }
}
