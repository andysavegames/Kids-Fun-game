package com.example.game.spotthedifference

import android.graphics.Bitmap
import android.graphics.Canvas as AndroidCanvas
import android.graphics.Color as AndroidColor
import android.graphics.Paint as AndroidPaint
import android.graphics.RectF as AndroidRectF
import androidx.activity.compose.BackHandler
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.gestures.detectTapGestures
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.BoxWithConstraints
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
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.CheckCircle
import androidx.compose.material.icons.rounded.Lightbulb
import androidx.compose.material.icons.rounded.RestartAlt
import androidx.compose.material.icons.rounded.SaveAlt
import androidx.compose.material3.Button
import androidx.compose.material3.FilledTonalButton
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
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
import androidx.compose.ui.geometry.CornerRadius
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.Path
import androidx.compose.ui.graphics.StrokeCap
import androidx.compose.ui.graphics.drawscope.DrawScope
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.graphics.toArgb
import androidx.compose.ui.input.pointer.pointerInput
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import com.example.multiplayer.MultiplayerSplitStage
import com.example.ui.components.WinnerCelebrationOverlay
import com.example.ui.theme.LocalIsDarkStudio
import com.example.ui.theme.PlayerLaneTheme
import com.example.viewmodel.DrawableUiState
import kotlinx.coroutines.delay
import kotlin.math.PI
import kotlin.math.cos
import kotlin.math.hypot
import kotlin.math.sin
import kotlin.random.Random

private data class DiffSpot(
    val id: Int,
    val label: String,
    val nx: Float,
    val ny: Float,
    val hitRadius: Float = 0.115f
)

private data class SpotSceneSpec(
    val id: Int,
    val title: String,
    val skyTop: Color,
    val skyBottom: Color,
    val groundColor: Color,
    val spots: List<DiffSpot>
)

private val SPOT_SCENES = listOf(
    SpotSceneSpec(
        id = 0,
        title = "Sunny Park",
        skyTop = Color(0xFF60A5FA),
        skyBottom = Color(0xFFDBEAFE),
        groundColor = Color(0xFF4ADE80),
        spots = listOf(
            DiffSpot(0, "Sun Color", 0.17f, 0.18f),
            DiffSpot(1, "Kite", 0.78f, 0.24f),
            DiffSpot(2, "Tree Apple", 0.24f, 0.50f),
            DiffSpot(3, "Pond Duck", 0.72f, 0.74f),
            DiffSpot(4, "Red Flower", 0.44f, 0.80f)
        )
    ),
    SpotSceneSpec(
        id = 1,
        title = "Space Outpost",
        skyTop = Color(0xFF0F172A),
        skyBottom = Color(0xFF1E3A8A),
        groundColor = Color(0xFF64748B),
        spots = listOf(
            DiffSpot(0, "Planet Ring", 0.20f, 0.22f),
            DiffSpot(1, "Gold Star", 0.82f, 0.18f),
            DiffSpot(2, "Rocket Window", 0.50f, 0.44f),
            DiffSpot(3, "Moon Crater", 0.26f, 0.78f),
            DiffSpot(4, "Rover Antenna", 0.78f, 0.72f)
        )
    ),
    SpotSceneSpec(
        id = 2,
        title = "Coral Reef",
        skyTop = Color(0xFF0284C7),
        skyBottom = Color(0xFF38BDF8),
        groundColor = Color(0xFFFDE68A),
        spots = listOf(
            DiffSpot(0, "Bubbles", 0.22f, 0.20f),
            DiffSpot(1, "Submarine Light", 0.54f, 0.34f),
            DiffSpot(2, "Striped Fish", 0.82f, 0.48f),
            DiffSpot(3, "Sea Star", 0.24f, 0.80f),
            DiffSpot(4, "Treasure Gem", 0.74f, 0.78f)
        )
    ),
    SpotSceneSpec(
        id = 3,
        title = "Castle Courtyard",
        skyTop = Color(0xFF818CF8),
        skyBottom = Color(0xFFE0E7FF),
        groundColor = Color(0xFF22C55E),
        spots = listOf(
            DiffSpot(0, "Tower Flag", 0.28f, 0.18f),
            DiffSpot(1, "Flying Bird", 0.76f, 0.20f),
            DiffSpot(2, "Castle Window", 0.50f, 0.42f),
            DiffSpot(3, "Door Shield", 0.50f, 0.70f),
            DiffSpot(4, "Garden Bush", 0.82f, 0.76f)
        )
    ),
    SpotSceneSpec(
        id = 4,
        title = "Harbor Lighthouse",
        skyTop = Color(0xFF38BDF8),
        skyBottom = Color(0xFFFEF3C7),
        groundColor = Color(0xFF0EA5E9),
        spots = listOf(
            DiffSpot(0, "Cloud Puff", 0.22f, 0.18f),
            DiffSpot(1, "Beacon Glow", 0.74f, 0.22f),
            DiffSpot(2, "Tower Stripe", 0.74f, 0.48f),
            DiffSpot(3, "Sailboat Sail", 0.30f, 0.62f),
            DiffSpot(4, "Red Buoy", 0.54f, 0.82f)
        )
    ),
    SpotSceneSpec(
        id = 5,
        title = "Campfire Woods",
        skyTop = Color(0xFF312E81),
        skyBottom = Color(0xFF6366F1),
        groundColor = Color(0xFF15803D),
        spots = listOf(
            DiffSpot(0, "Crescent Moon", 0.20f, 0.18f),
            DiffSpot(1, "Pine Top", 0.80f, 0.26f),
            DiffSpot(2, "Tent Stripe", 0.28f, 0.62f),
            DiffSpot(3, "Campfire Spark", 0.56f, 0.66f),
            DiffSpot(4, "Lantern", 0.80f, 0.76f)
        )
    )
)

