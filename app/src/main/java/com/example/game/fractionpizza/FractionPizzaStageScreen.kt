package com.example.game.fractionpizza

import android.graphics.Bitmap
import android.graphics.Canvas as AndroidCanvas
import android.graphics.Color as AndroidColor
import android.graphics.Paint as AndroidPaint
import android.graphics.RectF as AndroidRectF
import androidx.activity.compose.BackHandler
import androidx.compose.animation.core.animateFloatAsState
import androidx.compose.animation.core.spring
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.gestures.detectTapGestures
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.BoxWithConstraints
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.aspectRatio
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.CheckCircle
import androidx.compose.material.icons.rounded.LocalPizza
import androidx.compose.material.icons.rounded.Refresh
import androidx.compose.material.icons.rounded.RestartAlt
import androidx.compose.material.icons.rounded.SaveAlt
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.FilledTonalButton
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.material3.minimumInteractiveComponentSize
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
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.StrokeCap
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.graphics.toArgb
import androidx.compose.ui.input.pointer.pointerInput
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.example.multiplayer.MultiplayerSplitStage
import com.example.ui.components.WinnerCelebrationOverlay
import com.example.ui.theme.LocalIsDarkStudio
import com.example.ui.theme.PlayerLaneTheme
import com.example.viewmodel.DrawableUiState
import kotlinx.coroutines.delay
import kotlin.math.PI
import kotlin.math.atan2
import kotlin.math.cos
import kotlin.math.hypot
import kotlin.math.sin
import kotlin.random.Random

private enum class FractionTier(val label: String) {
    BASIC("G1–2 Basic"),
    STANDARD("G3–4 Mixed"),
    CHALLENGE("G5 Equiv & Add")
}

private enum class PizzaTopping(val label: String, val primaryColor: Color, val accentColor: Color) {
    PEPPERONI("Pepperoni", Color(0xFFDC2626), Color(0xFF991B1B)),
    VEGGIE("Garden Veggie", Color(0xFF16A34A), Color(0xFFFACC15)),
    OLIVE_MUSHROOM("Olive & Herb", Color(0xFF334155), Color(0xFF22C55E)),
    HAWAIIAN("Golden Pineapple", Color(0xFFEAB308), Color(0xFFEF4444))
}

private data class PizzaOrder(
    val orderLabel: String,
    val targetNum: Int,
    val targetDen: Int,
    val pizzaSlices: Int,
    val topping: PizzaTopping
)

private const val ORDERS_TO_WIN = 6

private fun generatePizzaOrders(tier: FractionTier, seed: Long, count: Int = ORDERS_TO_WIN + 4): List<PizzaOrder> {
    val rng = Random(seed)
    val toppings = PizzaTopping.entries
    return List(count) { idx ->
        val topping = toppings[(idx + rng.nextInt(toppings.size)) % toppings.size]
        when (tier) {
            FractionTier.BASIC -> {
                val den = listOf(2, 3, 4).random(rng)
                val num = rng.nextInt(1, den + 1)
                PizzaOrder(
                    orderLabel = "$num/$den",
                    targetNum = num,
                    targetDen = den,
                    pizzaSlices = den,
                    topping = topping
                )
            }
            FractionTier.STANDARD -> {
                val den = listOf(4, 6, 8).random(rng)
                val num = rng.nextInt(1, den)
                PizzaOrder(
                    orderLabel = "$num/$den",
                    targetNum = num,
                    targetDen = den,
                    pizzaSlices = den,
                    topping = topping
                )
            }
            FractionTier.CHALLENGE -> {
                when (idx % 3) {
                    0 -> {
                        // Equivalent fraction on 8-slice or 6-slice pizza!
                        val choices = listOf(
                            Triple("1/2", 1 to 2, 8),
                            Triple("1/4", 1 to 4, 8),
                            Triple("3/4", 3 to 4, 8),
                            Triple("1/3", 1 to 3, 6),
                            Triple("2/3", 2 to 3, 6)
                        )
                        val pick = choices.random(rng)
                        PizzaOrder(
                            orderLabel = "${pick.first} (equiv)",
                            targetNum = pick.second.first,
                            targetDen = pick.second.second,
                            pizzaSlices = pick.third,
                            topping = topping
                        )
                    }
                    1 -> {
                        // Simple addition with same denominator
                        val den = listOf(6, 8).random(rng)
                        val a = rng.nextInt(1, den - 1)
                        val b = rng.nextInt(1, den - a + 1)
                        PizzaOrder(
                            orderLabel = "$a/$den + $b/$den",
                            targetNum = a + b,
                            targetDen = den,
                            pizzaSlices = den,
                            topping = topping
                        )
                    }
                    else -> {
                        // Subtraction fraction order
                        val den = listOf(4, 6, 8).random(rng)
                        val total = rng.nextInt(2, den + 1)
                        val minus = rng.nextInt(1, total)
                        PizzaOrder(
                            orderLabel = "$total/$den − $minus/$den",
                            targetNum = total - minus,
                            targetDen = den,
                            pizzaSlices = den,
                            topping = topping
                        )
                    }
                }
            }
        }
    }
}

