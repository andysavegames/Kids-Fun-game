package com.example.viewmodel

import android.app.Application
import android.graphics.Bitmap
import android.graphics.Canvas as AndroidCanvas
import android.graphics.Color as AndroidColor
import android.net.Uri
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.toArgb
import androidx.lifecycle.AndroidViewModel
import androidx.lifecycle.viewModelScope
import com.example.BuildConfig
import com.example.R
import com.example.audio.CelebrationAudioManager
import com.example.bundles.BundleCatalogUiState
import com.example.bundles.BundleDownloadProgress
import com.example.bundles.BundleGameType
import com.example.bundles.GitHubBundleManager
import com.example.bundles.RemoteBundleInfo
import com.example.data.ColoringTemplateEntity
import com.example.data.DrawableDatabase
import com.example.data.DrawableRepository
import com.example.data.SavedArtworkEntity
import com.example.engine.LineArtProcessor
import com.example.engine.LowQualityImageException
import com.example.engine.PreparedLineArt
import com.example.game.fillthecolor.BrushSize
import com.example.game.fillthecolor.DrawingTool
import com.example.game.fillthecolor.FillTheColorPlayerState
import com.example.game.fillthecolor.FloodFillResult
import com.example.game.fillthecolor.LaneCanvasSession
import com.example.game.fillthecolor.MAX_BRUSH_STROKE_PX
import com.example.game.fillthecolor.MIN_BRUSH_STROKE_PX
import com.example.multiplayer.DrawableGameDescriptor
import com.example.multiplayer.DrawableGameRegistry
import com.example.search.ColoringSearchRepository
import com.example.settings.AppThemeMode
import com.example.settings.CelebrationSoundStyle
import com.example.settings.SoundSettings
import com.example.settings.SoundSettingsRepository
import com.example.ui.theme.DefaultFivePresets
import com.example.update.GitHubUpdateManager
import com.example.update.UpdateUiState
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.Job
import kotlinx.coroutines.delay
import kotlinx.coroutines.flow.MutableSharedFlow
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.SharingStarted
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asSharedFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.flow.stateIn
import kotlinx.coroutines.flow.update
import kotlinx.coroutines.launch
import kotlinx.coroutines.withContext

enum class DrawableScreen {
    MODE_SELECT,
    PLAYER_COUNT_SELECT,
    GAME_SELECT,
    DRAWING_SELECT,
    GAME_STAGE,
    PACKAGES,
    GALLERY,
    SETTINGS
}

data class WinnerCelebrationState(
    val winnerPlayerIndex: Int,
    val winnerDisplayName: String,
    val isMultiplayer: Boolean,
    val templateTitle: String,
    val isVisible: Boolean = true
)

data class DrawableUiState(
    val currentScreen: DrawableScreen = DrawableScreen.MODE_SELECT,
    val returnToStageFromDrawingPicker: Boolean = false,
    val packagesInitialGameType: BundleGameType = BundleGameType.COLOR_FILL,
    val returnToJigsawFromPackages: Boolean = false,
    val selectedJigsawTemplateId: String? = null,
    val activeGame: DrawableGameDescriptor = DrawableGameRegistry.fillTheColor,
    val playerCount: Int = DrawableGameDescriptor.DEFAULT_SMART_BOARD_PLAYERS,
    val lastMultiplayerCount: Int = DrawableGameDescriptor.DEFAULT_SMART_BOARD_PLAYERS,
    val playerNames: List<String> = List(DrawableGameDescriptor.MAX_SMART_BOARD_PLAYERS) { "" },
    val selectedTemplate: ColoringTemplateEntity? = null,
    val preparedLineArt: PreparedLineArt? = null,
    val referencePreviewBitmap: Bitmap? = null,
    val showReferencePreview: Boolean = false,
    val isLoadingTemplate: Boolean = false,
    val isImportingImage: Boolean = false,
    val isSavingArtworks: Boolean = false,
    val pendingImportUri: Uri? = null,
    val winnerCelebration: WinnerCelebrationState? = null,
    val timerTotalSeconds: Int? = null,
    val timerRemainingSeconds: Int? = null,
    val isTimerRunning: Boolean = false,
    val isBoardLocked: Boolean = false,
    val showTimerShowcase: Boolean = false,
    val showcaseSnapshots: List<Bitmap?> = emptyList(),
    val showcaseProgressPercents: List<Int> = emptyList(),
    val showcaseWinnerIndices: List<Int> = emptyList(),
    val gameResetToken: Int = 0,
    val showStartupUpdatePopup: Boolean = false,
    val playerStates: List<FillTheColorPlayerState> = createDefaultPlayerStates()
) {
    companion object {
        fun createDefaultPlayerStates(): List<FillTheColorPlayerState> =
            List(DrawableGameDescriptor.MAX_SMART_BOARD_PLAYERS) { idx ->
                val defaultIdx = idx % DefaultFivePresets.size
                FillTheColorPlayerState(
                    playerIndex = idx,
                    tool = DrawingTool.FILL,
                    presetColors = DefaultFivePresets,
                    selectedPresetIndex = defaultIdx,
                    activeColor = DefaultFivePresets[defaultIdx],
                    brushSize = BrushSize.MEDIUM
                )
            }
    }
}

class DrawableViewModel(application: Application) : AndroidViewModel(application) {

    private val database = DrawableDatabase.getInstance(application)
    private val repository = DrawableRepository(
        context = application,
        templateDao = database.templateDao(),
        artworkDao = database.artworkDao()
    )
    private val searchRepository = ColoringSearchRepository()
    private val soundSettingsRepository = SoundSettingsRepository(application)
    private val celebrationAudioManager = CelebrationAudioManager(application, viewModelScope)

    private var timerJob: Job? = null
    private var activeGameSnapshotProvider: (() -> List<Bitmap>)? = null
    private var activeGameProgressProvider: (() -> List<Int>)? = null

    val isPixabayConfigured: Boolean
        get() = searchRepository.isPixabayConfigured()

    val soundSettings: StateFlow<SoundSettings> = soundSettingsRepository.soundSettings
        .stateIn(
            scope = viewModelScope,
            started = SharingStarted.Eagerly,
            initialValue = SoundSettings()
        )

    val templates: StateFlow<List<ColoringTemplateEntity>> = repository.allTemplates
        .stateIn(
            scope = viewModelScope,
            started = SharingStarted.WhileSubscribed(5000),
            initialValue = repository.builtInTemplates
        )

    val savedArtworks: StateFlow<List<SavedArtworkEntity>> = repository.allSavedArtworks
        .stateIn(
            scope = viewModelScope,
            started = SharingStarted.WhileSubscribed(5000),
            initialValue = emptyList()
        )

    private val _uiState = MutableStateFlow(
        DrawableUiState(selectedTemplate = repository.builtInTemplates.first())
    )
    val uiState: StateFlow<DrawableUiState> = _uiState.asStateFlow()

    private val _updateState = MutableStateFlow<UpdateUiState>(UpdateUiState.Idle)
    val updateState: StateFlow<UpdateUiState> = _updateState.asStateFlow()

    private val _bundleCatalogState = MutableStateFlow(
        BundleCatalogUiState(
            bundles = GitHubBundleManager.builtInFallbackCatalog(),
            fromOfflineFallback = true
        )
    )
    val bundleCatalogState: StateFlow<BundleCatalogUiState> = _bundleCatalogState.asStateFlow()

