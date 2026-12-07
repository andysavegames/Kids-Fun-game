package com.example.viewmodel

import android.app.Application
import android.net.Uri
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.toArgb
import androidx.lifecycle.AndroidViewModel
import androidx.lifecycle.viewModelScope
import com.example.BuildConfig
import com.example.R
import com.example.audio.CelebrationAudioManager
import com.example.data.ColoringTemplateEntity
import com.example.data.DrawableDatabase
import com.example.data.DrawableRepository
import com.example.data.SavedArtworkEntity
import com.example.engine.PreparedLineArt
import com.example.game.fillthecolor.BrushSize
import com.example.game.fillthecolor.DrawingTool
import com.example.game.fillthecolor.FillTheColorPlayerState
import com.example.game.fillthecolor.LaneCanvasSession
import com.example.multiplayer.DrawableGameDescriptor
import com.example.multiplayer.DrawableGameRegistry
import com.example.search.ColoringSearchRepository
import com.example.search.SearchableDrawingResult
import com.example.settings.CelebrationSoundStyle
import com.example.settings.SoundSettings
import com.example.settings.SoundSettingsRepository
import com.example.ui.components.ImageSearchUiState
import com.example.ui.theme.DefaultFivePresets
import com.example.update.GitHubUpdateManager
import com.example.update.UpdateUiState
import kotlinx.coroutines.flow.MutableSharedFlow
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.SharingStarted
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asSharedFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.flow.stateIn
import kotlinx.coroutines.flow.update
import kotlinx.coroutines.launch

enum class DrawableScreen {
    MODE_SELECT,
    PLAYER_COUNT_SELECT,
    GAME_SELECT,
    DRAWING_SELECT,
    GAME_STAGE,
    GALLERY,
    SETTINGS
}

data class WinnerCelebrationState(
    val winnerPlayerIndex: Int,
    val isMultiplayer: Boolean,
    val templateTitle: String,
    val isVisible: Boolean = true
)

