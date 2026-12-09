package com.example.game.traceshapes

import android.graphics.Bitmap
import android.graphics.Canvas as AndroidCanvas
import android.graphics.Color as AndroidColor
import android.graphics.DashPathEffect
import android.graphics.Paint as AndroidPaint
import android.graphics.Path as AndroidPath
import android.graphics.Rect
import androidx.activity.compose.BackHandler
import com.example.ui.components.ResizableBottomToolbarContainer
import com.example.ui.components.ZoomableGameCanvasBox
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.gestures.detectDragGestures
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
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.rounded.ArrowForward
import androidx.compose.material.icons.automirrored.rounded.Undo
import androidx.compose.material.icons.rounded.AutoAwesome
import androidx.compose.material.icons.rounded.CheckCircle
import androidx.compose.material.icons.rounded.DeleteOutline
import androidx.compose.material.icons.rounded.Inventory2
import androidx.compose.material.icons.rounded.RestartAlt
import androidx.compose.material.icons.rounded.SaveAlt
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
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableStateListOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.produceState
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.Path
import androidx.compose.ui.graphics.PathEffect
import androidx.compose.ui.graphics.StrokeCap
import androidx.compose.ui.graphics.StrokeJoin
import androidx.compose.ui.graphics.asImageBitmap
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.graphics.toArgb
import androidx.compose.ui.input.pointer.pointerInput
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import com.example.bundles.BundleCrossGameAdapter
import com.example.bundles.BundleDrawingPickerDialog
import com.example.bundles.BundleTraceGuide
import com.example.data.ColoringTemplateEntity
import com.example.multiplayer.MultiplayerSplitStage
import com.example.ui.components.WinnerCelebrationOverlay
import com.example.ui.components.contrastLabelColor
import com.example.ui.theme.DefaultFivePresets
import com.example.ui.theme.LocalIsDarkStudio
import com.example.ui.theme.PlayerLaneTheme
import com.example.viewmodel.DrawableUiState
import kotlin.math.PI
import kotlin.math.cos
import kotlin.math.hypot
import kotlin.math.sin

private enum class TraceCategory(val label: String) {
    SHAPES("Shapes"),
    LETTERS("Letters"),
    FACES("Faces")
}

private data class TraceGuide(
    val id: String,
    val title: String,
    val category: TraceCategory,
    val paths: List<List<Pair<Float, Float>>>
) {
    val checkpoints: List<Pair<Float, Float>> by lazy {
        val pts = mutableListOf<Pair<Float, Float>>()
        paths.forEach { stroke ->
            for (i in 0 until stroke.lastIndex) {
                val (x1, y1) = stroke[i]
                val (x2, y2) = stroke[i + 1]
                val steps = (hypot(x2 - x1, y2 - y1) / 0.06f).toInt().coerceIn(2, 12)
                for (s in 0..steps) {
                    val t = s.toFloat() / steps
                    pts.add((x1 + (x2 - x1) * t) to (y1 + (y2 - y1) * t))
                }
            }
        }
        pts
    }
}

private object TraceGuideCatalog {
    private fun circlePoints(cx: Float, cy: Float, r: Float, segments: Int = 24): List<Pair<Float, Float>> =
        (0..segments).map { i ->
            val a = (i.toDouble() / segments) * 2.0 * PI - PI / 2.0
            (cx + (r * cos(a)).toFloat()) to (cy + (r * sin(a)).toFloat())
        }

    private fun starPoints(cx: Float, cy: Float, outerR: Float, innerR: Float): List<Pair<Float, Float>> =
        (0..10).map { i ->
            val r = if (i % 2 == 0) outerR else innerR
            val a = -PI / 2.0 + i * PI / 5.0
            (cx + (r * cos(a)).toFloat()) to (cy + (r * sin(a)).toFloat())
        }

    private fun arcPoints(cx: Float, cy: Float, r: Float, startDeg: Double, sweepDeg: Double, steps: Int = 14): List<Pair<Float, Float>> =
        (0..steps).map { i ->
            val rad = Math.toRadians(startDeg + sweepDeg * i / steps)
            (cx + (r * cos(rad)).toFloat()) to (cy + (r * sin(rad)).toFloat())
        }

