package com.example.multiplayer

import androidx.annotation.StringRes
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.FormatColorFill
import androidx.compose.ui.graphics.vector.ImageVector
import com.example.R

/**
 * Contract for every art game registered in Drawable.
 * All games inherit the default 1-to-4 player vertical split-screen multiplayer engine
 * (defaulting to 4 simultaneous side-by-side players on landscape smart boards).
 */
data class DrawableGameDescriptor(
    val id: String,
    @StringRes val titleRes: Int,
    @StringRes val descriptionRes: Int,
    val icon: ImageVector,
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
 * Central registry for all classroom art games in Drawable.
 * Adding any future drawing game here automatically equips it with
 * Drawable's default 4-player vertical split-screen multi-touch stage.
 */
object DrawableGameRegistry {
    const val GAME_FILL_THE_COLOR = "fill_the_color"

    val fillTheColor = DrawableGameDescriptor(
        id = GAME_FILL_THE_COLOR,
        titleRes = R.string.game_fill_color_title,
        descriptionRes = R.string.game_fill_color_desc,
        icon = Icons.Rounded.FormatColorFill,
        defaultPlayerCount = DrawableGameDescriptor.DEFAULT_SMART_BOARD_PLAYERS,
        minPlayers = 1,
        maxPlayers = DrawableGameDescriptor.MAX_SMART_BOARD_PLAYERS,
        supportsVerticalSplit = true
    )

    val registeredGames: List<DrawableGameDescriptor> = listOf(fillTheColor)

    fun findById(id: String): DrawableGameDescriptor =
        registeredGames.firstOrNull { it.id == id } ?: fillTheColor
}
