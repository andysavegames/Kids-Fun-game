package com.example.game.jigsawpuzzle

import android.graphics.Bitmap
import android.graphics.Canvas as AndroidCanvas
import android.graphics.Color as AndroidColor
import android.graphics.LinearGradient
import android.graphics.Paint as AndroidPaint
import android.graphics.Path as AndroidPath
import android.graphics.RectF as AndroidRectF
import android.graphics.Shader
import androidx.activity.compose.BackHandler
import androidx.compose.animation.AnimatedVisibility
import androidx.compose.animation.fadeIn
import androidx.compose.animation.fadeOut
import androidx.compose.animation.scaleIn
import androidx.compose.animation.scaleOut
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.BoxWithConstraints
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.WindowInsets
import androidx.compose.foundation.layout.aspectRatio
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.safeDrawing
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.layout.windowInsetsPadding
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.CheckCircle
import androidx.compose.material.icons.rounded.Collections
import androidx.compose.material.icons.rounded.RestartAlt
import androidx.compose.material.icons.rounded.SaveAlt
import androidx.compose.material.icons.rounded.Visibility
import androidx.compose.material.icons.rounded.VisibilityOff
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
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
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.asImageBitmap
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import com.example.data.ColoringTemplateEntity
import com.example.multiplayer.MultiplayerSplitStage
import com.example.ui.components.ReferencePreviewFloatingCard
import com.example.ui.components.WinnerCelebrationOverlay
import com.example.ui.theme.LocalIsDarkStudio
import com.example.ui.theme.PlayerLaneTheme
import com.example.viewmodel.DrawableUiState
import kotlin.random.Random

private enum class JigsawGridSize(val label: String, val dim: Int) {
    EASY_3X3("G1–2 (3×3)", 3),
    HARD_4X4("G3–5 (4×4)", 4)
}

internal val JIGSAW_THEMES = listOf(
    "Rainbow Castle",
    "Rocket Blastoff",
    "Coral Submarine",
    "Harbor Lighthouse",
    "Balloon Valley",
    "Starry Campfire"
)