    val shapes = listOf(
        TraceGuide("circle", "Circle", TraceCategory.SHAPES, listOf(circlePoints(0.5f, 0.5f, 0.34f))),
        TraceGuide(
            "triangle", "Triangle", TraceCategory.SHAPES,
            listOf(listOf(0.50f to 0.16f, 0.84f to 0.80f, 0.16f to 0.80f, 0.50f to 0.16f))
        ),
        TraceGuide(
            "square", "Square", TraceCategory.SHAPES,
            listOf(listOf(0.20f to 0.20f, 0.80f to 0.20f, 0.80f to 0.80f, 0.20f to 0.80f, 0.20f to 0.20f))
        ),
        TraceGuide("star", "Star", TraceCategory.SHAPES, listOf(starPoints(0.5f, 0.52f, 0.36f, 0.16f)))
    )

    val letters = listOf(
        TraceGuide(
            "letter_a", "Letter A", TraceCategory.LETTERS,
            listOf(
                listOf(0.50f to 0.16f, 0.20f to 0.84f),
                listOf(0.50f to 0.16f, 0.80f to 0.84f),
                listOf(0.32f to 0.58f, 0.68f to 0.58f)
            )
        ),
        TraceGuide(
            "letter_b", "Letter B", TraceCategory.LETTERS,
            listOf(
                listOf(0.28f to 0.16f, 0.28f to 0.84f),
                listOf(0.28f to 0.16f, 0.62f to 0.16f, 0.72f to 0.28f, 0.62f to 0.48f, 0.28f to 0.48f),
                listOf(0.28f to 0.48f, 0.66f to 0.48f, 0.76f to 0.66f, 0.66f to 0.84f, 0.28f to 0.84f)
            )
        ),
        TraceGuide(
            "letter_c", "Letter C", TraceCategory.LETTERS,
            listOf(arcPoints(0.54f, 0.50f, 0.33f, -45.0, -270.0, 20))
        ),
        TraceGuide(
            "letter_m", "Letter M", TraceCategory.LETTERS,
            listOf(listOf(0.18f to 0.84f, 0.18f to 0.18f, 0.50f to 0.56f, 0.82f to 0.18f, 0.82f to 0.84f))
        ),
        TraceGuide(
            "letter_s", "Cursive S", TraceCategory.LETTERS,
            listOf(
                arcPoints(0.50f, 0.33f, 0.18f, -20.0, -210.0, 12) +
                    arcPoints(0.50f, 0.67f, 0.18f, -110.0, 230.0, 12)
            )
        ),
        TraceGuide(
            "letter_z", "Letter Z", TraceCategory.LETTERS,
            listOf(listOf(0.22f to 0.20f, 0.78f to 0.20f, 0.22f to 0.80f, 0.78f to 0.80f))
        )
    )

    val faces = listOf(
        TraceGuide(
            "happy_face", "Happy Face", TraceCategory.FACES,
            listOf(
                circlePoints(0.50f, 0.50f, 0.36f, 24),
                circlePoints(0.36f, 0.40f, 0.05f, 10),
                circlePoints(0.64f, 0.40f, 0.05f, 10),
                arcPoints(0.50f, 0.50f, 0.20f, 25.0, 130.0, 12)
            )
        ),
        TraceGuide(
            "kitty_face", "Kitty Face", TraceCategory.FACES,
            listOf(
                listOf(0.22f to 0.44f, 0.22f to 0.18f, 0.40f to 0.32f, 0.60f to 0.32f, 0.78f to 0.18f, 0.78f to 0.44f),
                arcPoints(0.50f, 0.54f, 0.28f, -15.0, 210.0, 18),
                listOf(0.44f to 0.56f, 0.56f to 0.56f, 0.50f to 0.63f, 0.44f to 0.56f)
            )
        )
    )

    fun byCategory(cat: TraceCategory): List<TraceGuide> = when (cat) {
        TraceCategory.SHAPES -> shapes
        TraceCategory.LETTERS -> letters
        TraceCategory.FACES -> faces
    }
}

private data class TraceStroke(
    val points: List<Pair<Float, Float>>,
    val color: Color,
    val isRainbow: Boolean
)

