package com.example.settings

import android.content.Context
import androidx.datastore.preferences.core.booleanPreferencesKey
import androidx.datastore.preferences.core.edit
import androidx.datastore.preferences.core.floatPreferencesKey
import androidx.datastore.preferences.core.intPreferencesKey
import androidx.datastore.preferences.core.stringPreferencesKey
import androidx.datastore.preferences.preferencesDataStore
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.map

private val Context.drawableSettingsDataStore by preferencesDataStore(name = "drawable_sound_settings")

const val MIN_TOOLBAR_SCALE = 0.75f
const val MAX_TOOLBAR_SCALE = 1.45f
const val DEFAULT_TOOLBAR_SCALE = 1.0f

const val MIN_TOOLBAR_HEIGHT_FRACTION = 0.55f
const val MAX_TOOLBAR_HEIGHT_FRACTION = 1.00f
const val COMPACT_TOOLBAR_HEIGHT_FRACTION = 0.68f
const val STANDARD_TOOLBAR_HEIGHT_FRACTION = 0.86f
const val TALL_TOOLBAR_HEIGHT_FRACTION = 1.00f
const val DEFAULT_TOOLBAR_HEIGHT_FRACTION = STANDARD_TOOLBAR_HEIGHT_FRACTION

enum class AppThemeMode(val displayName: String, val description: String) {
    LIGHT("Light Mode", "Bright sunlit sketchbook studio (default)"),
    DARK("Dark Mode", "Calm low-glare studio for dimly lit classrooms"),
    SYSTEM("System Default", "Automatically follows Android device theme")
}

enum class CelebrationSoundStyle(val displayName: String, val description: String) {
    JOYFUL_FANFARE("Joyful Fanfare", "Triumphant horn & cheer chord"),
    SPARKLE_CHIME("Sparkle Chime", "Bright twinkling xylophone melody"),
    PARTY_HORN("Party Horn", "Playful celebratory party toot & ta-da")
}

data class SoundSettings(
    val hurraySoundEnabled: Boolean = true,
    val winnerVoiceEnabled: Boolean = true,
    val tapPopSoundEnabled: Boolean = true,
    val autoCompleteEnabled: Boolean = true,
    val soundStyle: CelebrationSoundStyle = CelebrationSoundStyle.JOYFUL_FANFARE,
    val themeMode: AppThemeMode = AppThemeMode.LIGHT,
    val autoStartMultiplayerTimer: Boolean = false,
    val defaultTimerMinutes: Int = 1,
    val twoFingerPanZoomEnabled: Boolean = true,
    val toolbarScale: Float = DEFAULT_TOOLBAR_SCALE,
    val toolbarHeightFraction: Float = DEFAULT_TOOLBAR_HEIGHT_FRACTION,
    val toolbarDragResizeEnabled: Boolean = false,
    val zoomControlsMinimizedByDefault: Boolean = true
)

class SoundSettingsRepository(private val context: Context) {

    private object Keys {
        val HURRAY_SOUND = booleanPreferencesKey("hurray_sound_enabled")
        val WINNER_VOICE = booleanPreferencesKey("winner_voice_enabled")
        val TAP_POP_SOUND = booleanPreferencesKey("tap_pop_sound_enabled")
        val AUTO_COMPLETE = booleanPreferencesKey("auto_complete_enabled")
        val SOUND_STYLE = stringPreferencesKey("celebration_sound_style")
        val THEME_MODE = stringPreferencesKey("app_theme_mode")
        val AUTO_START_MP_TIMER = booleanPreferencesKey("auto_start_mp_timer")
        val DEFAULT_TIMER_MINUTES = intPreferencesKey("default_timer_minutes")
        val TWO_FINGER_PAN_ZOOM = booleanPreferencesKey("two_finger_pan_zoom_enabled")
        val TOOLBAR_SCALE = floatPreferencesKey("toolbar_scale")
        val TOOLBAR_HEIGHT_FRACTION = floatPreferencesKey("toolbar_height_fraction")
        val TOOLBAR_DRAG_RESIZE = booleanPreferencesKey("toolbar_drag_resize_enabled")
        val ZOOM_MINIMIZED_DEFAULT = booleanPreferencesKey("zoom_controls_minimized_by_default")
    }

