package com.example.game.phonicsmatch

import android.graphics.Bitmap
import android.graphics.Canvas as AndroidCanvas
import android.graphics.Color as AndroidColor
import android.graphics.Paint as AndroidPaint
import android.graphics.RectF as AndroidRectF
import android.speech.tts.TextToSpeech
import androidx.activity.compose.BackHandler
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxHeight
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.CheckCircle
import androidx.compose.material.icons.rounded.LocalFireDepartment
import androidx.compose.material.icons.rounded.RecordVoiceOver
import androidx.compose.material.icons.rounded.RestartAlt
import androidx.compose.material.icons.rounded.SaveAlt
import androidx.compose.material.icons.rounded.VolumeUp
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.FilledTonalButton
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.material3.minimumInteractiveComponentSize
import androidx.compose.runtime.Composable
import androidx.compose.runtime.DisposableEffect
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableLongStateOf
import androidx.compose.runtime.mutableStateListOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberUpdatedState
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.toArgb
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.example.multiplayer.MultiplayerSplitStage
import com.example.ui.components.WinnerCelebrationOverlay
import com.example.ui.theme.LocalIsDarkStudio
import com.example.ui.theme.PlayerLaneTheme
import com.example.viewmodel.DrawableUiState
import kotlinx.coroutines.delay
import java.util.Locale
import kotlin.math.max
import kotlin.random.Random

private enum class PhonicsTrack(val label: String) {
    DIGRAPHS("G1–2 Digraphs"),
    VOWEL_TEAMS("G3–4 Vowels"),
    RHYMES("G5 Blends & Rhymes")
}

private data class PhonicsPrompt(
    val fullWord: String,
    val maskedWord: String,
    val clueHint: String,
    val correctSound: String,
    val choices: List<String>
)

private val DIGRAPH_BANK = listOf(
    PhonicsPrompt("SHIP", "___IP", "Sails across the ocean", "SH", listOf("SH", "CH", "TH", "WH")),
    PhonicsPrompt("CHAIR", "___AIR", "You sit on this in class", "CH", listOf("CH", "SH", "PH", "TH")),
    PhonicsPrompt("THUMB", "___UMB", "Short finger on your hand", "TH", listOf("TH", "SH", "CH", "WH")),
    PhonicsPrompt("WHALE", "___ALE", "Giant ocean mammal", "WH", listOf("WH", "SH", "TH", "CH")),
    PhonicsPrompt("PHONE", "___ONE", "Used to call someone", "PH", listOf("PH", "CH", "TH", "SH")),
    PhonicsPrompt("SHELL", "___ELL", "Found on a sandy beach", "SH", listOf("SH", "CH", "PH", "WH")),
    PhonicsPrompt("CHEESE", "___EESE", "Yellow topping on pizza", "CH", listOf("CH", "SH", "TH", "WH")),
    PhonicsPrompt("THREE", "___REE", "Number after two", "TH", listOf("TH", "CH", "SH", "PH")),
    PhonicsPrompt("WHEEL", "___EEL", "Spins on a bicycle", "WH", listOf("WH", "PH", "SH", "TH")),
    PhonicsPrompt("PHOTO", "___OTO", "Picture taken with a camera", "PH", listOf("PH", "WH", "CH", "SH"))
)

private val VOWEL_TEAM_BANK = listOf(
    PhonicsPrompt("TRAIN", "TR___N", "Rides along steel tracks", "AI", listOf("AI", "OA", "EE", "OO")),
    PhonicsPrompt("BOAT", "B___T", "Floats gently on a lake", "OA", listOf("OA", "AI", "EA", "OO")),
    PhonicsPrompt("LEAF", "L___F", "Grows green on a tree", "EA", listOf("EA", "OO", "OA", "AI")),
    PhonicsPrompt("MOON", "M___N", "Glows bright at night", "OO", listOf("OO", "EE", "AI", "OA")),
    PhonicsPrompt("SLEEP", "SL___P", "Rest with eyes closed", "EE", listOf("EE", "OA", "AI", "OO")),
    PhonicsPrompt("CLOUD", "CL___D", "Fluffy white sky floater", "OU", listOf("OU", "EE", "AI", "OA")),
    PhonicsPrompt("RAIN", "R___N", "Drops falling from clouds", "AI", listOf("AI", "OO", "OU", "EE")),
    PhonicsPrompt("COAT", "C___T", "Warm winter jacket", "OA", listOf("OA", "EA", "OU", "EE")),
    PhonicsPrompt("BEACH", "B___CH", "Sunny waves and sand", "EA", listOf("EA", "OO", "AI", "OA")),
    PhonicsPrompt("SPOON", "SP___N", "Scoops up tasty soup", "OO", listOf("OO", "AI", "EA", "OU"))
)