internal fun renderBuiltInJigsawBitmap(themeIndex: Int, sizePx: Int = 540): Bitmap {
    val bmp = Bitmap.createBitmap(sizePx, sizePx, Bitmap.Config.ARGB_8888)
    val c = AndroidCanvas(bmp)
    val p = AndroidPaint(AndroidPaint.ANTI_ALIAS_FLAG)
    val w = sizePx.toFloat()
    val h = sizePx.toFloat()

    when (themeIndex % JIGSAW_THEMES.size) {
        0 -> {
            // Rainbow Castle
            p.shader = LinearGradient(0f, 0f, 0f, h, AndroidColor.parseColor("#60A5FA"), AndroidColor.parseColor("#E0F2FE"), Shader.TileMode.CLAMP)
            c.drawRect(0f, 0f, w, h, p)
            p.shader = null
            // Rainbow bands
            val colors = listOf("#EF4444", "#F97316", "#FACC15", "#22C55E", "#3B82F6", "#8B5CF6")
            colors.forEachIndexed { idx, hex ->
                p.color = AndroidColor.parseColor(hex)
                p.style = AndroidPaint.Style.STROKE
                p.strokeWidth = 18f
                val inset = 24f + idx * 18f
                c.drawArc(AndroidRectF(inset, inset + 40f, w - inset, h + 120f), 180f, 180f, false, p)
            }
            p.style = AndroidPaint.Style.FILL
            // Rolling green meadow
            p.color = AndroidColor.parseColor("#4ADE80")
            c.drawRect(0f, h * 0.70f, w, h, p)
            // Castle body & spires
            p.color = AndroidColor.parseColor("#F8FAFC")
            c.drawRect(w * 0.24f, h * 0.38f, w * 0.76f, h * 0.76f, p)
            c.drawRect(w * 0.18f, h * 0.26f, w * 0.34f, h * 0.76f, p)
            c.drawRect(w * 0.66f, h * 0.26f, w * 0.82f, h * 0.76f, p)
            p.color = AndroidColor.parseColor("#EC4899")
            for (tx in listOf(0.26f, 0.50f, 0.74f)) {
                val topY = if (tx == 0.50f) h * 0.16f else h * 0.10f
                val baseY = if (tx == 0.50f) h * 0.38f else h * 0.26f
                val roof = AndroidPath().apply {
                    moveTo(w * tx, topY)
                    lineTo(w * (tx - 0.10f), baseY)
                    lineTo(w * (tx + 0.10f), baseY)
                    close()
                }
                c.drawPath(roof, p)
            }
            p.color = AndroidColor.parseColor("#78350F")
            c.drawRoundRect(AndroidRectF(w * 0.42f, h * 0.54f, w * 0.58f, h * 0.76f), 40f, 40f, p)
            p.color = AndroidColor.parseColor("#FACC15")
            c.drawCircle(w * 0.14f, h * 0.16f, 44f, p)
        }
        1 -> {
            // Rocket Blastoff
            p.shader = LinearGradient(0f, 0f, 0f, h, AndroidColor.parseColor("#0F172A"), AndroidColor.parseColor("#312E81"), Shader.TileMode.CLAMP)
            c.drawRect(0f, 0f, w, h, p)
            p.shader = null
            // Ringed Saturn + Stars
            p.color = AndroidColor.parseColor("#F97316")
            c.drawCircle(w * 0.20f, h * 0.22f, 48f, p)
            p.style = AndroidPaint.Style.STROKE
            p.strokeWidth = 10f
            p.color = AndroidColor.parseColor("#FDE047")
            c.drawOval(AndroidRectF(w * 0.04f, h * 0.18f, w * 0.36f, h * 0.27f), p)
            p.style = AndroidPaint.Style.FILL
            p.color = AndroidColor.parseColor("#FACC15")
            for ((sx, sy) in listOf(0.80f to 0.16f, 0.72f to 0.32f, 0.16f to 0.62f, 0.86f to 0.68f)) {
                c.drawCircle(w * sx, h * sy, 12f, p)
            }
            // Earth arc
            p.color = AndroidColor.parseColor("#0EA5E9")
            c.drawCircle(w * 0.5f, h * 1.15f, w * 0.48f, p)
            p.color = AndroidColor.parseColor("#22C55E")
            c.drawCircle(w * 0.34f, h * 0.88f, 62f, p)
            c.drawCircle(w * 0.68f, h * 0.90f, 54f, p)
            // Rocket body
            p.color = AndroidColor.parseColor("#EF4444")
            val fins = AndroidPath().apply {
                moveTo(w * 0.30f, h * 0.66f)
                lineTo(w * 0.50f, h * 0.48f)
                lineTo(w * 0.70f, h * 0.66f)
                close()
            }
            c.drawPath(fins, p)
            p.color = AndroidColor.WHITE
            c.drawOval(AndroidRectF(w * 0.38f, h * 0.18f, w * 0.62f, h * 0.68f), p)
            p.color = AndroidColor.parseColor("#EF4444")
            val nose = AndroidPath().apply {
                moveTo(w * 0.50f, h * 0.10f)
                lineTo(w * 0.60f, h * 0.28f)
                lineTo(w * 0.40f, h * 0.28f)
                close()
            }
            c.drawPath(nose, p)
            p.color = AndroidColor.parseColor("#38BDF8")
            c.drawCircle(w * 0.50f, h * 0.40f, 32f, p)
            p.color = AndroidColor.parseColor("#F59E0B")
            c.drawCircle(w * 0.50f, h * 0.72f, 34f, p)
        }
        2 -> {
            // Coral Submarine
            p.shader = LinearGradient(0f, 0f, 0f, h, AndroidColor.parseColor("#0284C7"), AndroidColor.parseColor("#0369A1"), Shader.TileMode.CLAMP)
            c.drawRect(0f, 0f, w, h, p)
            p.shader = null
            p.color = AndroidColor.parseColor("#FDE68A")
            c.drawRect(0f, h * 0.76f, w, h, p)
            // Seaweed & coral
            p.color = AndroidColor.parseColor("#10B981")
            c.drawRoundRect(AndroidRectF(w * 0.10f, h * 0.52f, w * 0.17f, h * 0.80f), 20f, 20f, p)
            p.color = AndroidColor.parseColor("#F43F5E")
            c.drawCircle(w * 0.82f, h * 0.74f, 52f, p)
            // Yellow Submarine
            p.color = AndroidColor.parseColor("#FACC15")
            c.drawRoundRect(AndroidRectF(w * 0.38f, h * 0.20f, w * 0.56f, h * 0.38f), 22f, 22f, p)
            c.drawOval(AndroidRectF(w * 0.20f, h * 0.32f, w * 0.78f, h * 0.62f), p)
            p.color = AndroidColor.parseColor("#38BDF8")
            for (px in listOf(0.36f, 0.50f, 0.64f)) {
                c.drawCircle(w * px, h * 0.47f, 26f, p)
            }
            // Orange fish
            p.color = AndroidColor.parseColor("#FB923C")
            c.drawOval(AndroidRectF(w * 0.72f, h * 0.16f, w * 0.90f, h * 0.28f), p)
        }
        3 -> {
            // Harbor Lighthouse
            p.shader = LinearGradient(0f, 0f, 0f, h, AndroidColor.parseColor("#38BDF8"), AndroidColor.parseColor("#FEF3C7"), Shader.TileMode.CLAMP)
            c.drawRect(0f, 0f, w, h, p)
            p.shader = null
            p.color = AndroidColor.parseColor("#0284C7")
            c.drawRect(0f, h * 0.66f, w, h, p)
            p.color = AndroidColor.parseColor("#F59E0B")
            c.drawCircle(w * 0.20f, h * 0.20f, 48f, p)
            // Striped Lighthouse
            p.color = AndroidColor.WHITE
            c.drawRect(w * 0.62f, h * 0.24f, w * 0.82f, h * 0.74f, p)
            p.color = AndroidColor.parseColor("#EF4444")
            c.drawRect(w * 0.62f, h * 0.36f, w * 0.82f, h * 0.48f, p)
            c.drawRect(w * 0.62f, h * 0.58f, w * 0.82f, h * 0.70f, p)
            p.color = AndroidColor.parseColor("#FDE047")
            c.drawCircle(w * 0.72f, h * 0.20f, 34f, p)
            // Sailboat
            p.color = AndroidColor.parseColor("#78350F")
            c.drawRect(w * 0.16f, h * 0.64f, w * 0.46f, h * 0.74f, p)
            p.color = AndroidColor.parseColor("#10B981")
            val sail = AndroidPath().apply {
                moveTo(w * 0.30f, h * 0.36f)
                lineTo(w * 0.44f, h * 0.62f)
                lineTo(w * 0.18f, h * 0.62f)
                close()
            }
            c.drawPath(sail, p)
        }
        4 -> {
            // Balloon Valley
            p.shader = LinearGradient(0f, 0f, 0f, h, AndroidColor.parseColor("#93C5FD"), AndroidColor.parseColor("#FEF9C3"), Shader.TileMode.CLAMP)
            c.drawRect(0f, 0f, w, h, p)
            p.shader = null
            p.color = AndroidColor.parseColor("#22C55E")
            c.drawOval(AndroidRectF(-80f, h * 0.66f, w * 0.70f, h * 1.1f), p)
            p.color = AndroidColor.parseColor("#16A34A")
            c.drawOval(AndroidRectF(w * 0.32f, h * 0.70f, w + 80f, h * 1.15f), p)
            // 3 Colorful Hot Air Balloons
            val balloons = listOf(
                Triple(0.50f to 0.36f, 88f, "#EF4444"),
                Triple(0.22f to 0.48f, 56f, "#8B5CF6"),
                Triple(0.80f to 0.28f, 60f, "#F97316")
            )
            balloons.forEach { (pos, rad, hex) ->
                val cx = w * pos.first
                val cy = h * pos.second
                p.color = AndroidColor.parseColor(hex)
                c.drawCircle(cx, cy, rad, p)
                p.color = AndroidColor.parseColor("#FDE047")
                c.drawOval(AndroidRectF(cx - rad * 0.42f, cy - rad, cx + rad * 0.42f, cy + rad), p)
                p.color = AndroidColor.parseColor("#92400E")
                c.drawRoundRect(AndroidRectF(cx - rad * 0.3f, cy + rad + 18f, cx + rad * 0.3f, cy + rad + 52f), 8f, 8f, p)
            }
        }
        else -> {
            // Starry Campfire
            p.shader = LinearGradient(0f, 0f, 0f, h, AndroidColor.parseColor("#1E1B4B"), AndroidColor.parseColor("#4338CA"), Shader.TileMode.CLAMP)
            c.drawRect(0f, 0f, w, h, p)
            p.shader = null
            p.color = AndroidColor.parseColor("#15803D")
            c.drawRect(0f, h * 0.68f, w, h, p)
            p.color = AndroidColor.parseColor("#FDE047")
            c.drawCircle(w * 0.20f, h * 0.18f, 44f, p)
            // Pine trees
            p.color = AndroidColor.parseColor("#14532D")
            for (tx in listOf(0.76f, 0.88f)) {
                val pine = AndroidPath().apply {
                    moveTo(w * tx, h * 0.22f)
                    lineTo(w * (tx + 0.12f), h * 0.72f)
                    lineTo(w * (tx - 0.12f), h * 0.72f)
                    close()
                }
                c.drawPath(pine, p)
            }
            // Tent & Glowing Campfire
            p.color = AndroidColor.parseColor("#F97316")
            val tent = AndroidPath().apply {
                moveTo(w * 0.28f, h * 0.38f)
                lineTo(w * 0.48f, h * 0.74f)
                lineTo(w * 0.08f, h * 0.74f)
                close()
            }
            c.drawPath(tent, p)
            p.color = AndroidColor.parseColor("#EF4444")
            c.drawCircle(w * 0.58f, h * 0.68f, 42f, p)
            p.color = AndroidColor.parseColor("#FACC15")
            c.drawCircle(w * 0.58f, h * 0.70f, 24f, p)
        }
    }

    // Crisp sun rays or border frame to help edge pieces stand out clearly!
    p.style = AndroidPaint.Style.STROKE
    p.strokeWidth = 12f
    p.color = AndroidColor.WHITE
    c.drawRect(6f, 6f, w - 6f, h - 6f, p)
    return bmp
}

