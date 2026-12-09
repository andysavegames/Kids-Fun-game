package com.example.game.colorbynumber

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
import androidx.compose.material.icons.rounded.AutoAwesome
import androidx.compose.material.icons.rounded.CheckCircle
import androidx.compose.material.icons.rounded.DeleteOutline
import androidx.compose.material.icons.rounded.Inventory2
import androidx.compose.material.icons.rounded.RestartAlt
import androidx.compose.material.icons.rounded.SaveAlt
import androidx.compose.material.icons.rounded.Visibility
import androidx.compose.material.icons.rounded.VisibilityOff
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.FilledTonalButton
import androidx.compose.material3.FilledTonalIconButton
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
import com.example.ui.components.ReferencePreviewFloatingCard
import com.example.ui.components.WinnerCelebrationOverlay
import com.example.ui.components.contrastLabelColor
import com.example.ui.theme.DefaultFivePresets
import com.example.ui.theme.LocalIsDarkStudio
import com.example.ui.theme.PlayerLaneTheme
import com.example.viewmodel.DrawableUiState

private data class ColorByNumberLaneState(
    val filledRegions: Map<String, Int> = emptyMap(),
    val selectedPresetIndex: Int = 0,
    val hintText: String? = null,
    val completed: Boolean = false
)

/**
 * Game 2: Color by Number / Math Color (1–4 Player Vertical Split-Screen Ready).
 * - Teacher toggles between Class 1–2 (numbers 1–5) and Class 3–5 (quick sums like 2 + 3, 6 - 2).
 * - Supports both built-in vector puzzles and any downloaded Bundle drawings (auto-segmented)!
 */
