package com.example.game.fillthecolor

import androidx.compose.ui.graphics.Color
import com.example.ui.theme.DefaultFivePresets

enum class DrawingTool {
    FILL,
    BRUSH,
    RAINBOW_BRUSH,
    ERASER,
    ERASE_OBJECT
}

enum class BrushSize(val label: String, val strokePx: Float, val dotDp: Int) {
    SMALL("S", 12f, 8),
    MEDIUM("M", 24f, 12),
    LARGE("L", 40f, 16);

    fun next(): BrushSize = when (this) {
        SMALL -> MEDIUM
        MEDIUM -> LARGE
        LARGE -> SMALL
    }
}

const val MIN_BRUSH_STROKE_PX = 4f
const val MAX_BRUSH_STROKE_PX = 64f

data class FillTheColorPlayerState(
    val playerIndex: Int,
    val tool: DrawingTool = DrawingTool.FILL,
    val presetColors: List<Color> = DefaultFivePresets,
    val selectedPresetIndex: Int? = 0,
    val activeColor: Color = DefaultFivePresets[0],
    val brushSize: BrushSize = BrushSize.MEDIUM,
    val brushStrokePx: Float = BrushSize.MEDIUM.strokePx,
    val isBackgroundUnlocked: Boolean = false,
    val canUndo: Boolean = false,
    val canRedo: Boolean = false,
    val canvasRevision: Int = 0,
    val isFilling: Boolean = false,
    val completionPercent: Int = 0,
    val finishRank: Int? = null
)