private fun sliceArtwork(fullBitmap: Bitmap, dim: Int): List<Bitmap> {
    val tileW = fullBitmap.width / dim
    val tileH = fullBitmap.height / dim
    val list = mutableListOf<Bitmap>()
    for (r in 0 until dim) {
        for (c in 0 until dim) {
            list.add(Bitmap.createBitmap(fullBitmap, c * tileW, r * tileH, tileW, tileH))
        }
    }
    return list
}

private fun createShuffledOrder(total: Int, seed: Long): List<Int> {
    val rng = Random(seed)
    val order = (0 until total).toMutableList()
    order.shuffle(rng)
    // Ensure at least half the pieces are scrambled
    if (order.indices.count { order[it] == it } > total / 3) {
        for (i in 0 until total - 1 step 2) {
            val tmp = order[i]
            order[i] = order[i + 1]
            order[i + 1] = tmp
        }
    }
    return order
}

private class JigsawPlayerState(val dim: Int, initialOrder: List<Int>) {
    val tileOrder = mutableStateListOf<Int>().apply { addAll(initialOrder) }
    var selectedSlot by mutableIntStateOf(-1)
    var swaps by mutableIntStateOf(0)
    var completed by mutableStateOf(false)

    val totalTiles: Int get() = dim * dim

    fun lockedCount(): Int = tileOrder.indices.count { tileOrder[it] == it }

