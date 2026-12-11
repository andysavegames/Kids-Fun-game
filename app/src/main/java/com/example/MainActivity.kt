package com.example

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.activity.result.PickVisualMediaRequest
import androidx.activity.result.contract.ActivityResultContracts
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.BoxWithConstraints
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.material3.Scaffold
import androidx.compose.runtime.Composable
import androidx.compose.runtime.CompositionLocalProvider
import androidx.compose.runtime.getValue
import androidx.compose.runtime.key
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.unit.Density
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import androidx.lifecycle.viewmodel.compose.viewModel
import com.example.bundles.BundleGameType
import com.example.bundles.GitHubBundleManager
import com.example.multiplayer.ClassroomTimerControls
import com.example.multiplayer.GameQuickSettingsControls
import com.example.multiplayer.LocalClassroomTimerControls
import com.example.multiplayer.LocalGameQuickSettingsControls
import kotlin.math.min
import com.example.game.colorbynumber.ColorByNumberStageScreen
import com.example.game.connectdots.ConnectDotsStageScreen
import com.example.game.fractionpizza.FractionPizzaStageScreen
import com.example.game.jigsawpuzzle.JigsawPuzzleStageScreen
import com.example.game.mandala.MandalaKaleidoscopeStageScreen
import com.example.game.mathrace.MathRaceStageScreen
import com.example.game.mazerunner.MazeRunnerStageScreen
import com.example.game.memoryflip.MemoryFlipStageScreen
import com.example.game.patternquest.PatternQuestStageScreen
import com.example.game.phonicsmatch.PhonicsMatchStageScreen
import com.example.game.pixelart.PixelArtStageScreen
import com.example.game.scratchreveal.ScratchRevealStageScreen
import com.example.game.speedcolor.SpeedColorStageScreen
import com.example.game.spellingpop.SpellingPopStageScreen
import com.example.game.spotthedifference.SpotTheDifferenceStageScreen
import com.example.game.stickercollage.StickerCollageStageScreen
import com.example.game.symmetry.SymmetryDrawStageScreen
import com.example.game.traceshapes.TraceShapesStageScreen
import com.example.game.wordscramble.WordScrambleStageScreen
import com.example.game.wordsearch.WordSearchStageScreen
import com.example.multiplayer.DrawableGameRegistry
import com.example.ui.components.CanvasGestureControls
import com.example.ui.components.ClassroomTimerDialog
import com.example.ui.components.ConfettiShowcaseOverlay
import com.example.ui.components.ImportNameDialog
import com.example.ui.components.InGameQuickSettingsDialog
import com.example.ui.components.LocalCanvasGestureControls
import com.example.ui.components.LocalToolbarScaleControls
import com.example.ui.components.ProcessingImportOverlay
import com.example.ui.components.StartupUpdateDialog
import com.example.ui.components.StudentNameEditDialog
import com.example.ui.components.ToolbarScaleControls
import com.example.ui.screens.DrawingSelectScreen
import com.example.ui.screens.FillTheColorStageScreen
import com.example.ui.screens.GalleryScreen
import com.example.ui.screens.GameSelectScreen
import com.example.ui.screens.ModeSelectScreen
import com.example.ui.screens.PackagesScreen
import com.example.ui.screens.PlayerCountSelectScreen
import com.example.ui.screens.SettingsScreen
import com.example.ui.theme.DrawableTheme
import com.example.viewmodel.DrawableScreen
import com.example.viewmodel.DrawableViewModel

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContent {
            val viewModel: DrawableViewModel = viewModel()
            val soundSettings by viewModel.soundSettings.collectAsStateWithLifecycle()
            UniformViewportScaleContainer {
                DrawableTheme(themeMode = soundSettings.themeMode) {
                    DrawableAppRoot(viewModel = viewModel)
                }
            }
        }
    }
}

/**
 * Normalizes UI density proportionally against a consistent 1120x650 landscape reference canvas
 * so the app looks identical in layout, font size, card proportions, and 2P–4P split spacing
 * across small phones, medium tablets, and giant 65"/75"/86" 4K classroom smart boards.
 */
@Composable
private fun UniformViewportScaleContainer(
    content: @Composable () -> Unit
) {
    val baseDensity = LocalDensity.current
    BoxWithConstraints(modifier = Modifier.fillMaxSize()) {
        val widthPx = constraints.maxWidth.toFloat()
        val heightPx = constraints.maxHeight.toFloat()
        val targetDensity = if (widthPx > 0f && heightPx > 0f) {
            val scaleW = widthPx / 1120f
            val scaleH = heightPx / 650f
            min(scaleW, scaleH).coerceIn(0.55f, 5.5f)
        } else {
            baseDensity.density
        }
        val uniformDensity = remember(targetDensity) {
            Density(density = targetDensity, fontScale = 1.0f)
        }
        CompositionLocalProvider(LocalDensity provides uniformDensity) {
            content()
        }
    }
}

