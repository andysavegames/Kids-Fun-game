package com.example.game.scratchreveal

import android.graphics.Bitmap
import android.graphics.Canvas as AndroidCanvas
import android.graphics.Color as AndroidColor
import android.graphics.LinearGradient
import android.graphics.Paint as AndroidPaint
import android.graphics.Path as AndroidPath
import android.graphics.PorterDuff
import android.graphics.PorterDuffXfermode
import android.graphics.Rect
import android.graphics.RectF
import android.graphics.Shader
import androidx.activity.compose.BackHandler
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.gestures.awaitEachGesture
import androidx.compose.foundation.gestures.awaitFirstDown
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.aspectRatio
import androidx.compose.foundation.layout.fillMaxHeight
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.AutoAwesome
import androidx.compose.material.icons.rounded.AutoFixHigh
import androidx.compose.material.icons.rounded.DeleteOutline
import androidx.compose.material.icons.rounded.Palette
import androidx.compose.material.icons.rounded.RestartAlt
import androidx.compose.material.icons.rounded.SaveAlt
import androidx.compose.material.icons.rounded.Visibility
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.FilledTonalButton
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.DisposableEffect
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableStateListOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberUpdatedState
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.drawscope.drawIntoCanvas
import androidx.compose.ui.graphics.nativeCanvas
import androidx.compose.ui.input.pointer.pointerInput
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.example.multiplayer.MultiplayerSplitStage
import com.example.ui.components.WinnerCelebrationOverlay
import com.example.ui.theme.LocalIsDarkStudio
import com.example.ui.theme.PlayerLaneTheme
import com.example.viewmodel.DrawableUiState
import kotlin.math.cos
import kotlin.math.hypot
import kotlin.math.roundToInt
import kotlin.math.sin

private const val SCRATCH_BMP_SIZE = 600
private const val COVERAGE_GRID = 24

private enum class ScratchScene(val title: String) {
    BUTTERFLY("Butterfly Garden"),
    ROCKET("Space Rocket"),
    DINO("Happy Dino"),
    WHALE("Ocean Whale"),
    CASTLE("Magic Castle"),
    TROPHY("Golden Star")
}

private enum class FoilTheme(
    val label: String,
    val startHex: String,
    val midHex: String,
    val endHex: String,
    val sparkleHex: String
) {
    GALAXY("Galaxy Foil", "#312E81", "#6D28D9", "#1E1B4B", "#E9D5FF"),
    GOLD("Gold Foil", "#B45309", "#F59E0B", "#78350F", "#FEF3C7"),
    NEON("Midnight Foil", "#0F172A", "#0E7490", "#1E293B", "#67E8F9")
}

private enum class ScratchCoinSize(val label: String, val radiusPx: Float) {
    SMALL("S", 30f),
    MEDIUM("M", 46f),
    LARGE("L", 64f);

    fun next(): ScratchCoinSize = when (this) {
        SMALL -> MEDIUM
        MEDIUM -> LARGE
        LARGE -> SMALL
    }
}

private class ScratchLaneSurface {
    val foilBitmap: Bitmap = Bitmap.createBitmap(SCRATCH_BMP_SIZE, SCRATCH_BMP_SIZE, Bitmap.Config.ARGB_8888)
    private val foilCanvas = AndroidCanvas(foilBitmap)
    private val clearPaint = AndroidPaint(AndroidPaint.ANTI_ALIAS_FLAG).apply {
        xfermode = PorterDuffXfermode(PorterDuff.Mode.CLEAR)
        style = AndroidPaint.Style.STROKE
        strokeCap = AndroidPaint.Cap.ROUND
        strokeJoin = AndroidPaint.Join.ROUND
    }
    private val clearDotPaint = AndroidPaint(AndroidPaint.ANTI_ALIAS_FLAG).apply {
        xfermode = PorterDuffXfermode(PorterDuff.Mode.CLEAR)
        style = AndroidPaint.Style.FILL
    }
    private val scratchedGrid = BooleanArray(COVERAGE_GRID * COVERAGE_GRID)
    private var scratchedCount = 0

    fun resetFoil(theme: FoilTheme) {
        scratchedGrid.fill(false)
        scratchedCount = 0
        paintMetallicFoil(foilCanvas, SCRATCH_BMP_SIZE, theme)
    }

    fun clearAllFoil() {
        foilCanvas.drawColor(AndroidColor.TRANSPARENT, PorterDuff.Mode.CLEAR)
        scratchedGrid.fill(true)
        scratchedCount = scratchedGrid.size
    }