private data class TraceLaneState(
    val strokes: List<TraceStroke> = emptyList(),
    val hitCheckpointIndices: Set<Int> = emptySet(),
    val selectedPresetIndex: Int = 1,
    val isRainbow: Boolean = false,
    val completed: Boolean = false
)

/**
 * Game 6: Trace the Shapes & Letters (1–4 Player Vertical Split-Screen Ready).
 * - Categories: Geometric Shapes, Block/Cursive Letters, Cute Cartoon Faces, plus any installed Bundle Drawing!
 */
@Composable
fun TraceShapesStageScreen(
    uiState: DrawableUiState,
    bundleTemplates: List<ColoringTemplateEntity> = emptyList(),
    onNavigateBack: () -> Unit,
    onPlayerCountChange: (Int) -> Unit,
    onEditPlayerName: (Int) -> Unit,
    onTimerClick: () -> Unit,
    onTriggerWinner: (playerIndex: Int, title: String) -> Unit,
    onSaveArtworks: (title: String, bitmaps: List<Bitmap>) -> Unit,
    onDismissWinnerCelebration: () -> Unit,
    onRegisterSnapshotProvider: ((() -> List<Bitmap>)?) -> Unit
) {
    BackHandler(onBack = onNavigateBack)

    var selectedCategory by remember { mutableStateOf(TraceCategory.SHAPES) }
    var itemIndex by remember { mutableIntStateOf(0) }
    var showBundlePicker by remember { mutableStateOf(false) }
    var selectedBundleTemplate by remember { mutableStateOf<ColoringTemplateEntity?>(null) }

    val bundleTraceGuide by produceState<BundleTraceGuide?>(initialValue = null, selectedBundleTemplate?.id) {
        val target = selectedBundleTemplate
        value = if (target != null) BundleCrossGameAdapter.loadTraceGuide(target) else null
    }

    val items = TraceGuideCatalog.byCategory(selectedCategory)
    val guide = items[itemIndex % items.size]
    val activeTitle = bundleTraceGuide?.title ?: guide.title
    val activeCheckpoints = bundleTraceGuide?.checkpoints ?: guide.checkpoints

    val laneStates = remember {
        mutableStateListOf(
            TraceLaneState(),
            TraceLaneState(),
            TraceLaneState(),
            TraceLaneState()
        )
    }

    fun resetAllLanes() {
        for (i in 0 until 4) {
            laneStates[i] = TraceLaneState()
        }
        onDismissWinnerCelebration()
    }

    DisposableEffect(guide.id, bundleTraceGuide?.templateId, uiState.playerCount) {
        onRegisterSnapshotProvider {
            (0 until uiState.playerCount).map { idx ->
                val bt = bundleTraceGuide
                if (bt != null) {
                    renderBundleTraceToBitmap(bt, laneStates[idx].strokes)
                } else {
                    renderTraceToBitmap(guide, laneStates[idx].strokes, sizePx = 640)
                }
            }
        }
        onDispose { onRegisterSnapshotProvider(null) }
    }

    Box(modifier = Modifier.fillMaxSize()) {
        MultiplayerSplitStage(
            game = uiState.activeGame,
            sessionSubtitle = if (bundleTraceGuide != null) "Bundle Trace • $activeTitle" else "${selectedCategory.label} • $activeTitle",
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
                // Category Switcher
                TraceCategory.entries.forEach { cat ->
                    val active = selectedBundleTemplate == null && selectedCategory == cat
                    Surface(
                        shape = RoundedCornerShape(10.dp),
                        color = if (active) MaterialTheme.colorScheme.primary else MaterialTheme.colorScheme.surfaceVariant,
                        modifier = Modifier
                            .clip(RoundedCornerShape(10.dp))
                            .clickable {
                                selectedBundleTemplate = null
                                selectedCategory = cat
                                itemIndex = 0
                                resetAllLanes()
                            }
                    ) {
                        Text(
                            text = cat.label,
                            style = MaterialTheme.typography.labelLarge,
                            color = if (active) MaterialTheme.colorScheme.onPrimary else MaterialTheme.colorScheme.onSurfaceVariant,
                            modifier = Modifier.padding(horizontal = 10.dp, vertical = 7.dp)
                        )
                    }
                }

                // Bundle Art Picker
                if (bundleTemplates.isNotEmpty()) {
                    FilledTonalButton(
                        onClick = { showBundlePicker = true },
                        modifier = Modifier.testTag("trace_bundle_art_button")
                    ) {
                        Icon(
                            imageVector = Icons.Rounded.Inventory2,
                            contentDescription = null,
                            modifier = Modifier.size(16.dp)
                        )
                        Spacer(modifier = Modifier.width(4.dp))
                        Text(if (selectedBundleTemplate != null) "Bundle ✓" else "Bundle")
                    }
                }

                FilledTonalButton(
                    onClick = {
                        val cur = selectedBundleTemplate
                        if (cur != null && bundleTemplates.isNotEmpty()) {
                            val idx = bundleTemplates.indexOfFirst { it.id == cur.id }
                            selectedBundleTemplate = bundleTemplates[(idx + 1) % bundleTemplates.size]
                        } else {
                            itemIndex = (itemIndex + 1) % items.size
                        }
                        resetAllLanes()
                    }
                ) {
                    Text(activeTitle)
                    Spacer(modifier = Modifier.width(3.dp))
                    Icon(imageVector = Icons.AutoMirrored.Rounded.ArrowForward, contentDescription = null, modifier = Modifier.size(16.dp))
                }

                Button(
                    onClick = {
                        val bitmaps = (0 until uiState.playerCount).map { idx ->
                            val bt = bundleTraceGuide
                            if (bt != null) {
                                renderBundleTraceToBitmap(bt, laneStates[idx].strokes)
                            } else {
                                renderTraceToBitmap(guide, laneStates[idx].strokes, sizePx = 768)
                            }
                        }
                        onSaveArtworks("Trace — $activeTitle", bitmaps)
                    },
                    colors = ButtonDefaults.buttonColors(
                        containerColor = MaterialTheme.colorScheme.tertiary,
                        contentColor = MaterialTheme.colorScheme.onTertiary
                    )
                ) {
                    Icon(imageVector = Icons.Rounded.SaveAlt, contentDescription = null, modifier = Modifier.size(17.dp))
                    Spacer(modifier = Modifier.width(4.dp))
                    Text("Save")
                }

                IconButton(onClick = { resetAllLanes() }) {
                    Icon(
                        imageVector = Icons.Rounded.RestartAlt,
                        contentDescription = "Reset All",
                        tint = MaterialTheme.colorScheme.error
                    )
                }
            }
        ) { playerIndex, laneTheme, laneModifier ->
            val state = laneStates[playerIndex]
            val progressPct = ((state.hitCheckpointIndices.size * 100f) / activeCheckpoints.size.coerceAtLeast(1))
                .toInt().coerceIn(0, 100)

            fun collectHits(pt: Pair<Float, Float>, existing: Set<Int>): Set<Int> {
                val next = existing.toMutableSet()
                activeCheckpoints.forEachIndexed { idx, (cx, cy) ->
                    if (idx !in next && hypot(pt.first - cx, pt.second - cy) <= 0.085f) {
                        next.add(idx)
                    }
                }
                return next
            }

            TraceLane(
                playerIndex = playerIndex,
                isSinglePlayer = uiState.playerCount == 1,
                laneTheme = laneTheme,
                guide = guide,
                bundleGuide = bundleTraceGuide,
                state = state,
                progressPct = progressPct,
                isBoardLocked = uiState.isBoardLocked,
                onStartStroke = { pt ->
                    val hits = collectHits(pt, state.hitCheckpointIndices)
                    val stroke = TraceStroke(
                        points = listOf(pt),
                        color = DefaultFivePresets[state.selectedPresetIndex],
                        isRainbow = state.isRainbow
                    )
                    laneStates[playerIndex] = state.copy(
                        strokes = state.strokes + stroke,
                        hitCheckpointIndices = hits
                    )
                },
                onAppendPoint = { pt ->
                    val cur = laneStates[playerIndex]
                    if (cur.strokes.isNotEmpty()) {
                        val hits = collectHits(pt, cur.hitCheckpointIndices)
                        val pct = ((hits.size * 100f) / activeCheckpoints.size.coerceAtLeast(1)).toInt()
                        val justFinished = pct >= 85 && !cur.completed
                        val last = cur.strokes.last()
                        laneStates[playerIndex] = cur.copy(
                            strokes = cur.strokes.dropLast(1) + last.copy(points = last.points + pt),
                            hitCheckpointIndices = hits,
                            completed = cur.completed || justFinished
                        )
                        if (justFinished) {
                            onTriggerWinner(playerIndex, activeTitle)
                        }
                    }
                },
                onSelectPreset = { slot ->
                    laneStates[playerIndex] = state.copy(selectedPresetIndex = slot, isRainbow = false)
                },
                onToggleRainbow = {
                    laneStates[playerIndex] = state.copy(isRainbow = true)
                },
                onUndo = {
                    if (state.strokes.isNotEmpty()) {
                        laneStates[playerIndex] = state.copy(strokes = state.strokes.dropLast(1))
                    }
                },
                onClear = {
                    laneStates[playerIndex] = TraceLaneState(
                        selectedPresetIndex = state.selectedPresetIndex,
                        isRainbow = state.isRainbow
                    )
                },
                onDone = {
                    onTriggerWinner(playerIndex, activeTitle)
                },
                modifier = laneModifier
            )
        }

        if (showBundlePicker) {
            BundleDrawingPickerDialog(
                gameTitle = "Trace Shapes & Drawings",
                bundleTemplates = bundleTemplates,
                selectedBundleTemplateId = selectedBundleTemplate?.id,
                onSelectBundleTemplate = { picked ->
                    selectedBundleTemplate = picked
                    resetAllLanes()
                },
                onUseBuiltInPuzzles = {
                    selectedBundleTemplate = null
                    resetAllLanes()
                },
                onDismiss = { showBundlePicker = false }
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
                    val cur = selectedBundleTemplate
                    if (cur != null && bundleTemplates.isNotEmpty()) {
                        val idx = bundleTemplates.indexOfFirst { it.id == cur.id }
                        selectedBundleTemplate = bundleTemplates[(idx + 1) % bundleTemplates.size]
                    } else {
                        itemIndex = (itemIndex + 1) % items.size
                    }
                    resetAllLanes()
                }
            )
        }
    }
}