data class DrawableUiState(
    val currentScreen: DrawableScreen = DrawableScreen.MODE_SELECT,
    val activeGame: DrawableGameDescriptor = DrawableGameRegistry.fillTheColor,
    val playerCount: Int = DrawableGameDescriptor.DEFAULT_SMART_BOARD_PLAYERS,
    val lastMultiplayerCount: Int = DrawableGameDescriptor.DEFAULT_SMART_BOARD_PLAYERS,
    val selectedTemplate: ColoringTemplateEntity? = null,
    val preparedLineArt: PreparedLineArt? = null,
    val isLoadingTemplate: Boolean = false,
    val isImportingImage: Boolean = false,
    val isSavingArtworks: Boolean = false,
    val pendingImportUri: Uri? = null,
    val winnerCelebration: WinnerCelebrationState? = null,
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

    private val _searchState = MutableStateFlow(ImageSearchUiState())
    val searchState: StateFlow<ImageSearchUiState> = _searchState.asStateFlow()

    private val _snackbarMessages = MutableSharedFlow<String>(extraBufferCapacity = 4)
    val snackbarMessages = _snackbarMessages.asSharedFlow()

    // 4 independent per-player drawing sessions so all 4 vertical lanes run concurrently
    val laneSessions: List<LaneCanvasSession> =
        List(DrawableGameDescriptor.MAX_SMART_BOARD_PLAYERS) { LaneCanvasSession() }

    init {
        loadTemplate(repository.builtInTemplates.first(), resetCanvases = true)
    }

    // --- Navigation ---

    fun navigateToModeSelect() {
        _uiState.update { it.copy(currentScreen = DrawableScreen.MODE_SELECT) }
    }

    fun navigateToSettings() {
        _uiState.update { it.copy(currentScreen = DrawableScreen.SETTINGS) }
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
        _uiState.update {
            it.copy(
                activeGame = game,
                currentScreen = DrawableScreen.DRAWING_SELECT
            )
        }
    }

    fun navigateBackToGameSelect() {
        _uiState.update { it.copy(currentScreen = DrawableScreen.GAME_SELECT) }
    }

    fun navigateBackToDrawingSelect() {
        _uiState.update { it.copy(currentScreen = DrawableScreen.DRAWING_SELECT) }
    }

    fun navigateToGallery() {
        _uiState.update { it.copy(currentScreen = DrawableScreen.GALLERY) }
    }

    fun openGameWithTemplate(template: ColoringTemplateEntity) {
        val currentTemplateId = _uiState.value.selectedTemplate?.id
        _uiState.update { it.copy(currentScreen = DrawableScreen.GAME_STAGE) }
        if (currentTemplateId != template.id || _uiState.value.preparedLineArt == null) {
            loadTemplate(template, resetCanvases = true)
        }
    }

    fun setPlayerCount(count: Int) {
        val game = _uiState.value.activeGame
        val clamped = count.coerceIn(game.minPlayers, game.maxPlayers)
        _uiState.update {
            it.copy(
                playerCount = clamped,
                lastMultiplayerCount = if (clamped >= 2) clamped else it.lastMultiplayerCount
            )
        }
    }

    // --- Sound & Celebration Preferences ---

    fun setHurraySoundEnabled(enabled: Boolean) {
        viewModelScope.launch { soundSettingsRepository.setHurraySoundEnabled(enabled) }
    }

    fun setWinnerVoiceEnabled(enabled: Boolean) {
        viewModelScope.launch { soundSettingsRepository.setWinnerVoiceEnabled(enabled) }
    }

    fun setAutoCompleteEnabled(enabled: Boolean) {
        viewModelScope.launch { soundSettingsRepository.setAutoCompleteEnabled(enabled) }
    }

    fun setCelebrationSoundStyle(style: CelebrationSoundStyle) {
        viewModelScope.launch { soundSettingsRepository.setSoundStyle(style) }
    }

    fun previewCelebrationSound() {
        celebrationAudioManager.previewCelebration(soundSettings.value)
    }

    fun selectTemplate(template: ColoringTemplateEntity) {
        loadTemplate(template, resetCanvases = true)
    }

    // --- GitHub In-App Update Checker & Downloader ---

    fun checkForGitHubUpdate() {
        if (_updateState.value is UpdateUiState.Checking || _updateState.value is UpdateUiState.Downloading) {
            return
        }
        _updateState.value = UpdateUiState.Checking
        viewModelScope.launch {
            val result = GitHubUpdateManager.checkForUpdate(
                currentVersionCode = BuildConfig.VERSION_CODE,
                currentVersionName = BuildConfig.VERSION_NAME
            )
            _updateState.value = result
        }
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
                onSuccess = { locationLabel ->
                    _updateState.value = UpdateUiState.Downloaded(
                        releaseInfo = info,
                        savedLocationLabel = locationLabel
                    )
                    _snackbarMessages.tryEmit("Downloaded ${info.apkFileName} into Downloads!")
                },
                onFailure = { err ->
                    _updateState.value = UpdateUiState.Error(
                        err.localizedMessage ?: "Failed downloading APK from GitHub."
                    )
                }
            )
        }
    }

    // --- Color-Fillable Image Search ---

    fun updateSearchQuery(query: String) {
        _searchState.update { it.copy(query = query) }
    }

    fun searchColorableImages(rawQuery: String) {
        val query = rawQuery.trim()
        if (query.isEmpty()) return
        _searchState.update {
            it.copy(
                query = query,
                isSearchingWeb = true,
                hasSearched = true,
                webError = null
            )
        }
        viewModelScope.launch {
            val outcome = searchRepository.searchColorFillableDrawings(query)
            _searchState.update {
                it.copy(
                    isSearchingWeb = false,
                    results = outcome.results,
                    activeSourceSummary = outcome.activeSourceSummary,
                    webError = outcome.errorMessage
                )
            }
        }
    }

    fun importSearchResultAndPlay(result: SearchableDrawingResult) {
        _uiState.update { it.copy(isImportingImage = true) }
        viewModelScope.launch {
            try {
                val bitmap = searchRepository.downloadBitmapFromUrl(result.fullImageUrl)
                    ?: searchRepository.downloadBitmapFromUrl(result.thumbnailUrl)
                if (bitmap == null) {
                    _uiState.update { it.copy(isImportingImage = false) }
                    _snackbarMessages.tryEmit(getApplication<Application>().getString(R.string.import_error_toast))
                    return@launch
                }
                val imported = try {
                    repository.importTemplateFromBitmap(bitmap, result.title)
                } finally {
                    if (!bitmap.isRecycled) bitmap.recycle()
                }
                _uiState.update {
                    it.copy(
                        isImportingImage = false,
                        currentScreen = DrawableScreen.GAME_STAGE
                    )
                }
                loadTemplate(imported, resetCanvases = true)
                _snackbarMessages.tryEmit(
                    getApplication<Application>().getString(R.string.imported_template_toast, imported.title)
                )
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
                val previousArt = _uiState.value.preparedLineArt
                if (resetCanvases) {
                    laneSessions.forEach { it.resetFresh() }
                }
                _uiState.update { state ->
                    state.copy(
                        selectedTemplate = template,
                        preparedLineArt = prepared,
                        isLoadingTemplate = false,
                        winnerCelebration = if (resetCanvases) null else state.winnerCelebration,
                        playerStates = state.playerStates.map { ps ->
                            ps.copy(
                                canUndo = if (resetCanvases) false else laneSessions[ps.playerIndex].hasUndo(),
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
                        currentScreen = DrawableScreen.GAME_STAGE
                    )
                }
                loadTemplate(imported, resetCanvases = true)
                _snackbarMessages.tryEmit(
                    getApplication<Application>().getString(R.string.imported_template_toast, imported.title)
                )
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
            if (tool == DrawingTool.BRUSH && current.tool == DrawingTool.BRUSH) {
                current.copy(brushSize = current.brushSize.next())
            } else {
                current.copy(tool = tool)
            }
        }
    }

    fun selectPlayerPreset(playerIndex: Int, presetIndex: Int) {
        updatePlayerState(playerIndex) { current ->
            val safeIdx = presetIndex.coerceIn(0, current.presetColors.lastIndex)
            val nextTool = if (current.tool == DrawingTool.ERASER) DrawingTool.FILL else current.tool
            current.copy(
                selectedPresetIndex = safeIdx,
                activeColor = current.presetColors[safeIdx],
                tool = nextTool
            )
        }
    }

    fun applyPlayerCustomColor(playerIndex: Int, color: Color) {
        updatePlayerState(playerIndex) { current ->
            val nextTool = if (current.tool == DrawingTool.ERASER) DrawingTool.FILL else current.tool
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
            val nextTool = if (current.tool == DrawingTool.ERASER) DrawingTool.FILL else current.tool
            current.copy(
                presetColors = updatedPresets,
                selectedPresetIndex = safeIdx,
                activeColor = color,
                tool = nextTool
            )
        }
    }

    fun onPlayerTapFill(playerIndex: Int, normX: Float, normY: Float) {
        val art = _uiState.value.preparedLineArt ?: return
        val playerState = _uiState.value.playerStates.getOrNull(playerIndex) ?: return
        if (playerState.isFilling) return

        val fillArgb = playerState.activeColor.toArgb()
        updatePlayerState(playerIndex) { it.copy(isFilling = true) }

        viewModelScope.launch {
            val changed = laneSessions[playerIndex].applyFloodFill(
                normX = normX,
                normY = normY,
                fillColorArgb = fillArgb,
                barrierMask = art.barrierMask
            )
            updatePlayerState(playerIndex) { current ->
                current.copy(
                    isFilling = false,
                    canUndo = laneSessions[playerIndex].hasUndo(),
                    canvasRevision = if (changed) current.canvasRevision + 1 else current.canvasRevision
                )
            }
            if (changed) {
                evaluatePlayerProgress(playerIndex)
            }
        }
    }

    fun onPlayerBeginStroke(playerIndex: Int) {
        val hasUndo = laneSessions[playerIndex].beginBrushOrEraserStroke()
        updatePlayerState(playerIndex) { it.copy(canUndo = hasUndo) }
    }

    fun onPlayerDrawSegment(
        playerIndex: Int,
        startNormX: Float,
        startNormY: Float,
        endNormX: Float,
        endNormY: Float
    ) {
        val playerState = _uiState.value.playerStates.getOrNull(playerIndex) ?: return
        val isEraser = playerState.tool == DrawingTool.ERASER
        val colorArgb = playerState.activeColor.toArgb()
        val strokePx = if (isEraser) playerState.brushSize.strokePx * 1.4f else playerState.brushSize.strokePx

        laneSessions[playerIndex].drawStrokeSegment(
            startNormX = startNormX,
            startNormY = startNormY,
            endNormX = endNormX,
            endNormY = endNormY,
            colorArgb = colorArgb,
            strokeWidthPx = strokePx,
            isEraser = isEraser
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
        val percent = laneSessions[playerIndex].computeCompletionPercent(art.interiorFillMask)
        updatePlayerState(playerIndex) { it.copy(completionPercent = percent) }

        val alreadyFinished = _uiState.value.playerStates.getOrNull(playerIndex)?.finishRank != null
        if (!alreadyFinished && soundSettings.value.autoCompleteEnabled && percent >= AUTO_COMPLETE_THRESHOLD_PERCENT) {
            markPlayerDone(playerIndex)
        }
    }

    fun markPlayerDone(playerIndex: Int) {
        val state = _uiState.value
        val player = state.playerStates.getOrNull(playerIndex) ?: return
        if (player.finishRank != null) return

        val finishedCount = state.playerStates.take(state.playerCount).count { it.finishRank != null }
        val rank = finishedCount + 1
        val isMultiplayer = state.playerCount >= 2
        val templateTitle = state.selectedTemplate?.title ?: "Drawing"

        updatePlayerState(playerIndex) { it.copy(finishRank = rank) }

        if (rank == 1) {
            _uiState.update {
                it.copy(
                    winnerCelebration = WinnerCelebrationState(
                        winnerPlayerIndex = playerIndex,
                        isMultiplayer = isMultiplayer,
                        templateTitle = templateTitle,
                        isVisible = true
                    )
                )
            }
            celebrationAudioManager.playWinnerCelebration(
                winnerPlayerNumber = playerIndex + 1,
                isMultiplayer = isMultiplayer,
                settings = soundSettings.value
            )
        } else {
            celebrationAudioManager.playRunnerUpCelebration(
                playerNumber = playerIndex + 1,
                settings = soundSettings.value
            )
            _snackbarMessages.tryEmit("Great job! Player ${playerIndex + 1} finished (#$rank)!")
        }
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
                            canUndo = laneSessions[idx].hasUndo(),
                            completionPercent = 0,
                            finishRank = null,
                            canvasRevision = ps.canvasRevision + 1
                        )
                    } else ps
                }
            )
        }
    }

    fun undoPlayer(playerIndex: Int) {
        val restored = laneSessions[playerIndex].undo()
        if (restored) {
            updatePlayerState(playerIndex) {
                it.copy(
                    canUndo = laneSessions[playerIndex].hasUndo(),
                    canvasRevision = it.canvasRevision + 1
                )
            }
            viewModelScope.launch {
                val art = _uiState.value.preparedLineArt ?: return@launch
                val percent = laneSessions[playerIndex].computeCompletionPercent(art.interiorFillMask)
                updatePlayerState(playerIndex) { it.copy(completionPercent = percent) }
            }
        }
    }

    fun clearPlayerLane(playerIndex: Int) {
        laneSessions[playerIndex].clearWithUndo()
        updatePlayerState(playerIndex) {
            it.copy(
                canUndo = laneSessions[playerIndex].hasUndo(),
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
                        completionPercent = 0,
                        finishRank = null
                    )
                    if (idx < count) {
                        resetPresets.copy(
                            canUndo = laneSessions[idx].hasUndo(),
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
        celebrationAudioManager.release()
        laneSessions.forEach { it.release() }
        _uiState.value.preparedLineArt?.outlineOverlay?.let {
            if (!it.isRecycled) it.recycle()
        }
    }

    companion object {
        private const val AUTO_COMPLETE_THRESHOLD_PERCENT = 85
    }
}
