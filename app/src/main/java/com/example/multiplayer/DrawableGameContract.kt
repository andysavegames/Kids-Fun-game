package com.example.multiplayer

import androidx.annotation.StringRes
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.Apps
import androidx.compose.material.icons.rounded.AutoFixHigh
import androidx.compose.material.icons.rounded.Calculate
import androidx.compose.material.icons.rounded.Category
import androidx.compose.material.icons.rounded.Draw
import androidx.compose.material.icons.rounded.EmojiEmotions
import androidx.compose.material.icons.rounded.Extension
import androidx.compose.material.icons.rounded.FilterVintage
import androidx.compose.material.icons.rounded.Flip
import androidx.compose.material.icons.rounded.FormatColorFill
import androidx.compose.material.icons.rounded.GridOn
import androidx.compose.material.icons.rounded.LocalPizza
import androidx.compose.material.icons.rounded.ManageSearch
import androidx.compose.material.icons.rounded.Palette
import androidx.compose.material.icons.rounded.RecordVoiceOver
import androidx.compose.material.icons.rounded.Route
import androidx.compose.material.icons.rounded.Search
import androidx.compose.material.icons.rounded.Shuffle
import androidx.compose.material.icons.rounded.Speed
import androidx.compose.material.icons.rounded.Spellcheck
import androidx.compose.material.icons.rounded.Style
import androidx.compose.material.icons.rounded.Timeline
import androidx.compose.material.icons.rounded.Timer
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.vector.ImageVector
import com.example.R

/**
 * Classroom subject categories shown as filter tabs on the Game Selection screen.
 */
enum class GameCategory(
    val label: String,
    val icon: ImageVector,
    val accentColor: Color
) {
    ALL("All", Icons.Rounded.Apps, Color(0xFF2563EB)),
    ART("Art", Icons.Rounded.Palette, Color(0xFFEC4899)),
    PUZZLE("Puzzle", Icons.Rounded.Extension, Color(0xFF10B981)),
    MATH("Math", Icons.Rounded.Calculate, Color(0xFFF97316)),
    ENGLISH("English", Icons.Rounded.Spellcheck, Color(0xFF0EA5E9))
}

/**
 * Contract for every classroom game registered in Drawable.
 * Every game works seamlessly in Single Player (1P) and 2-to-4 Player Vertical Split-Screen.
 */