    fun scratchSegment(x1Norm: Float, y1Norm: Float, x2Norm: Float, y2Norm: Float, radiusPx: Float): Int {
        val x1 = x1Norm.coerceIn(0f, 1f) * SCRATCH_BMP_SIZE
        val y1 = y1Norm.coerceIn(0f, 1f) * SCRATCH_BMP_SIZE
        val x2 = x2Norm.coerceIn(0f, 1f) * SCRATCH_BMP_SIZE
        val y2 = y2Norm.coerceIn(0f, 1f) * SCRATCH_BMP_SIZE

        clearPaint.strokeWidth = radiusPx * 2f
        foilCanvas.drawLine(x1, y1, x2, y2, clearPaint)
        foilCanvas.drawCircle(x2, y2, radiusPx, clearDotPaint)

        // Update 24x24 coverage grid along segment
        val steps = (hypot(x2 - x1, y2 - y1) / (radiusPx * 0.45f)).toInt().coerceIn(1, 20)
        val cellRadius = ((radiusPx / SCRATCH_BMP_SIZE) * COVERAGE_GRID).roundToInt().coerceAtLeast(1)
        for (s in 0..steps) {
            val t = s.toFloat() / steps
            val px = x1 + (x2 - x1) * t
            val py = y1 + (y2 - y1) * t
            val gx = ((px / SCRATCH_BMP_SIZE) * COVERAGE_GRID).toInt().coerceIn(0, COVERAGE_GRID - 1)
            val gy = ((py / SCRATCH_BMP_SIZE) * COVERAGE_GRID).toInt().coerceIn(0, COVERAGE_GRID - 1)
            for (dy in -cellRadius..cellRadius) {
                for (dx in -cellRadius..cellRadius) {
                    if (dx * dx + dy * dy <= cellRadius * cellRadius) {
                        val nx = gx + dx
                        val ny = gy + dy
                        if (nx in 0 until COVERAGE_GRID && ny in 0 until COVERAGE_GRID) {
                            val idx = ny * COVERAGE_GRID + nx
                            if (!scratchedGrid[idx]) {
                                scratchedGrid[idx] = true
                                scratchedCount++
                            }
                        }
                    }
                }
            }
        }
        return ((scratchedCount * 100f) / scratchedGrid.size).toInt().coerceIn(0, 100)
    }

    fun composeSnapshot(hiddenArt: Bitmap): Bitmap {
        val out = Bitmap.createBitmap(SCRATCH_BMP_SIZE, SCRATCH_BMP_SIZE, Bitmap.Config.ARGB_8888)
        val c = AndroidCanvas(out)
        val r = Rect(0, 0, SCRATCH_BMP_SIZE, SCRATCH_BMP_SIZE)
        if (!hiddenArt.isRecycled) c.drawBitmap(hiddenArt, r, r, null)
        if (!foilBitmap.isRecycled) c.drawBitmap(foilBitmap, r, r, null)
        return out
    }

    fun recycle() {
        if (!foilBitmap.isRecycled) foilBitmap.recycle()
    }
}

private data class ScratchLaneUiState(
    val revision: Int = 0,
    val revealedPercent: Int = 0,
    val coinSize: ScratchCoinSize = ScratchCoinSize.MEDIUM,
    val isRevealed: Boolean = false
)

/**
 * Game 11: Scratch & Reveal Magic (Art & Puzzle — Full 1P and 2P–4P Vertical Split-Screen).
 * Students rub metallic cosmic foil off their card to uncover hidden rainbow illustrations underneath!
 */
