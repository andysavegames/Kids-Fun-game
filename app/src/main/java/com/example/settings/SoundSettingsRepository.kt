package com.example.settings

import android.content.Context
import androidx.datastore.preferences.core.booleanPreferencesKey
import androidx.datastore.preferences.core.edit
import androidx.datastore.preferences.core.stringPreferencesKey
import androidx.datastore.preferences.preferencesDataStore
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.map

private val Context.drawableSettingsDataStore by preferencesDataStore(name = "drawable_sound_settings")

enum class CelebrationSoundStyle(val displayName: String, val description: String) {
    JOYFUL_FANFARE("Joyful Fanfare", "Triumphant horn & cheer chord"),
    SPARKLE_CHIME("Sparkle Chime", "Bright twinkling xylophone melody"),
    PARTY_HORN("Party Horn", "Playful celebratory party toot & ta-da")
}

data class SoundSettings(
    val hurraySoundEnabled: Boolean = true,
    val winnerVoiceEnabled: Boolean = true,
    val autoCompleteEnabled: Boolean = true,
    val soundStyle: CelebrationSoundStyle = CelebrationSoundStyle.JOYFUL_FANFARE
)

class SoundSettingsRepository(private val context: Context) {

    private object Keys {
        val HURRAY_SOUND = booleanPreferencesKey("hurray_sound_enabled")
        val WINNER_VOICE = booleanPreferencesKey("winner_voice_enabled")
        val AUTO_COMPLETE = booleanPreferencesKey("auto_complete_enabled")
        val SOUND_STYLE = stringPreferencesKey("celebration_sound_style")
    }

    val soundSettings: Flow<SoundSettings> = context.drawableSettingsDataStore.data.map { prefs ->
        val rawStyle = prefs[Keys.SOUND_STYLE]
        val style = CelebrationSoundStyle.entries.firstOrNull { it.name == rawStyle }
            ?: CelebrationSoundStyle.JOYFUL_FANFARE
        SoundSettings(
            hurraySoundEnabled = prefs[Keys.HURRAY_SOUND] ?: true,
            winnerVoiceEnabled = prefs[Keys.WINNER_VOICE] ?: true,
            autoCompleteEnabled = prefs[Keys.AUTO_COMPLETE] ?: true,
            soundStyle = style
        )
    }

    suspend fun setHurraySoundEnabled(enabled: Boolean) {
        context.drawableSettingsDataStore.edit { it[Keys.HURRAY_SOUND] = enabled }
    }

    suspend fun setWinnerVoiceEnabled(enabled: Boolean) {
        context.drawableSettingsDataStore.edit { it[Keys.WINNER_VOICE] = enabled }
    }

    suspend fun setAutoCompleteEnabled(enabled: Boolean) {
        context.drawableSettingsDataStore.edit { it[Keys.AUTO_COMPLETE] = enabled }
    }

    suspend fun setSoundStyle(style: CelebrationSoundStyle) {
        context.drawableSettingsDataStore.edit { it[Keys.SOUND_STYLE] = style.name }
    }
}