private const val SCENES_TO_WIN = 3
private const val DIFFS_PER_SCENE = 5

private class SpotPlayerState(val sceneOrder: List<SpotSceneSpec>) {
    var sceneIdx by mutableIntStateOf(0)
    var foundSpotIds by mutableStateOf(setOf<Int>())
    var hintSpotId by mutableIntStateOf(-1)
    var hintTick by mutableIntStateOf(0)
    var totalFound by mutableIntStateOf(0)
    var completed by mutableStateOf(false)
    val completedTitles = mutableStateListOf<String>()

    val currentScene: SpotSceneSpec
        get() = sceneOrder[sceneIdx % sceneOrder.size]

    fun progressPercent(): Int {
        val totalGoal = SCENES_TO_WIN * DIFFS_PER_SCENE
        return ((totalFound.toFloat() / totalGoal.toFloat()) * 100f).toInt().coerceIn(0, 100)
    }
}

@Composable
fun SpotTheDifferenceStageScreen(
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

    var roundSeed by remember { mutableLongStateOf(System.currentTimeMillis()) }

    val sharedSceneOrder = remember(roundSeed) {
        SPOT_SCENES.shuffled(Random(roundSeed)).take(SCENES_TO_WIN)
    }

    val playerStates = remember(roundSeed) {
        List(4) { SpotPlayerState(sharedSceneOrder) }
    }

    val latestPlayerCount by rememberUpdatedState(uiState.playerCount)
    val latestPlayerNames by rememberUpdatedState(uiState.playerNames)
    val latestStates by rememberUpdatedState(playerStates)

    val bitmapAccents = remember {
        listOf(Color(0xFF10B981), Color(0xFF2563EB), Color(0xFFEC4899), Color(0xFFF97316))
    }

    fun captureAllBitmaps(): List<Bitmap> =
        (0 until latestPlayerCount).map { idx ->
            renderSpotScoreBitmap(
                playerName = latestPlayerNames.getOrNull(idx) ?: "Player ${idx + 1}",
                state = latestStates[idx],
                accentColor = bitmapAccents[idx % bitmapAccents.size]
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
            sessionSubtitle = "Spot all $DIFFS_PER_SCENE differences on either picture • Finish $SCENES_TO_WIN scenes to win!",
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
                FilledTonalButton(
                    onClick = {
                        playerStates.forEach { st ->
                            val unfound = st.currentScene.spots.firstOrNull { it.id !in st.foundSpotIds }
                            if (unfound != null) {
                                st.hintSpotId = unfound.id
                                st.hintTick += 1
                            }
                        }
                        onPlayTapPop()
                    },
                    contentPadding = PaddingValues(horizontal = 10.dp, vertical = 4.dp),
                    modifier = Modifier.testTag("spot_hint_button")
                ) {
                    Icon(Icons.Rounded.Lightbulb, contentDescription = "Hint", modifier = Modifier.size(16.dp))
                    Spacer(modifier = Modifier.width(4.dp))
                    Text("Hint", style = MaterialTheme.typography.labelLarge)
                }

                Button(
                    onClick = { onSaveArtworks("Spot the Difference", captureAllBitmaps()) },
                    shape = RoundedCornerShape(50),
                    contentPadding = PaddingValues(horizontal = 12.dp, vertical = 6.dp),
                    modifier = Modifier.testTag("spot_save_button")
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
                    modifier = Modifier.testTag("spot_new_scenes_button")
                ) {
                    Icon(Icons.Rounded.RestartAlt, contentDescription = "New scenes", modifier = Modifier.size(18.dp))
                }
            }
        ) { playerIndex, laneTheme, laneModifier ->
            SpotDifferenceLane(
                playerIndex = playerIndex,
                isCompact = uiState.playerCount >= 3,
                laneTheme = laneTheme,
                state = playerStates[playerIndex],
                isLocked = uiState.isBoardLocked,
                onPlayTapPop = onPlayTapPop,
                onPlayGentleNudge = onPlayGentleNudge,
                onPlayerWon = {
                    if (uiState.winnerCelebration?.isVisible != true) {
                        onTriggerWinner(playerIndex, "Spot the Difference")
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
private fun SpotDifferenceLane(
    playerIndex: Int,
    isCompact: Boolean,
    laneTheme: PlayerLaneTheme,
    state: SpotPlayerState,
    isLocked: Boolean,
    onPlayTapPop: () -> Unit,
    onPlayGentleNudge: () -> Unit,
    onPlayerWon: () -> Unit,
    modifier: Modifier = Modifier
) {
    val laneAccent = laneTheme.accent
    val scene = state.currentScene

    LaunchedEffect(state.hintTick) {
        if (state.hintSpotId >= 0) {
            delay(2200L)
            state.hintSpotId = -1
        }
    }

    LaunchedEffect(state.foundSpotIds.size, state.sceneIdx) {
        if (!state.completed && state.foundSpotIds.size >= DIFFS_PER_SCENE) {
            delay(550L)
            state.completedTitles.add(scene.title)
            if (state.sceneIdx + 1 >= SCENES_TO_WIN) {
                state.completed = true
                onPlayerWon()
            } else {
                state.sceneIdx += 1
                state.foundSpotIds = emptySet()
                state.hintSpotId = -1
            }
        }
    }

    fun handleSceneTap(nx: Float, ny: Float) {
        if (isLocked || state.completed || state.foundSpotIds.size >= DIFFS_PER_SCENE) return
        val hit = scene.spots.firstOrNull { spot ->
            spot.id !in state.foundSpotIds && hypot(nx - spot.nx, ny - spot.ny) <= spot.hitRadius
        }
        if (hit != null) {
            state.foundSpotIds = state.foundSpotIds + hit.id
            state.totalFound += 1
            if (state.hintSpotId == hit.id) state.hintSpotId = -1
            onPlayTapPop()
        } else {
            onPlayGentleNudge()
        }
    }

    Column(
        modifier = modifier
            .fillMaxSize()
            .padding(if (isCompact) 6.dp else 10.dp),
        horizontalAlignment = Alignment.CenterHorizontally,
        verticalArrangement = Arrangement.spacedBy(if (isCompact) 6.dp else 8.dp)
    ) {
        // Scene Status Bar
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
                    text = "Scene ${state.sceneIdx + 1}/$SCENES_TO_WIN • ${scene.title}",
                    style = if (isCompact) MaterialTheme.typography.labelSmall else MaterialTheme.typography.labelLarge,
                    fontWeight = FontWeight.Bold,
                    color = laneAccent,
                    modifier = Modifier.padding(horizontal = 10.dp, vertical = 4.dp)
                )
            }
            Surface(
                shape = RoundedCornerShape(50),
                color = Color(0xFF10B981).copy(alpha = 0.16f),
                border = BorderStroke(1.dp, Color(0xFF10B981).copy(alpha = 0.55f))
            ) {
                Text(
                    text = "Found ${state.foundSpotIds.size}/$DIFFS_PER_SCENE",
                    style = if (isCompact) MaterialTheme.typography.labelSmall else MaterialTheme.typography.labelLarge,
                    fontWeight = FontWeight.ExtraBold,
                    color = Color(0xFF047857),
                    modifier = Modifier.padding(horizontal = 10.dp, vertical = 4.dp)
                )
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
                        Text("Eagle Eye Detective!", style = MaterialTheme.typography.titleMedium, fontWeight = FontWeight.Bold, textAlign = TextAlign.Center)
                        Text("Found all ${SCENES_TO_WIN * DIFFS_PER_SCENE} differences!", style = MaterialTheme.typography.labelLarge, color = MaterialTheme.colorScheme.onSurfaceVariant)
                    }
                }
            }
        } else {
            // Adaptive Dual Picture Panel: side-by-side when wide, stacked cleanly when narrow
            BoxWithConstraints(
                modifier = Modifier
                    .weight(1f)
                    .fillMaxWidth()
            ) {
                val sideBySide = maxWidth >= maxHeight * 1.05f
                if (sideBySide) {
                    Row(
                        modifier = Modifier.fillMaxSize(),
                        horizontalArrangement = Arrangement.spacedBy(8.dp)
                    ) {
                        SceneCanvasCard(
                            label = "A",
                            scene = scene,
                            isModified = false,
                            foundSpotIds = state.foundSpotIds,
                            hintSpotId = state.hintSpotId,
                            accent = laneAccent,
                            onTapNormalized = ::handleSceneTap,
                            modifier = Modifier
                                .weight(1f)
                                .fillMaxHeight()
                                .testTag("spot_panel_a_p$playerIndex")
                        )
                        SceneCanvasCard(
                            label = "B",
                            scene = scene,
                            isModified = true,
                            foundSpotIds = state.foundSpotIds,
                            hintSpotId = state.hintSpotId,
                            accent = laneAccent,
                            onTapNormalized = ::handleSceneTap,
                            modifier = Modifier
                                .weight(1f)
                                .fillMaxHeight()
                                .testTag("spot_panel_b_p$playerIndex")
                        )
                    }
                } else {
                    Column(
                        modifier = Modifier.fillMaxSize(),
                        verticalArrangement = Arrangement.spacedBy(6.dp)
                    ) {
                        SceneCanvasCard(
                            label = "A",
                            scene = scene,
                            isModified = false,
                            foundSpotIds = state.foundSpotIds,
                            hintSpotId = state.hintSpotId,
                            accent = laneAccent,
                            onTapNormalized = ::handleSceneTap,
                            modifier = Modifier
                                .fillMaxWidth()
                                .weight(1f)
                                .testTag("spot_panel_a_p$playerIndex")
                        )
                        SceneCanvasCard(
                            label = "B",
                            scene = scene,
                            isModified = true,
                            foundSpotIds = state.foundSpotIds,
                            hintSpotId = state.hintSpotId,
                            accent = laneAccent,
                            onTapNormalized = ::handleSceneTap,
                            modifier = Modifier
                                .fillMaxWidth()
                                .weight(1f)
                                .testTag("spot_panel_b_p$playerIndex")
                        )
                    }
                }
            }
        }
    }
}