    val soundSettings: Flow<SoundSettings> = context.drawableSettingsDataStore.data.map { prefs ->
        val rawStyle = prefs[Keys.SOUND_STYLE]
        val style = CelebrationSoundStyle.entries.firstOrNull { it.name == rawStyle }
            ?: CelebrationSoundStyle.JOYFUL_FANFARE
        val rawTheme = prefs[Keys.THEME_MODE]
        val theme = AppThemeMode.entries.firstOrNull { it.name == rawTheme }
            ?: AppThemeMode.LIGHT
        SoundSettings(
            hurraySoundEnabled = prefs[Keys.HURRAY_SOUND] ?: true,
            winnerVoiceEnabled = prefs[Keys.WINNER_VOICE] ?: true,
            tapPopSoundEnabled = prefs[Keys.TAP_POP_SOUND] ?: true,
            autoCompleteEnabled = prefs[Keys.AUTO_COMPLETE] ?: true,
            soundStyle = style,
            themeMode = theme,
            autoStartMultiplayerTimer = prefs[Keys.AUTO_START_MP_TIMER] ?: false,
            defaultTimerMinutes = (prefs[Keys.DEFAULT_TIMER_MINUTES] ?: 1).coerceIn(1, 15),
            twoFingerPanZoomEnabled = prefs[Keys.TWO_FINGER_PAN_ZOOM] ?: true,
            toolbarScale = (prefs[Keys.TOOLBAR_SCALE] ?: DEFAULT_TOOLBAR_SCALE)
                .coerceIn(MIN_TOOLBAR_SCALE, MAX_TOOLBAR_SCALE),
            toolbarHeightFraction = (prefs[Keys.TOOLBAR_HEIGHT_FRACTION] ?: DEFAULT_TOOLBAR_HEIGHT_FRACTION)
                .coerceIn(MIN_TOOLBAR_HEIGHT_FRACTION, MAX_TOOLBAR_HEIGHT_FRACTION),
            toolbarDragResizeEnabled = prefs[Keys.TOOLBAR_DRAG_RESIZE] ?: false,
            zoomControlsMinimizedByDefault = prefs[Keys.ZOOM_MINIMIZED_DEFAULT] ?: true
        )
    }

    suspend fun setHurraySoundEnabled(enabled: Boolean) {
        context.drawableSettingsDataStore.edit { it[Keys.HURRAY_SOUND] = enabled }
    }

    suspend fun setWinnerVoiceEnabled(enabled: Boolean) {
        context.drawableSettingsDataStore.edit { it[Keys.WINNER_VOICE] = enabled }
    }

    suspend fun setTapPopSoundEnabled(enabled: Boolean) {
        context.drawableSettingsDataStore.edit { it[Keys.TAP_POP_SOUND] = enabled }
    }

    suspend fun setAutoCompleteEnabled(enabled: Boolean) {
        context.drawableSettingsDataStore.edit { it[Keys.AUTO_COMPLETE] = enabled }
    }

    suspend fun setSoundStyle(style: CelebrationSoundStyle) {
        context.drawableSettingsDataStore.edit { it[Keys.SOUND_STYLE] = style.name }
    }

    suspend fun setThemeMode(mode: AppThemeMode) {
        context.drawableSettingsDataStore.edit { it[Keys.THEME_MODE] = mode.name }
    }

    suspend fun setAutoStartMultiplayerTimer(enabled: Boolean) {
        context.drawableSettingsDataStore.edit { it[Keys.AUTO_START_MP_TIMER] = enabled }
    }

    suspend fun setDefaultTimerMinutes(minutes: Int) {
        context.drawableSettingsDataStore.edit { it[Keys.DEFAULT_TIMER_MINUTES] = minutes.coerceIn(1, 15) }
    }

    suspend fun setTwoFingerPanZoomEnabled(enabled: Boolean) {
        context.drawableSettingsDataStore.edit { it[Keys.TWO_FINGER_PAN_ZOOM] = enabled }
    }

    suspend fun setToolbarScale(scale: Float) {
        val clamped = scale.coerceIn(MIN_TOOLBAR_SCALE, MAX_TOOLBAR_SCALE)
        context.drawableSettingsDataStore.edit { it[Keys.TOOLBAR_SCALE] = clamped }
    }

    suspend fun setToolbarHeightFraction(fraction: Float) {
        val clamped = fraction.coerceIn(MIN_TOOLBAR_HEIGHT_FRACTION, MAX_TOOLBAR_HEIGHT_FRACTION)
        context.drawableSettingsDataStore.edit { it[Keys.TOOLBAR_HEIGHT_FRACTION] = clamped }
    }

    suspend fun setToolbarDragResizeEnabled(enabled: Boolean) {
        context.drawableSettingsDataStore.edit { it[Keys.TOOLBAR_DRAG_RESIZE] = enabled }
    }

    suspend fun setZoomControlsMinimizedByDefault(minimized: Boolean) {
        context.drawableSettingsDataStore.edit { it[Keys.ZOOM_MINIMIZED_DEFAULT] = minimized }
    }
}