private enum class ServeFeedback { IDLE, CORRECT, TRY_AGAIN }

private class PizzaPlayerState(val orders: List<PizzaOrder>) {
    var servedCount by mutableIntStateOf(0)
    var orderIndex by mutableIntStateOf(0)
    var selectedSlices by mutableStateOf(setOf<Int>())
    var feedback by mutableStateOf(ServeFeedback.IDLE)
    var feedbackTick by mutableIntStateOf(0)
    var completed by mutableStateOf(false)
    val servedLog = mutableStateListOf<String>()

    val currentOrder: PizzaOrder
        get() = orders[orderIndex % orders.size]

    fun progressPercent(): Int =
        ((servedCount.toFloat() / ORDERS_TO_WIN.toFloat()) * 100f).toInt().coerceIn(0, 100)
}

@Composable
fun FractionPizzaStageScreen(
    uiState: DrawableUiState,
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

    var tier by remember { mutableStateOf(FractionTier.BASIC) }
    var roundSeed by remember { mutableLongStateOf(System.currentTimeMillis()) }

    val sharedOrders = remember(tier, roundSeed) {
        generatePizzaOrders(tier, roundSeed)
    }

    val playerStates = remember(tier, roundSeed) {
        List(4) { PizzaPlayerState(sharedOrders) }
    }

    val latestPlayerCount by rememberUpdatedState(uiState.playerCount)
    val latestPlayerNames by rememberUpdatedState(uiState.playerNames)
    val latestStates by rememberUpdatedState(playerStates)

    val bitmapAccents = remember {
        listOf(Color(0xFFEA580C), Color(0xFFEC4899), Color(0xFF10B981), Color(0xFF2563EB))
    }

    fun captureAllBitmaps(): List<Bitmap> =
        (0 until latestPlayerCount).map { idx ->
            renderPizzaScoreBitmap(
                playerName = latestPlayerNames.getOrNull(idx) ?: "Player ${idx + 1}",
                state = latestStates[idx],
                accentColor = bitmapAccents[idx % bitmapAccents.size],
                tierLabel = tier.label
            )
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
            sessionSubtitle = "${tier.label} • Tap pizza slices to match each fraction order ($ORDERS_TO_WIN to win)!",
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
                FractionTier.entries.forEach { option ->
                    val selected = tier == option
                    FilledTonalButton(
                        onClick = {
                            tier = option
                            roundSeed = System.currentTimeMillis()
                            onDismissWinnerCelebration()
                        },
                        colors = ButtonDefaults.filledTonalButtonColors(
                            containerColor = if (selected) MaterialTheme.colorScheme.secondary else MaterialTheme.colorScheme.surfaceVariant,
                            contentColor = if (selected) Color.White else MaterialTheme.colorScheme.onSurfaceVariant
                        ),
                        contentPadding = PaddingValues(horizontal = 10.dp, vertical = 4.dp),
                        modifier = Modifier.testTag("pizza_tier_${option.name.lowercase()}")
                    ) {
                        Text(option.label, style = MaterialTheme.typography.labelLarge)
                    }
                }

                Button(
                    onClick = { onSaveArtworks("Fraction Pizza (${tier.label})", captureAllBitmaps()) },
                    shape = RoundedCornerShape(50),
                    contentPadding = PaddingValues(horizontal = 12.dp, vertical = 6.dp),
                    modifier = Modifier.testTag("pizza_save_button")
                ) {
                    Icon(Icons.Rounded.SaveAlt, contentDescription = null, modifier = Modifier.size(16.dp))
                    Spacer(modifier = Modifier.width(4.dp))
                    Text("Save", style = MaterialTheme.typography.labelLarge)
                }

                FilledTonalButton(
                    onClick = {
                        roundSeed = System.currentTimeMillis()
                        onDismissWinnerCelebration()
                    },
                    contentPadding = PaddingValues(horizontal = 10.dp, vertical = 4.dp),
                    modifier = Modifier.testTag("pizza_new_round_button")
                ) {
                    Icon(Icons.Rounded.RestartAlt, contentDescription = "New orders", modifier = Modifier.size(18.dp))
                }
            }
        ) { playerIndex, laneTheme, laneModifier ->
            FractionPizzaLane(
                playerIndex = playerIndex,
                isCompact = uiState.playerCount >= 3,
                laneTheme = laneTheme,
                state = playerStates[playerIndex],
                isLocked = uiState.isBoardLocked,
                onPlayTapPop = onPlayTapPop,
                onPlayGentleNudge = onPlayGentleNudge,
                onPlayerWon = {
                    if (uiState.winnerCelebration?.isVisible != true) {
                        onTriggerWinner(playerIndex, "Fraction Pizza (${tier.label})")
                    }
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
                    onDismissWinnerCelebration()
                    roundSeed = System.currentTimeMillis()
                }
            )
        }
    }
}