@Composable
fun ScratchRevealStageScreen(
    uiState: DrawableUiState,
    onNavigateBack: () -> Unit,
    onPlayerCountChange: (Int) -> Unit,
    onEditPlayerName: (Int) -> Unit,
    onTimerClick: () -> Unit,
    onPlayTapPop: () -> Unit,
    onTriggerWinner: (playerIndex: Int, title: String) -> Unit,
    onSaveArtworks: (title: String, bitmaps: List<Bitmap>) -> Unit,
    onDismissWinnerCelebration: () -> Unit,
    onRegisterSnapshotProvider: ((() -> List<Bitmap>)?) -> Unit,
    onRegisterProgressProvider: ((() -> List<Int>)?) -> Unit
) {
    BackHandler(onBack = onNavigateBack)

    var sceneIndex by remember { mutableIntStateOf(0) }
    var foilIndex by remember { mutableIntStateOf(0) }
    val scene = ScratchScene.entries[sceneIndex % ScratchScene.entries.size]
    val foilTheme = FoilTheme.entries[foilIndex % FoilTheme.entries.size]

    val hiddenArtBitmap = remember(scene) {
        renderHiddenIllustration(scene, SCRATCH_BMP_SIZE)
    }

    val surfaces = remember { List(4) { ScratchLaneSurface() } }
    val laneStates = remember {
        mutableStateListOf(
            ScratchLaneUiState(),
            ScratchLaneUiState(),
            ScratchLaneUiState(),
            ScratchLaneUiState()
        )
    }

    fun resetAllCards(theme: FoilTheme = foilTheme) {
        for (i in 0 until 4) {
            surfaces[i].resetFoil(theme)
            laneStates[i] = laneStates[i].copy(
                revision = laneStates[i].revision + 1,
                revealedPercent = 0,
                isRevealed = false
            )
        }
        onDismissWinnerCelebration()
    }

    LaunchedEffect(scene, foilTheme) {
        resetAllCards(foilTheme)
    }

    DisposableEffect(Unit) {
        onDispose {
            surfaces.forEach { it.recycle() }
        }
    }

    DisposableEffect(hiddenArtBitmap) {
        onDispose {
            if (!hiddenArtBitmap.isRecycled) hiddenArtBitmap.recycle()
        }
    }

    DisposableEffect(scene, uiState.playerCount, hiddenArtBitmap) {
        onRegisterSnapshotProvider {
            (0 until uiState.playerCount).map { idx ->
                surfaces[idx].composeSnapshot(hiddenArtBitmap)
            }
        }
        onRegisterProgressProvider {
            (0 until uiState.playerCount).map { idx -> laneStates[idx].revealedPercent }
        }
        onDispose {
            onRegisterSnapshotProvider(null)
            onRegisterProgressProvider(null)
        }
    }

    Box(modifier = Modifier.fillMaxSize()) {
        MultiplayerSplitStage(
            game = uiState.activeGame,
            sessionSubtitle = "${scene.title} • Rub foil to reveal hidden art!",
            playerCount = uiState.playerCount,
            playerNames = uiState.playerNames,
            timerRemainingSeconds = uiState.timerRemainingSeconds,
            isTimerRunning = uiState.isTimerRunning,
            isBoardLocked = uiState.isBoardLocked,
            onPlayerCountChange = onPlayerCountChange,
            onEditPlayerName = onEditPlayerName,
            onTimerClick = onTimerClick,
            onNavigateBack = onNavigateBack,
            teacherActions = {
                FilledTonalButton(
                    onClick = { sceneIndex = (sceneIndex + 1) % ScratchScene.entries.size },
                    modifier = Modifier.testTag("scratch_scene_button")
                ) {
                    Icon(imageVector = Icons.Rounded.AutoAwesome, contentDescription = null, modifier = Modifier.size(16.dp))
                    Spacer(modifier = Modifier.width(4.dp))
                    Text(scene.title)
                }

                FilledTonalButton(
                    onClick = { foilIndex = (foilIndex + 1) % FoilTheme.entries.size },
                    modifier = Modifier.testTag("scratch_foil_button")
                ) {
                    Icon(imageVector = Icons.Rounded.Palette, contentDescription = null, modifier = Modifier.size(16.dp))
                    Spacer(modifier = Modifier.width(4.dp))
                    Text(foilTheme.label)
                }

                Button(
                    onClick = {
                        val bitmaps = (0 until uiState.playerCount).map { idx ->
                            surfaces[idx].composeSnapshot(hiddenArtBitmap)
                        }
                        onSaveArtworks("Scratch Magic — ${scene.title}", bitmaps)
                    },
                    colors = ButtonDefaults.buttonColors(
                        containerColor = MaterialTheme.colorScheme.tertiary,
                        contentColor = MaterialTheme.colorScheme.onTertiary
                    ),
                    modifier = Modifier.testTag("scratch_save_button")
                ) {
                    Icon(imageVector = Icons.Rounded.SaveAlt, contentDescription = null, modifier = Modifier.size(17.dp))
                    Spacer(modifier = Modifier.width(4.dp))
                    Text("Save")
                }

                IconButton(
                    onClick = { resetAllCards() },
                    modifier = Modifier.testTag("scratch_reset_all")
                ) {
                    Icon(
                        imageVector = Icons.Rounded.RestartAlt,
                        contentDescription = "Reset All",
                        tint = MaterialTheme.colorScheme.error
                    )
                }
            }
        ) { playerIndex, laneTheme, laneModifier ->
            val state = laneStates[playerIndex]
            ScratchRevealLane(
                playerIndex = playerIndex,
                isSinglePlayer = uiState.playerCount == 1,
                laneTheme = laneTheme,
                hiddenArt = hiddenArtBitmap,
                surface = surfaces[playerIndex],
                state = state,
                isBoardLocked = uiState.isBoardLocked,
                onScratch = { x1, y1, x2, y2 ->
                    val cur = laneStates[playerIndex]
                    if (cur.isRevealed) return@ScratchRevealLane
                    val pct = surfaces[playerIndex].scratchSegment(x1, y1, x2, y2, cur.coinSize.radiusPx)
                    if (pct >= 84) {
                        surfaces[playerIndex].clearAllFoil()
                        laneStates[playerIndex] = cur.copy(
                            revision = cur.revision + 1,
                            revealedPercent = 100,
                            isRevealed = true
                        )
                        onPlayTapPop()
                        onTriggerWinner(playerIndex, "Scratch & Reveal: ${scene.title}")
                    } else {
                        laneStates[playerIndex] = cur.copy(
                            revision = cur.revision + 1,
                            revealedPercent = pct
                        )
                    }
                },
                onCycleCoinSize = {
                    val cur = laneStates[playerIndex]
                    laneStates[playerIndex] = cur.copy(coinSize = cur.coinSize.next())
                },
                onRevealInstant = {
                    val cur = laneStates[playerIndex]
                    surfaces[playerIndex].clearAllFoil()
                    laneStates[playerIndex] = cur.copy(
                        revision = cur.revision + 1,
                        revealedPercent = 100,
                        isRevealed = true
                    )
                    onPlayTapPop()
                },
                onResetLane = {
                    surfaces[playerIndex].resetFoil(foilTheme)
                    laneStates[playerIndex] = laneStates[playerIndex].copy(
                        revision = laneStates[playerIndex].revision + 1,
                        revealedPercent = 0,
                        isRevealed = false
                    )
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
                    sceneIndex = (sceneIndex + 1) % ScratchScene.entries.size
                }
            )
        }
    }
}

