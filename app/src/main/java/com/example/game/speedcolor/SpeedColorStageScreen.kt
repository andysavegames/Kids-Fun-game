package com.example.game.speedcolor

import android.graphics.Bitmap
import androidx.activity.compose.BackHandler
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.gestures.detectTapGestures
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
import androidx.compose.material.icons.rounded.CheckCircle
import androidx.compose.material.icons.rounded.DeleteOutline
import androidx.compose.material.icons.rounded.FlashOn
import androidx.compose.material.icons.rounded.Inventory2
import androidx.compose.material.icons.rounded.RestartAlt
import androidx.compose.material.icons.rounded.SaveAlt
import androidx.compose.material.icons.rounded.Visibility
import androidx.compose.material.icons.rounded.VisibilityOff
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
import androidx.compose.runtime.produceState
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.asImageBitmap
import androidx.compose.ui.input.pointer.pointerInput
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import com.example.bundles.BundleCrossGameAdapter
import com.example.bundles.BundleDrawingPickerDialog
import com.example.bundles.BundleSegmentedPuzzle
import com.example.ui.components.ResizableBottomToolbarContainer
import com.example.ui.components.ZoomableGameCanvasBox
import com.example.data.ColoringTemplateEntity
import com.example.game.shared.VectorArtPuzzleCatalog
import com.example.game.shared.drawVectorColorPuzzle
import com.example.game.shared.renderVectorPuzzleToBitmap
import com.example.multiplayer.MultiplayerSplitStage
import com.example.ui.components.WinnerCelebrationOverlay
import com.example.ui.components.contrastLabelColor
import com.example.ui.theme.DefaultFivePresets
import com.example.ui.theme.LocalIsDarkStudio
import com.example.ui.theme.PlayerLaneTheme
import com.example.viewmodel.DrawableUiState
import kotlinx.coroutines.delay

private enum class SpeedReferenceMode(val label: String) {
    PEEK_15S("15s Peek"),
    ALWAYS_VISIBLE("Always Visible")
}

private data class SpeedColorLaneState(
    val filledRegions: Map<String, Int> = emptyMap(),
    val selectedPresetIndex: Int = 0,
    val won: Boolean = false
)

/**
 * Game 5: Speed Color Challenge (1–4 Player Vertical Split-Screen Ready).
 * - Teacher chooses between "15s Peek" (memory countdown) or "Always Visible" reference picture.
 * - Supports both built-in puzzles and any downloaded Bundle drawings (auto-colored reference)!
 */
