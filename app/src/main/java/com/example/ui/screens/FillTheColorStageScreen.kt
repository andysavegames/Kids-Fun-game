package com.example.ui.screens

import androidx.activity.compose.BackHandler
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.AddPhotoAlternate
import androidx.compose.material.icons.rounded.Collections
import androidx.compose.material.icons.rounded.Lock
import androidx.compose.material.icons.rounded.LockOpen
import androidx.compose.material.icons.rounded.RestartAlt
import androidx.compose.material.icons.rounded.SaveAlt
import androidx.compose.material.icons.rounded.Visibility
import androidx.compose.material.icons.rounded.VisibilityOff
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.CircularProgressIndicator
import androidx.compose.material3.FilledTonalButton
import androidx.compose.material3.FilledTonalIconButton
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.material3.minimumInteractiveComponentSize
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.unit.dp
import com.example.R
import com.example.data.ColoringTemplateEntity
import com.example.game.fillthecolor.DrawingTool
import com.example.game.fillthecolor.FillTheColorLane
import com.example.game.fillthecolor.LaneCanvasSession
import com.example.multiplayer.MultiplayerSplitStage
import com.example.ui.components.CustomColorPickerDialog
import com.example.ui.components.ReferencePreviewFloatingCard
import com.example.ui.components.TemplatePickerDialog
import com.example.ui.components.WinnerCelebrationOverlay
import com.example.viewmodel.DrawableUiState

/**
 * "Fill the Color" hosted inside Drawable's reusable [MultiplayerSplitStage],
 * equipped with Reference Color Preview, Student Name Tags, Classroom Timer, and Magic Rainbow Brush.
 */