private val RHYME_BLEND_BANK = listOf(
    PhonicsPrompt("BRIGHT", "Rhymes with LIGHT", "Shining very strongly", "BRIGHT", listOf("BRIGHT", "BREAD", "BRING", "BRAIN")),
    PhonicsPrompt("PLANET", "___ANET", "Earth or Mars in space", "PL", listOf("PL", "CR", "TR", "GR")),
    PhonicsPrompt("STREAM", "Rhymes with DREAM", "Small flowing river", "STREAM", listOf("STREAM", "STREET", "STRONG", "STRIPE")),
    PhonicsPrompt("CROWN", "___OWN", "Worn by a king or queen", "CR", listOf("CR", "PL", "SP", "FL")),
    PhonicsPrompt("SPARK", "Rhymes with PARK", "Tiny flash of bright light", "SPARK", listOf("SPARK", "SPORT", "SPACE", "SPINE")),
    PhonicsPrompt("FLUTE", "___UTE", "Woodwind musical pipe", "FL", listOf("FL", "GR", "TR", "BR")),
    PhonicsPrompt("FLIGHT", "Rhymes with NIGHT", "Airplane soaring high", "FLIGHT", listOf("FLIGHT", "FLOWER", "FLOAT", "FLAME")),
    PhonicsPrompt("GRAPE", "___APE", "Sweet purple bunch fruit", "GR", listOf("GR", "PL", "CR", "FL")),
    PhonicsPrompt("GLIDE", "Rhymes with SLIDE", "Move smoothly in the air", "GLIDE", listOf("GLIDE", "GLOBE", "GLASS", "GLOW")),
    PhonicsPrompt("BRIDGE", "___IDGE", "Crosses over a river", "BR", listOf("BR", "FL", "SP", "PL"))
)

private const val PHONICS_ROUNDS_TO_WIN = 8

private fun generatePhonicsDeck(track: PhonicsTrack, seed: Long): List<PhonicsPrompt> {
    val rng = Random(seed)
    val base = when (track) {
        PhonicsTrack.DIGRAPHS -> DIGRAPH_BANK
        PhonicsTrack.VOWEL_TEAMS -> VOWEL_TEAM_BANK
        PhonicsTrack.RHYMES -> RHYME_BLEND_BANK
    }
    return base.shuffled(rng).map { item ->
        item.copy(choices = item.choices.shuffled(rng))
    }
}

private class PhonicsPlayerState(val deck: List<PhonicsPrompt>) {
    var solvedCount by mutableIntStateOf(0)
    var index by mutableIntStateOf(0)
    var streak by mutableIntStateOf(0)
    var bestStreak by mutableIntStateOf(0)
    var wrongChoice by mutableStateOf<String?>(null)
    var correctChoice by mutableStateOf<String?>(null)
    var feedbackTick by mutableIntStateOf(0)
    var completed by mutableStateOf(false)
    val masteredWords = mutableStateListOf<String>()

    val currentPrompt: PhonicsPrompt
        get() = deck[index % deck.size]

    fun progressPercent(): Int =
        ((solvedCount.toFloat() / PHONICS_ROUNDS_TO_WIN.toFloat()) * 100f).toInt().coerceIn(0, 100)
}