@Composable
fun SpeedColorStageScreen(
    uiState: DrawableUiState,
    bundleTemplates: List<ColoringTemplateEntity> = emptyList(),
    onNavigateBack: () -> Unit,
    onPlayerCountChange: (Int) -> Unit,
    onEditPlayerName: (Int) -> Unit,
    onTimerClick: () -> Unit,
    onPlayTapPop: () -> Unit,
    onTriggerWinner: (playerIndex: Int, title: String) -> Unit,
    onSaveArtworks: (title: String, bitmaps: List<Bitmap>) -> Unit,
    onDismissWinnerCelebration: () -> Unit,
    onRegisterSnapshotProvider: ((() -> List<Bitmap>)?) -> Unit
) {
    BackHandler(onBack = onNavigateBack)

    var puzzleIndex by remember { mutableIntStateOf(0) }
    var referenceMode by remember { mutableStateOf(SpeedReferenceMode.PEEK_15S) }
    var peekSecondsLeft by remember { mutableIntStateOf(15) }
    var roundKey by remember { mutableIntStateOf(0) }
    var showBundlePicker by remember { mutableStateOf(false) }
    var selectedBundleTemplate by remember { mutableStateOf<ColoringTemplateEntity?>(null) }

    val bundlePuzzle by produceState<BundleSegmentedPuzzle?>(initialValue = null, selectedBundleTemplate?.id) {
        val target = selectedBundleTemplate
        value = if (target != null) BundleCrossGameAdapter.loadSegmentedPuzzle(target) else null
    }

    val puzzle = VectorArtPuzzleCatalog.allPuzzles[puzzleIndex % VectorArtPuzzleCatalog.allPuzzles.size]
    val activeTitle = bundlePuzzle?.title ?: puzzle.title

    val referenceBitmap = remember(puzzle.id, bundlePuzzle?.templateId) {
        val bp = bundlePuzzle
        if (bp != null) {
            bp.renderBitmap(
                filledRegionColors = emptyMap(),
                showClues = false,
                isMathMode = false,
                showReferenceColors = true
            )
        } else {
            renderVectorPuzzleToBitmap(puzzle, emptyMap(), showReferenceColors = true, sizePx = 512)
        }
    }

    val laneStates = remember {
        mutableStateListOf(
            SpeedColorLaneState(),
            SpeedColorLaneState(),
            SpeedColorLaneState(),
            SpeedColorLaneState()
        )
    }

    fun resetRound() {
        for (i in 0 until 4) {
            laneStates[i] = SpeedColorLaneState()
        }
        peekSecondsLeft = 15
        roundKey += 1
        onDismissWinnerCelebration()
    }

    fun renderLaneBitmap(idx: Int, sizePx: Int): Bitmap {
        val bp = bundlePuzzle
        return if (bp != null) {
            val intMap = laneStates[idx].filledRegions.mapNotNull { (k, v) ->
                k.toIntOrNull()?.let { it to v }
            }.toMap()
            bp.renderBitmap(
                filledRegionColors = intMap,
                showClues = false,
                isMathMode = false,
                showReferenceColors = false
            )
        } else {
            renderVectorPuzzleToBitmap(puzzle, laneStates[idx].filledRegions, sizePx = sizePx)
        }
    }

    LaunchedEffect(referenceMode, roundKey) {
        if (referenceMode == SpeedReferenceMode.PEEK_15S) {
            while (peekSecondsLeft > 0) {
                delay(1_000L)
                peekSecondsLeft = (peekSecondsLeft - 1).coerceAtLeast(0)
            }
        }
    }

    DisposableEffect(puzzle.id, bundlePuzzle?.templateId, uiState.playerCount) {
        onRegisterSnapshotProvider {
            (0 until uiState.playerCount).map { idx -> renderLaneBitmap(idx, 640) }
        }
        onDispose { onRegisterSnapshotProvider(null) }
    }

    val showReferencePicture = referenceMode == SpeedReferenceMode.ALWAYS_VISIBLE || peekSecondsLeft > 0

    Box(modifier = Modifier.fillMaxSize()) {
        Column(modifier = Modifier.fillMaxSize()) {
            MultiplayerSplitStage(
                game = uiState.activeGame,
                sessionSubtitle = "$activeTitle • ${referenceMode.label}",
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
                    // Toggle 15s Peek vs Always Visible
                    FilledTonalButton(
                        onClick = {
                            referenceMode = if (referenceMode == SpeedReferenceMode.PEEK_15S) {
                                SpeedReferenceMode.ALWAYS_VISIBLE
                            } else {
                                peekSecondsLeft = 15
                                roundKey += 1
                                SpeedReferenceMode.PEEK_15S
                            }
                        },
                        modifier = Modifier.testTag("speed_ref_mode_toggle")
                    ) {
                        Icon(
                            imageVector = if (referenceMode == SpeedReferenceMode.ALWAYS_VISIBLE) {
                                Icons.Rounded.Visibility
                            } else {
                                Icons.Rounded.FlashOn
                            },
                            contentDescription = null,
                            modifier = Modifier.size(16.dp)
                        )
                        Spacer(modifier = Modifier.width(4.dp))
                        Text(referenceMode.label)
                    }

                    // Bundle Art Picker
                    if (bundleTemplates.isNotEmpty()) {
                        FilledTonalButton(
                            onClick = { showBundlePicker = true },
                            modifier = Modifier.testTag("speed_bundle_art_button")
                        ) {
                            Icon(
                                imageVector = Icons.Rounded.Inventory2,
                                contentDescription = null,
                                modifier = Modifier.size(16.dp)
                            )
                            Spacer(modifier = Modifier.width(4.dp))
                            Text(if (selectedBundleTemplate != null) "Bundle Art ✓" else "Bundle Art")
                        }
                    }

                    // Next Picture
                    FilledTonalButton(
                        onClick = {
                            val cur = selectedBundleTemplate
                            if (cur != null && bundleTemplates.isNotEmpty()) {
                                val idx = bundleTemplates.indexOfFirst { it.id == cur.id }
                                selectedBundleTemplate = bundleTemplates[(idx + 1) % bundleTemplates.size]
                            } else {
                                puzzleIndex = (puzzleIndex + 1) % VectorArtPuzzleCatalog.allPuzzles.size
                            }
                            resetRound()
                        }
                    ) {
                        Text(activeTitle)
                    }

                    Button(
                        onClick = {
                            val bitmaps = (0 until uiState.playerCount).map { idx -> renderLaneBitmap(idx, 768) }
                            onSaveArtworks("Speed Color — $activeTitle", bitmaps)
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

                    IconButton(onClick = { resetRound() }) {
                        Icon(
                            imageVector = Icons.Rounded.RestartAlt,
                            contentDescription = "Reset Challenge",
                            tint = MaterialTheme.colorScheme.error
                        )
                    }
                }
            ) { playerIndex, laneTheme, laneModifier ->
                val state = laneStates[playerIndex]
                val bp = bundlePuzzle
                val correctCount = if (bp != null) {
                    bp.regions.count { r -> state.filledRegions[r.regionId.toString()] == r.targetColorIndex }
                } else {
                    puzzle.regions.count { r -> state.filledRegions[r.id] == r.targetColorIndex }
                }
                val totalRegions = (bp?.regions?.size ?: puzzle.regions.size).coerceAtLeast(1)
                val matchPercent = ((correctCount * 100f) / totalRegions).toInt()

                val bundleRenderBitmap = remember(bp?.templateId, state.filledRegions) {
                    bp?.let { segmented ->
                        val intMap = state.filledRegions.mapNotNull { (k, v) ->
                            k.toIntOrNull()?.let { it to v }
                        }.toMap()
                        segmented.renderBitmap(
                            filledRegionColors = intMap,
                            showClues = false,
                            isMathMode = false,
                            showReferenceColors = false
                        )
                    }
                }

                SpeedColorLane(
                    playerIndex = playerIndex,
                    isSinglePlayer = uiState.playerCount == 1,
                    laneTheme = laneTheme,
                    state = state,
                    matchPercent = matchPercent,
                    showReferenceBanner = showReferencePicture,
                    referenceBitmap = referenceBitmap,
                    peekSecondsLeft = if (referenceMode == SpeedReferenceMode.PEEK_15S) peekSecondsLeft else null,
                    onQuickPeek = {
                        peekSecondsLeft = 5
                        roundKey += 1
                    },
                    isBoardLocked = uiState.isBoardLocked,
                    bundleBitmap = bundleRenderBitmap,
                    canvasAspectRatio = if (bp != null) bp.width.toFloat() / bp.height.toFloat() else 1f,
                    drawPuzzle = { scope ->
                        scope.drawVectorColorPuzzle(
                            puzzle = puzzle,
                            filledRegionColorIndices = state.filledRegions,
                            showClues = false
                        )
                    },
                    onSelectPreset = { slot ->
                        laneStates[playerIndex] = state.copy(selectedPresetIndex = slot)
                    },
                    onTapCanvas = { nx, ny ->
                        if (uiState.isBoardLocked) return@SpeedColorLane
                        if (bp != null) {
                            val region = bp.hitTest(nx, ny) ?: return@SpeedColorLane
                            onPlayTapPop()
                            val updated = state.filledRegions + (region.regionId.toString() to state.selectedPresetIndex)
                            val allCorrect = bp.regions.all { r -> updated[r.regionId.toString()] == r.targetColorIndex }
                            laneStates[playerIndex] = state.copy(filledRegions = updated, won = allCorrect)
                            if (allCorrect && !state.won) {
                                onTriggerWinner(playerIndex, bp.title)
                            }
                        } else {
                            val region = puzzle.hitTest(nx, ny) ?: return@SpeedColorLane
                            onPlayTapPop()
                            val updated = state.filledRegions + (region.id to state.selectedPresetIndex)
                            val allCorrect = puzzle.regions.all { r -> updated[r.id] == r.targetColorIndex }
                            laneStates[playerIndex] = state.copy(filledRegions = updated, won = allCorrect)
                            if (allCorrect && !state.won) {
                                onTriggerWinner(playerIndex, puzzle.title)
                            }
                        }
                    },
                    onClearLane = {
                        laneStates[playerIndex] = SpeedColorLaneState(selectedPresetIndex = state.selectedPresetIndex)
                    },
                    modifier = laneModifier
                )
            }
        }

        if (showBundlePicker) {
            BundleDrawingPickerDialog(
                gameTitle = "Speed Color Challenge",
                bundleTemplates = bundleTemplates,
                selectedBundleTemplateId = selectedBundleTemplate?.id,
                onSelectBundleTemplate = { picked ->
                    selectedBundleTemplate = picked
                    resetRound()
                },
                onUseBuiltInPuzzles = {
                    selectedBundleTemplate = null
                    resetRound()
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
                        puzzleIndex = (puzzleIndex + 1) % VectorArtPuzzleCatalog.allPuzzles.size
                    }
                    resetRound()
                }
            )
        }
    }
}