@Composable
fun FillTheColorStageScreen(
    uiState: DrawableUiState,
    templates: List<ColoringTemplateEntity>,
    laneSessions: List<LaneCanvasSession>,
    onNavigateBack: () -> Unit,
    onPlayerCountChange: (Int) -> Unit,
    onEditPlayerName: (Int) -> Unit,
    onTimerClick: () -> Unit,
    onToggleReferencePreview: () -> Unit,
    onSelectTemplate: (ColoringTemplateEntity) -> Unit,
    onDeleteImportedTemplate: (ColoringTemplateEntity) -> Unit,
    onImportDrawingClick: () -> Unit,
    onSaveAllClick: () -> Unit,
    onResetAllBoardsAndPresets: () -> Unit,
    onPlayerSelectTool: (Int, DrawingTool) -> Unit,
    onPlayerSelectPreset: (Int, Int) -> Unit,
    onPlayerApplyCustomColor: (Int, Color) -> Unit,
    onPlayerAssignCustomColorToPreset: (Int, Int, Color) -> Unit,
    onPlayerTapFill: (Int, Float, Float) -> Unit,
    onPlayerBeginStroke: (Int) -> Unit,
    onPlayerDrawSegment: (Int, Float, Float, Float, Float) -> Unit,
    onPlayerEndStroke: (Int) -> Unit,
    onPlayerUndo: (Int) -> Unit,
    onPlayerRedo: (Int) -> Unit,
    onPlayerClearLane: (Int) -> Unit,
    onPlayerMarkDone: (Int) -> Unit,
    onPlayerToggleBackgroundLock: (Int) -> Unit,
    onToggleAllBackgroundLock: () -> Unit,
    onDismissWinnerCelebration: () -> Unit,
    onPlayNewRound: () -> Unit
) {
    BackHandler(onBack = onNavigateBack)

    var showTemplateDialog by remember { mutableStateOf(false) }
    var showClearAllConfirm by remember { mutableStateOf(false) }
    var customPickerPlayerIndex by remember { mutableStateOf<Int?>(null) }

    val templateTitle = uiState.selectedTemplate?.title ?: stringResource(R.string.template_dino)
    val templateKey = uiState.selectedTemplate?.id ?: "default"
    val isSinglePlayer = uiState.playerCount == 1

    Box(modifier = Modifier.fillMaxSize()) {
        MultiplayerSplitStage(
            game = uiState.activeGame,
            sessionSubtitle = templateTitle,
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
                // Background Colour Lock / Unlock Toggle (unlock when all parts are colored)
                val activePlayers = uiState.playerStates.take(uiState.playerCount)
                val allBgUnlocked = activePlayers.isNotEmpty() && activePlayers.all { it.isBackgroundUnlocked }
                FilledTonalButton(
                    onClick = onToggleAllBackgroundLock,
                    colors = if (allBgUnlocked) {
                        ButtonDefaults.filledTonalButtonColors(
                            containerColor = Color(0xFF16A34A),
                            contentColor = Color.White
                        )
                    } else {
                        ButtonDefaults.filledTonalButtonColors()
                    },
                    modifier = Modifier
                        .minimumInteractiveComponentSize()
                        .testTag("teacher_bg_lock_toggle")
                ) {
                    Icon(
                        imageVector = if (allBgUnlocked) Icons.Rounded.LockOpen else Icons.Rounded.Lock,
                        contentDescription = if (allBgUnlocked) "Background Unlocked" else "Background Locked",
                        modifier = Modifier.size(17.dp)
                    )
                    Spacer(modifier = Modifier.width(5.dp))
                    Text(if (allBgUnlocked) "BG Unlocked" else "BG Locked")
                }

                // Reference Color Preview Toggle
                FilledTonalIconButton(
                    onClick = onToggleReferencePreview,
                    modifier = Modifier
                        .size(40.dp)
                        .testTag("teacher_reference_preview_button")
                ) {
                    Icon(
                        imageVector = if (uiState.showReferencePreview) Icons.Rounded.VisibilityOff
                        else Icons.Rounded.Visibility,
                        contentDescription = "Toggle Reference Color Preview",
                        modifier = Modifier.size(20.dp)
                    )
                }

                FilledTonalButton(
                    onClick = { showTemplateDialog = true },
                    modifier = Modifier
                        .minimumInteractiveComponentSize()
                        .testTag("teacher_drawings_button")
                ) {
                    Icon(
                        imageVector = Icons.Rounded.Collections,
                        contentDescription = null,
                        modifier = Modifier.size(18.dp)
                    )
                    Spacer(modifier = Modifier.width(5.dp))
                    Text(stringResource(R.string.teacher_templates))
                }

                FilledTonalIconButton(
                    onClick = onImportDrawingClick,
                    modifier = Modifier
                        .size(40.dp)
                        .testTag("teacher_import_button")
                ) {
                    Icon(
                        imageVector = Icons.Rounded.AddPhotoAlternate,
                        contentDescription = stringResource(R.string.hub_import_drawing),
                        modifier = Modifier.size(20.dp)
                    )
                }

                Button(
                    onClick = onSaveAllClick,
                    enabled = !uiState.isSavingArtworks && uiState.preparedLineArt != null,
                    colors = ButtonDefaults.buttonColors(
                        containerColor = MaterialTheme.colorScheme.tertiary,
                        contentColor = MaterialTheme.colorScheme.onTertiary
                    ),
                    modifier = Modifier
                        .minimumInteractiveComponentSize()
                        .testTag("teacher_save_all_button")
                ) {
                    if (uiState.isSavingArtworks) {
                        CircularProgressIndicator(
                            color = MaterialTheme.colorScheme.onTertiary,
                            strokeWidth = 2.dp,
                            modifier = Modifier.size(16.dp)
                        )
                    } else {
                        Icon(
                            imageVector = Icons.Rounded.SaveAlt,
                            contentDescription = null,
                            modifier = Modifier.size(18.dp)
                        )
                    }
                    Spacer(modifier = Modifier.width(5.dp))
                    Text(
                        stringResource(
                            if (isSinglePlayer) R.string.teacher_save_single else R.string.teacher_save_all
                        )
                    )
                }

                IconButton(
                    onClick = { showClearAllConfirm = true },
                    modifier = Modifier
                        .minimumInteractiveComponentSize()
                        .testTag("teacher_clear_all_button")
                ) {
                    Icon(
                        imageVector = Icons.Rounded.RestartAlt,
                        contentDescription = stringResource(R.string.teacher_reset_all),
                        tint = MaterialTheme.colorScheme.error
                    )
                }
            }
        ) { playerIndex, laneTheme, laneModifier ->
            val playerState = uiState.playerStates[playerIndex]
            FillTheColorLane(
                playerIndex = playerIndex,
                isSinglePlayer = isSinglePlayer,
                laneTheme = laneTheme,
                playerState = playerState,
                laneSession = laneSessions[playerIndex],
                preparedLineArt = uiState.preparedLineArt,
                templateKey = templateKey,
                isLoadingTemplate = uiState.isLoadingTemplate,
                isBoardLocked = uiState.isBoardLocked,
                onSelectTool = { tool -> onPlayerSelectTool(playerIndex, tool) },
                onSelectPreset = { slotIdx -> onPlayerSelectPreset(playerIndex, slotIdx) },
                onOpenCustomColorPicker = { customPickerPlayerIndex = playerIndex },
                onTapFill = { nx, ny -> onPlayerTapFill(playerIndex, nx, ny) },
                onBeginStroke = { onPlayerBeginStroke(playerIndex) },
                onDrawSegment = { x1, y1, x2, y2 ->
                    onPlayerDrawSegment(playerIndex, x1, y1, x2, y2)
                },
                onEndStroke = { onPlayerEndStroke(playerIndex) },
                onUndo = { onPlayerUndo(playerIndex) },
                onRedo = { onPlayerRedo(playerIndex) },
                onClearLane = { onPlayerClearLane(playerIndex) },
                onMarkDone = { onPlayerMarkDone(playerIndex) },
                onToggleBackgroundLock = { onPlayerToggleBackgroundLock(playerIndex) },
                modifier = laneModifier
            )
        }

        // Reference Color Preview Floating Inspiration Card
        if (uiState.showReferencePreview && uiState.referencePreviewBitmap != null) {
            ReferencePreviewFloatingCard(
                title = "Color Idea",
                referenceBitmap = uiState.referencePreviewBitmap,
                onClose = onToggleReferencePreview,
                modifier = Modifier
                    .align(Alignment.TopEnd)
                    .padding(top = 64.dp, end = 16.dp)
            )
        }

        uiState.winnerCelebration?.takeIf { it.isVisible }?.let { celebration ->
            WinnerCelebrationOverlay(
                winnerPlayerIndex = celebration.winnerPlayerIndex,
                winnerDisplayName = celebration.winnerDisplayName,
                isMultiplayer = celebration.isMultiplayer,
                templateTitle = celebration.templateTitle,
                onKeepColoring = onDismissWinnerCelebration,
                onPlayNewRound = onPlayNewRound
            )
        }
    }

    customPickerPlayerIndex?.let { activeIdx ->
        val playerState = uiState.playerStates[activeIdx]
        CustomColorPickerDialog(
            playerIndex = activeIdx,
            initialColor = playerState.activeColor,
            currentPresets = playerState.presetColors,
            onUseColorNow = { picked ->
                onPlayerApplyCustomColor(activeIdx, picked)
            },
            onAssignToPreset = { slotIdx, picked ->
                onPlayerAssignCustomColorToPreset(activeIdx, slotIdx, picked)
            },
            onDismiss = { customPickerPlayerIndex = null }
        )
    }

    if (showTemplateDialog) {
        TemplatePickerDialog(
            templates = templates,
            selectedTemplateId = uiState.selectedTemplate?.id,
            onSelectTemplate = onSelectTemplate,
            onDeleteImportedTemplate = onDeleteImportedTemplate,
            onImportNewClick = onImportDrawingClick,
            onDismiss = { showTemplateDialog = false }
        )
    }

    if (showClearAllConfirm) {
        AlertDialog(
            onDismissRequest = { showClearAllConfirm = false },
            title = { Text(stringResource(R.string.confirm_clear_all_title)) },
            text = { Text(stringResource(R.string.confirm_clear_all_body)) },
            confirmButton = {
                Button(
                    onClick = {
                        showClearAllConfirm = false
                        onResetAllBoardsAndPresets()
                    },
                    colors = ButtonDefaults.buttonColors(containerColor = MaterialTheme.colorScheme.error),
                    modifier = Modifier.testTag("confirm_clear_all_button")
                ) {
                    Text(stringResource(R.string.teacher_reset_all))
                }
            },
            dismissButton = {
                TextButton(onClick = { showClearAllConfirm = false }) {
                    Text(stringResource(R.string.action_cancel))
                }
            }
        )
    }
}