@Composable
private fun DrawableAppRoot(
    viewModel: DrawableViewModel
) {
    val uiState by viewModel.uiState.collectAsStateWithLifecycle()
    val templates by viewModel.templates.collectAsStateWithLifecycle()
    val savedArtworks by viewModel.savedArtworks.collectAsStateWithLifecycle()
    val updateState by viewModel.updateState.collectAsStateWithLifecycle()
    val soundSettings by viewModel.soundSettings.collectAsStateWithLifecycle()
    val bundleCatalogState by viewModel.bundleCatalogState.collectAsStateWithLifecycle()
    val bundleTemplates = remember(templates) {
        templates.filter { !it.isBuiltIn && it.bundleId.isNotBlank() }
    }
    val colorFillBundleTemplates = remember(bundleTemplates, bundleCatalogState.bundles) {
        bundleTemplates.filter {
            GitHubBundleManager.resolveGameType(it.bundleId, bundleCatalogState.bundles) == BundleGameType.COLOR_FILL
        }
    }
    val jigsawBundleTemplates = remember(bundleTemplates, bundleCatalogState.bundles) {
        bundleTemplates.filter {
            GitHubBundleManager.resolveGameType(it.bundleId, bundleCatalogState.bundles) == BundleGameType.JIGSAW
        }
    }
    var editingPlayerNameIndex by remember { mutableStateOf<Int?>(null) }
    var showTimerDialog by remember { mutableStateOf(false) }
    var showInGameQuickSettings by remember { mutableStateOf(false) }

    val photoPickerLauncher = rememberLauncherForActivityResult(
        contract = ActivityResultContracts.PickVisualMedia(),
        onResult = { uri ->
            if (uri != null) {
                viewModel.onPhotoPickedForImport(uri)
            }
        }
    )

    val launchImportPicker: () -> Unit = {
        photoPickerLauncher.launch(
            PickVisualMediaRequest(ActivityResultContracts.PickVisualMedia.ImageOnly)
        )
    }

    val timerControls = remember(soundSettings.defaultTimerMinutes) {
        ClassroomTimerControls(
            defaultMinutes = soundSettings.defaultTimerMinutes,
            onStartOrToggle = viewModel::startOrToggleClassroomTimer,
            onResetToPaused = { viewModel.resetTimerToPaused() }
        )
    }

    val canvasGestureControls = remember(
        soundSettings.twoFingerPanZoomEnabled,
        soundSettings.zoomControlsMinimizedByDefault
    ) {
        CanvasGestureControls(
            twoFingerPanZoomEnabled = soundSettings.twoFingerPanZoomEnabled,
            zoomControlsMinimizedByDefault = soundSettings.zoomControlsMinimizedByDefault,
            onToggleTwoFingerPanZoom = viewModel::toggleTwoFingerPanZoom,
            onToggleZoomMinimizedByDefault = viewModel::toggleZoomControlsMinimizedByDefault
        )
    }

    val toolbarScaleControls = remember(
        soundSettings.toolbarScale,
        soundSettings.toolbarHeightFraction,
        soundSettings.toolbarDragResizeEnabled
    ) {
        ToolbarScaleControls(
            scale = soundSettings.toolbarScale,
            verticalHeightFraction = soundSettings.toolbarHeightFraction,
            dragResizeEnabled = soundSettings.toolbarDragResizeEnabled,
            onScaleChange = viewModel::setToolbarScale,
            onVerticalHeightChange = viewModel::setToolbarHeightFraction,
            onToggleDragResize = viewModel::toggleToolbarDragResize
        )
    }

    val quickSettingsControls = remember {
        GameQuickSettingsControls(
            onOpenQuickSettings = { showInGameQuickSettings = true }
        )
    }

    CompositionLocalProvider(
        LocalClassroomTimerControls provides timerControls,
        LocalCanvasGestureControls provides canvasGestureControls,
        LocalToolbarScaleControls provides toolbarScaleControls,
        LocalGameQuickSettingsControls provides quickSettingsControls
    ) {
        Scaffold(
            modifier = Modifier.fillMaxSize()
        ) { _ ->
            Box(modifier = Modifier.fillMaxSize()) {
            when (uiState.currentScreen) {
                DrawableScreen.MODE_SELECT -> {
                    ModeSelectScreen(
                        selectedMultiplayerCount = uiState.lastMultiplayerCount,
                        savedArtworkCount = savedArtworks.size,
                        installedBundleDrawingCount = bundleTemplates.size,
                        onStartSinglePlayer = viewModel::selectSinglePlayerMode,
                        onOpenMultiplayerCountSelect = viewModel::openMultiplayerCountSelect,
                        onOpenPackages = { viewModel.navigateToPackages() },
                        onOpenGallery = viewModel::navigateToGallery,
                        onOpenSettings = viewModel::navigateToSettings
                    )
                }

                DrawableScreen.PLAYER_COUNT_SELECT -> {
                    PlayerCountSelectScreen(
                        selectedPlayerCount = uiState.lastMultiplayerCount,
                        onSelectPlayerCount = viewModel::updatePreferredMultiplayerCount,
                        onConfirmPlayerCount = viewModel::confirmMultiplayerCount,
                        onNavigateBack = viewModel::navigateToModeSelect
                    )
                }

                DrawableScreen.GAME_SELECT -> {
                    GameSelectScreen(
                        playerCount = uiState.playerCount,
                        onSelectGame = viewModel::selectGame,
                        onNavigateBack = viewModel::navigateBackFromGameSelect
                    )
                }

                DrawableScreen.DRAWING_SELECT -> {
                    DrawingSelectScreen(
                        game = uiState.activeGame,
                        playerCount = uiState.playerCount,
                        templates = templates,
                        selectedTemplateId = uiState.selectedTemplate?.id,
                        bundleCatalogState = bundleCatalogState,
                        isImportingWebImage = uiState.isImportingImage,
                        onRefreshBundleCatalog = viewModel::refreshBundleCatalog,
                        onInstallBundle = viewModel::installBundle,
                        onRemoveBundle = viewModel::removeBundle,
                        onImportWebImageUrl = viewModel::importWebImageUrlAndPlay,
                        onImportCroppedBitmap = viewModel::importBitmapDirectAndPlay,
                        onSelectTemplateAndPlay = viewModel::openGameWithTemplate,
                        onDeleteImportedTemplate = viewModel::deleteImportedTemplate,
                        onImportDrawingClick = launchImportPicker,
                        onNavigateBack = viewModel::navigateBackToGameSelect
                    )
                }

                DrawableScreen.GAME_STAGE -> {
                    key(uiState.activeGame.id, uiState.gameResetToken) {
                        when (uiState.activeGame.id) {
                            DrawableGameRegistry.GAME_FILL_THE_COLOR -> {
                                FillTheColorStageScreen(
                                    uiState = uiState,
                                    laneSessions = viewModel.laneSessions,
                                    onNavigateBack = viewModel::navigateBackFromStage,
                                    onPlayerCountChange = viewModel::setPlayerCount,
                                    onEditPlayerName = { editingPlayerNameIndex = it },
                                    onTimerClick = { showTimerDialog = true },
                                    onToggleReferencePreview = viewModel::toggleReferencePreview,
                                    onOpenDrawingPicker = viewModel::openDrawingPickerFromStage,
                                    onImportDrawingClick = launchImportPicker,
                                    onSaveAllClick = viewModel::saveAllActiveArtworks,
                                    onResetAllBoardsAndPresets = viewModel::clearAllActiveLanesAndResetPresets,
                                    onPlayerSelectTool = viewModel::selectPlayerTool,
                                    onPlayerBrushStrokeChange = viewModel::setPlayerBrushStrokePx,
                                    onPlayerSelectPreset = viewModel::selectPlayerPreset,
                                    onPlayerApplyCustomColor = viewModel::applyPlayerCustomColor,
                                    onPlayerAssignCustomColorToPreset = viewModel::assignCustomColorToPreset,
                                    onPlayerTapFill = viewModel::onPlayerTapFill,
                                    onPlayerBeginStroke = viewModel::onPlayerBeginStroke,
                                    onPlayerDrawSegment = viewModel::onPlayerDrawSegment,
                                    onPlayerEndStroke = viewModel::onPlayerEndStroke,
                                    onPlayerUndo = viewModel::undoPlayer,
                                    onPlayerRedo = viewModel::redoPlayer,
                                    onPlayerClearLane = viewModel::clearPlayerLane,
                                    onPlayerMarkDone = viewModel::markPlayerDone,
                                    onPlayerToggleBackgroundLock = viewModel::togglePlayerBackgroundLock,
                                    onToggleAllBackgroundLock = viewModel::toggleAllBackgroundLock,
                                    onDismissWinnerCelebration = viewModel::dismissWinnerCelebration,
                                    onPlayNewRound = viewModel::playNewRound
                                )
                            }

                            DrawableGameRegistry.GAME_COLOR_BY_NUMBER -> {
                                ColorByNumberStageScreen(
                                    uiState = uiState,
                                    bundleTemplates = colorFillBundleTemplates,
                                    onNavigateBack = viewModel::navigateBackFromStage,
                                    onPlayerCountChange = viewModel::setPlayerCount,
                                    onEditPlayerName = { editingPlayerNameIndex = it },
                                    onTimerClick = { showTimerDialog = true },
                                    onPlayTapPop = viewModel::playTapPopSound,
                                    onPlayGentleNudge = viewModel::playGentleNudgeSound,
                                    onTriggerWinner = viewModel::triggerGameWinner,
                                    onSaveArtworks = viewModel::saveRenderedArtworks,
                                    onDismissWinnerCelebration = viewModel::dismissWinnerCelebration,
                                    onRegisterSnapshotProvider = viewModel::registerGameSnapshotProvider
                                )
                            }

                            DrawableGameRegistry.GAME_SYMMETRY_DRAW -> {
                                SymmetryDrawStageScreen(
                                    uiState = uiState,
                                    onNavigateBack = viewModel::navigateBackFromStage,
                                    onPlayerCountChange = viewModel::setPlayerCount,
                                    onEditPlayerName = { editingPlayerNameIndex = it },
                                    onTimerClick = { showTimerDialog = true },
                                    onTriggerWinner = viewModel::triggerGameWinner,
                                    onSaveArtworks = viewModel::saveRenderedArtworks,
                                    onDismissWinnerCelebration = viewModel::dismissWinnerCelebration,
                                    onRegisterSnapshotProvider = viewModel::registerGameSnapshotProvider
                                )
                            }

                            DrawableGameRegistry.GAME_CONNECT_DOTS -> {
                                ConnectDotsStageScreen(
                                    uiState = uiState,
                                    onNavigateBack = viewModel::navigateBackFromStage,
                                    onPlayerCountChange = viewModel::setPlayerCount,
                                    onEditPlayerName = { editingPlayerNameIndex = it },
                                    onTimerClick = { showTimerDialog = true },
                                    onPlayTapPop = viewModel::playTapPopSound,
                                    onPlayGentleNudge = viewModel::playGentleNudgeSound,
                                    onTriggerWinner = viewModel::triggerGameWinner,
                                    onSaveArtworks = viewModel::saveRenderedArtworks,
                                    onDismissWinnerCelebration = viewModel::dismissWinnerCelebration,
                                    onRegisterSnapshotProvider = viewModel::registerGameSnapshotProvider
                                )
                            }

                            DrawableGameRegistry.GAME_SPEED_COLOR -> {
                                SpeedColorStageScreen(
                                    uiState = uiState,
                                    bundleTemplates = colorFillBundleTemplates,
                                    onNavigateBack = viewModel::navigateBackFromStage,
                                    onPlayerCountChange = viewModel::setPlayerCount,
                                    onEditPlayerName = { editingPlayerNameIndex = it },
                                    onTimerClick = { showTimerDialog = true },
                                    onPlayTapPop = viewModel::playTapPopSound,
                                    onTriggerWinner = viewModel::triggerGameWinner,
                                    onSaveArtworks = viewModel::saveRenderedArtworks,
                                    onDismissWinnerCelebration = viewModel::dismissWinnerCelebration,
                                    onRegisterSnapshotProvider = viewModel::registerGameSnapshotProvider
                                )
                            }

                            DrawableGameRegistry.GAME_TRACE_SHAPES -> {
                                TraceShapesStageScreen(
                                    uiState = uiState,
                                    bundleTemplates = colorFillBundleTemplates,
                                    onNavigateBack = viewModel::navigateBackFromStage,
                                    onPlayerCountChange = viewModel::setPlayerCount,
                                    onEditPlayerName = { editingPlayerNameIndex = it },
                                    onTimerClick = { showTimerDialog = true },
                                    onTriggerWinner = viewModel::triggerGameWinner,
                                    onSaveArtworks = viewModel::saveRenderedArtworks,
                                    onDismissWinnerCelebration = viewModel::dismissWinnerCelebration,
                                    onRegisterSnapshotProvider = viewModel::registerGameSnapshotProvider
                                )
                            }

                            DrawableGameRegistry.GAME_STICKER_COLLAGE -> {
                                StickerCollageStageScreen(
                                    uiState = uiState,
                                    onNavigateBack = viewModel::navigateBackFromStage,
                                    onPlayerCountChange = viewModel::setPlayerCount,
                                    onEditPlayerName = { editingPlayerNameIndex = it },
                                    onTimerClick = { showTimerDialog = true },
                                    onPlayTapPop = viewModel::playTapPopSound,
                                    onTriggerWinner = viewModel::triggerGameWinner,
                                    onSaveArtworks = viewModel::saveRenderedArtworks,
                                    onDismissWinnerCelebration = viewModel::dismissWinnerCelebration,
                                    onRegisterSnapshotProvider = viewModel::registerGameSnapshotProvider
                                )
                            }

                            DrawableGameRegistry.GAME_PIXEL_ART -> {
                                PixelArtStageScreen(
                                    uiState = uiState,
                                    onNavigateBack = viewModel::navigateBackFromStage,
                                    onPlayerCountChange = viewModel::setPlayerCount,
                                    onEditPlayerName = { editingPlayerNameIndex = it },
                                    onTimerClick = { showTimerDialog = true },
                                    onPlayTapPop = viewModel::playTapPopSound,
                                    onTriggerWinner = viewModel::triggerGameWinner,
                                    onSaveArtworks = viewModel::saveRenderedArtworks,
                                    onDismissWinnerCelebration = viewModel::dismissWinnerCelebration,
                                    onRegisterSnapshotProvider = viewModel::registerGameSnapshotProvider,
                                    onRegisterProgressProvider = viewModel::registerGameProgressProvider
                                )
                            }

                            DrawableGameRegistry.GAME_MAZE_RUNNER -> {
                                MazeRunnerStageScreen(
                                    uiState = uiState,
                                    onNavigateBack = viewModel::navigateBackFromStage,
                                    onPlayerCountChange = viewModel::setPlayerCount,
                                    onEditPlayerName = { editingPlayerNameIndex = it },
                                    onTimerClick = { showTimerDialog = true },
                                    onPlayTapPop = viewModel::playTapPopSound,
                                    onPlayGentleNudge = viewModel::playGentleNudgeSound,
                                    onTriggerWinner = viewModel::triggerGameWinner,
                                    onSaveArtworks = viewModel::saveRenderedArtworks,
                                    onDismissWinnerCelebration = viewModel::dismissWinnerCelebration,
                                    onRegisterSnapshotProvider = viewModel::registerGameSnapshotProvider,
                                    onRegisterProgressProvider = viewModel::registerGameProgressProvider
                                )
                            }

                            DrawableGameRegistry.GAME_MANDALA_KALEIDOSCOPE -> {
                                MandalaKaleidoscopeStageScreen(
                                    uiState = uiState,
                                    onNavigateBack = viewModel::navigateBackFromStage,
                                    onPlayerCountChange = viewModel::setPlayerCount,
                                    onEditPlayerName = { editingPlayerNameIndex = it },
                                    onTimerClick = { showTimerDialog = true },
                                    onTriggerWinner = viewModel::triggerGameWinner,
                                    onSaveArtworks = viewModel::saveRenderedArtworks,
                                    onDismissWinnerCelebration = viewModel::dismissWinnerCelebration,
                                    onRegisterSnapshotProvider = viewModel::registerGameSnapshotProvider,
                                    onRegisterProgressProvider = viewModel::registerGameProgressProvider
                                )
                            }

                            DrawableGameRegistry.GAME_SCRATCH_REVEAL -> {
                                ScratchRevealStageScreen(
                                    uiState = uiState,
                                    onNavigateBack = viewModel::navigateBackFromStage,
                                    onPlayerCountChange = viewModel::setPlayerCount,
                                    onEditPlayerName = { editingPlayerNameIndex = it },
                                    onTimerClick = { showTimerDialog = true },
                                    onPlayTapPop = viewModel::playTapPopSound,
                                    onTriggerWinner = viewModel::triggerGameWinner,
                                    onSaveArtworks = viewModel::saveRenderedArtworks,
                                    onDismissWinnerCelebration = viewModel::dismissWinnerCelebration,
                                    onRegisterSnapshotProvider = viewModel::registerGameSnapshotProvider,
                                    onRegisterProgressProvider = viewModel::registerGameProgressProvider
                                )
                            }

                            DrawableGameRegistry.GAME_SPELLING_POP -> {
                                SpellingPopStageScreen(
                                    uiState = uiState,
                                    onNavigateBack = viewModel::navigateBackFromStage,
                                    onPlayerCountChange = viewModel::setPlayerCount,
                                    onEditPlayerName = { editingPlayerNameIndex = it },
                                    onTimerClick = { showTimerDialog = true },
                                    onPlayTapPop = viewModel::playTapPopSound,
                                    onPlayGentleNudge = viewModel::playGentleNudgeSound,
                                    onTriggerWinner = viewModel::triggerGameWinner,
                                    onSaveArtworks = viewModel::saveRenderedArtworks,
                                    onDismissWinnerCelebration = viewModel::dismissWinnerCelebration,
                                    onRegisterSnapshotProvider = viewModel::registerGameSnapshotProvider,
                                    onRegisterProgressProvider = viewModel::registerGameProgressProvider
                                )
                            }

                            DrawableGameRegistry.GAME_MATH_RACE -> {
                                MathRaceStageScreen(
                                    uiState = uiState,
                                    onNavigateBack = viewModel::navigateBackFromStage,
                                    onPlayerCountChange = viewModel::setPlayerCount,
                                    onEditPlayerName = { editingPlayerNameIndex = it },
                                    onTimerClick = { showTimerDialog = true },
                                    onPlayTapPop = viewModel::playTapPopSound,
                                    onPlayGentleNudge = viewModel::playGentleNudgeSound,
                                    onTriggerWinner = viewModel::triggerGameWinner,
                                    onSaveArtworks = viewModel::saveRenderedArtworks,
                                    onDismissWinnerCelebration = viewModel::dismissWinnerCelebration,
                                    onRegisterSnapshotProvider = viewModel::registerGameSnapshotProvider,
                                    onRegisterProgressProvider = viewModel::registerGameProgressProvider
                                )
                            }

                            DrawableGameRegistry.GAME_MEMORY_FLIP -> {
                                MemoryFlipStageScreen(
                                    uiState = uiState,
                                    onNavigateBack = viewModel::navigateBackFromStage,
                                    onPlayerCountChange = viewModel::setPlayerCount,
                                    onEditPlayerName = { editingPlayerNameIndex = it },
                                    onTimerClick = { showTimerDialog = true },
                                    onPlayTapPop = viewModel::playTapPopSound,
                                    onPlayGentleNudge = viewModel::playGentleNudgeSound,
                                    onTriggerWinner = viewModel::triggerGameWinner,
                                    onSaveArtworks = viewModel::saveRenderedArtworks,
                                    onDismissWinnerCelebration = viewModel::dismissWinnerCelebration,
                                    onRegisterSnapshotProvider = viewModel::registerGameSnapshotProvider,
                                    onRegisterProgressProvider = viewModel::registerGameProgressProvider
                                )
                            }

                            DrawableGameRegistry.GAME_PATTERN_QUEST -> {
                                PatternQuestStageScreen(
                                    uiState = uiState,
                                    onNavigateBack = viewModel::navigateBackFromStage,
                                    onPlayerCountChange = viewModel::setPlayerCount,
                                    onEditPlayerName = { editingPlayerNameIndex = it },
                                    onTimerClick = { showTimerDialog = true },
                                    onPlayTapPop = viewModel::playTapPopSound,
                                    onPlayGentleNudge = viewModel::playGentleNudgeSound,
                                    onTriggerWinner = viewModel::triggerGameWinner,
                                    onSaveArtworks = viewModel::saveRenderedArtworks,
                                    onDismissWinnerCelebration = viewModel::dismissWinnerCelebration,
                                    onRegisterSnapshotProvider = viewModel::registerGameSnapshotProvider,
                                    onRegisterProgressProvider = viewModel::registerGameProgressProvider
                                )
                            }

                            DrawableGameRegistry.GAME_WORD_SEARCH -> {
                                WordSearchStageScreen(
                                    uiState = uiState,
                                    onNavigateBack = viewModel::navigateBackFromStage,
                                    onPlayerCountChange = viewModel::setPlayerCount,
                                    onEditPlayerName = { editingPlayerNameIndex = it },
                                    onTimerClick = { showTimerDialog = true },
                                    onPlayTapPop = viewModel::playTapPopSound,
                                    onPlayGentleNudge = viewModel::playGentleNudgeSound,
                                    onTriggerWinner = viewModel::triggerGameWinner,
                                    onSaveArtworks = viewModel::saveRenderedArtworks,
                                    onDismissWinnerCelebration = viewModel::dismissWinnerCelebration,
                                    onRegisterSnapshotProvider = viewModel::registerGameSnapshotProvider,
                                    onRegisterProgressProvider = viewModel::registerGameProgressProvider
                                )
                            }

                            DrawableGameRegistry.GAME_FRACTION_PIZZA -> {
                                FractionPizzaStageScreen(
                                    uiState = uiState,
                                    onNavigateBack = viewModel::navigateBackFromStage,
                                    onPlayerCountChange = viewModel::setPlayerCount,
                                    onEditPlayerName = { editingPlayerNameIndex = it },
                                    onTimerClick = { showTimerDialog = true },
                                    onPlayTapPop = viewModel::playTapPopSound,
                                    onPlayGentleNudge = viewModel::playGentleNudgeSound,
                                    onTriggerWinner = viewModel::triggerGameWinner,
                                    onSaveArtworks = viewModel::saveRenderedArtworks,
                                    onDismissWinnerCelebration = viewModel::dismissWinnerCelebration,
                                    onRegisterSnapshotProvider = viewModel::registerGameSnapshotProvider,
                                    onRegisterProgressProvider = viewModel::registerGameProgressProvider
                                )
                            }

                            DrawableGameRegistry.GAME_SPOT_DIFFERENCE -> {
                                SpotTheDifferenceStageScreen(
                                    uiState = uiState,
                                    onNavigateBack = viewModel::navigateBackFromStage,
                                    onPlayerCountChange = viewModel::setPlayerCount,
                                    onEditPlayerName = { editingPlayerNameIndex = it },
                                    onTimerClick = { showTimerDialog = true },
                                    onPlayTapPop = viewModel::playTapPopSound,
                                    onPlayGentleNudge = viewModel::playGentleNudgeSound,
                                    onTriggerWinner = viewModel::triggerGameWinner,
                                    onSaveArtworks = viewModel::saveRenderedArtworks,
                                    onDismissWinnerCelebration = viewModel::dismissWinnerCelebration,
                                    onRegisterSnapshotProvider = viewModel::registerGameSnapshotProvider,
                                    onRegisterProgressProvider = viewModel::registerGameProgressProvider
                                )
                            }

                            DrawableGameRegistry.GAME_PHONICS_MATCH -> {
                                PhonicsMatchStageScreen(
                                    uiState = uiState,
                                    onNavigateBack = viewModel::navigateBackFromStage,
                                    onPlayerCountChange = viewModel::setPlayerCount,
                                    onEditPlayerName = { editingPlayerNameIndex = it },
                                    onTimerClick = { showTimerDialog = true },
                                    onPlayTapPop = viewModel::playTapPopSound,
                                    onPlayGentleNudge = viewModel::playGentleNudgeSound,
                                    onTriggerWinner = viewModel::triggerGameWinner,
                                    onSaveArtworks = viewModel::saveRenderedArtworks,
                                    onDismissWinnerCelebration = viewModel::dismissWinnerCelebration,
                                    onRegisterSnapshotProvider = viewModel::registerGameSnapshotProvider,
                                    onRegisterProgressProvider = viewModel::registerGameProgressProvider
                                )
                            }

                            DrawableGameRegistry.GAME_JIGSAW_PUZZLE -> {
                                JigsawPuzzleStageScreen(
                                    uiState = uiState,
                                    jigsawBundleTemplates = jigsawBundleTemplates,
                                    initialSelectedPictureId = uiState.selectedJigsawTemplateId,
                                    onOpenJigsawPackages = {
                                        viewModel.navigateToPackages(
                                            initialGameType = BundleGameType.JIGSAW,
                                            returnToJigsaw = true
                                        )
                                    },
                                    onNavigateBack = viewModel::navigateBackFromStage,
                                    onPlayerCountChange = viewModel::setPlayerCount,
                                    onEditPlayerName = { editingPlayerNameIndex = it },
                                    onTimerClick = { showTimerDialog = true },
                                    onPlayTapPop = viewModel::playTapPopSound,
                                    onPlayGentleNudge = viewModel::playGentleNudgeSound,
                                    onTriggerWinner = viewModel::triggerGameWinner,
                                    onSaveArtworks = viewModel::saveRenderedArtworks,
                                    onDismissWinnerCelebration = viewModel::dismissWinnerCelebration,
                                    onRegisterSnapshotProvider = viewModel::registerGameSnapshotProvider,
                                    onRegisterProgressProvider = viewModel::registerGameProgressProvider
                                )
                            }

                            DrawableGameRegistry.GAME_WORD_SCRAMBLE -> {
                                WordScrambleStageScreen(
                                    uiState = uiState,
                                    onNavigateBack = viewModel::navigateBackFromStage,
                                    onPlayerCountChange = viewModel::setPlayerCount,
                                    onEditPlayerName = { editingPlayerNameIndex = it },
                                    onTimerClick = { showTimerDialog = true },
                                    onPlayTapPop = viewModel::playTapPopSound,
                                    onPlayGentleNudge = viewModel::playGentleNudgeSound,
                                    onTriggerWinner = viewModel::triggerGameWinner,
                                    onSaveArtworks = viewModel::saveRenderedArtworks,
                                    onDismissWinnerCelebration = viewModel::dismissWinnerCelebration,
                                    onRegisterSnapshotProvider = viewModel::registerGameSnapshotProvider,
                                    onRegisterProgressProvider = viewModel::registerGameProgressProvider
                                )
                            }
                        }
                    }
                }

                DrawableScreen.PACKAGES -> {
                    PackagesScreen(
                        bundleTemplates = bundleTemplates,
                        selectedTemplateId = if (uiState.packagesInitialGameType == BundleGameType.JIGSAW) {
                            uiState.selectedJigsawTemplateId
                        } else {
                            uiState.selectedTemplate?.id
                        },
                        catalogState = bundleCatalogState,
                        initialGameType = uiState.packagesInitialGameType,
                        onRefreshCatalog = viewModel::refreshBundleCatalog,
                        onInstallBundle = viewModel::installBundle,
                        onRemoveBundle = viewModel::removeBundle,
                        onSelectTemplateAndPlay = viewModel::openTemplateFromPackages,
                        onNavigateBack = viewModel::navigateBackFromPackages
                    )
                }

                DrawableScreen.GALLERY -> {
                    GalleryScreen(
                        artworks = savedArtworks,
                        onNavigateBack = viewModel::navigateToModeSelect,
                        onDeleteArtwork = viewModel::deleteSavedArtwork,
                        onStartColoringClick = viewModel::navigateToModeSelect
                    )
                }

                DrawableScreen.SETTINGS -> {
                    SettingsScreen(
                        updateState = updateState,
                        soundSettings = soundSettings,
                        isPixabayConfigured = viewModel.isPixabayConfigured,
                        onSetThemeMode = viewModel::setThemeMode,
                        onSetHurraySoundEnabled = viewModel::setHurraySoundEnabled,
                        onSetWinnerVoiceEnabled = viewModel::setWinnerVoiceEnabled,
                        onSetAutoCompleteEnabled = viewModel::setAutoCompleteEnabled,
                        onSetTapPopSoundEnabled = viewModel::setTapPopSoundEnabled,
                        onSetCelebrationSoundStyle = viewModel::setCelebrationSoundStyle,
                        onPreviewCelebrationSound = viewModel::previewCelebrationSound,
                        onSetAutoStartMultiplayerTimer = viewModel::setAutoStartMultiplayerTimer,
                        onSetDefaultTimerMinutes = viewModel::setDefaultTimerMinutes,
                        onSetTwoFingerPanZoomEnabled = viewModel::setTwoFingerPanZoomEnabled,
                        onSetZoomControlsMinimizedByDefault = viewModel::setZoomControlsMinimizedByDefault,
                        onSetToolbarHeightFraction = viewModel::setToolbarHeightFraction,
                        onSetToolbarDragResizeEnabled = viewModel::setToolbarDragResizeEnabled,
                        onCheckForUpdate = { viewModel.checkForGitHubUpdate() },
                        onDownloadUpdate = viewModel::downloadGitHubUpdate,
                        onNavigateBack = viewModel::navigateBackFromSettings
                    )
                }
            }

            // Global Smart-Board Overlays (work across all 7 games)
            if (uiState.showTimerShowcase) {
                ConfettiShowcaseOverlay(
                    playerCount = uiState.playerCount,
                    playerNames = uiState.playerNames,
                    snapshots = uiState.showcaseSnapshots,
                    playerProgressPercents = uiState.showcaseProgressPercents,
                    winnerPlayerIndices = uiState.showcaseWinnerIndices,
                    onSaveAllToGallery = viewModel::saveShowcaseArtworksToGallery,
                    onStartNewRound = viewModel::startNewRoundFromShowcase,
                    onUnlockAndContinue = viewModel::dismissShowcaseAndUnlock
                )
            }

            editingPlayerNameIndex?.let { idx ->
                StudentNameEditDialog(
                    playerIndex = idx,
                    currentName = uiState.playerNames.getOrNull(idx).orEmpty(),
                    onConfirmName = { newName ->
                        viewModel.setPlayerName(idx, newName)
                        editingPlayerNameIndex = null
                    },
                    onDismiss = { editingPlayerNameIndex = null }
                )
            }

            if (showTimerDialog) {
                ClassroomTimerDialog(
                    remainingSeconds = uiState.timerRemainingSeconds,
                    isRunning = uiState.isTimerRunning,
                    defaultMinutes = soundSettings.defaultTimerMinutes,
                    onStartTimer = viewModel::startClassroomTimer,
                    onTogglePause = viewModel::toggleTimerPause,
                    onResetTimer = { resetSec -> viewModel.resetTimerToPaused(resetSec) },
                    onDismiss = { showTimerDialog = false }
                )
            }

            if (showInGameQuickSettings) {
                InGameQuickSettingsDialog(
                    soundSettings = soundSettings,
                    onSetToolbarHeightFraction = viewModel::setToolbarHeightFraction,
                    onSetToolbarDragResizeEnabled = viewModel::setToolbarDragResizeEnabled,
                    onSetZoomControlsMinimizedByDefault = viewModel::setZoomControlsMinimizedByDefault,
                    onSetTwoFingerPanZoomEnabled = viewModel::setTwoFingerPanZoomEnabled,
                    onSetThemeMode = viewModel::setThemeMode,
                    onSetHurraySoundEnabled = viewModel::setHurraySoundEnabled,
                    onSetTapPopSoundEnabled = viewModel::setTapPopSoundEnabled,
                    onOpenAllSettings = {
                        showInGameQuickSettings = false
                        viewModel.navigateToSettings()
                    },
                    onDismiss = { showInGameQuickSettings = false }
                )
            }

            if (uiState.pendingImportUri != null) {
                ImportNameDialog(
                    onConfirm = viewModel::confirmImportDrawing,
                    onDismiss = viewModel::dismissImportNameDialog
                )
            }

            if (uiState.isImportingImage) {
                ProcessingImportOverlay()
            }

            if (uiState.showStartupUpdatePopup) {
                StartupUpdateDialog(
                    updateState = updateState,
                    onDownloadUpdate = viewModel::downloadGitHubUpdate,
                    onDismiss = viewModel::dismissStartupUpdatePopup
                )
            }
        }
        }
    }
}
