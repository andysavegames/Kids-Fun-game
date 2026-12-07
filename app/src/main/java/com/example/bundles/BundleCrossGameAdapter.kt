package com.example.bundles

import android.graphics.Bitmap
import android.graphics.Canvas
import android.graphics.Color
import android.graphics.Paint
import android.graphics.Typeface
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.horizontalScroll
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.aspectRatio
import androidx.compose.foundation.layout.fillMaxHeight
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.grid.GridCells
import androidx.compose.foundation.lazy.grid.LazyVerticalGrid
import androidx.compose.foundation.lazy.grid.items
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.Close
import androidx.compose.material.icons.rounded.Inventory2
import androidx.compose.material3.FilterChip
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedButton
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.toArgb
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.compose.ui.window.Dialog
import androidx.compose.ui.window.DialogProperties
import coil.compose.SubcomposeAsyncImage
import com.example.data.ColoringTemplateEntity
import com.example.engine.LineArtProcessor
import com.example.ui.theme.DefaultFivePresets
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext
import java.io.File
import kotlin.math.abs

data class BundlePuzzleRegion(
    val regionId: Int,
    val labelX: Float,
    val labelY: Float,
    val targetColorIndex: Int,
    val mathClue: String,
    val pixelArea: Int
) {
    val targetNumber: Int get() = targetColorIndex + 1
}

/**
 * Automatically segments any installed Bundle drawing into crisp tappable regions
 * so all 100 Color Fill Bundle 1 drawings work directly inside:
 * - Color by Number & Math
 * - Speed Color Challenge
 */
class BundleSegmentedPuzzle(
    val templateId: String,
    val title: String,
    val width: Int,
    val height: Int,
    val pixelRegionMap: IntArray,
    val outlineBitmap: Bitmap,
    val regions: List<BundlePuzzleRegion>
) {
    private val regionById: Map<Int, BundlePuzzleRegion> = regions.associateBy { it.regionId }

    fun hitTest(normX: Float, normY: Float): BundlePuzzleRegion? {
        val px = (normX * width).toInt().coerceIn(0, width - 1)
        val py = (normY * height).toInt().coerceIn(0, height - 1)
        val direct = pixelRegionMap[py * width + px]
        if (direct > 0) return regionById[direct]

        // Forgiving small radius search for smart-board finger taps near an outline
        for (radius in listOf(4, 9, 15)) {
            val offsets = listOf(
                radius to 0, -radius to 0, 0 to radius, 0 to -radius,
                radius to radius, -radius to -radius, radius to -radius, -radius to radius
            )
            for ((dx, dy) in offsets) {
                val nx = (px + dx).coerceIn(0, width - 1)
                val ny = (py + dy).coerceIn(0, height - 1)
                val id = pixelRegionMap[ny * width + nx]
                if (id > 0) return regionById[id]
            }
        }
        return null
    }

    fun renderBitmap(
        filledRegionColors: Map<Int, Int>,
        showClues: Boolean,
        isMathMode: Boolean,
        showReferenceColors: Boolean
    ): Bitmap {
        val out = Bitmap.createBitmap(width, height, Bitmap.Config.ARGB_8888)
        val pixels = IntArray(width * height) { Color.WHITE }
        val presetArgb = DefaultFivePresets.map { it.toArgb() }

        val colorLookup = IntArray((regions.maxOfOrNull { it.regionId } ?: 0) + 1) { Color.WHITE }
        regions.forEach { region ->
            val slot = if (showReferenceColors) {
                region.targetColorIndex
            } else {
                filledRegionColors[region.regionId]
            }
            if (slot != null) {
                colorLookup[region.regionId] = presetArgb[slot % presetArgb.size]
            }
        }

        for (i in pixelRegionMap.indices) {
            val rid = pixelRegionMap[i]
            if (rid > 0 && rid < colorLookup.size) {
                pixels[i] = colorLookup[rid]
            }
        }
        out.setPixels(pixels, 0, width, 0, 0, width, height)

        val canvas = Canvas(out)
        if (!outlineBitmap.isRecycled) {
            canvas.drawBitmap(outlineBitmap, 0f, 0f, null)
        }

        if (showClues && !showReferenceColors) {
            val pillPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
                color = Color.argb(232, 255, 255, 255)
                style = Paint.Style.FILL
            }
            val borderPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
                color = Color.argb(180, 100, 116, 139)
                style = Paint.Style.STROKE
                strokeWidth = 2f
            }
            val textPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
                color = Color.parseColor("#0F172A")
                textAlign = Paint.Align.CENTER
                typeface = Typeface.create(Typeface.DEFAULT, Typeface.BOLD)
            }

            regions.forEach { region ->
                if (!filledRegionColors.containsKey(region.regionId)) {
                    val label = if (isMathMode) region.mathClue else "${region.targetNumber}"
                    textPaint.textSize = when {
                        isMathMode && region.pixelArea < 4500 -> 18f
                        isMathMode -> 22f
                        region.pixelArea < 4000 -> 22f
                        else -> 28f
                    }
                    val tw = textPaint.measureText(label)
                    val padX = if (isMathMode) 9f else 11f
                    val halfH = textPaint.textSize * 0.68f
                    val halfW = (tw / 2f + padX).coerceAtLeast(halfH)
                    canvas.drawRoundRect(
                        region.labelX - halfW,
                        region.labelY - halfH,
                        region.labelX + halfW,
                        region.labelY + halfH,
                        halfH,
                        halfH,
                        pillPaint
                    )
                    canvas.drawRoundRect(
                        region.labelX - halfW,
                        region.labelY - halfH,
                        region.labelX + halfW,
                        region.labelY + halfH,
                        halfH,
                        halfH,
                        borderPaint
                    )
                    val baseline = region.labelY - (textPaint.descent() + textPaint.ascent()) / 2f
                    canvas.drawText(label, region.labelX, baseline, textPaint)
                }
            }
        }
        return out
    }
}