    fun progressPercent(): Int =
        ((lockedCount().toFloat() / totalTiles.toFloat()) * 100f).toInt().coerceIn(0, 100)
}

@Composable
fun JigsawPuzzleStageScreen(
    uiState: DrawableUiState,
    jigsawBundleTemplates: List<ColoringTemplateEntity> = emptyList(),
    initialSelectedPictureId: String? = null,
    onOpenJigsawPackages: () -> Unit = {},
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
    val allPictures = remember(jigsawBundleTemplates) {
        val builtIns = JIGSAW_THEMES.mapIndexed { idx, title ->
            JigsawPictureOption.BuiltIn(themeIndex = idx, title = title)
        }
        val bundled = jigsawBundleTemplates.map { JigsawPictureOption.BundleItem(it) }
        builtIns + bundled
    }

    var gridSize by remember { mutableStateOf(JigsawGridSize.EASY_3X3) }
    var roundSeed by remember { mutableLongStateOf(System.currentTimeMillis()) }
    var showReferencePreview by remember { mutableStateOf(false) }
    var showPicturePicker by remember { mutableStateOf(false) }
    var selectedPictureId by remember {
        mutableStateOf(
            initialSelectedPictureId?.takeIf { id -> allPictures.any { it.id == id } }
                ?: allPictures.first().id
        )
    }
    var lastAppliedInitialId by remember { mutableStateOf(initialSelectedPictureId) }

    LaunchedEffect(initialSelectedPictureId, allPictures) {
        if (!initialSelectedPictureId.isNullOrBlank() &&
            initialSelectedPictureId != lastAppliedInitialId &&
            allPictures.any { it.id == initialSelectedPictureId }
        ) {
            selectedPictureId = initialSelectedPictureId
            lastAppliedInitialId = initialSelectedPictureId
            roundSeed = System.currentTimeMillis()
        }
    }

    val activePicture = remember(selectedPictureId, allPictures) {
        allPictures.firstOrNull { it.id == selectedPictureId } ?: allPictures.first()
    }
    val themeName = activePicture.title
    val activeLocalPath = (activePicture as? JigsawPictureOption.BundleItem)?.template?.localFilePath

    val fullArtwork = remember(activePicture.id, activeLocalPath) {
        loadJigsawPictureBitmap(context, activePicture, 540)
    }
    val slicedTiles = remember(fullArtwork, gridSize) { sliceArtwork(fullArtwork, gridSize.dim) }
    val initialOrder = remember(gridSize, roundSeed, activePicture.id) {
        createShuffledOrder(gridSize.dim * gridSize.dim, roundSeed)
    }

    val playerStates = remember(gridSize, roundSeed, activePicture.id) {
        List(4) { JigsawPlayerState(gridSize.dim, initialOrder) }
    }

    fun pickNextRandomPicture() {
        val nextPicture = if (allPictures.size > 1) {
            val candidates = allPictures.filter { it.id != activePicture.id }
            candidates[Random.nextInt(candidates.size)]
        } else {
            activePicture
        }
        selectedPictureId = nextPicture.id
        roundSeed = System.currentTimeMillis()
        onDismissWinnerCelebration()
    }

    val latestPlayerCount by rememberUpdatedState(uiState.playerCount)
    val latestStates by rememberUpdatedState(playerStates)

    fun captureAllBitmaps(): List<Bitmap> =
        (0 until latestPlayerCount).map { idx ->
            renderPlayerJigsawBitmap(latestStates[idx], slicedTiles, gridSize.dim)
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
            sessionSubtitle = "$themeName (${gridSize.label}) • Tap two puzzle tiles to swap & snap them into place!",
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
                JigsawGridSize.entries.forEach { option ->
                    val selected = gridSize == option
                    FilledTonalButton(
                        onClick = {
                            gridSize = option
                            roundSeed = System.currentTimeMillis()
                            onDismissWinnerCelebration()
                        },
                        colors = ButtonDefaults.filledTonalButtonColors(
                            containerColor = if (selected) MaterialTheme.colorScheme.primary else MaterialTheme.colorScheme.surfaceVariant,
                            contentColor = if (selected) Color.White else MaterialTheme.colorScheme.onSurfaceVariant
                        ),
                        contentPadding = PaddingValues(horizontal = 10.dp, vertical = 4.dp),
                        modifier = Modifier.testTag("jigsaw_size_${option.name.lowercase()}")
                    ) {
                        Text(option.label, style = MaterialTheme.typography.labelLarge)
                    }
                }

                // In-game Picture Picker button (6 Built-In + Installed Jigsaw Bundle scenes)
                FilledTonalButton(
                    onClick = { showPicturePicker = true },
                    colors = ButtonDefaults.filledTonalButtonColors(
                        containerColor = MaterialTheme.colorScheme.secondaryContainer,
                        contentColor = MaterialTheme.colorScheme.onSecondaryContainer
                    ),
                    contentPadding = PaddingValues(horizontal = 10.dp, vertical = 4.dp),
                    modifier = Modifier.testTag("jigsaw_pictures_button")
                ) {
                    Icon(
                        imageVector = Icons.Rounded.Collections,
                        contentDescription = "Choose picture",
                        modifier = Modifier.size(16.dp)
                    )
                    Spacer(modifier = Modifier.width(4.dp))
                    Text("Pictures (${allPictures.size})", style = MaterialTheme.typography.labelLarge)
                }

                // Peek Reference Toggle (Top-right floating solved card matching Fill the Color)
                FilledTonalButton(
                    onClick = { showReferencePreview = !showReferencePreview },
                    colors = ButtonDefaults.filledTonalButtonColors(
                        containerColor = if (showReferencePreview) MaterialTheme.colorScheme.tertiary else MaterialTheme.colorScheme.surfaceVariant,
                        contentColor = if (showReferencePreview) Color.White else MaterialTheme.colorScheme.onSurfaceVariant
                    ),
                    contentPadding = PaddingValues(horizontal = 10.dp, vertical = 4.dp),
                    modifier = Modifier.testTag("jigsaw_peek_button")
                ) {
                    Icon(
                        if (showReferencePreview) Icons.Rounded.VisibilityOff else Icons.Rounded.Visibility,
                        contentDescription = "Toggle solved picture preview",
                        modifier = Modifier.size(16.dp)
                    )
                    Spacer(modifier = Modifier.width(4.dp))
                    Text("Peek", style = MaterialTheme.typography.labelLarge)
                }

                Button(
                    onClick = { onSaveArtworks("Jigsaw Puzzle ($themeName)", captureAllBitmaps()) },
                    shape = RoundedCornerShape(50),
                    contentPadding = PaddingValues(horizontal = 12.dp, vertical = 6.dp),
                    modifier = Modifier.testTag("jigsaw_save_button")
                ) {
                    Icon(Icons.Rounded.SaveAlt, contentDescription = null, modifier = Modifier.size(16.dp))
                    Spacer(modifier = Modifier.width(4.dp))
                    Text("Save", style = MaterialTheme.typography.labelLarge)
                }

                FilledTonalButton(
                    onClick = { pickNextRandomPicture() },
                    contentPadding = PaddingValues(horizontal = 10.dp, vertical = 4.dp),
                    modifier = Modifier.testTag("jigsaw_new_picture_button")
                ) {
                    Icon(Icons.Rounded.RestartAlt, contentDescription = "Next random picture", modifier = Modifier.size(18.dp))
                }
            }
        ) { playerIndex, laneTheme, laneModifier ->
            JigsawLane(
                playerIndex = playerIndex,
                isCompact = uiState.playerCount >= 3,
                laneTheme = laneTheme,
                state = playerStates[playerIndex],
                slicedTiles = slicedTiles,
                isLocked = uiState.isBoardLocked,
                onPlayTapPop = onPlayTapPop,
                onPlayGentleNudge = onPlayGentleNudge,
                onPlayerWon = {
                    if (uiState.winnerCelebration?.isVisible != true) {
                        onTriggerWinner(playerIndex, "Jigsaw Puzzle ($themeName)")
                    }
                },
                modifier = laneModifier
            )
        }

        // Top-Right Floating Solved Picture Card (exact same Peek experience as Fill the Color!)
        AnimatedVisibility(
            visible = showReferencePreview,
            enter = fadeIn() + scaleIn(initialScale = 0.92f),
            exit = fadeOut() + scaleOut(targetScale = 0.92f),
            modifier = Modifier
                .align(Alignment.TopEnd)
                .windowInsetsPadding(WindowInsets.safeDrawing)
                .padding(top = 60.dp, end = 16.dp)
        ) {
            ReferencePreviewFloatingCard(
                title = "Solved Picture",
                referenceBitmap = fullArtwork,
                onClose = { showReferencePreview = false },
                imageAspectRatio = 1f,
                imageContentScale = ContentScale.Crop
            )
        }

        if (showPicturePicker) {
            JigsawPicturePickerDialog(
                pictures = allPictures,
                selectedPictureId = activePicture.id,
                hasInstalledJigsawBundle = jigsawBundleTemplates.isNotEmpty(),
                onSelectPicture = { chosen ->
                    selectedPictureId = chosen.id
                    roundSeed = System.currentTimeMillis()
                    onDismissWinnerCelebration()
                },
                onOpenJigsawPackages = onOpenJigsawPackages,
                onDismiss = { showPicturePicker = false }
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
                    pickNextRandomPicture()
                }
            )
        }
    }
}