@Composable
private fun SceneCanvasCard(
    label: String,
    scene: SpotSceneSpec,
    isModified: Boolean,
    foundSpotIds: Set<Int>,
    hintSpotId: Int,
    accent: Color,
    onTapNormalized: (Float, Float) -> Unit,
    modifier: Modifier = Modifier
) {
    Surface(
        shape = RoundedCornerShape(16.dp),
        border = BorderStroke(2.dp, accent.copy(alpha = 0.5f)),
        shadowElevation = 2.dp,
        modifier = modifier
    ) {
        Box(modifier = Modifier.fillMaxSize()) {
            Canvas(
                modifier = Modifier
                    .fillMaxSize()
                    .pointerInput(scene.id, foundSpotIds) {
                        detectTapGestures { offset ->
                            if (size.width > 0 && size.height > 0) {
                                onTapNormalized(offset.x / size.width, offset.y / size.height)
                            }
                        }
                    }
            ) {
                drawProceduralScene(scene = scene, isModified = isModified)

                // Draw emerald circles around every found difference on BOTH panels
                scene.spots.forEach { spot ->
                    val center = Offset(spot.nx * size.width, spot.ny * size.height)
                    val ringR = minOf(size.width, size.height) * 0.095f
                    if (spot.id in foundSpotIds) {
                        drawCircle(
                            color = Color(0xFF10B981).copy(alpha = 0.24f),
                            radius = ringR,
                            center = center
                        )
                        drawCircle(
                            color = Color(0xFF10B981),
                            radius = ringR,
                            center = center,
                            style = Stroke(width = 6f)
                        )
                    } else if (spot.id == hintSpotId) {
                        drawCircle(
                            color = Color(0xFFF59E0B).copy(alpha = 0.35f),
                            radius = ringR * 1.15f,
                            center = center
                        )
                        drawCircle(
                            color = Color(0xFFF59E0B),
                            radius = ringR * 1.15f,
                            center = center,
                            style = Stroke(width = 5f)
                        )
                    }
                }
            }

            // Corner Picture Label ("A" / "B")
            Surface(
                shape = RoundedCornerShape(bottomEnd = 10.dp),
                color = Color.Black.copy(alpha = 0.55f),
                modifier = Modifier.align(Alignment.TopStart)
            ) {
                Text(
                    text = label,
                    style = MaterialTheme.typography.labelMedium,
                    fontWeight = FontWeight.Black,
                    color = Color.White,
                    modifier = Modifier.padding(horizontal = 8.dp, vertical = 2.dp)
                )
            }
        }
    }
}