    private val _snackbarMessages = MutableSharedFlow<String>(extraBufferCapacity = 4)
    val snackbarMessages = _snackbarMessages.asSharedFlow()

    // 4 independent per-player drawing sessions for Fill the Color
    val laneSessions: List<LaneCanvasSession> =
        List(DrawableGameDescriptor.MAX_SMART_BOARD_PLAYERS) { LaneCanvasSession() }

    init {
        loadTemplate(repository.builtInTemplates.first(), resetCanvases = true)
        checkForGitHubUpdate(isSilentStartup = true)
    }

    // --- Navigation ---

    fun navigateToModeSelect() {
        resetClassroomTimer()
        _uiState.update { it.copy(currentScreen = DrawableScreen.MODE_SELECT, winnerCelebration = null) }
    }

    private var settingsReturnScreen: DrawableScreen = DrawableScreen.MODE_SELECT

    fun navigateToSettings() {
        val current = _uiState.value.currentScreen
        if (current != DrawableScreen.SETTINGS) {
            settingsReturnScreen = current
        }
        _uiState.update { it.copy(currentScreen = DrawableScreen.SETTINGS) }
    }

    fun navigateBackFromSettings() {
        val target = if (settingsReturnScreen == DrawableScreen.SETTINGS) {
            DrawableScreen.MODE_SELECT
        } else {
            settingsReturnScreen
        }
        _uiState.update { it.copy(currentScreen = target) }
    }

    fun openMultiplayerCountSelect() {
        _uiState.update { it.copy(currentScreen = DrawableScreen.PLAYER_COUNT_SELECT) }
    }

    fun selectSinglePlayerMode() {
        _uiState.update {
            it.copy(
                playerCount = 1,
                currentScreen = DrawableScreen.GAME_SELECT
            )
        }
    }

    fun confirmMultiplayerCount(playerCount: Int) {
        val clamped = playerCount.coerceIn(2, DrawableGameDescriptor.MAX_SMART_BOARD_PLAYERS)
        _uiState.update {
            it.copy(
                playerCount = clamped,
                lastMultiplayerCount = clamped,
                currentScreen = DrawableScreen.GAME_SELECT
            )
        }
    }

    fun updatePreferredMultiplayerCount(count: Int) {
        val clamped = count.coerceIn(2, DrawableGameDescriptor.MAX_SMART_BOARD_PLAYERS)
        _uiState.update { it.copy(lastMultiplayerCount = clamped) }
    }

    fun navigateBackFromGameSelect() {
        val backTarget = if (_uiState.value.playerCount >= 2) {
            DrawableScreen.PLAYER_COUNT_SELECT
        } else {
            DrawableScreen.MODE_SELECT
        }
        _uiState.update { it.copy(currentScreen = backTarget) }
    }

    fun selectGame(game: DrawableGameDescriptor) {
        resetClassroomTimer()
        _uiState.update {
            it.copy(
                activeGame = game,
                winnerCelebration = null,
                showReferencePreview = false,
                returnToStageFromDrawingPicker = false,
                currentScreen = if (game.requiresDrawingPicker) {
                    DrawableScreen.DRAWING_SELECT
                } else {
                    DrawableScreen.GAME_STAGE
                }
            )
        }
        if (!game.requiresDrawingPicker) {
            maybeAutoStartMultiplayerTimer()
        }
    }

    fun openDrawingPickerFromStage() {
        _uiState.update {
            it.copy(
                currentScreen = DrawableScreen.DRAWING_SELECT,
                returnToStageFromDrawingPicker = true,
                winnerCelebration = null
            )
        }
    }

    fun navigateBackToGameSelect() {
        if (_uiState.value.returnToStageFromDrawingPicker) {
            _uiState.update {
                it.copy(
                    currentScreen = DrawableScreen.GAME_STAGE,
                    returnToStageFromDrawingPicker = false
                )
            }
            return
        }
        resetClassroomTimer()
        _uiState.update {
            it.copy(
                currentScreen = DrawableScreen.GAME_SELECT,
                returnToStageFromDrawingPicker = false,
                winnerCelebration = null
            )
        }
    }

    fun navigateBackFromStage() {
        resetClassroomTimer()
        val backScreen = if (_uiState.value.activeGame.requiresDrawingPicker) {
            DrawableScreen.DRAWING_SELECT
        } else {
            DrawableScreen.GAME_SELECT
        }
        _uiState.update {
            it.copy(
                currentScreen = backScreen,
                returnToStageFromDrawingPicker = false,
                winnerCelebration = null
            )
        }
    }

    fun navigateToGallery() {
        _uiState.update { it.copy(currentScreen = DrawableScreen.GALLERY) }
    }

    fun navigateToPackages(
        initialGameType: BundleGameType = BundleGameType.COLOR_FILL,
        returnToJigsaw: Boolean = false
    ) {
        _uiState.update {
            it.copy(
                currentScreen = DrawableScreen.PACKAGES,
                packagesInitialGameType = initialGameType,
                returnToJigsawFromPackages = returnToJigsaw
            )
        }
        refreshBundleCatalog()
    }

    fun navigateBackFromPackages() {
        if (_uiState.value.returnToJigsawFromPackages) {
            _uiState.update {
                it.copy(
                    currentScreen = DrawableScreen.GAME_STAGE,
                    activeGame = DrawableGameRegistry.jigsawPuzzle,
                    returnToJigsawFromPackages = false
                )
            }
            return
        }
        navigateToModeSelect()
    }

    fun openTemplateFromPackages(template: ColoringTemplateEntity) {
        val gameType = GitHubBundleManager.resolveGameType(
            bundleId = template.bundleId,
            catalogBundles = _bundleCatalogState.value.bundles
        )
        if (gameType == BundleGameType.JIGSAW) {
            resetClassroomTimer()
            val targetPlayers = if (_uiState.value.returnToJigsawFromPackages) {
                _uiState.value.playerCount
            } else {
                1
            }
            _uiState.update {
                it.copy(
                    activeGame = DrawableGameRegistry.jigsawPuzzle,
                    playerCount = targetPlayers,
                    currentScreen = DrawableScreen.GAME_STAGE,
                    selectedJigsawTemplateId = template.id,
                    returnToJigsawFromPackages = false,
                    returnToStageFromDrawingPicker = false,
                    winnerCelebration = null
                )
            }
            return
        }

        val currentTemplateId = _uiState.value.selectedTemplate?.id
        resetClassroomTimer()
        _uiState.update {
            it.copy(
                activeGame = DrawableGameRegistry.fillTheColor,
                playerCount = 1,
                currentScreen = DrawableScreen.GAME_STAGE,
                returnToJigsawFromPackages = false,
                returnToStageFromDrawingPicker = false,
                winnerCelebration = null
            )
        }
        if (currentTemplateId != template.id || _uiState.value.preparedLineArt == null) {
            loadTemplate(template, resetCanvases = true)
        }
    }