data class DrawableGameDescriptor(
    val id: String,
    @StringRes val titleRes: Int,
    @StringRes val descriptionRes: Int,
    val icon: ImageVector,
    val accentColor: Color,
    val categories: Set<GameCategory> = setOf(GameCategory.ART),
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
 * Central registry for all 11 classroom art, puzzle, math, and English games in Drawable.
 */
object DrawableGameRegistry {
    const val GAME_FILL_THE_COLOR = "fill_the_color"
    const val GAME_COLOR_BY_NUMBER = "color_by_number"
    const val GAME_SYMMETRY_DRAW = "symmetry_draw"
    const val GAME_CONNECT_DOTS = "connect_dots"
    const val GAME_SPEED_COLOR = "speed_color"
    const val GAME_TRACE_SHAPES = "trace_shapes"
    const val GAME_STICKER_COLLAGE = "sticker_collage"
    const val GAME_PIXEL_ART = "pixel_art"
    const val GAME_MAZE_RUNNER = "maze_runner"
    const val GAME_MANDALA_KALEIDOSCOPE = "mandala_kaleidoscope"
    const val GAME_SCRATCH_REVEAL = "scratch_reveal"
    const val GAME_SPELLING_POP = "spelling_pop"
    const val GAME_MATH_RACE = "math_race"
    const val GAME_MEMORY_FLIP = "memory_flip"
    const val GAME_PATTERN_QUEST = "pattern_quest"
    const val GAME_WORD_SEARCH = "word_search"
    const val GAME_FRACTION_PIZZA = "fraction_pizza"
    const val GAME_SPOT_DIFFERENCE = "spot_difference"
    const val GAME_PHONICS_MATCH = "phonics_match"
    const val GAME_JIGSAW_PUZZLE = "jigsaw_puzzle"
    const val GAME_WORD_SCRAMBLE = "word_scramble"

    val fillTheColor = DrawableGameDescriptor(
        id = GAME_FILL_THE_COLOR,
        titleRes = R.string.game_fill_color_title,
        descriptionRes = R.string.game_fill_color_desc,
        icon = Icons.Rounded.FormatColorFill,
        accentColor = Color(0xFF2563EB),
        categories = setOf(GameCategory.ART),
        requiresDrawingPicker = true
    )

    val pixelArt = DrawableGameDescriptor(
        id = GAME_PIXEL_ART,
        titleRes = R.string.game_pixel_art_title,
        descriptionRes = R.string.game_pixel_art_desc,
        icon = Icons.Rounded.GridOn,
        accentColor = Color(0xFF6366F1),
        categories = setOf(GameCategory.ART, GameCategory.MATH)
    )

    val mazeRunner = DrawableGameDescriptor(
        id = GAME_MAZE_RUNNER,
        titleRes = R.string.game_maze_runner_title,
        descriptionRes = R.string.game_maze_runner_desc,
        icon = Icons.Rounded.Route,
        accentColor = Color(0xFF059669),
        categories = setOf(GameCategory.PUZZLE)
    )

    val mandalaKaleidoscope = DrawableGameDescriptor(
        id = GAME_MANDALA_KALEIDOSCOPE,
        titleRes = R.string.game_mandala_title,
        descriptionRes = R.string.game_mandala_desc,
        icon = Icons.Rounded.FilterVintage,
        accentColor = Color(0xFF7C3AED),
        categories = setOf(GameCategory.ART, GameCategory.MATH)
    )

    val scratchReveal = DrawableGameDescriptor(
        id = GAME_SCRATCH_REVEAL,
        titleRes = R.string.game_scratch_reveal_title,
        descriptionRes = R.string.game_scratch_reveal_desc,
        icon = Icons.Rounded.AutoFixHigh,
        accentColor = Color(0xFFD97706),
        categories = setOf(GameCategory.ART, GameCategory.PUZZLE)
    )

    val colorByNumber = DrawableGameDescriptor(
        id = GAME_COLOR_BY_NUMBER,
        titleRes = R.string.game_color_number_title,
        descriptionRes = R.string.game_color_number_desc,
        icon = Icons.Rounded.Calculate,
        accentColor = Color(0xFFF97316),
        categories = setOf(GameCategory.MATH, GameCategory.ART)
    )

    val symmetryDraw = DrawableGameDescriptor(
        id = GAME_SYMMETRY_DRAW,
        titleRes = R.string.game_symmetry_title,
        descriptionRes = R.string.game_symmetry_desc,
        icon = Icons.Rounded.Flip,
        accentColor = Color(0xFF9333EA),
        categories = setOf(GameCategory.ART, GameCategory.MATH)
    )

    val connectDots = DrawableGameDescriptor(
        id = GAME_CONNECT_DOTS,
        titleRes = R.string.game_connect_dots_title,
        descriptionRes = R.string.game_connect_dots_desc,
        icon = Icons.Rounded.Timeline,
        accentColor = Color(0xFF10B981),
        categories = setOf(GameCategory.PUZZLE, GameCategory.MATH, GameCategory.ENGLISH)
    )

    val speedColor = DrawableGameDescriptor(
        id = GAME_SPEED_COLOR,
        titleRes = R.string.game_speed_color_title,
        descriptionRes = R.string.game_speed_color_desc,
        icon = Icons.Rounded.Timer,
        accentColor = Color(0xFFEF4444),
        categories = setOf(GameCategory.ART, GameCategory.PUZZLE)
    )

    val traceShapes = DrawableGameDescriptor(
        id = GAME_TRACE_SHAPES,
        titleRes = R.string.game_trace_shapes_title,
        descriptionRes = R.string.game_trace_shapes_desc,
        icon = Icons.Rounded.Draw,
        accentColor = Color(0xFF0EA5E9),
        categories = setOf(GameCategory.ENGLISH, GameCategory.ART)
    )

    val stickerCollage = DrawableGameDescriptor(
        id = GAME_STICKER_COLLAGE,
        titleRes = R.string.game_sticker_collage_title,
        descriptionRes = R.string.game_sticker_collage_desc,
        icon = Icons.Rounded.EmojiEmotions,
        accentColor = Color(0xFFEC4899),
        categories = setOf(GameCategory.ART)
    )

    val spellingPop = DrawableGameDescriptor(
        id = GAME_SPELLING_POP,
        titleRes = R.string.game_spelling_pop_title,
        descriptionRes = R.string.game_spelling_pop_desc,
        icon = Icons.Rounded.Spellcheck,
        accentColor = Color(0xFF0284C7),
        categories = setOf(GameCategory.ENGLISH, GameCategory.PUZZLE)
    )

    val mathRace = DrawableGameDescriptor(
        id = GAME_MATH_RACE,
        titleRes = R.string.game_math_race_title,
        descriptionRes = R.string.game_math_race_desc,
        icon = Icons.Rounded.Speed,
        accentColor = Color(0xFFEA580C),
        categories = setOf(GameCategory.MATH)
    )

    val memoryFlip = DrawableGameDescriptor(
        id = GAME_MEMORY_FLIP,
        titleRes = R.string.game_memory_flip_title,
        descriptionRes = R.string.game_memory_flip_desc,
        icon = Icons.Rounded.Style,
        accentColor = Color(0xFF4F46E5),
        categories = setOf(GameCategory.PUZZLE, GameCategory.MATH)
    )

    val patternQuest = DrawableGameDescriptor(
        id = GAME_PATTERN_QUEST,
        titleRes = R.string.game_pattern_quest_title,
        descriptionRes = R.string.game_pattern_quest_desc,
        icon = Icons.Rounded.Category,
        accentColor = Color(0xFF0D9488),
        categories = setOf(GameCategory.PUZZLE, GameCategory.MATH)
    )

    val wordSearch = DrawableGameDescriptor(
        id = GAME_WORD_SEARCH,
        titleRes = R.string.game_word_search_title,
        descriptionRes = R.string.game_word_search_desc,
        icon = Icons.Rounded.ManageSearch,
        accentColor = Color(0xFF0284C7),
        categories = setOf(GameCategory.ENGLISH, GameCategory.PUZZLE)
    )

    val fractionPizza = DrawableGameDescriptor(
        id = GAME_FRACTION_PIZZA,
        titleRes = R.string.game_fraction_pizza_title,
        descriptionRes = R.string.game_fraction_pizza_desc,
        icon = Icons.Rounded.LocalPizza,
        accentColor = Color(0xFFEA580C),
        categories = setOf(GameCategory.MATH)
    )

    val spotDifference = DrawableGameDescriptor(
        id = GAME_SPOT_DIFFERENCE,
        titleRes = R.string.game_spot_difference_title,
        descriptionRes = R.string.game_spot_difference_desc,
        icon = Icons.Rounded.Search,
        accentColor = Color(0xFF10B981),
        categories = setOf(GameCategory.PUZZLE)
    )

    val phonicsMatch = DrawableGameDescriptor(
        id = GAME_PHONICS_MATCH,
        titleRes = R.string.game_phonics_match_title,
        descriptionRes = R.string.game_phonics_match_desc,
        icon = Icons.Rounded.RecordVoiceOver,
        accentColor = Color(0xFF0EA5E9),
        categories = setOf(GameCategory.ENGLISH)
    )

    val jigsawPuzzle = DrawableGameDescriptor(
        id = GAME_JIGSAW_PUZZLE,
        titleRes = R.string.game_jigsaw_puzzle_title,
        descriptionRes = R.string.game_jigsaw_puzzle_desc,
        icon = Icons.Rounded.Extension,
        accentColor = Color(0xFF8B5CF6),
        categories = setOf(GameCategory.PUZZLE, GameCategory.ART)
    )

    val wordScramble = DrawableGameDescriptor(
        id = GAME_WORD_SCRAMBLE,
        titleRes = R.string.game_word_scramble_title,
        descriptionRes = R.string.game_word_scramble_desc,
        icon = Icons.Rounded.Shuffle,
        accentColor = Color(0xFFD97706),
        categories = setOf(GameCategory.ENGLISH, GameCategory.PUZZLE)
    )

    val registeredGames: List<DrawableGameDescriptor> = listOf(
        fillTheColor,
        phonicsMatch,
        jigsawPuzzle,
        wordScramble,
        wordSearch,
        fractionPizza,
        spotDifference,
        spellingPop,
        mathRace,
        memoryFlip,
        patternQuest,
        pixelArt,
        mazeRunner,
        mandalaKaleidoscope,
        scratchReveal,
        colorByNumber,
        symmetryDraw,
        connectDots,
        speedColor,
        traceShapes,
        stickerCollage
    )

    fun gamesForCategory(category: GameCategory): List<DrawableGameDescriptor> {
        if (category == GameCategory.ALL) return registeredGames
        return registeredGames.filter { category in it.categories }
    }

    fun findById(id: String): DrawableGameDescriptor =
        registeredGames.firstOrNull { it.id == id } ?: fillTheColor
}