private fun DrawScope.drawProceduralScene(scene: SpotSceneSpec, isModified: Boolean) {
    val w = size.width
    val h = size.height

    // Sky gradient
    drawRect(
        brush = Brush.verticalGradient(listOf(scene.skyTop, scene.skyBottom)),
        size = Size(w, h)
    )
    // Ground band
    drawRect(
        color = scene.groundColor,
        topLeft = Offset(0f, h * 0.66f),
        size = Size(w, h * 0.34f)
    )

    when (scene.id) {
        0 -> drawSunnyPark(isModified)
        1 -> drawSpaceOutpost(isModified)
        2 -> drawCoralReef(isModified)
        3 -> drawCastleCourtyard(isModified)
        4 -> drawHarborLighthouse(isModified)
        else -> drawCampfireWoods(isModified)
    }
}

private fun DrawScope.drawSunnyPark(mod: Boolean) {
    val w = size.width
    val h = size.height
    // Spot 0: Sun (yellow vs bright orange + extra rays)
    val sunC = Offset(w * 0.17f, h * 0.18f)
    drawCircle(if (mod) Color(0xFFFB923C) else Color(0xFFFACC15), radius = minOf(w, h) * 0.09f, center = sunC)
    if (!mod) {
        for (i in 0 until 8) {
            val a = (i * 45.0 * PI / 180.0).toFloat()
            drawLine(
                Color(0xFFFACC15),
                Offset(sunC.x + cos(a) * minOf(w, h) * 0.105f, sunC.y + sin(a) * minOf(w, h) * 0.105f),
                Offset(sunC.x + cos(a) * minOf(w, h) * 0.145f, sunC.y + sin(a) * minOf(w, h) * 0.145f),
                strokeWidth = 4f,
                cap = StrokeCap.Round
            )
        }
    }
    // Cloud (same)
    drawCircle(Color.White, radius = w * 0.06f, center = Offset(w * 0.48f, h * 0.17f))
    drawCircle(Color.White, radius = w * 0.075f, center = Offset(w * 0.54f, h * 0.16f))
    drawCircle(Color.White, radius = w * 0.055f, center = Offset(w * 0.60f, h * 0.18f))

    // Spot 1: Kite (purple vs missing/pink)
    val kx = w * 0.78f
    val ky = h * 0.24f
    val kitePath = Path().apply {
        moveTo(kx, ky - h * 0.10f)
        lineTo(kx + w * 0.065f, ky)
        lineTo(kx, ky + h * 0.10f)
        lineTo(kx - w * 0.065f, ky)
        close()
    }
    drawPath(kitePath, color = if (mod) Color(0xFFEC4899) else Color(0xFF8B5CF6))
    drawLine(Color(0xFF475569), Offset(kx, ky + h * 0.10f), Offset(kx - w * 0.07f, ky + h * 0.28f), strokeWidth = 3f)

    // Tree + Spot 2: Red Apple on canopy (present vs missing)
    drawRect(Color(0xFF78350F), topLeft = Offset(w * 0.20f, h * 0.52f), size = Size(w * 0.08f, h * 0.22f))
    drawCircle(Color(0xFF15803D), radius = minOf(w, h) * 0.15f, center = Offset(w * 0.24f, h * 0.45f))
    if (!mod) {
        drawCircle(Color(0xFFEF4444), radius = minOf(w, h) * 0.036f, center = Offset(w * 0.24f, h * 0.50f))
    }

    // Pond + Spot 3: Yellow duck (present vs blue fish/missing)
    drawOval(Color(0xFF38BDF8), topLeft = Offset(w * 0.56f, h * 0.68f), size = Size(w * 0.34f, h * 0.22f))
    if (!mod) {
        drawCircle(Color(0xFFFACC15), radius = minOf(w, h) * 0.048f, center = Offset(w * 0.72f, h * 0.75f))
        drawCircle(Color(0xFFFACC15), radius = minOf(w, h) * 0.032f, center = Offset(w * 0.76f, h * 0.71f))
    }

    // Spot 4: Red flower vs Blue flower
    drawLine(Color(0xFF15803D), Offset(w * 0.44f, h * 0.80f), Offset(w * 0.44f, h * 0.92f), strokeWidth = 5f)
    drawCircle(if (mod) Color(0xFF2563EB) else Color(0xFFEF4444), radius = minOf(w, h) * 0.048f, center = Offset(w * 0.44f, h * 0.80f))
    drawCircle(Color(0xFFFDE047), radius = minOf(w, h) * 0.02f, center = Offset(w * 0.44f, h * 0.80f))
}