@Composable
fun PhonicsMatchStageScreen(
    uiState: DrawableUiState,
    onNavigateBack: () -> Unit,
    onPlayerCountChange: (Int) -> Unit,
    onEditPlayerName: (Int) -> Unit,
    onTimerClick: () -> Unit,
    onPlayTapPop: () -> Unit,
    onPlayGentleNudge: () -> Unit,
    onTriggerWinner: (playerIndex: Int, title: String) -> Unit,
    onSaveArtworks: (title: String, bitmaps: List<Bitmap>) -> Unit,
    onDismissWinnerCelebration: () -> Unit,
    onRegisterSnapshotProvider: ((() -> List<Bitmap>)?) -> Unit,
    onRegisterProgressProvider: ((() -> List<Int>)?) -> Unit
) {
    BackHandler(onBack = onNavigateBack)

    val context = LocalContext.current
    var ttsReady by remember { mutableStateOf(false) }
    val tts = remember {
        var engine: TextToSpeech? = null
        engine = TextToSpeech(context) { status ->
            if (status == TextToSpeech.SUCCESS) {
                engine?.language = Locale.US
                ttsReady = true
            }
        }
        engine
    }

    DisposableEffect(Unit) {
        onDispose {
            runCatching {
                tts.stop()
                tts.shutdown()
            }
        }
    }

    fun speakWord(word: String) {
        if (ttsReady) {
            runCatching {
                tts.speak(word, TextToSpeech.QUEUE_FLUSH, null, "phonics_${System.currentTimeMillis()}")
            }
        }
    }

    var track by remember { mutableStateOf(PhonicsTrack.DIGRAPHS) }
    var roundSeed by remember { mutableLongStateOf(System.currentTimeMillis()) }

    val sharedDeck = remember(track, roundSeed) {
        generatePhonicsDeck(track, roundSeed)
    }

    val playerStates = remember(track, roundSeed) {
        List(4) { PhonicsPlayerState(sharedDeck) }
    }

    val latestPlayerCount by rememberUpdatedState(uiState.playerCount)
    val latestPlayerNames by rememberUpdatedState(uiState.playerNames)
    val latestStates by rememberUpdatedState(playerStates)

    val bitmapAccents = remember {
        listOf(Color(0xFF0284C7), Color(0xFFEC4899), Color(0xFF10B981), Color(0xFFF97316))
    }

    fun captureAllBitmaps(): List<Bitmap> =
        (0 until latestPlayerCount).map { idx ->
            renderPhonicsCardBitmap(
                playerName = latestPlayerNames.getOrNull(idx) ?: "Player ${idx + 1}",
                state = latestStates[idx],
                accentColor = bitmapAccents[idx % bitmapAccents.size],
                trackLabel = track.label
            )
        }

    DisposableEffect(Unit) {
        onRegisterSnapshotProvider { captureAllBitmaps() }
        onRegisterProgressProvider {
            (0 until latestPlayerCount).map { idx -> latestStates[idx].progressPercent() }
        }
        onDispose {
            onRegisterSnapshotProvider(null)
            onRegisterProgressProvider(null)
        }
    }

    Box(modifier = Modifier.fillMaxSize()) {
        MultiplayerSplitStage(
            game = uiState.activeGame,
            sessionSubtitle = "${track.label} • Match the right sound or rhyme ($PHONICS_ROUNDS_TO_WIN to win)!",
            playerCount = uiState.playerCount,
            playerNames = uiState.playerNames,
            timerRemainingSeconds = uiState.timerRemainingSeconds,
            isTimerRunning = uiState.isTimerRunning,
            isBoardLocked = uiState.isBoardLocked,
            onNavigateBack = onNavigateBack,
            onPlayerCountChange = onPlayerCountChange,
            onEditPlayerName = onEditPlayerName,
            onTimerClick = onTimerClick,
            teacherActions = {
                PhonicsTrack.entries.forEach { option ->
                    val selected = track == option
                    FilledTonalButton(
                        onClick = {
                            track = option
                            roundSeed = System.currentTimeMillis()
                            onDismissWinnerCelebration()
                        },
                        colors = ButtonDefaults.filledTonalButtonColors(
                            containerColor = if (selected) MaterialTheme.colorScheme.primary else MaterialTheme.colorScheme.surfaceVariant,
                            contentColor = if (selected) Color.White else MaterialTheme.colorScheme.onSurfaceVariant
                        ),
                        contentPadding = PaddingValues(horizontal = 10.dp, vertical = 4.dp),
                        modifier = Modifier.testTag("phonics_track_${option.name.lowercase()}")
                    ) {
                        Text(option.label, style = MaterialTheme.typography.labelLarge)
                    }
                }

                Button(
                    onClick = { onSaveArtworks("Phonics Match (${track.label})", captureAllBitmaps()) },
                    shape = RoundedCornerShape(50),
                    contentPadding = PaddingValues(horizontal = 12.dp, vertical = 6.dp),
                    modifier = Modifier.testTag("phonics_save_button")
                ) {
                    Icon(Icons.Rounded.SaveAlt, contentDescription = null, modifier = Modifier.size(16.dp))
                    Spacer(modifier = Modifier.width(4.dp))
                    Text("Save", style = MaterialTheme.typography.labelLarge)
                }

                FilledTonalButton(
                    onClick = {
                        roundSeed = System.currentTimeMillis()
                        onDismissWinnerCelebration()
                    },
                    contentPadding = PaddingValues(horizontal = 10.dp, vertical = 4.dp),
                    modifier = Modifier.testTag("phonics_new_round_button")
                ) {
                    Icon(Icons.Rounded.RestartAlt, contentDescription = "New deck", modifier = Modifier.size(18.dp))
                }
            }
        ) { playerIndex, laneTheme, laneModifier ->
            PhonicsLane(
                playerIndex = playerIndex,
                isCompact = uiState.playerCount >= 3,
                laneTheme = laneTheme,
                state = playerStates[playerIndex],
                isLocked = uiState.isBoardLocked,
                onSpeakWord = ::speakWord,
                onPlayTapPop = onPlayTapPop,
                onPlayGentleNudge = onPlayGentleNudge,
                onPlayerWon = {
                    if (uiState.winnerCelebration?.isVisible != true) {
                        onTriggerWinner(playerIndex, "Phonics Match (${track.label})")
                    }
                },
                modifier = laneModifier
            )
        }

        uiState.winnerCelebration?.takeIf { it.isVisible }?.let { celebration ->
            WinnerCelebrationOverlay(
                winnerPlayerIndex = celebration.winnerPlayerIndex,
                winnerDisplayName = celebration.winnerDisplayName,
                isMultiplayer = celebration.isMultiplayer,
                templateTitle = celebration.templateTitle,
                onKeepColoring = onDismissWinnerCelebration,
                onPlayNewRound = {
                    onDismissWinnerCelebration()
                    roundSeed = System.currentTimeMillis()
                }
            )
        }
    }
}