@Composable
private fun TraceLane(
    playerIndex: Int,
    isSinglePlayer: Boolean,
    laneTheme: PlayerLaneTheme,
    guide: TraceGuide,
    bundleGuide: BundleTraceGuide?,
    state: TraceLaneState,
    progressPct: Int,
    isBoardLocked: Boolean,
    onStartStroke: (Pair<Float, Float>) -> Unit,
    onAppendPoint: (Pair<Float, Float>) -> Unit,
    onSelectPreset: (Int) -> Unit,
    onToggleRainbow: () -> Unit,
    onUndo: () -> Unit,
    onClear: () -> Unit,
    onDone: () -> Unit,
    modifier: Modifier = Modifier
) {
    val isDark = LocalIsDarkStudio.current
    val aspect = if (bundleGuide != null) {
        bundleGuide.underlayBitmap.width.toFloat() / bundleGuide.underlayBitmap.height.toFloat()
    } else {
        1f
    }

    Column(
        modifier = modifier
            .fillMaxSize()
            .background(if (isSinglePlayer) MaterialTheme.colorScheme.background else laneTheme.surfaceTint(isDark))
            .padding(if (isSinglePlayer) 8.dp else 4.dp),
        horizontalAlignment = Alignment.CenterHorizontally,
        verticalArrangement = Arrangement.spacedBy(5.dp)
    ) {
        // Progress strip
        Surface(
            shape = RoundedCornerShape(10.dp),
            color = if (progressPct >= 85) MaterialTheme.colorScheme.tertiaryContainer else MaterialTheme.colorScheme.primaryContainer
        ) {
            Text(
                text = if (progressPct >= 85) "Great Tracing! ($progressPct%)" else "Trace the lines • $progressPct%",
                style = MaterialTheme.typography.labelLarge,
                color = if (progressPct >= 85) MaterialTheme.colorScheme.onTertiaryContainer else MaterialTheme.colorScheme.onPrimaryContainer,
                modifier = Modifier.padding(horizontal = 10.dp, vertical = 3.dp)
            )
        }

        // Tracing Canvas
        ZoomableGameCanvasBox(
            resetKey = bundleGuide?.templateId ?: guide.id,
            accentColor = laneTheme.accent,
            isBoardLocked = isBoardLocked,
            tagPrefix = "trace_$playerIndex",
            modifier = Modifier
                .fillMaxWidth()
                .weight(1f)
        ) {
            Box(
                modifier = Modifier
                    .fillMaxHeight()
                    .aspectRatio(aspect, matchHeightConstraintsFirst = true)
                    .clip(RoundedCornerShape(16.dp))
                    .background(Color.White)
                    .border(1.5.dp, MaterialTheme.colorScheme.outlineVariant, RoundedCornerShape(16.dp))
                    .pointerInput(guide.id, bundleGuide?.templateId, isBoardLocked, state.selectedPresetIndex, state.isRainbow) {
                        detectDragGestures(
                            onDragStart = { pos ->
                                if (!isBoardLocked && size.width > 0 && size.height > 0) {
                                    onStartStroke(
                                        (pos.x / size.width).coerceIn(0f, 1f) to
                                            (pos.y / size.height).coerceIn(0f, 1f)
                                    )
                                }
                            },
                            onDrag = { change, _ ->
                                change.consume()
                                if (!isBoardLocked && size.width > 0 && size.height > 0) {
                                    onAppendPoint(
                                        (change.position.x / size.width).coerceIn(0f, 1f) to
                                            (change.position.y / size.height).coerceIn(0f, 1f)
                                    )
                                }
                            }
                        )
                    }
                    .testTag("trace_canvas_$playerIndex")
            ) {
                if (bundleGuide != null && !bundleGuide.underlayBitmap.isRecycled) {
                    Image(
                        bitmap = bundleGuide.underlayBitmap.asImageBitmap(),
                        contentDescription = bundleGuide.title,
                        contentScale = ContentScale.FillBounds,
                        modifier = Modifier.fillMaxSize()
                    )
                }

                Canvas(modifier = Modifier.fillMaxSize()) {
                    val w = size.width
                    val h = size.height

                    if (bundleGuide == null) {
                        // Light notebook horizontal guidelines for letters
                        if (guide.category == TraceCategory.LETTERS) {
                            listOf(0.18f, 0.50f, 0.82f).forEachIndexed { idx, y ->
                                drawLine(
                                    color = Color(0xFF93C5FD).copy(alpha = 0.5f),
                                    start = Offset(0.06f * w, y * h),
                                    end = Offset(0.94f * w, y * h),
                                    strokeWidth = 2.5f,
                                    pathEffect = if (idx == 1) PathEffect.dashPathEffect(floatArrayOf(10f, 8f), 0f) else null
                                )
                            }
                        }

                        // Dotted guide strokes
                        val dottedStroke = Stroke(
                            width = (w * 0.024f).coerceIn(6f, 12f),
                            cap = StrokeCap.Round,
                            join = StrokeJoin.Round,
                            pathEffect = PathEffect.dashPathEffect(floatArrayOf(16f, 16f), 0f)
                        )
                        guide.paths.forEach { pathPts ->
                            if (pathPts.size >= 2) {
                                val p = Path().apply {
                                    moveTo(pathPts[0].first * w, pathPts[0].second * h)
                                    for (i in 1 until pathPts.size) lineTo(pathPts[i].first * w, pathPts[i].second * h)
                                }
                                drawPath(p, color = Color(0xFFCBD5E1), style = dottedStroke)
                            }
                        }

                        // Green Start Dot on first guide point
                        guide.paths.firstOrNull()?.firstOrNull()?.let { (sx, sy) ->
                            drawCircle(
                                color = Color(0xFF10B981).copy(alpha = 0.25f),
                                radius = (w * 0.048f).coerceAtLeast(14f),
                                center = Offset(sx * w, sy * h)
                            )
                            drawCircle(
                                color = Color(0xFF10B981),
                                radius = (w * 0.026f).coerceAtLeast(8f),
                                center = Offset(sx * w, sy * h)
                            )
                        }
                    }

                    // Student's traced strokes
                    val strokeW = (w * 0.032f).coerceIn(8f, 18f)
                    state.strokes.forEach { stroke ->
                        val pts = stroke.points.map { Offset(it.first * w, it.second * h) }
                        if (stroke.isRainbow) {
                            for (i in 1 until pts.size) {
                                val hue = ((i * 15) % 360).toFloat()
                                drawLine(
                                    color = Color(AndroidColor.HSVToColor(floatArrayOf(hue, 0.88f, 0.96f))),
                                    start = pts[i - 1],
                                    end = pts[i],
                                    strokeWidth = strokeW,
                                    cap = StrokeCap.Round
                                )
                            }
                        } else if (pts.size == 1) {
                            drawCircle(color = stroke.color, radius = strokeW / 2f, center = pts[0])
                        } else if (pts.size >= 2) {
                            val p = Path().apply {
                                moveTo(pts[0].x, pts[0].y)
                                for (i in 1 until pts.size) lineTo(pts[i].x, pts[i].y)
                            }
                            drawPath(
                                p,
                                color = stroke.color,
                                style = Stroke(width = strokeW, cap = StrokeCap.Round, join = StrokeJoin.Round)
                            )
                        }
                    }
                }
            }
        }

        // Tracing Dock
        ResizableBottomToolbarContainer(
            tag = "trace_toolbar_resize_$playerIndex",
            compact = !isSinglePlayer
        ) {
        Surface(
            shape = RoundedCornerShape(16.dp),
            color = MaterialTheme.colorScheme.surface,
            border = BorderStroke(1.dp, MaterialTheme.colorScheme.outlineVariant),
            modifier = Modifier.fillMaxWidth()
        ) {
            Row(
                modifier = Modifier
                    .fillMaxWidth()
                    .padding(horizontal = 6.dp, vertical = 5.dp),
                verticalAlignment = Alignment.CenterVertically,
                horizontalArrangement = Arrangement.SpaceEvenly
            ) {
                DefaultFivePresets.forEachIndexed { idx, col ->
                    val selected = !state.isRainbow && state.selectedPresetIndex == idx
                    Box(
                        modifier = Modifier
                            .size(if (isSinglePlayer) 40.dp else 30.dp)
                            .clip(CircleShape)
                            .background(col)
                            .border(
                                width = if (selected) 3.dp else 1.5.dp,
                                color = if (selected) MaterialTheme.colorScheme.onSurface else Color.White,
                                shape = CircleShape
                            )
                            .clickable(enabled = !isBoardLocked) { onSelectPreset(idx) },
                        contentAlignment = Alignment.Center
                    ) {
                        Text(
                            text = "${idx + 1}",
                            style = MaterialTheme.typography.labelSmall,
                            fontWeight = FontWeight.ExtraBold,
                            color = contrastLabelColor(col)
                        )
                    }
                }

                IconButton(
                    onClick = onToggleRainbow,
                    enabled = !isBoardLocked,
                    modifier = Modifier
                        .size(34.dp)
                        .clip(RoundedCornerShape(8.dp))
                        .background(if (state.isRainbow) MaterialTheme.colorScheme.primaryContainer else Color.Transparent)
                ) {
                    Icon(imageVector = Icons.Rounded.AutoAwesome, contentDescription = "Rainbow", modifier = Modifier.size(18.dp))
                }

                IconButton(onClick = onUndo, enabled = !isBoardLocked && state.strokes.isNotEmpty(), modifier = Modifier.size(34.dp)) {
                    Icon(imageVector = Icons.AutoMirrored.Rounded.Undo, contentDescription = "Undo", modifier = Modifier.size(18.dp))
                }

                IconButton(onClick = onClear, enabled = !isBoardLocked && state.strokes.isNotEmpty(), modifier = Modifier.size(34.dp)) {
                    Icon(imageVector = Icons.Rounded.DeleteOutline, contentDescription = "Clear", tint = MaterialTheme.colorScheme.error, modifier = Modifier.size(18.dp))
                }

                IconButton(
                    onClick = onDone,
                    enabled = !isBoardLocked && state.strokes.isNotEmpty(),
                    modifier = Modifier
                        .size(34.dp)
                        .clip(RoundedCornerShape(8.dp))
                        .background(MaterialTheme.colorScheme.tertiaryContainer)
                ) {
                    Icon(imageVector = Icons.Rounded.CheckCircle, contentDescription = "Done", tint = MaterialTheme.colorScheme.tertiary, modifier = Modifier.size(19.dp))
                }
            }
        }
        }
    }
}