private fun DrawScope.drawSpaceOutpost(mod: Boolean) {
    val w = size.width
    val h = size.height
    // Spot 0: Planet Ring (ring present vs no ring)
    val pc = Offset(w * 0.20f, h * 0.22f)
    drawCircle(Color(0xFFF97316), radius = minOf(w, h) * 0.09f, center = pc)
    if (!mod) {
        drawOval(
            Color(0xFFFDE047),
            topLeft = Offset(pc.x - minOf(w, h) * 0.16f, pc.y - minOf(w, h) * 0.035f),
            size = Size(minOf(w, h) * 0.32f, minOf(w, h) * 0.07f),
            style = Stroke(width = 5f)
        )
    }
    // Spot 1: Gold Star (present vs missing)
    if (!mod) {
        drawCircle(Color(0xFFFACC15), radius = minOf(w, h) * 0.052f, center = Offset(w * 0.82f, h * 0.18f))
    }
    // Rocket + Spot 2: Rocket Window color (cyan vs lime)
    drawRoundRect(
        color = Color(0xFFF8FAFC),
        topLeft = Offset(w * 0.43f, h * 0.28f),
        size = Size(w * 0.14f, h * 0.36f),
        cornerRadius = CornerRadius(32f, 32f)
    )
    drawCircle(if (mod) Color(0xFF22C55E) else Color(0xFF38BDF8), radius = minOf(w, h) * 0.05f, center = Offset(w * 0.50f, h * 0.44f))
    // Rocket nose cone
    val nose = Path().apply {
        moveTo(w * 0.50f, h * 0.16f)
        lineTo(w * 0.57f, h * 0.30f)
        lineTo(w * 0.43f, h * 0.30f)
        close()
    }
    drawPath(nose, Color(0xFFEF4444))

    // Spot 3: Moon Crater (present vs missing)
    if (!mod) {
        drawOval(Color(0xFF334155), topLeft = Offset(w * 0.18f, h * 0.74f), size = Size(w * 0.16f, h * 0.09f))
    }
    // Rover + Spot 4: Rover antenna dish (red vs absent)
    drawRoundRect(Color(0xFFE2E8F0), topLeft = Offset(w * 0.70f, h * 0.74f), size = Size(w * 0.16f, h * 0.10f), cornerRadius = CornerRadius(12f, 12f))
    drawCircle(Color(0xFF0F172A), radius = minOf(w, h) * 0.036f, center = Offset(w * 0.73f, h * 0.86f))
    drawCircle(Color(0xFF0F172A), radius = minOf(w, h) * 0.036f, center = Offset(w * 0.83f, h * 0.86f))
    if (!mod) {
        drawLine(Color.White, Offset(w * 0.78f, h * 0.74f), Offset(w * 0.78f, h * 0.65f), strokeWidth = 4f)
        drawCircle(Color(0xFFEF4444), radius = minOf(w, h) * 0.032f, center = Offset(w * 0.78f, h * 0.64f))
    }
}