    fun openGameWithTemplate(template: ColoringTemplateEntity) {
        val currentTemplateId = _uiState.value.selectedTemplate?.id
        val wasInStage = _uiState.value.returnToStageFromDrawingPicker
        val isSameTemplate = currentTemplateId == template.id && _uiState.value.preparedLineArt != null
        if (!isSameTemplate || !wasInStage) {
            resetClassroomTimer()
        }
        _uiState.update {
            it.copy(
                currentScreen = DrawableScreen.GAME_STAGE,
                returnToStageFromDrawingPicker = false,
                winnerCelebration = null
            )
        }
        if (!isSameTemplate) {
            loadTemplate(template, resetCanvases = true)
            maybeAutoStartMultiplayerTimer()
        } else if (!wasInStage) {
            maybeAutoStartMultiplayerTimer()
        }
    }

    fun setPlayerCount(count: Int) {
        val prevCount = _uiState.value.playerCount
        val game = _uiState.value.activeGame
        val clamped = count.coerceIn(game.minPlayers, game.maxPlayers)
        _uiState.update {
            it.copy(
                playerCount = clamped,
                lastMultiplayerCount = if (clamped >= 2) clamped else it.lastMultiplayerCount
            )
        }
        if (clamped >= 2 && prevCount < 2 && _uiState.value.currentScreen == DrawableScreen.GAME_STAGE && _uiState.value.timerRemainingSeconds == null) {
            maybeAutoStartMultiplayerTimer()
        } else if (clamped < 2 && prevCount >= 2 && _uiState.value.isTimerRunning) {
            resetClassroomTimer()
        }
    }

    // --- Student Name Tags ---

    fun setPlayerName(playerIndex: Int, rawName: String) {
        val clean = rawName.trim().take(24)
        _uiState.update { state ->
            val updated = state.playerNames.toMutableList()
            if (playerIndex in updated.indices) {
                updated[playerIndex] = clean
            }
            state.copy(playerNames = updated)
        }
    }

    fun getPlayerDisplayName(playerIndex: Int): String {
        val custom = _uiState.value.playerNames.getOrNull(playerIndex).orEmpty().trim()
        return custom.ifBlank { "Player ${playerIndex + 1}" }
    }

    // --- Theme, Sound & Celebration Preferences ---

    fun setThemeMode(mode: AppThemeMode) {
        viewModelScope.launch { soundSettingsRepository.setThemeMode(mode) }
    }

    fun setHurraySoundEnabled(enabled: Boolean) {
        viewModelScope.launch { soundSettingsRepository.setHurraySoundEnabled(enabled) }
    }

    fun setWinnerVoiceEnabled(enabled: Boolean) {
        viewModelScope.launch { soundSettingsRepository.setWinnerVoiceEnabled(enabled) }
    }

    fun setAutoCompleteEnabled(enabled: Boolean) {
        viewModelScope.launch { soundSettingsRepository.setAutoCompleteEnabled(enabled) }
    }

    fun setTapPopSoundEnabled(enabled: Boolean) {
        viewModelScope.launch { soundSettingsRepository.setTapPopSoundEnabled(enabled) }
    }

    fun setCelebrationSoundStyle(style: CelebrationSoundStyle) {
        viewModelScope.launch { soundSettingsRepository.setSoundStyle(style) }
    }

    fun setAutoStartMultiplayerTimer(enabled: Boolean) {
        viewModelScope.launch { soundSettingsRepository.setAutoStartMultiplayerTimer(enabled) }
    }

    fun setDefaultTimerMinutes(minutes: Int) {
        viewModelScope.launch { soundSettingsRepository.setDefaultTimerMinutes(minutes) }
    }

    fun setTwoFingerPanZoomEnabled(enabled: Boolean) {
        viewModelScope.launch { soundSettingsRepository.setTwoFingerPanZoomEnabled(enabled) }
    }

    fun toggleTwoFingerPanZoom() {
        val next = !soundSettings.value.twoFingerPanZoomEnabled
        viewModelScope.launch { soundSettingsRepository.setTwoFingerPanZoomEnabled(next) }
    }

    fun setToolbarScale(scale: Float) {
        viewModelScope.launch { soundSettingsRepository.setToolbarScale(scale) }
    }

    fun setToolbarHeightFraction(fraction: Float) {
        viewModelScope.launch { soundSettingsRepository.setToolbarHeightFraction(fraction) }
    }

    fun setToolbarDragResizeEnabled(enabled: Boolean) {
        viewModelScope.launch { soundSettingsRepository.setToolbarDragResizeEnabled(enabled) }
    }

    fun toggleToolbarDragResize() {
        val next = !soundSettings.value.toolbarDragResizeEnabled
        viewModelScope.launch { soundSettingsRepository.setToolbarDragResizeEnabled(next) }
    }

    fun setZoomControlsMinimizedByDefault(minimized: Boolean) {
        viewModelScope.launch { soundSettingsRepository.setZoomControlsMinimizedByDefault(minimized) }
    }

    fun toggleZoomControlsMinimizedByDefault() {
        val next = !soundSettings.value.zoomControlsMinimizedByDefault
        viewModelScope.launch { soundSettingsRepository.setZoomControlsMinimizedByDefault(next) }
    }

    fun previewCelebrationSound() {
        celebrationAudioManager.previewCelebration(soundSettings.value)
    }

    fun playTapPopSound() {
        celebrationAudioManager.playTapPopSound(soundSettings.value)
    }

    fun playGentleNudgeSound() {
        celebrationAudioManager.playGentleNudgeSound(soundSettings.value)
    }

    fun toggleReferencePreview() {
        _uiState.update { it.copy(showReferencePreview = !it.showReferencePreview) }
    }

    fun selectTemplate(template: ColoringTemplateEntity) {
        loadTemplate(template, resetCanvases = true)
    }

    // --- Classroom Countdown Timer & Confetti Showcase ---

    fun registerGameSnapshotProvider(provider: (() -> List<Bitmap>)?) {
        activeGameSnapshotProvider = provider
    }

    fun registerGameProgressProvider(provider: (() -> List<Int>)?) {
        activeGameProgressProvider = provider
    }

    private fun maybeAutoStartMultiplayerTimer() {
        // Timer only starts manually when the user clicks the Timer icon or Start button.
        // Pre-populate the paused timer readout without starting the countdown.
        val state = _uiState.value
        val settings = soundSettings.value
        if (state.currentScreen == DrawableScreen.GAME_STAGE && state.timerRemainingSeconds == null) {
            val defaultSec = settings.defaultTimerMinutes * 60
            _uiState.update {
                it.copy(
                    timerTotalSeconds = defaultSec,
                    timerRemainingSeconds = defaultSec,
                    isTimerRunning = false,
                    isBoardLocked = false
                )
            }
        }
    }

    fun startClassroomTimer(totalSeconds: Int) {
        timerJob?.cancel()
        recycleShowcaseSnapshots()
        val safeSeconds = totalSeconds.coerceAtLeast(10)
        _uiState.update {
            it.copy(
                timerTotalSeconds = safeSeconds,
                timerRemainingSeconds = safeSeconds,
                isTimerRunning = true,
                isBoardLocked = false,
                showTimerShowcase = false,
                showcaseSnapshots = emptyList(),
                showcaseProgressPercents = emptyList(),
                showcaseWinnerIndices = emptyList()
            )
        }
        launchTimerLoop()
    }

