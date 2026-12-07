package com.example.multiplayer

import androidx.annotation.StringRes
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.Calculate
import androidx.compose.material.icons.rounded.Draw
import androidx.compose.material.icons.rounded.EmojiEmotions
import androidx.compose.material.icons.rounded.Flip
import androidx.compose.material.icons.rounded.FormatColorFill
import androidx.compose.material.icons.rounded.Timeline
import androidx.compose.material.icons.rounded.Timer
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.vector.ImageVector
import com.example.R

/**
 * Contract for every art game registered in Drawable.
 * All 7 games work seamlessly in Single Player (1P) and 2-to-4 Player Vertical Split-Screen.
 */
data class DrawableGameDescriptor(
    val id: String,
    @StringRes val titleRes: Int,
    @StringRes val descriptionRes: Int,
    val icon: ImageVector,
    val accentColor: Color,
    val requiresDrawingPicker: Boolean = false,
    val defaultPlayerCount: Int = DEFAULT_SMART_BOARD_PLAYERS,
    val minPlayers: Int = 1,
    val maxPlayers: Int = MAX_SMART_BOARD_PLAYERS,
    val supportsVerticalSplit: Boolean = true
) {
    companion object {
        const val DEFAULT_SMART_BOARD_PLAYERS = 4
        const val MAX_SMART_BOARD_PLAYERS = 4
    }
}

/**
 * Central registry for all 7 classroom art games in Drawable.
 */
object DrawableGameRegistry {
    const val GAME_FILL_THE_COLOR = "fill_the_color"
    const val GAME_COLOR_BY_NUMBER = "color_by_number"
    const val GAME_SYMMETRY_DRAW = "symmetry_draw"
    const val GAME_CONNECT_DOTS = "connect_dots"
    const val GAME_SPEED_COLOR = "speed_color"
    const val GAME_TRACE_SHAPES = "trace_shapes"
    const val GAME_STICKER_COLLAGE = "sticker_collage"

    val fillTheColor = DrawableGameDescriptor(
        id = GAME_FILL_THE_COLOR,
        titleRes = R.string.game_fill_color_title,
        descriptionRes = R.string.game_fill_color_desc,
        icon = Icons.Rounded.FormatColorFill,
        accentColor = Color(0xFF2563EB),
        requiresDrawingPicker = true
    )

    val colorByNumber = DrawableGameDescriptor(
        id = GAME_COLOR_BY_NUMBER,
        titleRes = R.string.game_color_number_title,
        descriptionRes = R.string.game_color_number_desc,
        icon = Icons.Rounded.Calculate,
        accentColor = Color(0xFFF97316)
    )

    val symmetryDraw = DrawableGameDescriptor(
        id = GAME_SYMMETRY_DRAW,
        titleRes = R.string.game_symmetry_title,
        descriptionRes = R.string.game_symmetry_desc,
        icon = Icons.Rounded.Flip,
        accentColor = Color(0xFF9333EA)
    )

    val connectDots = DrawableGameDescriptor(
        id = GAME_CONNECT_DOTS,
        titleRes = R.string.game_connect_dots_title,
        descriptionRes = R.string.game_connect_dots_desc,
        icon = Icons.Rounded.Timeline,
        accentColor = Color(0xFF10B981)
    )

    val speedColor = DrawableGameDescriptor(
        id = GAME_SPEED_COLOR,
        titleRes = R.string.game_speed_color_title,
        descriptionRes = R.string.game_speed_color_desc,
        icon = Icons.Rounded.Timer,
        accentColor = Color(0xFFEF4444)
    )

    val traceShapes = DrawableGameDescriptor(
        id = GAME_TRACE_SHAPES,
        titleRes = R.string.game_trace_shapes_title,
        descriptionRes = R.string.game_trace_shapes_desc,
        icon = Icons.Rounded.Draw,
        accentColor = Color(0xFF0EA5E9)
    )

    val stickerCollage = DrawableGameDescriptor(
        id = GAME_STICKER_COLLAGE,
        titleRes = R.string.game_sticker_collage_title,
        descriptionRes = R.string.game_sticker_collage_desc,
        icon = Icons.Rounded.EmojiEmotions,
        accentColor = Color(0xFFEC4899)
    )

    val registeredGames: List<DrawableGameDescriptor> = listOf(
        fillTheColor,
        colorByNumber,
        symmetryDraw,
        connectDots,
        speedColor,
        traceShapes,
        stickerCollage
    )

    fun findById(id: String): DrawableGameDescriptor =
        registeredGames.firstOrNull { it.id == id } ?: fillTheColor
}