private fun DrawScope.drawCoralReef(mod: Boolean) {
    val w = size.width
    val h = size.height
    // Spot 0: Rising bubbles (3 bubbles vs none)
    if (!mod) {
        drawCircle(Color.White.copy(alpha = 0.75f), radius = minOf(w, h) * 0.035f, center = Offset(w * 0.22f, h * 0.20f), style = Stroke(4f))
        drawCircle(Color.White.copy(alpha = 0.75f), radius = minOf(w, h) * 0.025f, center = Offset(w * 0.26f, h * 0.14f), style = Stroke(3f))
    }
    // Submarine + Spot 1: Submarine light/window color
    drawOval(Color(0xFFFACC15), topLeft = Offset(w * 0.34f, h * 0.26f), size = Size(w * 0.34f, h * 0.18f))
    drawCircle(if (mod) Color(0xFFEC4899) else Color(0xFF38BDF8), radius = minOf(w, h) * 0.048f, center = Offset(w * 0.54f, h * 0.34f))
    drawCircle(Color(0xFF38BDF8), radius = minOf(w, h) * 0.036f, center = Offset(w * 0.43f, h * 0.34f))

    // Spot 2: Striped fish (orange vs purple)
    drawOval(if (mod) Color(0xFF8B5CF6) else Color(0xFFF97316), topLeft = Offset(w * 0.74f, h * 0.42f), size = Size(w * 0.15f, h * 0.11f))
    // Spot 3: Sea Star (present vs missing)
    if (!mod) {
        drawCircle(Color(0xFFEF4444), radius = minOf(w, h) * 0.055f, center = Offset(w * 0.24f, h * 0.80f))
    }
    // Treasure chest + Spot 4: Gold gem on top
    drawRoundRect(Color(0xFF92400E), topLeft = Offset(w * 0.65f, h * 0.74f), size = Size(w * 0.18f, h * 0.13f), cornerRadius = CornerRadius(10f, 10f))
    if (!mod) {
        drawCircle(Color(0xFF22C55E), radius = minOf(w, h) * 0.038f, center = Offset(w * 0.74f, h * 0.78f))
    }
}