@Composable
private fun ScratchRevealLane(
    playerIndex: Int,
    isSinglePlayer: Boolean,
    laneTheme: PlayerLaneTheme,
    hiddenArt: Bitmap,
    surface: ScratchLaneSurface,
    state: ScratchLaneUiState,
    isBoardLocked: Boolean,
    onScratch: (Float, Float, Float, Float) -> Unit,
    onCycleCoinSize: () -> Unit,
    onRevealInstant: () -> Unit,
    onResetLane: () -> Unit,
    modifier: Modifier = Modifier
) {
    val isDark = LocalIsDarkStudio.current
    val currentScratch by rememberUpdatedState(onScratch)
    val currentLocked by rememberUpdatedState(isBoardLocked)
    val bitmapPaint = remember { AndroidPaint(AndroidPaint.ANTI_ALIAS_FLAG or AndroidPaint.FILTER_BITMAP_FLAG) }
    var sparklePos by remember { mutableStateOf<Offset?>(null) }

    Column(
        modifier = modifier
            .fillMaxSize()
            .background(if (isSinglePlayer) MaterialTheme.colorScheme.background else laneTheme.surfaceTint(isDark))
            .padding(if (isSinglePlayer) 8.dp else 4.dp),
        horizontalAlignment = Alignment.CenterHorizontally,
        verticalArrangement = Arrangement.spacedBy(5.dp)
    ) {
        Box(
            modifier = Modifier
                .fillMaxWidth()
                .weight(1f),
            contentAlignment = Alignment.Center
        ) {
            Canvas(
                modifier = Modifier
                    .fillMaxHeight()
                    .aspectRatio(1f, matchHeightConstraintsFirst = true)
                    .clip(RoundedCornerShape(16.dp))
                    .border(2.dp, laneTheme.accent.copy(alpha = 0.5f), RoundedCornerShape(16.dp))
                    .pointerInput(playerIndex, state.coinSize) {
                        awaitEachGesture {
                            val down = awaitFirstDown(requireUnconsumed = false)
                            if (currentLocked) return@awaitEachGesture
                            if (size.width <= 0 || size.height <= 0) return@awaitEachGesture

                            var lastNormX = (down.position.x / size.width).coerceIn(0f, 1f)
                            var lastNormY = (down.position.y / size.height).coerceIn(0f, 1f)
                            sparklePos = down.position
                            currentScratch(lastNormX, lastNormY, lastNormX, lastNormY)
                            down.consume()

                            while (true) {
                                val event = awaitPointerEvent()
                                val active = event.changes.firstOrNull { it.id == down.id } ?: break
                                if (!active.pressed) break
                                val nx = (active.position.x / size.width).coerceIn(0f, 1f)
                                val ny = (active.position.y / size.height).coerceIn(0f, 1f)
                                sparklePos = active.position
                                currentScratch(lastNormX, lastNormY, nx, ny)
                                lastNormX = nx
                                lastNormY = ny
                                active.consume()
                            }
                            sparklePos = null
                        }
                    }
                    .testTag("scratch_canvas_$playerIndex")
            ) {
                @Suppress("UNUSED_VARIABLE")
                val trigger = state.revision
                val src = Rect(0, 0, SCRATCH_BMP_SIZE, SCRATCH_BMP_SIZE)
                val dst = Rect(0, 0, size.width.roundToInt(), size.height.roundToInt())

                drawIntoCanvas { canvas ->
                    if (!hiddenArt.isRecycled) {
                        canvas.nativeCanvas.drawBitmap(hiddenArt, src, dst, bitmapPaint)
                    }
                    if (!surface.foilBitmap.isRecycled) {
                        canvas.nativeCanvas.drawBitmap(surface.foilBitmap, src, dst, bitmapPaint)
                    }
                }

                // Bright magic sparkle ring while scratching
                sparklePos?.let { sp ->
                    drawCircle(
                        color = Color(0xFFFEF08A).copy(alpha = 0.65f),
                        radius = 20.dp.toPx(),
                        center = sp
                    )
                    drawCircle(
                        color = Color.White,
                        radius = 8.dp.toPx(),
                        center = sp
                    )
                }
            }

            // Live Revealed % Badge
            Surface(
                shape = RoundedCornerShape(50),
                color = MaterialTheme.colorScheme.surface.copy(alpha = 0.94f),
                shadowElevation = 2.dp,
                border = BorderStroke(1.dp, laneTheme.accent.copy(alpha = 0.5f)),
                modifier = Modifier
                    .align(Alignment.TopEnd)
                    .padding(5.dp)
            ) {
                Text(
                    text = if (state.isRevealed) "100%!" else "${state.revealedPercent}%",
                    fontSize = 11.sp,
                    fontWeight = FontWeight.ExtraBold,
                    color = if (state.isRevealed) Color(0xFF16A34A) else laneTheme.accent,
                    modifier = Modifier.padding(horizontal = 8.dp, vertical = 3.dp)
                )
            }
        }

        // Compact Controls Row: Coin Size (S/M/L), Quick Reveal, Re-coat Foil
        Surface(
            shape = RoundedCornerShape(14.dp),
            color = MaterialTheme.colorScheme.surface,
            border = BorderStroke(1.dp, MaterialTheme.colorScheme.outlineVariant),
            modifier = Modifier.fillMaxWidth()
        ) {
            Row(
                modifier = Modifier
                    .fillMaxWidth()
                    .padding(horizontal = 8.dp, vertical = 4.dp),
                verticalAlignment = Alignment.CenterVertically,
                horizontalArrangement = Arrangement.SpaceEvenly
            ) {
                Surface(
                    shape = RoundedCornerShape(10.dp),
                    color = laneTheme.accent.copy(alpha = 0.14f),
                    border = BorderStroke(1.dp, laneTheme.accent.copy(alpha = 0.5f)),
                    modifier = Modifier
                        .clip(RoundedCornerShape(10.dp))
                        .clickable(enabled = !isBoardLocked, onClick = onCycleCoinSize)
                        .testTag("scratch_${playerIndex}_coin_size")
                ) {
                    Row(
                        modifier = Modifier.padding(horizontal = 9.dp, vertical = 5.dp),
                        verticalAlignment = Alignment.CenterVertically,
                        horizontalArrangement = Arrangement.spacedBy(4.dp)
                    ) {
                        Icon(
                            imageVector = Icons.Rounded.AutoFixHigh,
                            contentDescription = "Coin Size",
                            tint = laneTheme.accent,
                            modifier = Modifier.size(16.dp)
                        )
                        Text(
                            text = "Coin ${state.coinSize.label}",
                            fontSize = 11.sp,
                            fontWeight = FontWeight.ExtraBold,
                            color = laneTheme.accent
                        )
                    }
                }

                IconButton(
                    onClick = onRevealInstant,
                    enabled = !isBoardLocked && !state.isRevealed,
                    modifier = Modifier.size(34.dp)
                ) {
                    Icon(
                        imageVector = Icons.Rounded.Visibility,
                        contentDescription = "Reveal All",
                        tint = Color(0xFF16A34A),
                        modifier = Modifier.size(18.dp)
                    )
                }

                IconButton(
                    onClick = onResetLane,
                    enabled = !isBoardLocked && state.revealedPercent > 0,
                    modifier = Modifier.size(34.dp)
                ) {
                    Icon(
                        imageVector = Icons.Rounded.DeleteOutline,
                        contentDescription = "Reset Foil",
                        tint = MaterialTheme.colorScheme.error,
                        modifier = Modifier.size(18.dp)
                    )
                }
            }
        }
    }
}