@Composable
private fun FractionPizzaLane(
    playerIndex: Int,
    isCompact: Boolean,
    laneTheme: PlayerLaneTheme,
    state: PizzaPlayerState,
    isLocked: Boolean,
    onPlayTapPop: () -> Unit,
    onPlayGentleNudge: () -> Unit,
    onPlayerWon: () -> Unit,
    modifier: Modifier = Modifier
) {
    val isDark = LocalIsDarkStudio.current
    val laneAccent = laneTheme.accent
    val order = state.currentOrder

    LaunchedEffect(state.feedbackTick) {
        when (state.feedback) {
            ServeFeedback.CORRECT -> {
                delay(520L)
                state.feedback = ServeFeedback.IDLE
                state.selectedSlices = emptySet()
                if (state.servedCount >= ORDERS_TO_WIN) {
                    state.completed = true
                    onPlayerWon()
                } else {
                    state.orderIndex += 1
                }
            }
            ServeFeedback.TRY_AGAIN -> {
                delay(720L)
                state.feedback = ServeFeedback.IDLE
            }
            ServeFeedback.IDLE -> Unit
        }
    }

    val feedbackPulse by animateFloatAsState(
        targetValue = if (state.feedback == ServeFeedback.CORRECT) 1.06f else 1f,
        animationSpec = spring(dampingRatio = 0.65f, stiffness = 420f),
        label = "pizza_serve_pulse"
    )

    Column(
        modifier = modifier
            .fillMaxSize()
            .padding(if (isCompact) 6.dp else 12.dp),
        horizontalAlignment = Alignment.CenterHorizontally,
        verticalArrangement = Arrangement.spacedBy(if (isCompact) 6.dp else 10.dp)
    ) {
        // Order Ticket Header
        Surface(
            shape = RoundedCornerShape(16.dp),
            color = when (state.feedback) {
                ServeFeedback.CORRECT -> Color(0xFF10B981).copy(alpha = 0.16f)
                ServeFeedback.TRY_AGAIN -> Color(0xFFEF4444).copy(alpha = 0.14f)
                ServeFeedback.IDLE -> if (isDark) MaterialTheme.colorScheme.surfaceContainer else Color.White
            },
            border = BorderStroke(
                2.dp,
                when (state.feedback) {
                    ServeFeedback.CORRECT -> Color(0xFF10B981)
                    ServeFeedback.TRY_AGAIN -> Color(0xFFEF4444)
                    ServeFeedback.IDLE -> laneAccent.copy(alpha = 0.45f)
                }
            ),
            modifier = Modifier.fillMaxWidth()
        ) {
            Row(
                modifier = Modifier
                    .fillMaxWidth()
                    .padding(horizontal = if (isCompact) 10.dp else 14.dp, vertical = if (isCompact) 6.dp else 10.dp),
                verticalAlignment = Alignment.CenterVertically,
                horizontalArrangement = Arrangement.SpaceBetween
            ) {
                Column {
                    Text(
                        text = "Order ${state.servedCount + 1}/$ORDERS_TO_WIN • ${order.topping.label}",
                        style = MaterialTheme.typography.labelSmall,
                        color = MaterialTheme.colorScheme.onSurfaceVariant,
                        fontWeight = FontWeight.Bold
                    )
                    Text(
                        text = "Serve ${order.orderLabel}",
                        fontSize = if (isCompact) 18.sp else 26.sp,
                        fontWeight = FontWeight.ExtraBold,
                        color = MaterialTheme.colorScheme.onSurface
                    )
                }
                Surface(
                    shape = RoundedCornerShape(12.dp),
                    color = laneAccent.copy(alpha = 0.14f)
                ) {
                    Text(
                        text = "${state.selectedSlices.size}/${order.pizzaSlices}",
                        fontSize = if (isCompact) 16.sp else 22.sp,
                        fontWeight = FontWeight.Black,
                        color = laneAccent,
                        modifier = Modifier.padding(horizontal = 10.dp, vertical = 4.dp)
                    )
                }
            }
        }

        if (state.completed) {
            Box(modifier = Modifier.weight(1f).fillMaxWidth(), contentAlignment = Alignment.Center) {
                Surface(
                    shape = RoundedCornerShape(22.dp),
                    color = Color(0xFF10B981).copy(alpha = 0.14f),
                    border = BorderStroke(2.dp, Color(0xFF10B981))
                ) {
                    Column(
                        modifier = Modifier.padding(20.dp),
                        horizontalAlignment = Alignment.CenterHorizontally,
                        verticalArrangement = Arrangement.spacedBy(8.dp)
                    ) {
                        Icon(Icons.Rounded.CheckCircle, contentDescription = null, tint = Color(0xFF10B981), modifier = Modifier.size(48.dp))
                        Text("Master Pizza Chef!", style = MaterialTheme.typography.titleMedium, fontWeight = FontWeight.Bold, textAlign = TextAlign.Center)
                        Text("All $ORDERS_TO_WIN Fraction Orders Served", style = MaterialTheme.typography.labelLarge, color = MaterialTheme.colorScheme.onSurfaceVariant)
                    }
                }
            }
        } else {
            // Interactive Pizza Wheel Canvas
            BoxWithConstraints(
                modifier = Modifier
                    .weight(1f)
                    .fillMaxWidth(),
                contentAlignment = Alignment.Center
            ) {
                val diameter = minOf(maxWidth, maxHeight) * feedbackPulse.coerceAtMost(1f)
                Canvas(
                    modifier = Modifier
                        .size(diameter)
                        .aspectRatio(1f)
                        .testTag("pizza_canvas_p$playerIndex")
                        .pointerInput(order, isLocked, state.feedback) {
                            if (isLocked || state.feedback == ServeFeedback.CORRECT) return@pointerInput
                            detectTapGestures { offset ->
                                val cx = size.width / 2f
                                val cy = size.height / 2f
                                val dx = offset.x - cx
                                val dy = offset.y - cy
                                val radius = minOf(size.width, size.height) * 0.45f
                                if (hypot(dx, dy) <= radius) {
                                    // Angle starting at 12 o'clock (-90 deg) clockwise
                                    var angleDeg = Math.toDegrees(atan2(dy.toDouble(), dx.toDouble())).toFloat() + 90f
                                    if (angleDeg < 0f) angleDeg += 360f
                                    val sliceSweep = 360f / order.pizzaSlices
                                    val sliceIdx = (angleDeg / sliceSweep).toInt().coerceIn(0, order.pizzaSlices - 1)
                                    state.selectedSlices = if (sliceIdx in state.selectedSlices) {
                                        state.selectedSlices - sliceIdx
                                    } else {
                                        state.selectedSlices + sliceIdx
                                    }
                                    onPlayTapPop()
                                }
                            }
                        }
                ) {
                    val cx = size.width / 2f
                    val cy = size.height / 2f
                    val outerRadius = minOf(size.width, size.height) * 0.46f
                    val crustRadius = outerRadius * 0.92f
                    val sauceRadius = outerRadius * 0.80f
                    val sweep = 360f / order.pizzaSlices

                    // Warm wooden pizza board shadow & plate
                    drawCircle(
                        color = Color(0xFFD6B98C),
                        radius = outerRadius,
                        center = Offset(cx, cy)
                    )
                    drawCircle(
                        color = Color(0xFFB48A5A),
                        radius = outerRadius,
                        center = Offset(cx, cy),
                        style = Stroke(width = 4f)
                    )

                    // Draw each slice
                    for (i in 0 until order.pizzaSlices) {
                        val startAngle = -90f + i * sweep
                        val isSelected = i in state.selectedSlices

                        // Crust wedge
                        drawArc(
                            color = if (isSelected) Color(0xFFE09F3E) else Color(0xFFF3E5CE),
                            startAngle = startAngle,
                            sweepAngle = sweep,
                            useCenter = true,
                            topLeft = Offset(cx - crustRadius, cy - crustRadius),
                            size = Size(crustRadius * 2f, crustRadius * 2f)
                        )

                        // Sauce + Cheese wedge
                        drawArc(
                            color = if (isSelected) Color(0xFFFDE047) else Color(0xFFFFFBEB),
                            startAngle = startAngle,
                            sweepAngle = sweep,
                            useCenter = true,
                            topLeft = Offset(cx - sauceRadius, cy - sauceRadius),
                            size = Size(sauceRadius * 2f, sauceRadius * 2f)
                        )

                        if (isSelected) {
                            // Tomato rim glow
                            drawArc(
                                color = Color(0xFFEF4444).copy(alpha = 0.72f),
                                startAngle = startAngle,
                                sweepAngle = sweep,
                                useCenter = false,
                                topLeft = Offset(cx - sauceRadius, cy - sauceRadius),
                                size = Size(sauceRadius * 2f, sauceRadius * 2f),
                                style = Stroke(width = outerRadius * 0.045f)
                            )

                            // Draw delicious toppings inside selected wedge
                            val midAngleRad = ((startAngle + sweep / 2f) * PI / 180.0).toFloat()
                            val innerRad = ((startAngle + sweep * 0.34f) * PI / 180.0).toFloat()
                            val outerRad = ((startAngle + sweep * 0.66f) * PI / 180.0).toFloat()
                            val dotSize = outerRadius * (if (order.pizzaSlices >= 8) 0.068f else 0.088f)

                            val p1 = Offset(cx + cos(midAngleRad) * sauceRadius * 0.42f, cy + sin(midAngleRad) * sauceRadius * 0.42f)
                            val p2 = Offset(cx + cos(innerRad) * sauceRadius * 0.72f, cy + sin(innerRad) * sauceRadius * 0.72f)
                            val p3 = Offset(cx + cos(outerRad) * sauceRadius * 0.68f, cy + sin(outerRad) * sauceRadius * 0.68f)

                            drawCircle(order.topping.primaryColor, radius = dotSize, center = p1)
                            drawCircle(order.topping.primaryColor, radius = dotSize * 0.92f, center = p2)
                            drawCircle(order.topping.accentColor, radius = dotSize * 0.75f, center = p3)
                        }
                    }

                    // Crisp slice divider spokes
                    for (i in 0 until order.pizzaSlices) {
                        val rad = ((-90f + i * sweep) * PI / 180.0).toFloat()
                        drawLine(
                            color = Color(0xFF78350F).copy(alpha = 0.75f),
                            start = Offset(cx, cy),
                            end = Offset(cx + cos(rad) * crustRadius, cy + sin(rad) * crustRadius),
                            strokeWidth = 4.5f,
                            cap = StrokeCap.Round
                        )
                    }
                    // Outer crust outline
                    drawCircle(
                        color = Color(0xFF92400E).copy(alpha = 0.7f),
                        radius = crustRadius,
                        center = Offset(cx, cy),
                        style = Stroke(width = 4.5f)
                    )
                }
            }

            // Bottom Action Row: Clear + Serve Order
            Row(
                modifier = Modifier.fillMaxWidth(),
                horizontalArrangement = Arrangement.spacedBy(8.dp),
                verticalAlignment = Alignment.CenterVertically
            ) {
                FilledTonalButton(
                    onClick = {
                        state.selectedSlices = emptySet()
                        onPlayTapPop()
                    },
                    enabled = !isLocked && state.selectedSlices.isNotEmpty() && state.feedback != ServeFeedback.CORRECT,
                    contentPadding = PaddingValues(horizontal = 12.dp, vertical = 10.dp),
                    modifier = Modifier
                        .minimumInteractiveComponentSize()
                        .testTag("pizza_clear_p$playerIndex")
                ) {
                    Icon(Icons.Rounded.Refresh, contentDescription = "Clear slices", modifier = Modifier.size(18.dp))
                }

                Button(
                    onClick = {
                        val isMatch = state.selectedSlices.size * order.targetDen == order.targetNum * order.pizzaSlices
                        if (isMatch) {
                            state.servedCount += 1
                            state.servedLog.add("${order.orderLabel} (${state.selectedSlices.size}/${order.pizzaSlices}) — ${order.topping.label}")
                            state.feedback = ServeFeedback.CORRECT
                            state.feedbackTick += 1
                            onPlayTapPop()
                        } else {
                            state.feedback = ServeFeedback.TRY_AGAIN
                            state.feedbackTick += 1
                            onPlayGentleNudge()
                        }
                    },
                    enabled = !isLocked && state.feedback != ServeFeedback.CORRECT,
                    colors = ButtonDefaults.buttonColors(
                        containerColor = when (state.feedback) {
                            ServeFeedback.CORRECT -> Color(0xFF10B981)
                            ServeFeedback.TRY_AGAIN -> Color(0xFFEF4444)
                            ServeFeedback.IDLE -> laneAccent
                        }
                    ),
                    shape = RoundedCornerShape(16.dp),
                    contentPadding = PaddingValues(horizontal = 14.dp, vertical = 10.dp),
                    modifier = Modifier
                        .weight(1f)
                        .minimumInteractiveComponentSize()
                        .testTag("pizza_serve_p$playerIndex")
                ) {
                    Icon(Icons.Rounded.LocalPizza, contentDescription = null, modifier = Modifier.size(18.dp))
                    Spacer(modifier = Modifier.width(6.dp))
                    Text(
                        text = when (state.feedback) {
                            ServeFeedback.CORRECT -> "Yum! Served!"
                            ServeFeedback.TRY_AGAIN -> "Check Slices!"
                            ServeFeedback.IDLE -> "Serve Pizza"
                        },
                        fontWeight = FontWeight.ExtraBold,
                        style = MaterialTheme.typography.titleSmall
                    )
                }
            }
        }
    }
}