@Composable
fun ColorByNumberStageScreen(
    uiState: DrawableUiState,
    bundleTemplates: List<ColoringTemplateEntity> = emptyList(),
    onNavigateBack: () -> Unit,
    onPlayerCountChange: (Int) -> Unit,
    onEditPlayerName: (Int) -> Unit,
    onTimerClick: () -> Unit,
    onPlayTapPop: () -> Unit,
    onPlayGentleNudge: () -> Unit,
    onTriggerWinner: (playerIndex: Int, title: String) -> Unit,
    onSaveArtworks: (title: String, bitmaps: List<Bitmap>) -> Unit,
    onDismissWinnerCelebration: () -> Unit,
    onRegisterSnapshotProvider: ((() -> List<Bitmap>)?) -> Unit
) {
    BackHandler(onBack = onNavigateBack)

    var puzzleIndex by remember { mutableIntStateOf(0) }
    var isMathMode by remember { mutableStateOf(false) } // false = Class 1-2 (1-5), true = Class 3-5 (Math)
    var showReference by remember { mutableStateOf(false) }
    var showBundlePicker by remember { mutableStateOf(false) }
    var selectedBundleTemplate by remember { mutableStateOf<ColoringTemplateEntity?>(null) }

    val bundlePuzzle by produceState<BundleSegmentedPuzzle?>(initialValue = null, selectedBundleTemplate?.id) {
        val target = selectedBundleTemplate
        value = if (target != null) BundleCrossGameAdapter.loadSegmentedPuzzle(target) else null
    }

    val puzzle = VectorArtPuzzleCatalog.allPuzzles[puzzleIndex % VectorArtPuzzleCatalog.allPuzzles.size]
    val activeTitle = bundlePuzzle?.title ?: puzzle.title
    val activeRegionCount = bundlePuzzle?.regions?.size ?: puzzle.regions.size

    val laneStates = remember {
        mutableStateListOf(
            ColorByNumberLaneState(),
            ColorByNumberLaneState(),
            ColorByNumberLaneState(),
            ColorByNumberLaneState()
        )
    }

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

    fun resetAllLanes() {
        for (i in 0 until 4) {
            laneStates[i] = ColorByNumberLaneState()
        }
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
                isMathMode = isMathMode,
                showReferenceColors = false
            )
        } else {
            renderVectorPuzzleToBitmap(puzzle, laneStates[idx].filledRegions, sizePx = sizePx)
        }
    }

    DisposableEffect(puzzle.id, bundlePuzzle?.templateId, uiState.playerCount) {
        onRegisterSnapshotProvider {
            (0 until uiState.playerCount).map { idx -> renderLaneBitmap(idx, 640) }
        }
        onDispose { onRegisterSnapshotProvider(null) }
    }

    Box(modifier = Modifier.fillMaxSize()) {
        MultiplayerSplitStage(
            game = uiState.activeGame,
            sessionSubtitle = "$activeTitle • ${if (isMathMode) "Class 3–5 Math" else "Class 1–2 (1–5)"}",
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
                // Class 1-2 vs Class 3-5 Math Toggle
                FilledTonalButton(
                    onClick = { isMathMode = !isMathMode },
                    modifier = Modifier.testTag("cbn_difficulty_toggle")
                ) {
                    Icon(
                        imageVector = Icons.Rounded.AutoAwesome,
                        contentDescription = null,
                        modifier = Modifier.size(16.dp)
                    )
                    Spacer(modifier = Modifier.width(4.dp))
                    Text(if (isMathMode) "Class 3–5" else "Class 1–2")
                }

                // Bundle Art Picker (when any Bundle is installed)
                if (bundleTemplates.isNotEmpty()) {
                    FilledTonalButton(
                        onClick = { showBundlePicker = true },
                        modifier = Modifier.testTag("cbn_bundle_art_button")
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

                // Cycle Picture
                FilledTonalButton(
                    onClick = {
                        val currentBundle = selectedBundleTemplate
                        if (currentBundle != null && bundleTemplates.isNotEmpty()) {
                            val curIdx = bundleTemplates.indexOfFirst { it.id == currentBundle.id }
                            selectedBundleTemplate = bundleTemplates[(curIdx + 1) % bundleTemplates.size]
                        } else {
                            puzzleIndex = (puzzleIndex + 1) % VectorArtPuzzleCatalog.allPuzzles.size
                        }
                        resetAllLanes()
                    },
                    modifier = Modifier.testTag("cbn_next_puzzle_button")
                ) {
                    Text(activeTitle)
                }

                // Reference Preview Toggle
                FilledTonalIconButton(
                    onClick = { showReference = !showReference },
                    modifier = Modifier.size(40.dp)
                ) {
                    Icon(
                        imageVector = if (showReference) Icons.Rounded.VisibilityOff else Icons.Rounded.Visibility,
                        contentDescription = "Reference Preview",
                        modifier = Modifier.size(19.dp)
                    )
                }

                // Save All
                Button(
                    onClick = {
                        val bitmaps = (0 until uiState.playerCount).map { idx -> renderLaneBitmap(idx, 768) }
                        onSaveArtworks("Color by Number — $activeTitle", bitmaps)
                    },
                    colors = ButtonDefaults.buttonColors(
                        containerColor = MaterialTheme.colorScheme.tertiary,
                        contentColor = MaterialTheme.colorScheme.onTertiary
                    ),
                    modifier = Modifier.testTag("cbn_save_button")
                ) {
                    Icon(imageVector = Icons.Rounded.SaveAlt, contentDescription = null, modifier = Modifier.size(17.dp))
                    Spacer(modifier = Modifier.width(4.dp))
                    Text("Save")
                }

                IconButton(
                    onClick = { resetAllLanes() },
                    modifier = Modifier.testTag("cbn_reset_all_button")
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
            val activeBundle = bundlePuzzle
            val bundleRenderBitmap = remember(activeBundle?.templateId, state.filledRegions, isMathMode) {
                activeBundle?.let { bp ->
                    val intMap = state.filledRegions.mapNotNull { (k, v) ->
                        k.toIntOrNull()?.let { it to v }
                    }.toMap()
                    bp.renderBitmap(
                        filledRegionColors = intMap,
                        showClues = true,
                        isMathMode = isMathMode,
                        showReferenceColors = false
                    )
                }
            }

            ColorByNumberLane(
                playerIndex = playerIndex,
                isSinglePlayer = uiState.playerCount == 1,
                laneTheme = laneTheme,
                puzzleTitle = activeTitle,
                puzzleRegionsCount = activeRegionCount,
                state = state,
                isMathMode = isMathMode,
                isBoardLocked = uiState.isBoardLocked,
                bundleBitmap = bundleRenderBitmap,
                canvasAspectRatio = if (activeBundle != null) {
                    activeBundle.width.toFloat() / activeBundle.height.toFloat()
                } else {
                    1f
                },
                drawPuzzle = { scope ->
                    scope.drawVectorColorPuzzle(
                        puzzle = puzzle,
                        filledRegionColorIndices = state.filledRegions,
                        showClues = true,
                        isMathMode = isMathMode
                    )
                },
                onSelectPreset = { slot ->
                    laneStates[playerIndex] = state.copy(selectedPresetIndex = slot, hintText = null)
                },
                onTapCanvas = { nx, ny ->
                    if (uiState.isBoardLocked) return@ColorByNumberLane
                    val bp = bundlePuzzle
                    if (bp != null) {
                        val region = bp.hitTest(nx, ny) ?: return@ColorByNumberLane
                        val key = region.regionId.toString()
                        if (state.filledRegions.containsKey(key)) return@ColorByNumberLane

                        if (region.targetColorIndex == state.selectedPresetIndex) {
                            onPlayTapPop()
                            val updatedMap = state.filledRegions + (key to state.selectedPresetIndex)
                            val isNowDone = updatedMap.size >= bp.regions.size
                            laneStates[playerIndex] = state.copy(
                                filledRegions = updatedMap,
                                hintText = null,
                                completed = isNowDone
                            )
                            if (isNowDone && !state.completed) {
                                onTriggerWinner(playerIndex, bp.title)
                            }
                        } else {
                            onPlayGentleNudge()
                            val clue = if (isMathMode) "Solve ${region.mathClue}!" else "Try color #${region.targetNumber}!"
                            laneStates[playerIndex] = state.copy(hintText = clue)
                        }
                    } else {
                        val region = puzzle.hitTest(nx, ny) ?: return@ColorByNumberLane
                        if (state.filledRegions.containsKey(region.id)) return@ColorByNumberLane

                        if (region.targetColorIndex == state.selectedPresetIndex) {
                            onPlayTapPop()
                            val updatedMap = state.filledRegions + (region.id to state.selectedPresetIndex)
                            val isNowDone = updatedMap.size >= puzzle.regions.size
                            laneStates[playerIndex] = state.copy(
                                filledRegions = updatedMap,
                                hintText = null,
                                completed = isNowDone
                            )
                            if (isNowDone && !state.completed) {
                                onTriggerWinner(playerIndex, puzzle.title)
                            }
                        } else {
                            onPlayGentleNudge()
                            val clue = if (isMathMode) "Solve ${region.mathClue}!" else "Try color #${region.targetNumber}!"
                            laneStates[playerIndex] = state.copy(hintText = clue)
                        }
                    }
                },
                onClearLane = {
                    laneStates[playerIndex] = ColorByNumberLaneState(selectedPresetIndex = state.selectedPresetIndex)
                },
                modifier = laneModifier
            )
        }

        if (showReference) {
            ReferencePreviewFloatingCard(
                title = "Color Guide",
                referenceBitmap = referenceBitmap,
                onClose = { showReference = false },
                modifier = Modifier
                    .align(Alignment.TopEnd)
                    .padding(top = 64.dp, end = 16.dp)
            )
        }

        if (showBundlePicker) {
            BundleDrawingPickerDialog(
                gameTitle = "Color by Number",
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
                        puzzleIndex = (puzzleIndex + 1) % VectorArtPuzzleCatalog.allPuzzles.size
                    }
                    resetAllLanes()
                }
            )
        }
    }
}