@Composable
private fun SpeedColorLane(
    playerIndex: Int,
    isSinglePlayer: Boolean,
    laneTheme: PlayerLaneTheme,
    state: SpeedColorLaneState,
    matchPercent: Int,
    showReferenceBanner: Boolean,
    referenceBitmap: Bitmap,
    peekSecondsLeft: Int?,
    onQuickPeek: () -> Unit,
    isBoardLocked: Boolean,
    bundleBitmap: Bitmap?,
    canvasAspectRatio: Float,
    drawPuzzle: (androidx.compose.ui.graphics.drawscope.DrawScope) -> Unit,
    onSelectPreset: (Int) -> Unit,
    onTapCanvas: (Float, Float) -> Unit,
    onClearLane: () -> Unit,
    modifier: Modifier = Modifier
) {
    val isDark = LocalIsDarkStudio.current

    Column(
        modifier = modifier
            .fillMaxSize()
            .background(if (isSinglePlayer) MaterialTheme.colorScheme.background else laneTheme.surfaceTint(isDark))
            .padding(if (isSinglePlayer) 8.dp else 4.dp),
        horizontalAlignment = Alignment.CenterHorizontally,
        verticalArrangement = Arrangement.spacedBy(5.dp)
    ) {
        // Compact Reference Preview Strip + Live Accuracy %
        Surface(
            shape = RoundedCornerShape(12.dp),
            color = MaterialTheme.colorScheme.surface,
            border = BorderStroke(1.dp, MaterialTheme.colorScheme.outlineVariant),
            modifier = Modifier.fillMaxWidth()
        ) {
            Row(
                modifier = Modifier
                    .fillMaxWidth()
                    .padding(horizontal = 8.dp, vertical = 4.dp),
                verticalAlignment = Alignment.CenterVertically,
                horizontalArrangement = Arrangement.SpaceBetween
            ) {
                Row(
                    verticalAlignment = Alignment.CenterVertically,
                    horizontalArrangement = Arrangement.spacedBy(8.dp)
                ) {
                    if (showReferenceBanner) {
                        Image(
                            bitmap = referenceBitmap.asImageBitmap(),
                            contentDescription = "Target Reference",
                            contentScale = ContentScale.Fit,
                            modifier = Modifier
                                .size(if (isSinglePlayer) 64.dp else 46.dp)
                                .clip(RoundedCornerShape(8.dp))
                                .background(Color.White)
                                .border(1.dp, MaterialTheme.colorScheme.primary, RoundedCornerShape(8.dp))
                        )
                        Column {
                            Text(
                                text = if (peekSecondsLeft != null) "Memorize: ${peekSecondsLeft}s" else "Match Picture",
                                style = MaterialTheme.typography.labelMedium,
                                fontWeight = FontWeight.Bold,
                                color = if (peekSecondsLeft != null && peekSecondsLeft <= 5) MaterialTheme.colorScheme.error
                                else MaterialTheme.colorScheme.primary
                            )
                            Text(
                                text = "Tap regions to match!",
                                style = MaterialTheme.typography.labelSmall,
                                color = MaterialTheme.colorScheme.onSurfaceVariant
                            )
                        }
                    } else {
                        Box(
                            modifier = Modifier
                                .size(if (isSinglePlayer) 52.dp else 42.dp)
                                .clip(RoundedCornerShape(8.dp))
                                .background(MaterialTheme.colorScheme.secondaryContainer)
                                .clickable(onClick = onQuickPeek),
                            contentAlignment = Alignment.Center
                        ) {
                            Icon(
                                imageVector = Icons.Rounded.VisibilityOff,
                                contentDescription = "Peek Reference",
                                tint = MaterialTheme.colorScheme.onSecondaryContainer,
                                modifier = Modifier.size(20.dp)
                            )
                        }
                        Column {
                            Text(
                                text = "Memory Mode!",
                                style = MaterialTheme.typography.labelMedium,
                                fontWeight = FontWeight.Bold
                            )
                            Text(
                                text = "Tap eye for 5s peek",
                                style = MaterialTheme.typography.labelSmall,
                                color = MaterialTheme.colorScheme.primary,
                                modifier = Modifier.clickable(onClick = onQuickPeek)
                            )
                        }
                    }
                }

                // Live Accuracy Badge
                Surface(
                    shape = RoundedCornerShape(10.dp),
                    color = if (matchPercent == 100) MaterialTheme.colorScheme.tertiary
                    else MaterialTheme.colorScheme.primaryContainer
                ) {
                    Row(
                        modifier = Modifier.padding(horizontal = 8.dp, vertical = 4.dp),
                        verticalAlignment = Alignment.CenterVertically,
                        horizontalArrangement = Arrangement.spacedBy(3.dp)
                    ) {
                        if (matchPercent == 100) {
                            Icon(
                                imageVector = Icons.Rounded.CheckCircle,
                                contentDescription = null,
                                tint = Color.White,
                                modifier = Modifier.size(14.dp)
                            )
                        }
                        Text(
                            text = "$matchPercent%",
                            style = MaterialTheme.typography.labelLarge,
                            fontWeight = FontWeight.ExtraBold,
                            color = if (matchPercent == 100) Color.White
                            else MaterialTheme.colorScheme.onPrimaryContainer
                        )
                    }
                }
            }
        }

        // Canvas
        ZoomableGameCanvasBox(
            resetKey = bundleBitmap ?: playerIndex,
            accentColor = laneTheme.accent,
            isBoardLocked = isBoardLocked,
            tagPrefix = "speed_$playerIndex",
            modifier = Modifier
                .fillMaxWidth()
                .weight(1f)
        ) {
            Box(
                modifier = Modifier
                    .fillMaxHeight()
                    .aspectRatio(canvasAspectRatio, matchHeightConstraintsFirst = true)
                    .clip(RoundedCornerShape(16.dp))
                    .background(Color.White)
                    .border(1.5.dp, MaterialTheme.colorScheme.outlineVariant, RoundedCornerShape(16.dp))
                    .pointerInput(isBoardLocked, state.selectedPresetIndex, state.filledRegions, bundleBitmap) {
                        detectTapGestures { offset ->
                            if (!isBoardLocked && size.width > 0 && size.height > 0) {
                                onTapCanvas(offset.x / size.width, offset.y / size.height)
                            }
                        }
                    }
                    .testTag("speed_canvas_$playerIndex")
            ) {
                if (bundleBitmap != null && !bundleBitmap.isRecycled) {
                    Image(
                        bitmap = bundleBitmap.asImageBitmap(),
                        contentDescription = "Speed color canvas",
                        contentScale = ContentScale.FillBounds,
                        modifier = Modifier.fillMaxSize()
                    )
                } else {
                    Canvas(modifier = Modifier.fillMaxSize()) {
                        drawPuzzle(this)
                    }
                }
            }
        }

        // 5 Presets Dock + Clear
        ResizableBottomToolbarContainer(
            tag = "speed_toolbar_resize_$playerIndex",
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
                    .padding(horizontal = 8.dp, vertical = 6.dp),
                verticalAlignment = Alignment.CenterVertically,
                horizontalArrangement = Arrangement.SpaceEvenly
            ) {
                DefaultFivePresets.forEachIndexed { idx, col ->
                    val selected = state.selectedPresetIndex == idx
                    Box(
                        modifier = Modifier
                            .size(if (isSinglePlayer) 46.dp else 36.dp)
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
                            style = MaterialTheme.typography.labelLarge,
                            fontWeight = FontWeight.ExtraBold,
                            color = contrastLabelColor(col)
                        )
                    }
                }
                IconButton(
                    onClick = onClearLane,
                    enabled = !isBoardLocked && state.filledRegions.isNotEmpty(),
                    modifier = Modifier.size(36.dp)
                ) {
                    Icon(
                        imageVector = Icons.Rounded.DeleteOutline,
                        contentDescription = "Clear",
                        tint = MaterialTheme.colorScheme.error
                    )
                }
            }
        }
        }
    }
}