private fun renderBundleTraceToBitmap(
    bundleGuide: BundleTraceGuide,
    strokes: List<TraceStroke>
): Bitmap {
    val w = bundleGuide.underlayBitmap.width
    val h = bundleGuide.underlayBitmap.height
    val bmp = Bitmap.createBitmap(w, h, Bitmap.Config.ARGB_8888)
    val canvas = AndroidCanvas(bmp)
    canvas.drawColor(AndroidColor.WHITE)
    if (!bundleGuide.underlayBitmap.isRecycled) {
        canvas.drawBitmap(bundleGuide.underlayBitmap, null, Rect(0, 0, w, h), null)
    }

    val drawPaint = AndroidPaint(AndroidPaint.ANTI_ALIAS_FLAG).apply {
        style = AndroidPaint.Style.STROKE
        strokeWidth = w * 0.032f
        strokeCap = AndroidPaint.Cap.ROUND
        strokeJoin = AndroidPaint.Join.ROUND
    }
    strokes.forEach { stroke ->
        val pts = stroke.points.map { (it.first * w) to (it.second * h) }
        if (stroke.isRainbow) {
            for (i in 1 until pts.size) {
                drawPaint.color = AndroidColor.HSVToColor(floatArrayOf(((i * 15) % 360).toFloat(), 0.88f, 0.96f))
                canvas.drawLine(pts[i - 1].first, pts[i - 1].second, pts[i].first, pts[i].second, drawPaint)
            }
        } else if (pts.size >= 2) {
            drawPaint.color = stroke.color.toArgb()
            val p = AndroidPath().apply {
                moveTo(pts[0].first, pts[0].second)
                for (i in 1 until pts.size) lineTo(pts[i].first, pts[i].second)
            }
            canvas.drawPath(p, drawPaint)
        }
    }
    return bmp
}