@Composable
private fun ColorByNumberLane(
    playerIndex: Int,
    isSinglePlayer: Boolean,
    laneTheme: PlayerLaneTheme,
    puzzleTitle: String,
    puzzleRegionsCount: Int,
    state: ColorByNumberLaneState,
    isMathMode: Boolean,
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
    val filledCount = state.filledRegions.size

    Column(
        modifier = modifier
            .fillMaxSize()
            .background(if (isSinglePlayer) MaterialTheme.colorScheme.background else laneTheme.surfaceTint(isDark))
            .padding(if (isSinglePlayer) 8.dp else 4.dp),
        horizontalAlignment = Alignment.CenterHorizontally,
        verticalArrangement = Arrangement.spacedBy(6.dp)
    ) {
        // Progress + Hint Strip
        Row(
            modifier = Modifier
                .fillMaxWidth()
                .padding(horizontal = 4.dp),
            verticalAlignment = Alignment.CenterVertically,
            horizontalArrangement = Arrangement.SpaceBetween
        ) {
            Row(
                verticalAlignment = Alignment.CenterVertically,
                horizontalArrangement = Arrangement.spacedBy(5.dp)
            ) {
                if (state.completed) {
                    Icon(
                        imageVector = Icons.Rounded.CheckCircle,
                        contentDescription = null,
                        tint = MaterialTheme.colorScheme.tertiary,
                        modifier = Modifier.size(18.dp)
                    )
                }
                Text(
                    text = if (state.completed) "Completed!" else "$filledCount / $puzzleRegionsCount colored",
                    style = MaterialTheme.typography.labelLarge,
                    color = if (state.completed) MaterialTheme.colorScheme.tertiary else MaterialTheme.colorScheme.onSurfaceVariant
                )
            }
            if (state.hintText != null) {
                Surface(
                    shape = RoundedCornerShape(8.dp),
                    color = MaterialTheme.colorScheme.secondaryContainer
                ) {
                    Text(
                        text = state.hintText,
                        style = MaterialTheme.typography.labelMedium,
                        color = MaterialTheme.colorScheme.onSecondaryContainer,
                        modifier = Modifier.padding(horizontal = 8.dp, vertical = 2.dp)
                    )
                }
            }
        }

        // Interactive Puzzle Canvas
        ZoomableGameCanvasBox(
            resetKey = puzzleTitle,
            accentColor = laneTheme.accent,
            isBoardLocked = isBoardLocked,
            tagPrefix = "cbn_$playerIndex",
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
                    .pointerInput(puzzleTitle, isMathMode, isBoardLocked, state.selectedPresetIndex, state.filledRegions, bundleBitmap) {
                        detectTapGestures { offset ->
                            if (!isBoardLocked && size.width > 0 && size.height > 0) {
                                onTapCanvas(offset.x / size.width.toFloat(), offset.y / size.height.toFloat())
                            }
                        }
                    }
                    .testTag("cbn_canvas_$playerIndex")
            ) {
                if (bundleBitmap != null && !bundleBitmap.isRecycled) {
                    Image(
                        bitmap = bundleBitmap.asImageBitmap(),
                        contentDescription = puzzleTitle,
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

        // 5 Numbered Color Preset Dock (1..5) + Clear
        ResizableBottomToolbarContainer(
            tag = "cbn_toolbar_resize_$playerIndex",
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
                    DefaultFivePresets.forEachIndexed { idx, color ->
                        val isSelected = state.selectedPresetIndex == idx
                        Box(
                            modifier = Modifier
                                .size(if (isSinglePlayer) 48.dp else 38.dp)
                                .clip(CircleShape)
                                .background(color)
                                .border(
                                    width = if (isSelected) 3.dp else 1.5.dp,
                                    color = if (isSelected) MaterialTheme.colorScheme.onSurface else Color.White,
                                    shape = CircleShape
                                )
                                .clickable(enabled = !isBoardLocked) { onSelectPreset(idx) }
                                .testTag("cbn_preset_${playerIndex}_${idx + 1}"),
                            contentAlignment = Alignment.Center
                        ) {
                            Text(
                                text = "${idx + 1}",
                                style = if (isSinglePlayer) MaterialTheme.typography.titleMedium else MaterialTheme.typography.labelLarge,
                                fontWeight = FontWeight.ExtraBold,
                                color = contrastLabelColor(color)
                            )
                        }
                    }

                    IconButton(
                        onClick = onClearLane,
                        enabled = !isBoardLocked && state.filledRegions.isNotEmpty(),
                        modifier = Modifier.size(38.dp)
                    ) {
                        Icon(
                            imageVector = Icons.Rounded.DeleteOutline,
                            contentDescription = "Clear Lane",
                            tint = MaterialTheme.colorScheme.error
                        )
                    }
                }
            }
        }
    }
}