    fun startOrToggleClassroomTimer() {
        val state = _uiState.value
        val remaining = state.timerRemainingSeconds
        if (remaining == null || remaining <= 0) {
            val total = state.timerTotalSeconds ?: (soundSettings.value.defaultTimerMinutes * 60)
            startClassroomTimer(total)
        } else {
            toggleTimerPause()
        }
    }

    fun toggleTimerPause() {
        val remaining = _uiState.value.timerRemainingSeconds ?: return
        if (remaining <= 0) return
        val nextRunning = !_uiState.value.isTimerRunning
        _uiState.update { it.copy(isTimerRunning = nextRunning) }
        if (nextRunning) {
            launchTimerLoop()
        } else {
            timerJob?.cancel()
        }
    }

    /**
     * Resets the countdown back to its full selected duration and keeps it PAUSED
     * until the user explicitly taps Start.
     */
    fun resetTimerToPaused(overrideTotalSeconds: Int? = null) {
        timerJob?.cancel()
        recycleShowcaseSnapshots()
        val targetTotal = (overrideTotalSeconds
            ?: _uiState.value.timerTotalSeconds
            ?: (soundSettings.value.defaultTimerMinutes * 60)).coerceAtLeast(10)
        _uiState.update {
            it.copy(
                timerTotalSeconds = targetTotal,
                timerRemainingSeconds = targetTotal,
                isTimerRunning = false,
                isBoardLocked = false,
                showTimerShowcase = false,
                showcaseSnapshots = emptyList(),
                showcaseProgressPercents = emptyList(),
                showcaseWinnerIndices = emptyList()
            )
        }
    }

    fun resetClassroomTimer() {
        timerJob?.cancel()
        recycleShowcaseSnapshots()
        _uiState.update {
            it.copy(
                timerTotalSeconds = null,
                timerRemainingSeconds = null,
                isTimerRunning = false,
                isBoardLocked = false,
                showTimerShowcase = false,
                showcaseSnapshots = emptyList(),
                showcaseProgressPercents = emptyList(),
                showcaseWinnerIndices = emptyList()
            )
        }
    }

    fun dismissShowcaseAndUnlock() {
        recycleShowcaseSnapshots()
        val resetSec = _uiState.value.timerTotalSeconds ?: (soundSettings.value.defaultTimerMinutes * 60)
        _uiState.update {
            it.copy(
                timerTotalSeconds = resetSec,
                timerRemainingSeconds = resetSec,
                isTimerRunning = false,
                isBoardLocked = false,
                showTimerShowcase = false,
                showcaseSnapshots = emptyList(),
                showcaseProgressPercents = emptyList(),
                showcaseWinnerIndices = emptyList()
            )
        }
    }

    fun startNewRoundFromShowcase() {
        dismissShowcaseAndUnlock()
        if (_uiState.value.activeGame.id == DrawableGameRegistry.GAME_FILL_THE_COLOR) {
            playNewRound()
        } else {
            _uiState.update { it.copy(winnerCelebration = null, gameResetToken = it.gameResetToken + 1) }
            maybeAutoStartMultiplayerTimer()
        }
    }

    fun saveShowcaseArtworksToGallery() {
        val state = _uiState.value
        if (state.activeGame.id == DrawableGameRegistry.GAME_FILL_THE_COLOR) {
            saveAllActiveArtworks()
        } else {
            val captured = activeGameSnapshotProvider?.invoke() ?: return
            val gameTitle = getApplication<Application>().getString(state.activeGame.titleRes)
            saveRenderedArtworks(gameTitle, captured)
        }
    }

    private fun launchTimerLoop() {
        timerJob?.cancel()
        timerJob = viewModelScope.launch {
            while (true) {
                delay(1_000L)
                val current = _uiState.value
                val rem = current.timerRemainingSeconds ?: break
                if (!current.isTimerRunning) break
                val next = (rem - 1).coerceAtLeast(0)
                if (next == 0) {
                    onClassroomTimerExpired()
                    break
                } else {
                    _uiState.update { it.copy(timerRemainingSeconds = next) }
                }
            }
        }
    }

    private fun onClassroomTimerExpired() {
        val state = _uiState.value
        val snapshots: List<Bitmap?> = if (state.activeGame.id == DrawableGameRegistry.GAME_FILL_THE_COLOR) {
            val outline = state.preparedLineArt?.outlineOverlay
            (0 until state.playerCount).map { idx ->
                val colorCopy = laneSessions[idx].copyForExport()
                if (outline != null && !outline.isRecycled) {
                    val composed = Bitmap.createBitmap(colorCopy.width, colorCopy.height, Bitmap.Config.ARGB_8888)
                    val canvas = AndroidCanvas(composed)
                    canvas.drawColor(AndroidColor.WHITE)
                    canvas.drawBitmap(colorCopy, 0f, 0f, null)
                    canvas.drawBitmap(outline, 0f, 0f, null)
                    if (!colorCopy.isRecycled) colorCopy.recycle()
                    composed
                } else {
                    colorCopy
                }
            }
        } else {
            activeGameSnapshotProvider?.invoke() ?: List(state.playerCount) { null }
        }

        val progressPercents: List<Int> = if (state.activeGame.id == DrawableGameRegistry.GAME_FILL_THE_COLOR) {
            (0 until state.playerCount).map { idx ->
                state.playerStates.getOrNull(idx)?.completionPercent ?: 0
            }
        } else {
            activeGameProgressProvider?.invoke()?.take(state.playerCount) ?: emptyList()
        }

        val hasMultiplayerProgress = state.playerCount >= 2 && progressPercents.size == state.playerCount
        val maxProgress = if (hasMultiplayerProgress) progressPercents.maxOrNull() ?: 0 else 0
        val winnerIndices = if (hasMultiplayerProgress && maxProgress > 0) {
            progressPercents.indices.filter { progressPercents[it] == maxProgress }
        } else {
            emptyList()
        }

        _uiState.update {
            it.copy(
                timerRemainingSeconds = 0,
                isTimerRunning = false,
                isBoardLocked = true,
                showTimerShowcase = true,
                showcaseSnapshots = snapshots,
                showcaseProgressPercents = progressPercents,
                showcaseWinnerIndices = winnerIndices
            )
        }

        if (hasMultiplayerProgress && winnerIndices.isNotEmpty()) {
            celebrationAudioManager.playTimerProgressWinnerCelebration(
                winnerNames = winnerIndices.map { getPlayerDisplayName(it) },
                topPercent = maxProgress,
                settings = soundSettings.value
            )
        } else {
            celebrationAudioManager.playTimeUpShowcaseCelebration(soundSettings.value)
        }
    }

    private fun recycleShowcaseSnapshots() {
        _uiState.value.showcaseSnapshots.forEach { bmp ->
            if (bmp != null && !bmp.isRecycled) bmp.recycle()
        }
    }

    // --- Shared Winner Celebration & Gallery Export for All 6 New Games ---

    fun triggerGameWinner(playerIndex: Int, title: String) {
        val state = _uiState.value
        val isMultiplayer = state.playerCount >= 2
        val winnerName = getPlayerDisplayName(playerIndex)
        _uiState.update {
            it.copy(
                winnerCelebration = WinnerCelebrationState(
                    winnerPlayerIndex = playerIndex,
                    winnerDisplayName = winnerName,
                    isMultiplayer = isMultiplayer,
                    templateTitle = title,
                    isVisible = true
                )
            )
        }
        celebrationAudioManager.playWinnerCelebration(
            winnerDisplayName = winnerName,
            isMultiplayer = isMultiplayer,
            settings = soundSettings.value
        )
    }