private fun renderTraceToBitmap(
    guide: TraceGuide,
    strokes: List<TraceStroke>,
    sizePx: Int = 768
): Bitmap {
    val bmp = Bitmap.createBitmap(sizePx, sizePx, Bitmap.Config.ARGB_8888)
    val canvas = AndroidCanvas(bmp)
    canvas.drawColor(AndroidColor.WHITE)

    val w = sizePx.toFloat()
    val h = sizePx.toFloat()

    // Dotted guide
    val guidePaint = AndroidPaint(AndroidPaint.ANTI_ALIAS_FLAG).apply {
        style = AndroidPaint.Style.STROKE
        strokeWidth = w * 0.02f
        color = AndroidColor.rgb(203, 213, 225)
        strokeCap = AndroidPaint.Cap.ROUND
        pathEffect = DashPathEffect(floatArrayOf(18f, 18f), 0f)
    }
    guide.paths.forEach { pts ->
        if (pts.size >= 2) {
            val p = AndroidPath().apply {
                moveTo(pts[0].first * w, pts[0].second * h)
                for (i in 1 until pts.size) lineTo(pts[i].first * w, pts[i].second * h)
            }
            canvas.drawPath(p, guidePaint)
        }
    }

    // Traced strokes
    val drawPaint = AndroidPaint(AndroidPaint.ANTI_ALIAS_FLAG).apply {
        style = AndroidPaint.Style.STROKE
        strokeWidth = w * 0.032f
        strokeCap = AndroidPaint.Cap.ROUND
        strokeJoin = AndroidPaint.Join.ROUND
    }
    strokes.forEach { stroke ->
        val pts = stroke.points.map { (it.first * w) to (it.second * h) }
        if (stroke.isRainbow) {
            for (i in 1 until pts.size) {
                drawPaint.color = AndroidColor.HSVToColor(floatArrayOf(((i * 15) % 360).toFloat(), 0.88f, 0.96f))
                canvas.drawLine(pts[i - 1].first, pts[i - 1].second, pts[i].first, pts[i].second, drawPaint)
            }
        } else if (pts.size >= 2) {
            drawPaint.color = stroke.color.toArgb()
            val p = AndroidPath().apply {
                moveTo(pts[0].first, pts[0].second)
                for (i in 1 until pts.size) lineTo(pts[i].first, pts[i].second)
            }
            canvas.drawPath(p, drawPaint)
        }
    }
    return bmp
}