private fun DrawScope.drawCastleCourtyard(mod: Boolean) {
    val w = size.width
    val h = size.height
    // Castle body
    drawRect(Color(0xFFCBD5E1), topLeft = Offset(w * 0.24f, h * 0.32f), size = Size(w * 0.52f, h * 0.44f))
    drawRect(Color(0xFF94A3B8), topLeft = Offset(w * 0.20f, h * 0.24f), size = Size(w * 0.16f, h * 0.52f))
    drawRect(Color(0xFF94A3B8), topLeft = Offset(w * 0.64f, h * 0.24f), size = Size(w * 0.16f, h * 0.52f))

    // Spot 0: Left Tower Flag (red vs yellow)
    drawLine(Color(0xFF334155), Offset(w * 0.28f, h * 0.24f), Offset(w * 0.28f, h * 0.12f), strokeWidth = 4f)
    val flag = Path().apply {
        moveTo(w * 0.28f, h * 0.12f)
        lineTo(w * 0.39f, h * 0.16f)
        lineTo(w * 0.28f, h * 0.20f)
        close()
    }
    drawPath(flag, if (mod) Color(0xFFFACC15) else Color(0xFFEF4444))

    // Spot 1: Flying bird (present vs missing)
    if (!mod) {
        drawLine(Color(0xFF1E293B), Offset(w * 0.71f, h * 0.20f), Offset(w * 0.76f, h * 0.17f), strokeWidth = 5f, cap = StrokeCap.Round)
        drawLine(Color(0xFF1E293B), Offset(w * 0.76f, h * 0.17f), Offset(w * 0.81f, h * 0.20f), strokeWidth = 5f, cap = StrokeCap.Round)
    }

    // Spot 2: Center Window (gold glow vs dark navy)
    drawRoundRect(
        color = if (mod) Color(0xFF1E293B) else Color(0xFFFDE047),
        topLeft = Offset(w * 0.45f, h * 0.37f),
        size = Size(w * 0.10f, h * 0.12f),
        cornerRadius = CornerRadius(24f, 24f)
    )

    // Door + Spot 3: Shield emblem on gate (present vs missing)
    drawRoundRect(Color(0xFF78350F), topLeft = Offset(w * 0.42f, h * 0.58f), size = Size(w * 0.16f, h * 0.18f), cornerRadius = CornerRadius(30f, 30f))
    if (!mod) {
        drawCircle(Color(0xFF38BDF8), radius = minOf(w, h) * 0.042f, center = Offset(w * 0.50f, h * 0.68f))
    }

    // Spot 4: Garden flower bush on right (present vs missing)
    if (!mod) {
        drawCircle(Color(0xFF15803D), radius = minOf(w, h) * 0.07f, center = Offset(w * 0.82f, h * 0.76f))
        drawCircle(Color(0xFFEC4899), radius = minOf(w, h) * 0.025f, center = Offset(w * 0.82f, h * 0.74f))
    }
}

private fun DrawScope.drawHarborLighthouse(mod: Boolean) {
    val w = size.width
    val h = size.height
    // Spot 0: Cloud puff (present vs missing)
    if (!mod) {
        drawCircle(Color.White, radius = w * 0.065f, center = Offset(w * 0.22f, h * 0.18f))
        drawCircle(Color.White, radius = w * 0.05f, center = Offset(w * 0.28f, h * 0.19f))
    }
    // Lighthouse Tower
    drawRect(Color.White, topLeft = Offset(w * 0.68f, h * 0.26f), size = Size(w * 0.12f, h * 0.46f))
    // Spot 1: Beacon glow (bright yellow vs off/gray)
    drawCircle(if (mod) Color(0xFF94A3B8) else Color(0xFFFACC15), radius = minOf(w, h) * 0.055f, center = Offset(w * 0.74f, h * 0.22f))
    // Spot 2: Red lighthouse stripe (red vs blue)
    drawRect(
        color = if (mod) Color(0xFF2563EB) else Color(0xFFEF4444),
        topLeft = Offset(w * 0.68f, h * 0.44f),
        size = Size(w * 0.12f, h * 0.09f)
    )
    // Sailboat + Spot 3: Sail color (coral vs emerald)
    drawRect(Color(0xFF78350F), topLeft = Offset(w * 0.20f, h * 0.69f), size = Size(w * 0.22f, h * 0.07f))
    val sail = Path().apply {
        moveTo(w * 0.30f, h * 0.48f)
        lineTo(w * 0.41f, h * 0.68f)
        lineTo(w * 0.22f, h * 0.68f)
        close()
    }
    drawPath(sail, if (mod) Color(0xFF10B981) else Color(0xFFF97316))
    // Spot 4: Red buoy bobbing in water (present vs missing)
    if (!mod) {
        drawCircle(Color(0xFFEF4444), radius = minOf(w, h) * 0.048f, center = Offset(w * 0.54f, h * 0.82f))
    }
}