    fun saveRenderedArtworks(title: String, bitmaps: List<Bitmap>) {
        val state = _uiState.value
        if (state.isSavingArtworks || bitmaps.isEmpty()) return
        _uiState.update { it.copy(isSavingArtworks = true) }
        viewModelScope.launch {
            var saved = 0
            bitmaps.forEachIndexed { idx, bmp ->
                repository.saveRenderedBitmapArtwork(
                    gameId = state.activeGame.id,
                    templateTitle = title,
                    playerIndex = idx,
                    playerCount = state.playerCount,
                    studentName = getPlayerDisplayName(idx),
                    renderedBitmap = bmp
                )
                saved++
            }
            _uiState.update { it.copy(isSavingArtworks = false) }
            _snackbarMessages.tryEmit(
                getApplication<Application>().getString(R.string.saved_artwork_toast, saved)
            )
        }
    }

    // --- GitHub In-App Update Checker & Downloader ---

    fun checkForGitHubUpdate(isSilentStartup: Boolean = false) {
        if (_updateState.value is UpdateUiState.Checking || _updateState.value is UpdateUiState.Downloading) {
            return
        }
        if (!isSilentStartup) {
            _updateState.value = UpdateUiState.Checking
        }
        viewModelScope.launch {
            val result = GitHubUpdateManager.checkForUpdate(
                currentVersionCode = BuildConfig.VERSION_CODE,
                currentVersionName = BuildConfig.VERSION_NAME
            )
            if (isSilentStartup) {
                if (result is UpdateUiState.UpdateAvailable) {
                    _updateState.value = result
                    _uiState.update { it.copy(showStartupUpdatePopup = true) }
                }
            } else {
                _updateState.value = result
            }
        }
    }

    fun dismissStartupUpdatePopup() {
        _uiState.update { it.copy(showStartupUpdatePopup = false) }
    }

    fun downloadGitHubUpdate() {
        val current = _updateState.value as? UpdateUiState.UpdateAvailable ?: return
        val info = current.releaseInfo
        _updateState.value = UpdateUiState.Downloading(
            releaseInfo = info,
            downloadedBytes = 0L,
            totalBytes = -1L,
            progressPercent = 0
        )
        viewModelScope.launch {
            val downloadResult = GitHubUpdateManager.downloadUpdateInApp(
                context = getApplication(),
                releaseInfo = info
            ) { downloaded, total, percent ->
                _updateState.value = UpdateUiState.Downloading(
                    releaseInfo = info,
                    downloadedBytes = downloaded,
                    totalBytes = total,
                    progressPercent = percent
                )
            }
            downloadResult.fold(
                onSuccess = { downloaded ->
                    _updateState.value = UpdateUiState.Downloaded(
                        releaseInfo = info,
                        savedLocationLabel = downloaded.savedLocationLabel,
                        localApkPath = downloaded.localApkPath
                    )
                    _snackbarMessages.tryEmit("Downloaded ${info.apkFileName}! Tap Install Update Now.")
                },
                onFailure = { err ->
                    _updateState.value = UpdateUiState.Error(
                        err.localizedMessage ?: "Failed downloading APK from GitHub."
                    )
                }
            )
        }
    }

    // --- GitHub Drawing Bundles (Packages Tab: Downloaded & Install) ---

    fun refreshBundleCatalog() {
        if (_bundleCatalogState.value.isLoadingCatalog) return
        _bundleCatalogState.update { it.copy(isLoadingCatalog = true, statusNote = null) }
        viewModelScope.launch {
            val result = GitHubBundleManager.fetchCatalog()
            _bundleCatalogState.update {
                it.copy(
                    isLoadingCatalog = false,
                    bundles = result.bundles,
                    fromOfflineFallback = result.fromOfflineFallback
                )
            }
        }
    }

    fun installBundle(bundle: RemoteBundleInfo) {
        if (_bundleCatalogState.value.activeDownload != null) return
        _bundleCatalogState.update {
            it.copy(
                activeDownload = BundleDownloadProgress(
                    bundleId = bundle.id,
                    completed = 0,
                    total = bundle.itemCount.coerceAtLeast(1)
                )
            )
        }
        viewModelScope.launch {
            try {
                val targetDir = repository.getBundleDirectory(bundle.id)
                val entities = GitHubBundleManager.downloadAndPrepareBundle(
                    context = getApplication(),
                    bundle = bundle,
                    targetDir = targetDir
                ) { completed, total ->
                    _bundleCatalogState.update {
                        it.copy(
                            activeDownload = BundleDownloadProgress(
                                bundleId = bundle.id,
                                completed = completed,
                                total = total
                            )
                        )
                    }
                }
                repository.insertBundleTemplates(entities)
                _bundleCatalogState.update { it.copy(activeDownload = null) }
                _snackbarMessages.tryEmit(
                    if (bundle.gameType == BundleGameType.JIGSAW) {
                        "Installed ${bundle.title} (${entities.size} scenes)! Ready in Jigsaw Puzzle & Downloaded tab."
                    } else {
                        "Installed ${bundle.title} (${entities.size} drawings)! Ready in Downloaded tab & other games."
                    }
                )
            } catch (e: Exception) {
                _bundleCatalogState.update { it.copy(activeDownload = null) }
                _snackbarMessages.tryEmit(
                    e.localizedMessage ?: "Failed to install ${bundle.title}."
                )
            }
        }
    }

    fun removeBundle(bundleId: String) {
        if (_bundleCatalogState.value.removingBundleId != null) return
        _bundleCatalogState.update { it.copy(removingBundleId = bundleId) }
        viewModelScope.launch {
            try {
                val removedCount = repository.removeBundle(bundleId)
                if (_uiState.value.selectedTemplate?.bundleId == bundleId) {
                    loadTemplate(repository.builtInTemplates.first(), resetCanvases = true)
                }
                if (_uiState.value.selectedJigsawTemplateId?.startsWith("bundle_${bundleId}_") == true) {
                    _uiState.update { it.copy(selectedJigsawTemplateId = null) }
                }
                val isJigsaw = GitHubBundleManager.resolveGameType(bundleId, _bundleCatalogState.value.bundles) == BundleGameType.JIGSAW
                _bundleCatalogState.update { it.copy(removingBundleId = null) }
                _snackbarMessages.tryEmit(
                    "Removed bundle ($removedCount ${if (isJigsaw) "scenes" else "drawings"} deleted)."
                )
            } catch (_: Exception) {
                _bundleCatalogState.update { it.copy(removingBundleId = null) }
                _snackbarMessages.tryEmit("Could not remove bundle.")
            }
        }
    }

    // --- Google Images / Pinterest WebView Direct Import & Cropped Bitmap Import ---