@Composable
private fun PhonicsLane(
    playerIndex: Int,
    isCompact: Boolean,
    laneTheme: PlayerLaneTheme,
    state: PhonicsPlayerState,
    isLocked: Boolean,
    onSpeakWord: (String) -> Unit,
    onPlayTapPop: () -> Unit,
    onPlayGentleNudge: () -> Unit,
    onPlayerWon: () -> Unit,
    modifier: Modifier = Modifier
) {
    val isDark = LocalIsDarkStudio.current
    val laneAccent = laneTheme.accent
    val prompt = state.currentPrompt

    LaunchedEffect(state.feedbackTick) {
        if (state.wrongChoice != null) {
            delay(380L)
            state.wrongChoice = null
        }
        if (state.correctChoice != null) {
            delay(460L)
            state.correctChoice = null
            if (state.solvedCount >= PHONICS_ROUNDS_TO_WIN) {
                state.completed = true
                onPlayerWon()
            } else {
                state.index += 1
            }
        }
    }

    Column(
        modifier = modifier
            .fillMaxSize()
            .padding(if (isCompact) 8.dp else 14.dp),
        horizontalAlignment = Alignment.CenterHorizontally,
        verticalArrangement = Arrangement.spacedBy(if (isCompact) 8.dp else 12.dp)
    ) {
        // Progress + Streak Header
        Row(
            modifier = Modifier.fillMaxWidth(),
            verticalAlignment = Alignment.CenterVertically,
            horizontalArrangement = Arrangement.SpaceBetween
        ) {
            Surface(
                shape = RoundedCornerShape(50),
                color = laneAccent.copy(alpha = 0.14f),
                border = BorderStroke(1.dp, laneAccent.copy(alpha = 0.45f))
            ) {
                Text(
                    text = "Matched ${state.solvedCount}/$PHONICS_ROUNDS_TO_WIN",
                    style = if (isCompact) MaterialTheme.typography.labelSmall else MaterialTheme.typography.labelLarge,
                    fontWeight = FontWeight.Bold,
                    color = laneAccent,
                    modifier = Modifier.padding(horizontal = 10.dp, vertical = 4.dp)
                )
            }
            if (state.streak >= 2) {
                Surface(
                    shape = RoundedCornerShape(50),
                    color = Color(0xFFFEF3C7),
                    border = BorderStroke(1.dp, Color(0xFFF59E0B))
                ) {
                    Row(
                        modifier = Modifier.padding(horizontal = 8.dp, vertical = 3.dp),
                        verticalAlignment = Alignment.CenterVertically,
                        horizontalArrangement = Arrangement.spacedBy(3.dp)
                    ) {
                        Icon(Icons.Rounded.LocalFireDepartment, contentDescription = null, tint = Color(0xFFEA580C), modifier = Modifier.size(14.dp))
                        Text("${state.streak}×", style = MaterialTheme.typography.labelSmall, fontWeight = FontWeight.ExtraBold, color = Color(0xFF9A3412))
                    }
                }
            }
        }

        if (state.completed) {
            Box(modifier = Modifier.weight(1f).fillMaxWidth(), contentAlignment = Alignment.Center) {
                Surface(
                    shape = RoundedCornerShape(22.dp),
                    color = Color(0xFF10B981).copy(alpha = 0.14f),
                    border = BorderStroke(2.dp, Color(0xFF10B981))
                ) {
                    Column(
                        modifier = Modifier.padding(20.dp),
                        horizontalAlignment = Alignment.CenterHorizontally,
                        verticalArrangement = Arrangement.spacedBy(8.dp)
                    ) {
                        Icon(Icons.Rounded.CheckCircle, contentDescription = null, tint = Color(0xFF10B981), modifier = Modifier.size(48.dp))
                        Text("Phonics Star!", style = MaterialTheme.typography.titleMedium, fontWeight = FontWeight.Bold, textAlign = TextAlign.Center)
                        Text("Best Streak: ${state.bestStreak} in a row", style = MaterialTheme.typography.labelLarge, color = MaterialTheme.colorScheme.onSurfaceVariant)
                    }
                }
            }
        } else {
            // Clue & Hear Word Card
            Surface(
                shape = RoundedCornerShape(22.dp),
                color = if (isDark) MaterialTheme.colorScheme.surfaceContainer else Color.White,
                border = BorderStroke(2.dp, laneAccent.copy(alpha = 0.45f)),
                shadowElevation = 3.dp,
                modifier = Modifier
                    .fillMaxWidth()
                    .weight(0.48f)
            ) {
                Column(
                    modifier = Modifier
                        .fillMaxSize()
                        .padding(if (isCompact) 8.dp else 14.dp),
                    horizontalAlignment = Alignment.CenterHorizontally,
                    verticalArrangement = Arrangement.SpaceEvenly
                ) {
                    Text(
                        text = if (state.correctChoice != null) prompt.fullWord else prompt.maskedWord,
                        fontSize = if (isCompact) 24.sp else 36.sp,
                        fontWeight = FontWeight.Black,
                        color = if (state.correctChoice != null) Color(0xFF059669) else MaterialTheme.colorScheme.onSurface,
                        textAlign = TextAlign.Center
                    )

                    Text(
                        text = prompt.clueHint,
                        style = if (isCompact) MaterialTheme.typography.bodySmall else MaterialTheme.typography.bodyLarge,
                        color = MaterialTheme.colorScheme.onSurfaceVariant,
                        textAlign = TextAlign.Center,
                        fontWeight = FontWeight.SemiBold
                    )

                    FilledTonalButton(
                        onClick = { onSpeakWord(prompt.fullWord) },
                        shape = CircleShape,
                        contentPadding = PaddingValues(horizontal = 14.dp, vertical = 6.dp),
                        modifier = Modifier
                            .minimumInteractiveComponentSize()
                            .testTag("phonics_hear_p$playerIndex")
                    ) {
                        Icon(Icons.Rounded.VolumeUp, contentDescription = "Hear word", modifier = Modifier.size(18.dp))
                        Spacer(modifier = Modifier.width(6.dp))
                        Text("Hear Word", style = MaterialTheme.typography.labelLarge, fontWeight = FontWeight.Bold)
                    }
                }
            }

            // 2x2 Sound Tiles Grid
            Column(
                modifier = Modifier
                    .fillMaxWidth()
                    .weight(0.52f),
                verticalArrangement = Arrangement.spacedBy(if (isCompact) 8.dp else 12.dp)
            ) {
                prompt.choices.chunked(2).forEachIndexed { rIdx, rowChoices ->
                    Row(
                        modifier = Modifier
                            .fillMaxWidth()
                            .weight(1f),
                        horizontalArrangement = Arrangement.spacedBy(if (isCompact) 8.dp else 12.dp)
                    ) {
                        rowChoices.forEachIndexed { cIdx, sound ->
                            val isWrong = state.wrongChoice == sound
                            val isRight = state.correctChoice == sound
                            val bg = when {
                                isRight -> Color(0xFF10B981)
                                isWrong -> Color(0xFFEF4444)
                                else -> if (isDark) MaterialTheme.colorScheme.surfaceContainerHigh else Color.White
                            }
                            val fg = if (isRight || isWrong) Color.White else MaterialTheme.colorScheme.onSurface
                            val border = when {
                                isRight -> Color(0xFF059669)
                                isWrong -> Color(0xFFDC2626)
                                else -> laneAccent.copy(alpha = 0.55f)
                            }
                            Surface(
                                shape = RoundedCornerShape(18.dp),
                                color = bg,
                                border = BorderStroke(2.dp, border),
                                shadowElevation = 2.dp,
                                modifier = Modifier
                                    .weight(1f)
                                    .fillMaxHeight()
                                    .clip(RoundedCornerShape(18.dp))
                                    .clickable(enabled = !isLocked && !state.completed && state.correctChoice == null) {
                                        if (sound == prompt.correctSound) {
                                            state.correctChoice = sound
                                            state.wrongChoice = null
                                            state.solvedCount += 1
                                            state.streak += 1
                                            state.bestStreak = max(state.bestStreak, state.streak)
                                            state.masteredWords.add("${prompt.fullWord} (${prompt.correctSound})")
                                            state.feedbackTick += 1
                                            onPlayTapPop()
                                            onSpeakWord(prompt.fullWord)
                                        } else {
                                            state.wrongChoice = sound
                                            state.streak = 0
                                            state.feedbackTick += 1
                                            onPlayGentleNudge()
                                        }
                                    }
                                    .minimumInteractiveComponentSize()
                                    .testTag("phonics_choice_p${playerIndex}_${rIdx}_${cIdx}")
                            ) {
                                Box(contentAlignment = Alignment.Center) {
                                    Text(
                                        text = sound,
                                        fontSize = if (isCompact) 20.sp else 28.sp,
                                        fontWeight = FontWeight.ExtraBold,
                                        color = fg
                                    )
                                }
                            }
                        }
                    }
                }
            }
        }
    }
}