private fun DrawScope.drawCampfireWoods(mod: Boolean) {
    val w = size.width
    val h = size.height
    // Spot 0: Moon (yellow crescent vs pale cyan full)
    drawCircle(if (mod) Color(0xFFBAE6FD) else Color(0xFFFDE047), radius = minOf(w, h) * 0.078f, center = Offset(w * 0.20f, h * 0.18f))
    if (!mod) {
        drawCircle(sceneSkyDark(), radius = minOf(w, h) * 0.065f, center = Offset(w * 0.23f, h * 0.16f))
    }
    // Pine Tree + Spot 1: Gold star on pine top (present vs missing)
    val tree = Path().apply {
        moveTo(w * 0.80f, h * 0.28f)
        lineTo(w * 0.92f, h * 0.66f)
        lineTo(w * 0.68f, h * 0.66f)
        close()
    }
    drawPath(tree, Color(0xFF14532D))
    if (!mod) {
        drawCircle(Color(0xFFFACC15), radius = minOf(w, h) * 0.042f, center = Offset(w * 0.80f, h * 0.26f))
    }
    // Tent + Spot 2: Tent color (orange vs teal)
    val tent = Path().apply {
        moveTo(w * 0.28f, h * 0.46f)
        lineTo(w * 0.44f, h * 0.72f)
        lineTo(w * 0.12f, h * 0.72f)
        close()
    }
    drawPath(tent, if (mod) Color(0xFF14B8A6) else Color(0xFFF97316))
    // Campfire + Spot 3: Bright flame (orange vs missing flame)
    drawRect(Color(0xFF78350F), topLeft = Offset(w * 0.50f, h * 0.73f), size = Size(w * 0.12f, h * 0.05f))
    if (!mod) {
        drawCircle(Color(0xFFEF4444), radius = minOf(w, h) * 0.052f, center = Offset(w * 0.56f, h * 0.67f))
        drawCircle(Color(0xFFFACC15), radius = minOf(w, h) * 0.03f, center = Offset(w * 0.56f, h * 0.68f))
    }
    // Spot 4: Glowing lantern on right (present vs missing)
    if (!mod) {
        drawRoundRect(Color(0xFFFDE047), topLeft = Offset(w * 0.76f, h * 0.71f), size = Size(w * 0.08f, h * 0.11f), cornerRadius = CornerRadius(10f, 10f))
    }
}

private fun sceneSkyDark(): Color = Color(0xFF312E81)

private fun renderSpotScoreBitmap(
    playerName: String,
    state: SpotPlayerState,
    accentColor: Color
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
    c.drawText("Spot the Difference", 56f, 88f, titlePaint)
    titlePaint.textSize = 24f
    titlePaint.isFakeBoldText = false
    c.drawText("$playerName • ${state.totalFound}/${SCENES_TO_WIN * DIFFS_PER_SCENE} Differences Found", 56f, 134f, titlePaint)

    val rowBg = AndroidPaint(AndroidPaint.ANTI_ALIAS_FLAG).apply { color = AndroidColor.parseColor("#DCFCE7") }
    val rowText = AndroidPaint(AndroidPaint.ANTI_ALIAS_FLAG).apply {
        color = AndroidColor.parseColor("#065F46")
        textSize = 28f
        isFakeBoldText = true
    }
    var y = 235f
    state.completedTitles.forEach { title ->
        c.drawRoundRect(AndroidRectF(48f, y - 38f, 592f, y + 20f), 18f, 18f, rowBg)
        c.drawText("✓  $title (5/5 Spotted)", 72f, y, rowText)
        y += 82f
    }
    return bmp
}