@Composable
private fun JigsawLane(
    playerIndex: Int,
    isCompact: Boolean,
    laneTheme: PlayerLaneTheme,
    state: JigsawPlayerState,
    slicedTiles: List<Bitmap>,
    isLocked: Boolean,
    onPlayTapPop: () -> Unit,
    onPlayGentleNudge: () -> Unit,
    onPlayerWon: () -> Unit,
    modifier: Modifier = Modifier
) {
    val isDark = LocalIsDarkStudio.current
    val laneAccent = laneTheme.accent
    val dim = state.dim
    val tileImageBitmaps = remember(slicedTiles) { slicedTiles.map { it.asImageBitmap() } }

    Column(
        modifier = modifier
            .fillMaxSize()
            .padding(if (isCompact) 6.dp else 12.dp),
        horizontalAlignment = Alignment.CenterHorizontally,
        verticalArrangement = Arrangement.spacedBy(if (isCompact) 6.dp else 10.dp)
    ) {
        // Piece Lock Status Pill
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
                    text = "Snapped ${state.lockedCount()}/${state.totalTiles}",
                    style = if (isCompact) MaterialTheme.typography.labelSmall else MaterialTheme.typography.labelLarge,
                    fontWeight = FontWeight.Bold,
                    color = laneAccent,
                    modifier = Modifier.padding(horizontal = 10.dp, vertical = 4.dp)
                )
            }
            Text(
                text = if (state.selectedSlot >= 0) "Tap piece to swap" else "Swaps: ${state.swaps}",
                style = MaterialTheme.typography.labelSmall,
                color = if (state.selectedSlot >= 0) MaterialTheme.colorScheme.secondary else MaterialTheme.colorScheme.onSurfaceVariant,
                fontWeight = FontWeight.Bold
            )
        }

        // Square Jigsaw Board
        BoxWithConstraints(
            modifier = Modifier
                .weight(1f)
                .fillMaxWidth(),
            contentAlignment = Alignment.Center
        ) {
            val boardSide = minOf(maxWidth, maxHeight)
            Surface(
                shape = RoundedCornerShape(18.dp),
                color = if (isDark) MaterialTheme.colorScheme.surfaceContainer else Color.White,
                border = BorderStroke(
                    width = if (state.completed) 3.dp else 2.dp,
                    color = if (state.completed) Color(0xFF10B981) else laneAccent.copy(alpha = 0.45f)
                ),
                shadowElevation = 3.dp,
                modifier = Modifier
                    .size(boardSide)
                    .aspectRatio(1f)
                    .testTag("jigsaw_board_p$playerIndex")
            ) {
                Box(modifier = Modifier.fillMaxSize().padding(4.dp)) {
                    Column(
                        modifier = Modifier.fillMaxSize(),
                        verticalArrangement = Arrangement.spacedBy(if (state.completed) 0.dp else 3.dp)
                    ) {
                        for (r in 0 until dim) {
                            Row(
                                modifier = Modifier
                                    .fillMaxWidth()
                                    .weight(1f),
                                horizontalArrangement = Arrangement.spacedBy(if (state.completed) 0.dp else 3.dp)
                            ) {
                                for (c in 0 until dim) {
                                    val slotIdx = r * dim + c
                                    val pieceId = state.tileOrder[slotIdx]
                                    val isCorrect = pieceId == slotIdx
                                    val isSelected = state.selectedSlot == slotIdx

                                    Surface(
                                        shape = RoundedCornerShape(if (state.completed) 0.dp else 8.dp),
                                        border = when {
                                            state.completed -> null
                                            isSelected -> BorderStroke(3.dp, Color(0xFFF59E0B))
                                            isCorrect -> BorderStroke(2.dp, Color(0xFF10B981))
                                            else -> BorderStroke(1.dp, MaterialTheme.colorScheme.outlineVariant)
                                        },
                                        modifier = Modifier
                                            .weight(1f)
                                            .fillMaxSize()
                                            .clip(RoundedCornerShape(if (state.completed) 0.dp else 8.dp))
                                            .clickable(enabled = !isLocked && !state.completed && !isCorrect) {
                                                val prev = state.selectedSlot
                                                if (prev == -1) {
                                                    state.selectedSlot = slotIdx
                                                    onPlayTapPop()
                                                } else if (prev == slotIdx) {
                                                    state.selectedSlot = -1
                                                } else {
                                                    val a = state.tileOrder[prev]
                                                    val b = state.tileOrder[slotIdx]
                                                    state.tileOrder[prev] = b
                                                    state.tileOrder[slotIdx] = a
                                                    state.selectedSlot = -1
                                                    state.swaps += 1
                                                    if (state.tileOrder[prev] == prev || state.tileOrder[slotIdx] == slotIdx) {
                                                        onPlayTapPop()
                                                    } else {
                                                        onPlayGentleNudge()
                                                    }
                                                    if (state.lockedCount() == state.totalTiles) {
                                                        state.completed = true
                                                        onPlayerWon()
                                                    }
                                                }
                                            }
                                            .testTag("jigsaw_slot_p${playerIndex}_$slotIdx")
                                    ) {
                                        Box(modifier = Modifier.fillMaxSize()) {
                                            Image(
                                                bitmap = tileImageBitmaps[pieceId],
                                                contentDescription = "Puzzle piece ${pieceId + 1}",
                                                contentScale = ContentScale.Crop,
                                                modifier = Modifier.fillMaxSize()
                                            )
                                            if (isCorrect && !state.completed) {
                                                Icon(
                                                    Icons.Rounded.CheckCircle,
                                                    contentDescription = null,
                                                    tint = Color(0xFF10B981),
                                                    modifier = Modifier
                                                        .align(Alignment.TopEnd)
                                                        .padding(3.dp)
                                                        .size(if (isCompact) 14.dp else 18.dp)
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
        }
    }
}

private fun renderPlayerJigsawBitmap(
    state: JigsawPlayerState,
    slicedTiles: List<Bitmap>,
    dim: Int
): Bitmap {
    val sizePx = 540
    val bmp = Bitmap.createBitmap(sizePx, sizePx, Bitmap.Config.ARGB_8888)
    val c = AndroidCanvas(bmp)
    val tilePx = sizePx / dim
    for (r in 0 until dim) {
        for (col in 0 until dim) {
            val slot = r * dim + col
            val piece = slicedTiles[state.tileOrder[slot]]
            c.drawBitmap(piece, (col * tilePx).toFloat(), (r * tilePx).toFloat(), null)
        }
    }
    return bmp
}