private fun renderPhonicsCardBitmap(
    playerName: String,
    state: PhonicsPlayerState,
    accentColor: Color,
    trackLabel: String
): Bitmap {
    val bmp = Bitmap.createBitmap(640, 800, Bitmap.Config.ARGB_8888)
    val c = AndroidCanvas(bmp)
    c.drawColor(AndroidColor.WHITE)

    val headerPaint = AndroidPaint(AndroidPaint.ANTI_ALIAS_FLAG).apply { color = accentColor.toArgb() }
    c.drawRoundRect(AndroidRectF(32f, 32f, 608f, 158f), 28f, 28f, headerPaint)

    val titlePaint = AndroidPaint(AndroidPaint.ANTI_ALIAS_FLAG).apply {
        color = AndroidColor.WHITE
        textSize = 36f
        isFakeBoldText = true
    }
    c.drawText("Phonics Match ($trackLabel)", 56f, 88f, titlePaint)
    titlePaint.textSize = 24f
    titlePaint.isFakeBoldText = false
    c.drawText("$playerName • ${state.solvedCount}/$PHONICS_ROUNDS_TO_WIN Matched • Streak ${state.bestStreak}×", 56f, 134f, titlePaint)

    val rowBg = AndroidPaint(AndroidPaint.ANTI_ALIAS_FLAG).apply { color = AndroidColor.parseColor("#E0F2FE") }
    val rowText = AndroidPaint(AndroidPaint.ANTI_ALIAS_FLAG).apply {
        color = AndroidColor.parseColor("#0C4A6E")
        textSize = 28f
        isFakeBoldText = true
    }
    var y = 225f
    state.masteredWords.take(8).forEach { line ->
        c.drawRoundRect(AndroidRectF(48f, y - 38f, 592f, y + 18f), 16f, 16f, rowBg)
        c.drawText("✓  $line", 72f, y, rowText)
        y += 68f
    }
    return bmp
}