    fun importWebImageUrlAndPlay(urlOrDataUri: String, title: String) {
        if (_uiState.value.isImportingImage) return
        _uiState.update { it.copy(isImportingImage = true) }
        viewModelScope.launch {
            try {
                val bitmap = withContext(Dispatchers.IO) {
                    if (urlOrDataUri.startsWith("data:image/", ignoreCase = true)) {
                        val comma = urlOrDataUri.indexOf(',')
                        if (comma > 0) {
                            val bytes = android.util.Base64.decode(
                                urlOrDataUri.substring(comma + 1),
                                android.util.Base64.DEFAULT
                            )
                            android.graphics.BitmapFactory.decodeByteArray(bytes, 0, bytes.size)
                        } else null
                    } else {
                        searchRepository.downloadBitmapFromUrl(urlOrDataUri)
                    }
                }
                if (bitmap == null) {
                    _uiState.update { it.copy(isImportingImage = false) }
                    _snackbarMessages.tryEmit("Could not download that image. Tap an image preview first, then press & hold!")
                    return@launch
                }
                val imported = try {
                    repository.importTemplateFromBitmap(bitmap, title, allowSmallCropped = true)
                } finally {
                    if (!bitmap.isRecycled) bitmap.recycle()
                }
                _uiState.update {
                    it.copy(
                        isImportingImage = false,
                        currentScreen = DrawableScreen.GAME_STAGE,
                        returnToStageFromDrawingPicker = false
                    )
                }
                loadTemplate(imported, resetCanvases = true)
                maybeAutoStartMultiplayerTimer()
                _snackbarMessages.tryEmit(
                    getApplication<Application>().getString(R.string.imported_template_toast, imported.title)
                )
            } catch (e: LowQualityImageException) {
                _uiState.update { it.copy(isImportingImage = false) }
                _snackbarMessages.tryEmit(e.message ?: "Image is too small. Please open a clearer preview image.")
            } catch (_: Exception) {
                _uiState.update { it.copy(isImportingImage = false) }
                _snackbarMessages.tryEmit(getApplication<Application>().getString(R.string.import_error_toast))
            }
        }
    }

    fun importBitmapDirectAndPlay(bitmap: Bitmap, title: String) {
        if (_uiState.value.isImportingImage) return
        _uiState.update { it.copy(isImportingImage = true) }
        viewModelScope.launch {
            try {
                val imported = try {
                    repository.importTemplateFromBitmap(bitmap, title, allowSmallCropped = true)
                } finally {
                    if (!bitmap.isRecycled) bitmap.recycle()
                }
                _uiState.update {
                    it.copy(
                        isImportingImage = false,
                        currentScreen = DrawableScreen.GAME_STAGE,
                        returnToStageFromDrawingPicker = false
                    )
                }
                loadTemplate(imported, resetCanvases = true)
                maybeAutoStartMultiplayerTimer()
                _snackbarMessages.tryEmit(
                    getApplication<Application>().getString(R.string.imported_template_toast, imported.title)
                )
            } catch (e: LowQualityImageException) {
                _uiState.update { it.copy(isImportingImage = false) }
                _snackbarMessages.tryEmit(e.message ?: "Cropped area is too small. Try selecting a larger region.")
            } catch (_: Exception) {
                _uiState.update { it.copy(isImportingImage = false) }
                _snackbarMessages.tryEmit(getApplication<Application>().getString(R.string.import_error_toast))
            }
        }
    }

    // --- Template Loading & Device Photo Picker Import ---

    private fun loadTemplate(template: ColoringTemplateEntity, resetCanvases: Boolean) {
        viewModelScope.launch {
            _uiState.update { it.copy(selectedTemplate = template, isLoadingTemplate = true) }
            try {
                val prepared = repository.loadPreparedLineArt(template)
                val refPreview = withContext(Dispatchers.Default) {
                    LineArtProcessor.buildColoredReferencePreview(prepared)
                }
                val previousArt = _uiState.value.preparedLineArt
                val previousRef = _uiState.value.referencePreviewBitmap
                if (resetCanvases) {
                    laneSessions.forEach { it.resetFresh() }
                }
                _uiState.update { state ->
                    state.copy(
                        selectedTemplate = template,
                        preparedLineArt = prepared,
                        referencePreviewBitmap = refPreview,
                        isLoadingTemplate = false,
                        winnerCelebration = if (resetCanvases) null else state.winnerCelebration,
                        playerStates = state.playerStates.map { ps ->
                            ps.copy(
                                isBackgroundUnlocked = if (resetCanvases) false else ps.isBackgroundUnlocked,
                                canUndo = if (resetCanvases) false else laneSessions[ps.playerIndex].hasUndo(),
                                canRedo = if (resetCanvases) false else laneSessions[ps.playerIndex].hasRedo(),
                                completionPercent = if (resetCanvases) 0 else ps.completionPercent,
                                finishRank = if (resetCanvases) null else ps.finishRank,
                                canvasRevision = ps.canvasRevision + 1
                            )
                        }
                    )
                }
                if (previousArt != null && previousArt !== prepared && !previousArt.outlineOverlay.isRecycled) {
                    previousArt.outlineOverlay.recycle()
                }
                if (previousRef != null && previousRef !== refPreview && !previousRef.isRecycled) {
                    previousRef.recycle()
                }
            } catch (_: Exception) {
                _uiState.update { it.copy(isLoadingTemplate = false) }
                _snackbarMessages.tryEmit(getApplication<Application>().getString(R.string.import_error_toast))
            }
        }
    }

    fun onPhotoPickedForImport(uri: Uri) {
        _uiState.update { it.copy(pendingImportUri = uri) }
    }

    fun dismissImportNameDialog() {
        _uiState.update { it.copy(pendingImportUri = null) }
    }

    fun confirmImportDrawing(title: String) {
        val uri = _uiState.value.pendingImportUri ?: return
        _uiState.update { it.copy(pendingImportUri = null, isImportingImage = true) }
        viewModelScope.launch {
            try {
                val imported = repository.importTemplateFromUri(uri, title)
                _uiState.update {
                    it.copy(
                        isImportingImage = false,
                        currentScreen = DrawableScreen.GAME_STAGE,
                        returnToStageFromDrawingPicker = false
                    )
                }
                loadTemplate(imported, resetCanvases = true)
                maybeAutoStartMultiplayerTimer()
                _snackbarMessages.tryEmit(
                    getApplication<Application>().getString(R.string.imported_template_toast, imported.title)
                )
            } catch (e: LowQualityImageException) {
                _uiState.update { it.copy(isImportingImage = false) }
                _snackbarMessages.tryEmit(e.message ?: "Skipped low-resolution image. Please choose an HD drawing.")
            } catch (_: Exception) {
                _uiState.update { it.copy(isImportingImage = false) }
                _snackbarMessages.tryEmit(getApplication<Application>().getString(R.string.import_error_toast))
            }
        }
    }

    fun deleteImportedTemplate(template: ColoringTemplateEntity) {
        if (template.isBuiltIn) return
        viewModelScope.launch {
            repository.deleteImportedTemplate(template)
            if (_uiState.value.selectedTemplate?.id == template.id) {
                loadTemplate(repository.builtInTemplates.first(), resetCanvases = true)
            }
        }
    }

    // --- Per-Player Independent Tool, Preset 1-5 & Custom Color Actions ---