private fun paintMetallicFoil(canvas: AndroidCanvas, size: Int, theme: FoilTheme) {
    val bgPaint = AndroidPaint(AndroidPaint.ANTI_ALIAS_FLAG).apply {
        shader = LinearGradient(
            0f, 0f, size.toFloat(), size.toFloat(),
            intArrayOf(
                AndroidColor.parseColor(theme.startHex),
                AndroidColor.parseColor(theme.midHex),
                AndroidColor.parseColor(theme.endHex)
            ),
            floatArrayOf(0f, 0.5f, 1f),
            Shader.TileMode.CLAMP
        )
    }
    canvas.drawRect(0f, 0f, size.toFloat(), size.toFloat(), bgPaint)

    // Subtle shimmer sparkles across the foil
    val sparklePaint = AndroidPaint(AndroidPaint.ANTI_ALIAS_FLAG).apply {
        color = AndroidColor.parseColor(theme.sparkleHex)
        alpha = 110
    }
    for (i in 0 until 28) {
        val sx = ((i * 197 + 43) % (size - 40)) + 20f
        val sy = ((i * 263 + 71) % (size - 40)) + 20f
        val r = if (i % 3 == 0) 6f else 3.5f
        canvas.drawCircle(sx, sy, r, sparklePaint)
    }

    val textPaint = AndroidPaint(AndroidPaint.ANTI_ALIAS_FLAG).apply {
        color = AndroidColor.parseColor(theme.sparkleHex)
        alpha = 175
        textAlign = AndroidPaint.Align.CENTER
        textSize = size * 0.068f
        isFakeBoldText = true
    }
    canvas.drawText("SCRATCH HERE!", size / 2f, size * 0.52f, textPaint)
}

