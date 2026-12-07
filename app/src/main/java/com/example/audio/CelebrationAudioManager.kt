package com.example.audio

import android.content.Context
import android.media.AudioAttributes
import android.media.AudioFormat
import android.media.AudioTrack
import android.speech.tts.TextToSpeech
import android.util.Log
import com.example.settings.CelebrationSoundStyle
import com.example.settings.SoundSettings
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.Job
import kotlinx.coroutines.delay
import kotlinx.coroutines.launch
import java.util.Locale
import kotlin.math.PI
import kotlin.math.exp
import kotlin.math.sin
import kotlin.random.Random

private const val TAG = "CelebrationAudio"
private const val SAMPLE_RATE = 22050

/**
 * Plays joyful synthesized "Hurray!" celebration fanfare/chimes using AudioTrack
 * and speaks winner announcements ("Hurray! Congratulations! Player 2 wins!") using Android TTS.
 * 100% on-device, zero external audio assets, zero permissions required.
 */
class CelebrationAudioManager(
    context: Context,
    private val scope: CoroutineScope
) {
    private var tts: TextToSpeech? = null

    @Volatile
    private var ttsReady = false

    private var activeSoundJob: Job? = null

    init {
        try {
            tts = TextToSpeech(context.applicationContext) { status ->
                if (status == TextToSpeech.SUCCESS) {
                    val engine = tts ?: return@TextToSpeech
                    val langResult = engine.setLanguage(Locale.US)
                    if (langResult == TextToSpeech.LANG_MISSING_DATA ||
                        langResult == TextToSpeech.LANG_NOT_SUPPORTED
                    ) {
                        engine.setLanguage(Locale.getDefault())
                    }
                    engine.setPitch(1.14f)
                    engine.setSpeechRate(0.96f)
                    ttsReady = true
                } else {
                    Log.w(TAG, "TextToSpeech init failed with status=$status")
                }
            }
        } catch (e: Exception) {
            Log.w(TAG, "Unable to initialize TextToSpeech", e)
        }
    }

    fun playWinnerCelebration(
        winnerDisplayName: String,
        isMultiplayer: Boolean,
        settings: SoundSettings
    ) {
        val spokenText = if (isMultiplayer) {
            "Hurray! Congratulations! $winnerDisplayName wins!"
        } else {
            "Hurray! Congratulations! $winnerDisplayName completed the drawing!"
        }
        playCelebration(spokenText, settings, isMainWinner = true)
    }

    fun playRunnerUpCelebration(
        playerDisplayName: String,
        settings: SoundSettings
    ) {
        val spokenText = "Great job, $playerDisplayName!"
        playCelebration(spokenText, settings, isMainWinner = false)
    }

    fun playTimeUpShowcaseCelebration(settings: SoundSettings) {
        playCelebration("Time is up! Great job everyone! Look at all your amazing artworks!", settings, isMainWinner = true)
    }

    fun playTimerProgressWinnerCelebration(
        winnerNames: List<String>,
        topPercent: Int,
        settings: SoundSettings
    ) {
        if (winnerNames.isEmpty() || topPercent <= 0) {
            playTimeUpShowcaseCelebration(settings)
            return
        }
        val spokenText = if (winnerNames.size == 1) {
            "Time is up! Hurray! Congratulations! ${winnerNames.first()} wins with $topPercent percent!"
        } else {
            "Time is up! Hurray! It's a tie between ${winnerNames.joinToString(" and ")} with $topPercent percent!"
        }
        playCelebration(spokenText, settings, isMainWinner = true)
    }

    fun previewCelebration(settings: SoundSettings) {
        val spokenText = "Hurray! Congratulations! Player 1 wins!"
        playCelebration(spokenText, settings, isMainWinner = true)
    }

    fun playTapPopSound(settings: SoundSettings) {
        if (!settings.tapPopSoundEnabled) return
        scope.launch(Dispatchers.Default) {
            playPcmBlocking(synthesizeBubblePop())
        }
    }

    fun playGentleNudgeSound(settings: SoundSettings) {
        if (!settings.tapPopSoundEnabled) return
        scope.launch(Dispatchers.Default) {
            playPcmBlocking(synthesizeGentleBoop())
        }
    }

    private fun playCelebration(
        spokenText: String,
        settings: SoundSettings,
        isMainWinner: Boolean
    ) {
        activeSoundJob?.cancel()
        activeSoundJob = scope.launch(Dispatchers.Default) {
            if (settings.hurraySoundEnabled) {
                val samples = if (isMainWinner) {
                    when (settings.soundStyle) {
                        CelebrationSoundStyle.JOYFUL_FANFARE -> synthesizeJoyfulFanfare()
                        CelebrationSoundStyle.SPARKLE_CHIME -> synthesizeSparkleChime()
                        CelebrationSoundStyle.PARTY_HORN -> synthesizePartyHorn()
                    }
                } else {
                    synthesizeMiniChime()
                }
                playPcmBlocking(samples)
            }

            if (settings.winnerVoiceEnabled) {
                if (settings.hurraySoundEnabled) {
                    delay(80L)
                }
                speakText(spokenText)
            }
        }
    }

    private fun speakText(text: String) {
        if (!ttsReady) return
        try {
            tts?.speak(text, TextToSpeech.QUEUE_FLUSH, null, "drawable_celebration_${System.currentTimeMillis()}")
        } catch (e: Exception) {
            Log.w(TAG, "TTS speak failed", e)
        }
    }

    private fun playPcmBlocking(samples: ShortArray) {
        if (samples.isEmpty()) return
        val byteLen = samples.size * 2
        val minBuf = AudioTrack.getMinBufferSize(
            SAMPLE_RATE,
            AudioFormat.CHANNEL_OUT_MONO,
            AudioFormat.ENCODING_PCM_16BIT
        ).coerceAtLeast(byteLen)

        var track: AudioTrack? = null
        try {
            track = AudioTrack.Builder()
                .setAudioAttributes(
                    AudioAttributes.Builder()
                        .setUsage(AudioAttributes.USAGE_GAME)
                        .setContentType(AudioAttributes.CONTENT_TYPE_SONIFICATION)
                        .build()
                )
                .setAudioFormat(
                    AudioFormat.Builder()
                        .setEncoding(AudioFormat.ENCODING_PCM_16BIT)
                        .setSampleRate(SAMPLE_RATE)
                        .setChannelMask(AudioFormat.CHANNEL_OUT_MONO)
                        .build()
                )
                .setBufferSizeInBytes(minBuf)
                .setTransferMode(AudioTrack.MODE_STATIC)
                .build()

            track.write(samples, 0, samples.size)
            track.play()
            val durationMs = (samples.size * 1000L) / SAMPLE_RATE + 60L
            Thread.sleep(durationMs)
        } catch (e: Exception) {
            Log.w(TAG, "AudioTrack playback failed", e)
        } finally {
            try {
                track?.stop()
                track?.release()
            } catch (_: Exception) {
            }
        }
    }

    /**
     * Bright classroom fanfare: C5 -> E5 -> G5 -> C6 chord + subtle rhythmic applause sparkle.
     */
    private fun synthesizeJoyfulFanfare(): ShortArray {
        val totalSamples = (SAMPLE_RATE * 1.35).toInt()
        val buf = DoubleArray(totalSamples)

        // Arpeggio notes: C5, E5, G5, C6
        addTone(buf, freq = 523.25, startSec = 0.00, durSec = 0.16, amp = 0.42, richHarmonics = true)
        addTone(buf, freq = 659.25, startSec = 0.13, durSec = 0.16, amp = 0.44, richHarmonics = true)
        addTone(buf, freq = 783.99, startSec = 0.26, durSec = 0.18, amp = 0.46, richHarmonics = true)

        // Big triumphant C-major winner chord (C5 + E5 + G5 + C6)
        addTone(buf, freq = 523.25, startSec = 0.42, durSec = 0.78, amp = 0.28, richHarmonics = true)
        addTone(buf, freq = 659.25, startSec = 0.42, durSec = 0.78, amp = 0.26, richHarmonics = true)
        addTone(buf, freq = 783.99, startSec = 0.42, durSec = 0.78, amp = 0.28, richHarmonics = true)
        addTone(buf, freq = 1046.50, startSec = 0.42, durSec = 0.82, amp = 0.36, richHarmonics = true)

        // Soft festive clap/cheer bursts during chord
        val rng = Random(42)
        val clapTimes = doubleArrayOf(0.45, 0.56, 0.67, 0.79, 0.91, 1.03)
        for (clapT in clapTimes) {
            addSoftClap(buf, startSec = clapT, durSec = 0.06, amp = 0.14, rng = rng)
        }

        return normalizeToPcm16(buf)
    }

    /**
     * Magical bright xylophone sparkle cascade.
     */
    private fun synthesizeSparkleChime(): ShortArray {
        val totalSamples = (SAMPLE_RATE * 1.15).toInt()
        val buf = DoubleArray(totalSamples)
        val freqs = doubleArrayOf(523.25, 587.33, 659.25, 783.99, 880.0, 1046.50, 1318.51)
        freqs.forEachIndexed { idx, freq ->
            addTone(
                buf = buf,
                freq = freq,
                startSec = idx * 0.085,
                durSec = 0.38,
                amp = 0.36,
                richHarmonics = false
            )
        }
        return normalizeToPcm16(buf)
    }

    /**
     * Playful rising party horn + joyful ta-da chord.
     */
    private fun synthesizePartyHorn(): ShortArray {
        val totalSamples = (SAMPLE_RATE * 1.25).toInt()
        val buf = DoubleArray(totalSamples)

        // Rising cheerful horn slide (380 Hz -> 760 Hz)
        val slideStart = 0
        val slideEnd = (SAMPLE_RATE * 0.36).toInt()
        var phase = 0.0
        for (i in slideStart until slideEnd) {
            val progress = i.toDouble() / slideEnd
            val freq = 392.0 + 392.0 * progress * progress
            val env = sin(PI * progress).coerceAtLeast(0.0)
            phase += 2.0 * PI * freq / SAMPLE_RATE
            val wave = 0.65 * sin(phase) + 0.25 * sin(2.0 * phase) + 0.1 * sin(3.0 * phase)
            buf[i] += wave * env * 0.55
        }

        // Ta-Da!
        addTone(buf, freq = 783.99, startSec = 0.42, durSec = 0.16, amp = 0.44, richHarmonics = true)
        addTone(buf, freq = 1046.50, startSec = 0.58, durSec = 0.62, amp = 0.48, richHarmonics = true)
        addTone(buf, freq = 1318.51, startSec = 0.58, durSec = 0.62, amp = 0.30, richHarmonics = true)

        return normalizeToPcm16(buf)
    }

    private fun synthesizeMiniChime(): ShortArray {
        val totalSamples = (SAMPLE_RATE * 0.65).toInt()
        val buf = DoubleArray(totalSamples)
        addTone(buf, freq = 659.25, startSec = 0.0, durSec = 0.22, amp = 0.38, richHarmonics = false)
        addTone(buf, freq = 880.00, startSec = 0.14, durSec = 0.42, amp = 0.42, richHarmonics = false)
        return normalizeToPcm16(buf)
    }

    private fun synthesizeBubblePop(): ShortArray {
        val totalSamples = (SAMPLE_RATE * 0.11).toInt()
        val buf = DoubleArray(totalSamples)
        var phase = 0.0
        for (i in 0 until totalSamples) {
            val p = i.toDouble() / totalSamples
            val freq = 420.0 + 480.0 * p
            val env = sin(PI * p) * exp(-4.0 * p)
            phase += 2.0 * PI * freq / SAMPLE_RATE
            buf[i] = sin(phase) * env * 0.42
        }
        return normalizeToPcm16(buf)
    }

    private fun synthesizeGentleBoop(): ShortArray {
        val totalSamples = (SAMPLE_RATE * 0.14).toInt()
        val buf = DoubleArray(totalSamples)
        var phase = 0.0
        for (i in 0 until totalSamples) {
            val p = i.toDouble() / totalSamples
            val freq = 260.0 - 70.0 * p
            val env = sin(PI * p) * exp(-3.5 * p)
            phase += 2.0 * PI * freq / SAMPLE_RATE
            buf[i] = sin(phase) * env * 0.35
        }
        return normalizeToPcm16(buf)
    }

    private fun addTone(
        buf: DoubleArray,
        freq: Double,
        startSec: Double,
        durSec: Double,
        amp: Double,
        richHarmonics: Boolean
    ) {
        val startIdx = (startSec * SAMPLE_RATE).toInt().coerceAtLeast(0)
        val count = (durSec * SAMPLE_RATE).toInt()
        val endIdx = (startIdx + count).coerceAtMost(buf.size)
        val attackSamples = (0.014 * SAMPLE_RATE).toInt().coerceAtLeast(1)

        for (i in startIdx until endIdx) {
            val local = i - startIdx
            val t = local.toDouble() / SAMPLE_RATE
            val attack = if (local < attackSamples) local.toDouble() / attackSamples else 1.0
            val decay = exp(-3.4 * t / durSec)
            val env = attack * decay
            val w = 2.0 * PI * freq * t
            val wave = if (richHarmonics) {
                0.68 * sin(w) + 0.22 * sin(2.0 * w) + 0.10 * sin(3.0 * w)
            } else {
                0.82 * sin(w) + 0.18 * sin(2.0 * w)
            }
            buf[i] += wave * env * amp
        }
    }

    private fun addSoftClap(
        buf: DoubleArray,
        startSec: Double,
        durSec: Double,
        amp: Double,
        rng: Random
    ) {
        val startIdx = (startSec * SAMPLE_RATE).toInt().coerceAtLeast(0)
        val endIdx = (startIdx + (durSec * SAMPLE_RATE).toInt()).coerceAtMost(buf.size)
        for (i in startIdx until endIdx) {
            val t = (i - startIdx).toDouble() / SAMPLE_RATE
            val env = exp(-42.0 * t)
            buf[i] += (rng.nextDouble() * 2.0 - 1.0) * env * amp
        }
    }

    private fun normalizeToPcm16(buf: DoubleArray): ShortArray {
        var peak = 0.01
        for (v in buf) {
            val abs = kotlin.math.abs(v)
            if (abs > peak) peak = abs
        }
        val gain = if (peak > 0.92) 0.92 / peak else 1.0
        return ShortArray(buf.size) { i ->
            (buf[i] * gain * Short.MAX_VALUE).toInt()
                .coerceIn(Short.MIN_VALUE.toInt(), Short.MAX_VALUE.toInt())
                .toShort()
        }
    }

    fun release() {
        activeSoundJob?.cancel()
        try {
            tts?.stop()
            tts?.shutdown()
        } catch (_: Exception) {
        }
        tts = null
        ttsReady = false
    }
}
