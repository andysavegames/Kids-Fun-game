package com.example

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.activity.result.PickVisualMediaRequest
import androidx.activity.result.contract.ActivityResultContracts
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.material3.Scaffold
import androidx.compose.material3.SnackbarHost
import androidx.compose.material3.SnackbarHostState
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.remember
import androidx.compose.ui.Modifier
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import androidx.lifecycle.viewmodel.compose.viewModel
import com.example.ui.components.ImportNameDialog
import com.example.ui.components.ProcessingImportOverlay
import com.example.ui.screens.DrawingSelectScreen
import com.example.ui.screens.FillTheColorStageScreen
import com.example.ui.screens.GalleryScreen
import com.example.ui.screens.GameSelectScreen
import com.example.ui.screens.ModeSelectScreen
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
            DrawableTheme {
                DrawableAppRoot()
            }
        }
    }
}

@Composable
private fun DrawableAppRoot(
    viewModel: DrawableViewModel = viewModel()
) {
    val uiState by viewModel.uiState.collectAsStateWithLifecycle()
    val templates by viewModel.templates.collectAsStateWithLifecycle()
    val savedArtworks by viewModel.savedArtworks.collectAsStateWithLifecycle()
    val updateState by viewModel.updateState.collectAsStateWithLifecycle()
    val soundSettings by viewModel.soundSettings.collectAsStateWithLifecycle()
    val searchState by viewModel.searchState.collectAsStateWithLifecycle()
    val snackbarHostState = remember { SnackbarHostState() }

    LaunchedEffect(Unit) {
        viewModel.snackbarMessages.collect { message ->
            snackbarHostState.showSnackbar(message)
        }
    }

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

    Scaffold(
        snackbarHost = { SnackbarHost(hostState = snackbarHostState) },
        modifier = Modifier.fillMaxSize()
    ) { _ ->
        Box(modifier = Modifier.fillMaxSize()) {
            when (uiState.currentScreen) {
                DrawableScreen.MODE_SELECT -> {
                    ModeSelectScreen(
                        selectedMultiplayerCount = uiState.lastMultiplayerCount,
                        savedArtworkCount = savedArtworks.size,
                        onStartSinglePlayer = viewModel::selectSinglePlayerMode,
                        onOpenMultiplayerCountSelect = viewModel::openMultiplayerCountSelect,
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
                        searchState = searchState,
                        onSearchQueryChange = viewModel::updateSearchQuery,
                        onSearchSubmit = viewModel::searchColorableImages,
                        onSelectSearchResult = viewModel::importSearchResultAndPlay,
                        onSelectTemplateAndPlay = viewModel::openGameWithTemplate,
                        onDeleteImportedTemplate = viewModel::deleteImportedTemplate,
                        onImportDrawingClick = launchImportPicker,
                        onNavigateBack = viewModel::navigateBackToGameSelect
                    )
                }

                DrawableScreen.GAME_STAGE -> {
                    FillTheColorStageScreen(
                        uiState = uiState,
                        templates = templates,
                        laneSessions = viewModel.laneSessions,
                        onNavigateBack = viewModel::navigateBackToDrawingSelect,
                        onPlayerCountChange = viewModel::setPlayerCount,
                        onSelectTemplate = viewModel::selectTemplate,
                        onDeleteImportedTemplate = viewModel::deleteImportedTemplate,
                        onImportDrawingClick = launchImportPicker,
                        onSaveAllClick = viewModel::saveAllActiveArtworks,
                        onResetAllBoardsAndPresets = viewModel::clearAllActiveLanesAndResetPresets,
                        onPlayerSelectTool = viewModel::selectPlayerTool,
                        onPlayerSelectPreset = viewModel::selectPlayerPreset,
                        onPlayerApplyCustomColor = viewModel::applyPlayerCustomColor,
                        onPlayerAssignCustomColorToPreset = viewModel::assignCustomColorToPreset,
                        onPlayerTapFill = viewModel::onPlayerTapFill,
                        onPlayerBeginStroke = viewModel::onPlayerBeginStroke,
                        onPlayerDrawSegment = viewModel::onPlayerDrawSegment,
                        onPlayerEndStroke = viewModel::onPlayerEndStroke,
                        onPlayerUndo = viewModel::undoPlayer,
                        onPlayerClearLane = viewModel::clearPlayerLane,
                        onPlayerMarkDone = viewModel::markPlayerDone,
                        onDismissWinnerCelebration = viewModel::dismissWinnerCelebration,
                        onPlayNewRound = viewModel::playNewRound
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
                        onSetHurraySoundEnabled = viewModel::setHurraySoundEnabled,
                        onSetWinnerVoiceEnabled = viewModel::setWinnerVoiceEnabled,
                        onSetAutoCompleteEnabled = viewModel::setAutoCompleteEnabled,
                        onSetCelebrationSoundStyle = viewModel::setCelebrationSoundStyle,
                        onPreviewCelebrationSound = viewModel::previewCelebrationSound,
                        onCheckForUpdate = viewModel::checkForGitHubUpdate,
                        onDownloadUpdate = viewModel::downloadGitHubUpdate,
                        onNavigateBack = viewModel::navigateToModeSelect
                    )
                }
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
        }
    }
}
