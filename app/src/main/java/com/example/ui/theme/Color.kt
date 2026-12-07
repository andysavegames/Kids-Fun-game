package com.example.ui.theme

import androidx.compose.ui.graphics.Color

// Sunlit Classroom Art Studio Palette
val StudioCobalt = Color(0xFF2563EB)
val StudioCobaltDark = Color(0xFF1D4ED8)
val StudioCobaltContainer = Color(0xFFDBEAFE)
val OnStudioCobaltContainer = Color(0xFF1E3A8A)

val CrayonTangerine = Color(0xFFF97316)
val CrayonTangerineContainer = Color(0xFFFFEDD5)
val OnCrayonTangerineContainer = Color(0xFF7C2D12)

val MeadowEmerald = Color(0xFF10B981)
val MeadowEmeraldContainer = Color(0xFFD1FAE5)
val OnMeadowEmeraldContainer = Color(0xFF064E3B)

val SketchbookCream = Color(0xFFFFFBF5)
val CrispPaperWhite = Color(0xFFFFFFFF)
val SoftSandTray = Color(0xFFF4EDE2)
val WarmSandHigh = Color(0xFFEAE0D0)
val InkCharcoal = Color(0xFF1E293B)
val SlateMuted = Color(0xFF64748B)
val DividerSand = Color(0xFFD6CEC2)
val CoralDanger = Color(0xFFDC2626)

// Distinct Player Lane Identity Accents (up to 4 vertical smart-board lanes)
data class PlayerLaneTheme(
    val index: Int,
    val accent: Color,
    val softTint: Color,
    val badgeText: Color,
    val borderColor: Color
)

val PlayerLaneThemes = listOf(
    PlayerLaneTheme(
        index = 0,
        accent = Color(0xFFEF4444),
        softTint = Color(0xFFFEF2F2),
        badgeText = Color(0xFFFFFFFF),
        borderColor = Color(0xFFFCA5A5)
    ),
    PlayerLaneTheme(
        index = 1,
        accent = Color(0xFF2563EB),
        softTint = Color(0xFFEFF6FF),
        badgeText = Color(0xFFFFFFFF),
        borderColor = Color(0xFF93C5FD)
    ),
    PlayerLaneTheme(
        index = 2,
        accent = Color(0xFF10B981),
        softTint = Color(0xFFECFDF5),
        badgeText = Color(0xFFFFFFFF),
        borderColor = Color(0xFF6EE7B7)
    ),
    PlayerLaneTheme(
        index = 3,
        accent = Color(0xFFF59E0B),
        softTint = Color(0xFFFFFBEB),
        badgeText = Color(0xFF1E293B),
        borderColor = Color(0xFFFCD34D)
    )
)

// Default 5 Numbered Toolbar Preset Colors (1..5) — automatically restored on Clear All / Reset
val DefaultFivePresets: List<Color> = listOf(
    Color(0xFFEF4444), // 1 - Crimson Red
    Color(0xFF2563EB), // 2 - Cobalt Blue
    Color(0xFF22C55E), // 3 - Meadow Green
    Color(0xFFFACC15), // 4 - Sunflower Yellow
    Color(0xFFF97316)  // 5 - Tangerine Orange
)

// Quick helper swatches inside the Custom Color Picker dialog for instant kid selection
val CustomPickerQuickSwatches: List<Color> = listOf(
    Color(0xFFEF4444), Color(0xFFF97316), Color(0xFFFACC15), Color(0xFF84CC16),
    Color(0xFF22C55E), Color(0xFF14B8A6), Color(0xFF06B6D4), Color(0xFF38BDF8),
    Color(0xFF2563EB), Color(0xFF6366F1), Color(0xFF9333EA), Color(0xFFD946EF),
    Color(0xFFEC4899), Color(0xFFFB7185), Color(0xFFFDBA74), Color(0xFF92400E),
    Color(0xFF334155), Color(0xFF94A3B8)
)