    fun selectPlayerTool(playerIndex: Int, tool: DrawingTool) {
        updatePlayerState(playerIndex) { current ->
            if (tool == DrawingTool.RAINBOW_BRUSH && current.tool == tool) {
                val nextSize = current.brushSize.next()
                current.copy(brushSize = nextSize, brushStrokePx = nextSize.strokePx)
            } else {
                current.copy(tool = tool)
            }
        }
    }

    fun setPlayerBrushStrokePx(playerIndex: Int, strokePx: Float) {
        if (_uiState.value.isBoardLocked) return
        val clamped = strokePx.coerceIn(MIN_BRUSH_STROKE_PX, MAX_BRUSH_STROKE_PX)
        val bucket = when {
            clamped <= 16f -> BrushSize.SMALL
            clamped <= 34f -> BrushSize.MEDIUM
            else -> BrushSize.LARGE
        }
        updatePlayerState(playerIndex) { current ->
            current.copy(
                brushStrokePx = clamped,
                brushSize = bucket
            )
        }
    }

    fun togglePlayerBackgroundLock(playerIndex: Int) {
        if (_uiState.value.isBoardLocked) return
        val currentlyUnlocked = _uiState.value.playerStates.getOrNull(playerIndex)?.isBackgroundUnlocked ?: false
        updatePlayerState(playerIndex) { it.copy(isBackgroundUnlocked = !currentlyUnlocked) }
    }

    fun toggleAllBackgroundLock() {
        if (_uiState.value.isBoardLocked) return
        val count = _uiState.value.playerCount
        val activePlayers = _uiState.value.playerStates.take(count)
        val shouldUnlock = activePlayers.any { !it.isBackgroundUnlocked }
        _uiState.update { state ->
            state.copy(
                playerStates = state.playerStates.mapIndexed { idx, ps ->
                    if (idx < count) ps.copy(isBackgroundUnlocked = shouldUnlock) else ps
                }
            )
        }
    }

    fun selectPlayerPreset(playerIndex: Int, presetIndex: Int) {
        updatePlayerState(playerIndex) { current ->
            val safeIdx = presetIndex.coerceIn(0, current.presetColors.lastIndex)
            val nextTool = if (
                current.tool == DrawingTool.ERASER ||
                current.tool == DrawingTool.ERASE_OBJECT ||
                current.tool == DrawingTool.RAINBOW_BRUSH
            ) {
                DrawingTool.FILL
            } else current.tool
            current.copy(
                selectedPresetIndex = safeIdx,
                activeColor = current.presetColors[safeIdx],
                tool = nextTool
            )
        }
    }

    fun applyPlayerCustomColor(playerIndex: Int, color: Color) {
        updatePlayerState(playerIndex) { current ->
            val nextTool = if (
                current.tool == DrawingTool.ERASER ||
                current.tool == DrawingTool.ERASE_OBJECT ||
                current.tool == DrawingTool.RAINBOW_BRUSH
            ) {
                DrawingTool.FILL
            } else current.tool
            current.copy(
                selectedPresetIndex = null,
                activeColor = color,
                tool = nextTool
            )
        }
    }

    fun assignCustomColorToPreset(playerIndex: Int, presetIndex: Int, color: Color) {
        updatePlayerState(playerIndex) { current ->
            val safeIdx = presetIndex.coerceIn(0, current.presetColors.lastIndex)
            val updatedPresets = current.presetColors.toMutableList().apply {
                this[safeIdx] = color
            }
            val nextTool = if (
                current.tool == DrawingTool.ERASER ||
                current.tool == DrawingTool.ERASE_OBJECT ||
                current.tool == DrawingTool.RAINBOW_BRUSH
            ) {
                DrawingTool.FILL
            } else current.tool
            current.copy(
                presetColors = updatedPresets,
                selectedPresetIndex = safeIdx,
                activeColor = color,
                tool = nextTool
            )
        }
    }

    fun onPlayerTapFill(playerIndex: Int, normX: Float, normY: Float) {
        if (_uiState.value.isBoardLocked) return
        val art = _uiState.value.preparedLineArt ?: return
        val playerState = _uiState.value.playerStates.getOrNull(playerIndex) ?: return
        if (playerState.isFilling) return

        val isEraseObject = playerState.tool == DrawingTool.ERASE_OBJECT
        val fillArgb = if (isEraseObject) AndroidColor.WHITE else playerState.activeColor.toArgb()
        val allowBackground = playerState.isBackgroundUnlocked
        updatePlayerState(playerIndex) { it.copy(isFilling = true) }

        viewModelScope.launch {
            val result = laneSessions[playerIndex].applyFloodFill(
                normX = normX,
                normY = normY,
                fillColorArgb = fillArgb,
                barrierMask = art.barrierMask,
                exteriorMask = art.exteriorMask,
                allowBackgroundFill = allowBackground,
                isEraseObject = isEraseObject,
                lockColoredRegions = true
            )
            val changed = result == FloodFillResult.CHANGED
            updatePlayerState(playerIndex) { current ->
                current.copy(
                    isFilling = false,
                    canUndo = laneSessions[playerIndex].hasUndo(),
                    canRedo = laneSessions[playerIndex].hasRedo(),
                    canvasRevision = if (changed) current.canvasRevision + 1 else current.canvasRevision
                )
            }
            when (result) {
                FloodFillResult.CHANGED -> {
                    celebrationAudioManager.playTapPopSound(soundSettings.value)
                    evaluatePlayerProgress(playerIndex)
                }
                FloodFillResult.BACKGROUND_LOCKED -> {
                    // Silent visual lock (no blocking popup message over the color palette)
                    celebrationAudioManager.playGentleNudgeSound(soundSettings.value)
                }
                FloodFillResult.ALREADY_COLORED -> {
                    // Silent protection for already-colored regions (no blocking snackbar)
                    celebrationAudioManager.playGentleNudgeSound(soundSettings.value)
                }
                FloodFillResult.NO_CHANGE -> Unit
            }
        }
    }

    fun onPlayerBeginStroke(playerIndex: Int) {
        if (_uiState.value.isBoardLocked) return
        val hasUndo = laneSessions[playerIndex].beginBrushOrEraserStroke()
        updatePlayerState(playerIndex) {
            it.copy(
                canUndo = hasUndo,
                canRedo = laneSessions[playerIndex].hasRedo()
            )
        }
    }

    fun onPlayerDrawSegment(
        playerIndex: Int,
        startNormX: Float,
        startNormY: Float,
        endNormX: Float,
        endNormY: Float
    ) {
        if (_uiState.value.isBoardLocked) return
        val playerState = _uiState.value.playerStates.getOrNull(playerIndex) ?: return
        val isEraser = playerState.tool == DrawingTool.ERASER
        val isRainbow = playerState.tool == DrawingTool.RAINBOW_BRUSH
        val colorArgb = playerState.activeColor.toArgb()
        val strokePx = if (isEraser) {
            (playerState.brushStrokePx * 1.35f).coerceIn(10f, 84f)
        } else {
            playerState.brushStrokePx
        }

        laneSessions[playerIndex].drawStrokeSegment(
            startNormX = startNormX,
            startNormY = startNormY,
            endNormX = endNormX,
            endNormY = endNormY,
            colorArgb = colorArgb,
            strokeWidthPx = strokePx,
            isEraser = isEraser,
            isRainbow = isRainbow
        )
        updatePlayerState(playerIndex) { it.copy(canvasRevision = it.canvasRevision + 1) }
    }