/**
 * Tracing underlay + sampled outline checkpoints so any installed Bundle drawing
 * can be traced directly in Trace Shapes & Letters!
 */
data class BundleTraceGuide(
    val templateId: String,
    val title: String,
    val underlayBitmap: Bitmap,
    val checkpoints: List<Pair<Float, Float>>
)

object BundleCrossGameAdapter {

    private val mathCluesByNumber = mapOf(
        1 to listOf("3 - 2", "5 - 4", "1 + 0", "4 - 3"),
        2 to listOf("1 + 1", "5 - 3", "4 - 2", "6 - 4"),
        3 to listOf("1 + 2", "5 - 2", "2 + 1", "6 - 3"),
        4 to listOf("2 + 2", "3 + 1", "6 - 2", "5 - 1"),
        5 to listOf("2 + 3", "4 + 1", "7 - 2", "3 + 2")
    )

    suspend fun loadSegmentedPuzzle(template: ColoringTemplateEntity): BundleSegmentedPuzzle? =
        withContext(Dispatchers.Default) {
            if (template.localFilePath.isBlank() || !File(template.localFilePath).exists()) {
                return@withContext null
            }
            val prepared = runCatching {
                LineArtProcessor.loadFromLocalFile(template.localFilePath)
            }.getOrNull() ?: return@withContext null

            val w = prepared.width
            val h = prepared.height
            val total = w * h
            val rawRegionMap = IntArray(total)
            val queue = IntArray(total)
            val minArea = (total * 0.0014f).toInt().coerceAtLeast(360)

            data class RawComponent(
                val rawId: Int,
                val area: Int,
                val centroidX: Float,
                val centroidY: Float,
                val pixelsSample: IntArray
            )

            val components = mutableListOf<RawComponent>()
            var nextId = 1

            for (idx in 0 until total) {
                if (rawRegionMap[idx] != 0) continue
                if (!prepared.interiorFillMask[idx] || prepared.barrierMask[idx]) continue

                var head = 0
                var tail = 0
                rawRegionMap[idx] = nextId
                queue[tail++] = idx

                var sumX = 0L
                var sumY = 0L
                var count = 0

                while (head < tail) {
                    val cur = queue[head++]
                    val cx = cur % w
                    val cy = cur / w
                    sumX += cx
                    sumY += cy
                    count++

                    if (cx > 0) {
                        val n = cur - 1
                        if (rawRegionMap[n] == 0 && prepared.interiorFillMask[n] && !prepared.barrierMask[n]) {
                            rawRegionMap[n] = nextId
                            queue[tail++] = n
                        }
                    }
                    if (cx + 1 < w) {
                        val n = cur + 1
                        if (rawRegionMap[n] == 0 && prepared.interiorFillMask[n] && !prepared.barrierMask[n]) {
                            rawRegionMap[n] = nextId
                            queue[tail++] = n
                        }
                    }
                    if (cy > 0) {
                        val n = cur - w
                        if (rawRegionMap[n] == 0 && prepared.interiorFillMask[n] && !prepared.barrierMask[n]) {
                            rawRegionMap[n] = nextId
                            queue[tail++] = n
                        }
                    }
                    if (cy + 1 < h) {
                        val n = cur + w
                        if (rawRegionMap[n] == 0 && prepared.interiorFillMask[n] && !prepared.barrierMask[n]) {
                            rawRegionMap[n] = nextId
                            queue[tail++] = n
                        }
                    }
                }

                if (count >= minArea) {
                    val cxAvg = sumX.toFloat() / count
                    val cyAvg = sumY.toFloat() / count
                    // Sample up to 64 pixels from queue to pick an interior label anchor guaranteed inside the shape
                    val step = (count / 64).coerceAtLeast(1)
                    val sampleSize = ((count + step - 1) / step).coerceAtMost(64)
                    val sample = IntArray(sampleSize)
                    var sIdx = 0
                    var qIdx = 0
                    while (qIdx < count && sIdx < sampleSize) {
                        sample[sIdx++] = queue[qIdx]
                        qIdx += step
                    }
                    components.add(RawComponent(nextId, count, cxAvg, cyAvg, sample))
                }
                nextId++
            }

            if (components.isEmpty()) return@withContext null

            // Keep top 12 largest clean regions so kids never hunt for invisible micro-gaps
            val kept = components
                .sortedByDescending { it.area }
                .take(12)
                .sortedWith(compareBy<RawComponent> { it.centroidY }.thenBy { it.centroidX })

            val remap = IntArray(nextId)
            val regions = mutableListOf<BundlePuzzleRegion>()
            kept.forEachIndexed { idx, comp ->
                val finalId = idx + 1
                remap[comp.rawId] = finalId

                // Choose pixel inside region closest to its centroid
                var bestX = comp.centroidX
                var bestY = comp.centroidY
                var bestDist = Float.MAX_VALUE
                comp.pixelsSample.forEach { pIdx ->
                    val px = (pIdx % w).toFloat()
                    val py = (pIdx / w).toFloat()
                    val d = abs(px - comp.centroidX) + abs(py - comp.centroidY)
                    if (d < bestDist) {
                        bestDist = d
                        bestX = px
                        bestY = py
                    }
                }

                val targetSlot = (idx + abs(template.id.hashCode())) % 5
                val clues = mathCluesByNumber[targetSlot + 1] ?: listOf("1 + 0")
                val clue = clues[(idx + template.title.length) % clues.size]

                regions.add(
                    BundlePuzzleRegion(
                        regionId = finalId,
                        labelX = bestX,
                        labelY = bestY,
                        targetColorIndex = targetSlot,
                        mathClue = clue,
                        pixelArea = comp.area
                    )
                )
            }

            val finalPixelMap = IntArray(total)
            for (i in 0 until total) {
                val raw = rawRegionMap[i]
                if (raw > 0 && raw < remap.size) {
                    finalPixelMap[i] = remap[raw]
                }
            }

            BundleSegmentedPuzzle(
                templateId = template.id,
                title = template.title,
                width = w,
                height = h,
                pixelRegionMap = finalPixelMap,
                outlineBitmap = prepared.outlineOverlay,
                regions = regions
            )
        }