private fun renderHiddenIllustration(scene: ScratchScene, size: Int): Bitmap {
    val bmp = Bitmap.createBitmap(size, size, Bitmap.Config.ARGB_8888)
    val c = AndroidCanvas(bmp)
    val w = size.toFloat()
    val h = size.toFloat()
    val p = AndroidPaint(AndroidPaint.ANTI_ALIAS_FLAG)

    when (scene) {
        ScratchScene.BUTTERFLY -> {
            // Sunny meadow sky
            p.shader = LinearGradient(0f, 0f, 0f, h, AndroidColor.parseColor("#38BDF8"), AndroidColor.parseColor("#FEF08A"), Shader.TileMode.CLAMP)
            c.drawRect(0f, 0f, w, h, p)
            p.shader = null
            // Green hills
            p.color = AndroidColor.parseColor("#22C55E")
            c.drawOval(RectF(-w * 0.1f, h * 0.72f, w * 1.1f, h * 1.15f), p)
            // Sun
            p.color = AndroidColor.parseColor("#FACC15")
            c.drawCircle(w * 0.82f, h * 0.18f, w * 0.1f, p)
            // Vibrant Butterfly Wings
            p.color = AndroidColor.parseColor("#EC4899")
            c.drawOval(RectF(w * 0.14f, h * 0.24f, w * 0.50f, h * 0.54f), p)
            c.drawOval(RectF(w * 0.50f, h * 0.24f, w * 0.86f, h * 0.54f), p)
            p.color = AndroidColor.parseColor("#A855F7")
            c.drawOval(RectF(w * 0.20f, h * 0.48f, w * 0.49f, h * 0.72f), p)
            c.drawOval(RectF(w * 0.51f, h * 0.48f, w * 0.80f, h * 0.72f), p)
            // Wing Polka Dots
            p.color = AndroidColor.parseColor("#FDE047")
            c.drawCircle(w * 0.30f, h * 0.38f, w * 0.055f, p)
            c.drawCircle(w * 0.70f, h * 0.38f, w * 0.055f, p)
            p.color = AndroidColor.parseColor("#38BDF8")
            c.drawCircle(w * 0.33f, h * 0.60f, w * 0.04f, p)
            c.drawCircle(w * 0.67f, h * 0.60f, w * 0.04f, p)
            // Body & Antennae
            p.color = AndroidColor.parseColor("#1E293B")
            c.drawRoundRect(RectF(w * 0.465f, h * 0.30f, w * 0.535f, h * 0.70f), 20f, 20f, p)
            c.drawCircle(w * 0.50f, h * 0.26f, w * 0.048f, p)
        }

        ScratchScene.ROCKET -> {
            // Deep space gradient
            p.shader = LinearGradient(0f, 0f, w, h, AndroidColor.parseColor("#0F172A"), AndroidColor.parseColor("#4338CA"), Shader.TileMode.CLAMP)
            c.drawRect(0f, 0f, w, h, p)
            p.shader = null
            // Twinkling stars
            p.color = AndroidColor.parseColor("#FEF08A")
            for (i in 0 until 24) {
                c.drawCircle(((i * 151 + 29) % size).toFloat(), ((i * 211 + 37) % size).toFloat(), if (i % 4 == 0) 5f else 3f, p)
            }
            // Ringed Planet
            p.color = AndroidColor.parseColor("#FB923C")
            c.drawCircle(w * 0.20f, h * 0.24f, w * 0.09f, p)
            // Flame
            p.color = AndroidColor.parseColor("#F97316")
            c.drawOval(RectF(w * 0.40f, h * 0.68f, w * 0.60f, h * 0.92f), p)
            p.color = AndroidColor.parseColor("#FDE047")
            c.drawOval(RectF(w * 0.44f, h * 0.70f, w * 0.56f, h * 0.86f), p)
            // Fins
            p.color = AndroidColor.parseColor("#EF4444")
            val leftFin = AndroidPath().apply {
                moveTo(w * 0.38f, h * 0.56f); lineTo(w * 0.24f, h * 0.74f); lineTo(w * 0.39f, h * 0.72f); close()
            }
            val rightFin = AndroidPath().apply {
                moveTo(w * 0.62f, h * 0.56f); lineTo(w * 0.76f, h * 0.74f); lineTo(w * 0.61f, h * 0.72f); close()
            }
            c.drawPath(leftFin, p)
            c.drawPath(rightFin, p)
            // Rocket Body
            p.color = AndroidColor.parseColor("#F8FAFC")
            c.drawOval(RectF(w * 0.36f, h * 0.16f, w * 0.64f, h * 0.74f), p)
            // Nose Cone
            p.color = AndroidColor.parseColor("#EF4444")
            val nose = AndroidPath().apply {
                moveTo(w * 0.50f, h * 0.10f); lineTo(w * 0.38f, h * 0.32f); lineTo(w * 0.62f, h * 0.32f); close()
            }
            c.drawPath(nose, p)
            // Window
            p.color = AndroidColor.parseColor("#38BDF8")
            c.drawCircle(w * 0.50f, h * 0.46f, w * 0.075f, p)
        }

        ScratchScene.DINO -> {
            p.shader = LinearGradient(0f, 0f, 0f, h, AndroidColor.parseColor("#7DD3FC"), AndroidColor.parseColor("#FDE68A"), Shader.TileMode.CLAMP)
            c.drawRect(0f, 0f, w, h, p)
            p.shader = null
            p.color = AndroidColor.parseColor("#4ADE80")
            c.drawRect(0f, h * 0.74f, w, h, p)
            // Dino Tail & Body
            p.color = AndroidColor.parseColor("#16A34A")
            c.drawOval(RectF(w * 0.22f, h * 0.44f, w * 0.68f, h * 0.78f), p)
            val tail = AndroidPath().apply {
                moveTo(w * 0.28f, h * 0.58f); lineTo(w * 0.08f, h * 0.68f); lineTo(w * 0.30f, h * 0.72f); close()
            }
            c.drawPath(tail, p)
            // Neck & Head
            c.drawRoundRect(RectF(w * 0.52f, h * 0.24f, w * 0.66f, h * 0.56f), 26f, 26f, p)
            c.drawOval(RectF(w * 0.52f, h * 0.18f, w * 0.84f, h * 0.38f), p)
            // Legs
            c.drawRoundRect(RectF(w * 0.30f, h * 0.68f, w * 0.41f, h * 0.84f), 14f, 14f, p)
            c.drawRoundRect(RectF(w * 0.52f, h * 0.68f, w * 0.63f, h * 0.84f), 14f, 14f, p)
            // Orange Spikes
            p.color = AndroidColor.parseColor("#F97316")
            for (i in 0..3) {
                c.drawCircle(w * (0.48f - i * 0.07f), h * (0.30f + i * 0.07f), w * 0.032f, p)
            }
            // Friendly Eye & Belly
            p.color = AndroidColor.parseColor("#BBF7D0")
            c.drawOval(RectF(w * 0.34f, h * 0.54f, w * 0.62f, h * 0.74f), p)
            p.color = AndroidColor.WHITE
            c.drawCircle(w * 0.69f, h * 0.26f, w * 0.032f, p)
            p.color = AndroidColor.parseColor("#0F172A")
            c.drawCircle(w * 0.70f, h * 0.26f, w * 0.016f, p)
        }

        ScratchScene.WHALE -> {
            p.shader = LinearGradient(0f, 0f, 0f, h, AndroidColor.parseColor("#BAE6FD"), AndroidColor.parseColor("#0284C7"), Shader.TileMode.CLAMP)
            c.drawRect(0f, 0f, w, h, p)
            p.shader = null
            // Water Spout
            p.color = AndroidColor.parseColor("#E0F2FE")
            c.drawOval(RectF(w * 0.42f, h * 0.14f, w * 0.50f, h * 0.36f), p)
            c.drawOval(RectF(w * 0.50f, h * 0.14f, w * 0.58f, h * 0.36f), p)
            // Whale Body
            p.color = AndroidColor.parseColor("#2563EB")
            c.drawOval(RectF(w * 0.16f, h * 0.36f, w * 0.78f, h * 0.74f), p)
            // Tail
            val tail = AndroidPath().apply {
                moveTo(w * 0.72f, h * 0.54f); lineTo(w * 0.90f, h * 0.38f); lineTo(w * 0.88f, h * 0.64f); close()
            }
            c.drawPath(tail, p)
            // Belly & Eye
            p.color = AndroidColor.parseColor("#DBEAFE")
            c.drawOval(RectF(w * 0.22f, h * 0.56f, w * 0.64f, h * 0.72f), p)
            p.color = AndroidColor.WHITE
            c.drawCircle(w * 0.34f, h * 0.50f, w * 0.032f, p)
            p.color = AndroidColor.parseColor("#0F172A")
            c.drawCircle(w * 0.33f, h * 0.50f, w * 0.016f, p)
        }

        ScratchScene.CASTLE -> {
            p.shader = LinearGradient(0f, 0f, 0f, h, AndroidColor.parseColor("#60A5FA"), AndroidColor.parseColor("#FDE68A"), Shader.TileMode.CLAMP)
            c.drawRect(0f, 0f, w, h, p)
            p.shader = null
            // Rainbow behind castle
            val rbColors = listOf("#EF4444", "#F97316", "#FACC15", "#22C55E", "#3B82F6")
            p.style = AndroidPaint.Style.STROKE
            p.strokeWidth = w * 0.035f
            rbColors.forEachIndexed { idx, hex ->
                p.color = AndroidColor.parseColor(hex)
                val inset = w * (0.08f + idx * 0.036f)
                c.drawArc(RectF(inset, inset, w - inset, h * 0.95f), 180f, 180f, false, p)
            }
            p.style = AndroidPaint.Style.FILL
            // Castle Towers & Keep
            p.color = AndroidColor.parseColor("#F8FAFC")
            c.drawRect(w * 0.22f, h * 0.44f, w * 0.78f, h * 0.84f, p)
            c.drawRect(w * 0.16f, h * 0.34f, w * 0.32f, h * 0.84f, p)
            c.drawRect(w * 0.68f, h * 0.34f, w * 0.84f, h * 0.84f, p)
            c.drawRect(w * 0.42f, h * 0.26f, w * 0.58f, h * 0.84f, p)
            // Roofs
            p.color = AndroidColor.parseColor("#EC4899")
            fun roof(left: Float, right: Float, baseY: Float, peakY: Float) {
                val path = AndroidPath().apply {
                    moveTo((left + right) / 2f, peakY); lineTo(left, baseY); lineTo(right, baseY); close()
                }
                c.drawPath(path, p)
            }
            roof(w * 0.14f, w * 0.34f, h * 0.34f, h * 0.20f)
            roof(w * 0.66f, w * 0.86f, h * 0.34f, h * 0.20f)
            p.color = AndroidColor.parseColor("#9333EA")
            roof(w * 0.40f, w * 0.60f, h * 0.26f, h * 0.12f)
            // Gate
            p.color = AndroidColor.parseColor("#92400E")
            c.drawRoundRect(RectF(w * 0.43f, h * 0.62f, w * 0.57f, h * 0.84f), 28f, 28f, p)
        }

        ScratchScene.TROPHY -> {
            p.shader = LinearGradient(0f, 0f, w, h, AndroidColor.parseColor("#7C3AED"), AndroidColor.parseColor("#EC4899"), Shader.TileMode.CLAMP)
            c.drawRect(0f, 0f, w, h, p)
            p.shader = null
            // Starburst rays
            p.color = AndroidColor.parseColor("#FDE047")
            p.alpha = 90
            for (i in 0 until 12) {
                val a1 = Math.toRadians(i * 30.0)
                val a2 = Math.toRadians(i * 30.0 + 12.0)
                val ray = AndroidPath().apply {
                    moveTo(w / 2f, h / 2f)
                    lineTo(w / 2f + (w * 0.7f * cos(a1)).toFloat(), h / 2f + (h * 0.7f * sin(a1)).toFloat())
                    lineTo(w / 2f + (w * 0.7f * cos(a2)).toFloat(), h / 2f + (h * 0.7f * sin(a2)).toFloat())
                    close()
                }
                c.drawPath(ray, p)
            }
            p.alpha = 255
            // Giant Golden Star
            p.color = AndroidColor.parseColor("#FACC15")
            val star = AndroidPath()
            for (i in 0 until 10) {
                val angle = Math.toRadians(-90.0 + i * 36.0)
                val rad = if (i % 2 == 0) w * 0.34f else w * 0.16f
                val sx = w / 2f + (rad * cos(angle)).toFloat()
                val sy = h / 2f + (rad * sin(angle)).toFloat()
                if (i == 0) star.moveTo(sx, sy) else star.lineTo(sx, sy)
            }
            star.close()
            c.drawPath(star, p)
            p.color = AndroidColor.parseColor("#1E293B")
            c.drawCircle(w * 0.44f, h * 0.47f, w * 0.024f, p)
            c.drawCircle(w * 0.56f, h * 0.47f, w * 0.024f, p)
        }
    }
    return bmp
}