    fun onPlayerEndStroke(playerIndex: Int) {
        viewModelScope.launch {
            evaluatePlayerProgress(playerIndex)
        }
    }

    private suspend fun evaluatePlayerProgress(playerIndex: Int) {
        val art = _uiState.value.preparedLineArt ?: return
        val eval = laneSessions[playerIndex].evaluateCompletion(art)
        updatePlayerState(playerIndex) { it.copy(completionPercent = eval.progressPercent) }
    }

    fun markPlayerDone(playerIndex: Int) {
        val state = _uiState.value
        val player = state.playerStates.getOrNull(playerIndex) ?: return
        if (player.finishRank != null) return

        val finishedCount = state.playerStates.take(state.playerCount).count { it.finishRank != null }
        val rank = finishedCount + 1
        val displayName = getPlayerDisplayName(playerIndex)

        updatePlayerState(playerIndex) { it.copy(finishRank = rank) }
        celebrationAudioManager.playRunnerUpCelebration(
            playerDisplayName = displayName,
            settings = soundSettings.value
        )
        _snackbarMessages.tryEmit("$displayName marked drawing as Done (${player.completionPercent}%)!")
    }

    fun dismissWinnerCelebration() {
        _uiState.update { state ->
            state.copy(
                winnerCelebration = state.winnerCelebration?.copy(isVisible = false)
            )
        }
    }

    fun playNewRound() {
        val count = _uiState.value.playerCount
        for (i in 0 until count) {
            laneSessions[i].clearWithUndo()
        }
        _uiState.update { state ->
            state.copy(
                winnerCelebration = null,
                playerStates = state.playerStates.mapIndexed { idx, ps ->
                    if (idx < count) {
                        ps.copy(
                            isBackgroundUnlocked = false,
                            canUndo = laneSessions[idx].hasUndo(),
                            canRedo = laneSessions[idx].hasRedo(),
                            completionPercent = 0,
                            finishRank = null,
                            canvasRevision = ps.canvasRevision + 1
                        )
                    } else ps
                }
            )
        }
        maybeAutoStartMultiplayerTimer()
    }

    fun undoPlayer(playerIndex: Int) {
        if (_uiState.value.isBoardLocked) return
        val restored = laneSessions[playerIndex].undo()
        if (restored) {
            updatePlayerState(playerIndex) {
                it.copy(
                    canUndo = laneSessions[playerIndex].hasUndo(),
                    canRedo = laneSessions[playerIndex].hasRedo(),
                    canvasRevision = it.canvasRevision + 1
                )
            }
            viewModelScope.launch {
                val art = _uiState.value.preparedLineArt ?: return@launch
                val eval = laneSessions[playerIndex].evaluateCompletion(art)
                updatePlayerState(playerIndex) { it.copy(completionPercent = eval.progressPercent) }
            }
        }
    }

    fun redoPlayer(playerIndex: Int) {
        if (_uiState.value.isBoardLocked) return
        val restored = laneSessions[playerIndex].redo()
        if (restored) {
            updatePlayerState(playerIndex) {
                it.copy(
                    canUndo = laneSessions[playerIndex].hasUndo(),
                    canRedo = laneSessions[playerIndex].hasRedo(),
                    canvasRevision = it.canvasRevision + 1
                )
            }
            viewModelScope.launch {
                evaluatePlayerProgress(playerIndex)
            }
        }
    }

    fun clearPlayerLane(playerIndex: Int) {
        if (_uiState.value.isBoardLocked) return
        laneSessions[playerIndex].clearWithUndo()
        updatePlayerState(playerIndex) {
            it.copy(
                isBackgroundUnlocked = false,
                canUndo = laneSessions[playerIndex].hasUndo(),
                canRedo = laneSessions[playerIndex].hasRedo(),
                completionPercent = 0,
                finishRank = null,
                canvasRevision = it.canvasRevision + 1
            )
        }
    }

    fun clearAllActiveLanesAndResetPresets() {
        val count = _uiState.value.playerCount
        for (i in 0 until count) {
            laneSessions[i].clearWithUndo()
        }
        _uiState.update { state ->
            state.copy(
                winnerCelebration = null,
                playerStates = state.playerStates.mapIndexed { idx, ps ->
                    val defaultIdx = idx % DefaultFivePresets.size
                    val resetPresets = ps.copy(
                        presetColors = DefaultFivePresets,
                        selectedPresetIndex = defaultIdx,
                        activeColor = DefaultFivePresets[defaultIdx],
                        tool = DrawingTool.FILL,
                        isBackgroundUnlocked = false,
                        completionPercent = 0,
                        finishRank = null
                    )
                    if (idx < count) {
                        resetPresets.copy(
                            canUndo = laneSessions[idx].hasUndo(),
                            canRedo = laneSessions[idx].hasRedo(),
                            canvasRevision = ps.canvasRevision + 1
                        )
                    } else resetPresets
                }
            )
        }
        _snackbarMessages.tryEmit(getApplication<Application>().getString(R.string.reset_all_done_toast))
    }

    fun saveAllActiveArtworks() {
        val state = _uiState.value
        val art = state.preparedLineArt ?: return
        val templateTitle = state.selectedTemplate?.title ?: "Drawing"
        if (state.isSavingArtworks) return

        _uiState.update { it.copy(isSavingArtworks = true) }
        viewModelScope.launch {
            var savedCount = 0
            for (playerIdx in 0 until state.playerCount) {
                val colorCopy = laneSessions[playerIdx].copyForExport()
                repository.saveCompositeArtwork(
                    gameId = state.activeGame.id,
                    templateTitle = templateTitle,
                    playerIndex = playerIdx,
                    playerCount = state.playerCount,
                    studentName = getPlayerDisplayName(playerIdx),
                    colorBitmapCopy = colorCopy,
                    outlineBitmap = art.outlineOverlay
                )
                savedCount++
            }
            _uiState.update { it.copy(isSavingArtworks = false) }
            _snackbarMessages.tryEmit(
                getApplication<Application>().getString(R.string.saved_artwork_toast, savedCount)
            )
        }
    }

    fun deleteSavedArtwork(artwork: SavedArtworkEntity) {
        viewModelScope.launch {
            repository.deleteArtwork(artwork)
        }
    }

    private fun updatePlayerState(
        playerIndex: Int,
        transform: (FillTheColorPlayerState) -> FillTheColorPlayerState
    ) {
        _uiState.update { state ->
            val updated = state.playerStates.toMutableList()
            if (playerIndex in updated.indices) {
                updated[playerIndex] = transform(updated[playerIndex])
            }
            state.copy(playerStates = updated)
        }
    }

    override fun onCleared() {
        super.onCleared()
        timerJob?.cancel()
        celebrationAudioManager.release()
        laneSessions.forEach { it.release() }
        recycleShowcaseSnapshots()
        _uiState.value.preparedLineArt?.outlineOverlay?.let {
            if (!it.isRecycled) it.recycle()
        }
        _uiState.value.referencePreviewBitmap?.let {
            if (!it.isRecycled) it.recycle()
        }
    }

    companion object {
        const val BACKGROUND_UNLOCK_PERCENT = 80
    }
}