    suspend fun loadTraceGuide(template: ColoringTemplateEntity): BundleTraceGuide? =
        withContext(Dispatchers.Default) {
            if (template.localFilePath.isBlank() || !File(template.localFilePath).exists()) {
                return@withContext null
            }
            val prepared = runCatching {
                LineArtProcessor.loadFromLocalFile(template.localFilePath)
            }.getOrNull() ?: return@withContext null

            val w = prepared.width
            val h = prepared.height
            val underlay = Bitmap.createBitmap(w, h, Bitmap.Config.ARGB_8888)
            val pixels = IntArray(w * h) { Color.WHITE }
            val guideStrokeColor = Color.rgb(186, 198, 214)

            val checkpoints = mutableListOf<Pair<Float, Float>>()
            val cellSize = (minOf(w, h) / 14).coerceAtLeast(24)
            val seenCells = HashSet<Int>()

            for (y in 0 until h) {
                val rowOff = y * w
                for (x in 0 until w) {
                    if (prepared.barrierMask[rowOff + x]) {
                        pixels[rowOff + x] = guideStrokeColor
                        val cellKey = (y / cellSize) * 100 + (x / cellSize)
                        if (seenCells.add(cellKey)) {
                            checkpoints.add((x.toFloat() / w) to (y.toFloat() / h))
                        }
                    }
                }
            }
            underlay.setPixels(pixels, 0, w, 0, 0, w, h)
            if (!prepared.outlineOverlay.isRecycled) {
                prepared.outlineOverlay.recycle()
            }

            BundleTraceGuide(
                templateId = template.id,
                title = template.title,
                underlayBitmap = underlay,
                checkpoints = checkpoints.take(64)
            )
        }
}