private fun renderPizzaScoreBitmap(
    playerName: String,
    state: PizzaPlayerState,
    accentColor: Color,
    tierLabel: String
): Bitmap {
    val bmp = Bitmap.createBitmap(640, 800, Bitmap.Config.ARGB_8888)
    val c = AndroidCanvas(bmp)
    c.drawColor(AndroidColor.WHITE)

    val headerPaint = AndroidPaint(AndroidPaint.ANTI_ALIAS_FLAG).apply { color = accentColor.toArgb() }
    c.drawRoundRect(AndroidRectF(32f, 32f, 608f, 158f), 28f, 28f, headerPaint)

    val titlePaint = AndroidPaint(AndroidPaint.ANTI_ALIAS_FLAG).apply {
        color = AndroidColor.WHITE
        textSize = 36f
        isFakeBoldText = true
    }
    c.drawText("Fraction Pizza ($tierLabel)", 56f, 88f, titlePaint)
    titlePaint.textSize = 24f
    titlePaint.isFakeBoldText = false
    c.drawText("$playerName • Served ${state.servedCount}/$ORDERS_TO_WIN Pizzas", 56f, 134f, titlePaint)

    val rowBg = AndroidPaint(AndroidPaint.ANTI_ALIAS_FLAG).apply { color = AndroidColor.parseColor("#FEF3C7") }
    val rowText = AndroidPaint(AndroidPaint.ANTI_ALIAS_FLAG).apply {
        color = AndroidColor.parseColor("#78350F")
        textSize = 26f
        isFakeBoldText = true
    }
    var y = 225f
    state.servedLog.take(7).forEach { line ->
        c.drawRoundRect(AndroidRectF(44f, y - 36f, 596f, y + 18f), 16f, 16f, rowBg)
        c.drawText("✓  $line", 66f, y, rowText)
        y += 74f
    }
    return bmp
}