/**
 * Reusable in-game Bundle Art Picker modal so teachers can load any of the 100 downloaded
 * Bundle drawings directly inside Color by Number, Speed Color Challenge, or Trace Shapes!
 */
@Composable
fun BundleDrawingPickerDialog(
    gameTitle: String,
    bundleTemplates: List<ColoringTemplateEntity>,
    selectedBundleTemplateId: String?,
    onSelectBundleTemplate: (ColoringTemplateEntity) -> Unit,
    onUseBuiltInPuzzles: () -> Unit,
    onDismiss: () -> Unit
) {
    var selectedCategory by remember { mutableStateOf("All") }
    val categories = remember(bundleTemplates) {
        listOf("All") + bundleTemplates.mapNotNull { it.category.takeIf(String::isNotBlank) }.distinct().sorted()
    }
    val filtered = remember(bundleTemplates, selectedCategory) {
        if (selectedCategory == "All") bundleTemplates
        else bundleTemplates.filter { it.category.equals(selectedCategory, ignoreCase = true) }
    }

    Dialog(
        onDismissRequest = onDismiss,
        properties = DialogProperties(usePlatformDefaultWidth = false)
    ) {
        Surface(
            shape = RoundedCornerShape(24.dp),
            color = MaterialTheme.colorScheme.surface,
            tonalElevation = 6.dp,
            modifier = Modifier
                .fillMaxWidth(0.88f)
                .fillMaxHeight(0.86f)
        ) {
            Column(
                modifier = Modifier
                    .fillMaxSize()
                    .padding(18.dp),
                verticalArrangement = Arrangement.spacedBy(10.dp)
            ) {
                Row(
                    modifier = Modifier.fillMaxWidth(),
                    verticalAlignment = Alignment.CenterVertically,
                    horizontalArrangement = Arrangement.SpaceBetween
                ) {
                    Row(
                        verticalAlignment = Alignment.CenterVertically,
                        horizontalArrangement = Arrangement.spacedBy(8.dp)
                    ) {
                        Icon(
                            imageVector = Icons.Rounded.Inventory2,
                            contentDescription = null,
                            tint = MaterialTheme.colorScheme.primary
                        )
                        Column {
                            Text(
                                text = "Bundle Drawings for $gameTitle",
                                style = MaterialTheme.typography.titleLarge,
                                fontWeight = FontWeight.Bold
                            )
                            Text(
                                text = "${bundleTemplates.size} downloaded drawings ready to play",
                                style = MaterialTheme.typography.bodySmall,
                                color = MaterialTheme.colorScheme.onSurfaceVariant
                            )
                        }
                    }

                    Row(
                        verticalAlignment = Alignment.CenterVertically,
                        horizontalArrangement = Arrangement.spacedBy(8.dp)
                    ) {
                        if (selectedBundleTemplateId != null) {
                            OutlinedButton(
                                onClick = {
                                    onUseBuiltInPuzzles()
                                    onDismiss()
                                }
                            ) {
                                Text("Back to Built-in")
                            }
                        }
                        IconButton(onClick = onDismiss) {
                            Icon(Icons.Rounded.Close, contentDescription = "Close")
                        }
                    }
                }

                Row(
                    modifier = Modifier
                        .fillMaxWidth()
                        .horizontalScroll(rememberScrollState()),
                    horizontalArrangement = Arrangement.spacedBy(6.dp)
                ) {
                    categories.forEach { cat ->
                        FilterChip(
                            selected = selectedCategory == cat,
                            onClick = { selectedCategory = cat },
                            label = { Text(cat) }
                        )
                    }
                }

                LazyVerticalGrid(
                    columns = GridCells.Adaptive(minSize = 140.dp),
                    horizontalArrangement = Arrangement.spacedBy(10.dp),
                    verticalArrangement = Arrangement.spacedBy(10.dp),
                    contentPadding = PaddingValues(bottom = 8.dp),
                    modifier = Modifier
                        .fillMaxWidth()
                        .weight(1f)
                ) {
                    items(filtered, key = { it.id }) { item ->
                        val isSelected = item.id == selectedBundleTemplateId
                        Surface(
                            shape = RoundedCornerShape(14.dp),
                            color = MaterialTheme.colorScheme.surfaceContainerLowest,
                            border = BorderStroke(
                                width = if (isSelected) 2.5.dp else 1.dp,
                                color = if (isSelected) MaterialTheme.colorScheme.primary
                                else MaterialTheme.colorScheme.outlineVariant
                            ),
                            modifier = Modifier
                                .clip(RoundedCornerShape(14.dp))
                                .clickable {
                                    onSelectBundleTemplate(item)
                                    onDismiss()
                                }
                                .testTag("bundle_picker_item_${item.id}")
                        ) {
                            Column(
                                modifier = Modifier.padding(8.dp),
                                horizontalAlignment = Alignment.CenterHorizontally
                            ) {
                                Box(
                                    modifier = Modifier
                                        .fillMaxWidth()
                                        .aspectRatio(3f / 4f)
                                        .clip(RoundedCornerShape(10.dp))
                                        .background(androidx.compose.ui.graphics.Color.White)
                                ) {
                                    SubcomposeAsyncImage(
                                        model = File(item.localFilePath),
                                        contentDescription = item.title,
                                        contentScale = ContentScale.Fit,
                                        modifier = Modifier
                                            .fillMaxSize()
                                            .padding(4.dp)
                                    )
                                }
                                Spacer(modifier = Modifier.height(6.dp))
                                Text(
                                    text = item.title,
                                    style = MaterialTheme.typography.labelLarge,
                                    maxLines = 1,
                                    overflow = TextOverflow.Ellipsis
                                )
                            }
                        }
                    }
                }
            }
        }
    }
}
