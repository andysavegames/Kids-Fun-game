package com.example.bundles

import android.content.Context
import android.graphics.Bitmap
import android.graphics.Canvas
import android.graphics.Color
import android.graphics.LinearGradient
import android.graphics.Paint
import android.graphics.Path
import android.graphics.RectF
import android.graphics.Shader
import org.json.JSONArray
import org.json.JSONObject
import java.util.concurrent.ConcurrentHashMap

data class OfflineBundleRecipe(
    val id: String,
    val title: String,
    val category: String,
    val shapesJson: JSONArray,
    val canvasWidth: Float = 600f,
    val canvasHeight: Float = 800f
)

/**
 * Lightweight vector renderer for prebuilt Color Fill Bundles 1 through 11 (850 classroom drawings).
 * Reads compact `assets/bundle_1_recipes.json` .. `bundle_11_recipes.json` and renders crisp 600x800
 * black-and-white line art directly onto Android Bitmaps as an instant offline fallback
 * when GitHub raw bundles have not been pushed yet or the classroom smart-board is offline.
 */
object BundleOneDrawingEngine {

    private const val BASE_WIDTH = 600f
    private const val BASE_HEIGHT = 800f

    private val bundleAssetMap = mapOf(
        "color-fill-bundle-1" to "bundle_1_recipes.json",
        "color-fill-bundle-2" to "bundle_2_recipes.json",
        "color-fill-bundle-3" to "bundle_3_recipes.json",
        "color-fill-bundle-4" to "bundle_4_recipes.json",
        "color-fill-bundle-5" to "bundle_5_recipes.json",
        "color-fill-bundle-6" to "bundle_6_recipes.json",
        "color-fill-bundle-7" to "bundle_7_recipes.json",
        "color-fill-bundle-8" to "bundle_8_recipes.json",
        "color-fill-bundle-9" to "bundle_9_recipes.json",
        "color-fill-bundle-10" to "bundle_10_recipes.json",
        "color-fill-bundle-11" to "bundle_11_recipes.json",
        "color-fill-bundle-12" to "bundle_12_recipes.json",
        "color-fill-bundle-13" to "bundle_13_recipes.json",
        "color-fill-bundle-14" to "bundle_14_recipes.json",
        "color-fill-bundle-15" to "bundle_15_recipes.json",
        "color-fill-bundle-16" to "bundle_16_recipes.json",
        "color-fill-bundle-17" to "bundle_17_recipes.json",
        "color-fill-bundle-18" to "bundle_18_recipes.json",
        "color-fill-bundle-19" to "bundle_19_recipes.json",
        "color-fill-bundle-20" to "bundle_20_recipes.json",
        "color-fill-bundle-21" to "bundle_21_recipes.json",
        "color-fill-bundle-22" to "bundle_22_recipes.json",
        "color-fill-bundle-23" to "bundle_23_recipes.json",
        "jigsaw-bundle-1" to "jigsaw_bundle_1_recipes.json"
    )

    private val prefixToBundleId = mapOf(
        "b1_" to "color-fill-bundle-1",
        "b2_" to "color-fill-bundle-2",
        "b3_" to "color-fill-bundle-3",
        "b4_" to "color-fill-bundle-4",
        "b5_" to "color-fill-bundle-5",
        "b6_" to "color-fill-bundle-6",
        "b7_" to "color-fill-bundle-7",
        "b8_" to "color-fill-bundle-8",
        "b9_" to "color-fill-bundle-9",
        "b10_" to "color-fill-bundle-10",
        "b11_" to "color-fill-bundle-11",
        "b12_" to "color-fill-bundle-12",
        "b13_" to "color-fill-bundle-13",
        "b14_" to "color-fill-bundle-14",
        "b15_" to "color-fill-bundle-15",
        "b16_" to "color-fill-bundle-16",
        "b17_" to "color-fill-bundle-17",
        "b18_" to "color-fill-bundle-18",
        "b19_" to "color-fill-bundle-19",
        "b20_" to "color-fill-bundle-20",
        "b21_" to "color-fill-bundle-21",
        "b22_" to "color-fill-bundle-22",
        "b23_" to "color-fill-bundle-23",
        "j1_" to "jigsaw-bundle-1"
    )

    private val cachedByBundle = ConcurrentHashMap<String, List<OfflineBundleRecipe>>()

    fun loadRecipes(context: Context): List<OfflineBundleRecipe> =
        loadRecipesForBundle(context, "color-fill-bundle-1")

    fun loadRecipesForBundle(context: Context, bundleId: String): List<OfflineBundleRecipe> {
        cachedByBundle[bundleId]?.let { return it }
        val assetFile = bundleAssetMap[bundleId] ?: return emptyList()
        val loaded = runCatching {
            val raw = context.assets.open(assetFile).bufferedReader().use { it.readText() }
            val root = JSONObject(raw)
            val canvasW = root.optDouble("width", BASE_WIDTH.toDouble()).toFloat()
            val canvasH = root.optDouble("height", BASE_HEIGHT.toDouble()).toFloat()
            val items = root.optJSONArray("items") ?: JSONArray()
            buildList {
                for (i in 0 until items.length()) {
                    val obj = items.optJSONObject(i) ?: continue
                    add(
                        OfflineBundleRecipe(
                            id = obj.optString("id"),
                            title = obj.optString("title"),
                            category = obj.optString("category"),
                            shapesJson = obj.optJSONArray("shapes") ?: JSONArray(),
                            canvasWidth = canvasW,
                            canvasHeight = canvasH
                        )
                    )
                }
            }
        }.getOrDefault(emptyList())
        if (loaded.isNotEmpty()) {
            cachedByBundle[bundleId] = loaded
        }
        return loaded
    }

    fun renderRecipeBitmap(
        recipe: OfflineBundleRecipe,
        width: Int = recipe.canvasWidth.toInt().coerceAtLeast(120),
        height: Int = recipe.canvasHeight.toInt().coerceAtLeast(120)
    ): Bitmap = renderShapesToBitmap(
        shapes = recipe.shapesJson,
        width = width,
        height = height,
        baseWidth = recipe.canvasWidth,
        baseHeight = recipe.canvasHeight
    )

    fun renderRecipeToBitmap(
        context: Context,
        recipeId: String,
        width: Int = 600,
        height: Int = 800
    ): Bitmap? {
        val exactPrefix = recipeId.substringBefore("_", "") + "_"
        val bundleId = prefixToBundleId[exactPrefix] ?: "color-fill-bundle-1"
        val recipe = loadRecipesForBundle(context, bundleId).firstOrNull { it.id == recipeId }
            ?: return null
        val targetW = width
        val targetH = if (recipe.canvasWidth == recipe.canvasHeight && width != height) {
            minOf(width, height)
        } else {
            height
        }
        val finalW = if (recipe.canvasWidth == recipe.canvasHeight && width != height) {
            targetH
        } else {
            targetW
        }
        return renderShapesToBitmap(
            shapes = recipe.shapesJson,
            width = finalW,
            height = targetH,
            baseWidth = recipe.canvasWidth,
            baseHeight = recipe.canvasHeight
        )
    }

    fun renderShapesToBitmap(
        shapes: JSONArray,
        width: Int = 600,
        height: Int = 800,
        baseWidth: Float = BASE_WIDTH,
        baseHeight: Float = BASE_HEIGHT
    ): Bitmap {
        val bitmap = Bitmap.createBitmap(width, height, Bitmap.Config.ARGB_8888)
        val canvas = Canvas(bitmap)
        canvas.drawColor(Color.WHITE)
        canvas.save()
        canvas.scale(width / baseWidth, height / baseHeight)

        val defaultStrokeColor = Color.parseColor("#111111")
        val fillPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
            style = Paint.Style.FILL
        }
        val strokePaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
            style = Paint.Style.STROKE
            color = defaultStrokeColor
            strokeCap = Paint.Cap.ROUND
            strokeJoin = Paint.Join.ROUND
        }

        val rectF = RectF()
        val path = Path()

        for (i in 0 until shapes.length()) {
            val s = shapes.optJSONObject(i) ?: continue
            val type = s.optString("t")

            if (type == "grad") {
                val x = s.optDouble("x", 0.0).toFloat()
                val y = s.optDouble("y", 0.0).toFloat()
                val w = s.optDouble("w", baseWidth.toDouble()).toFloat()
                val h = s.optDouble("h", baseHeight.toDouble()).toFloat()
                val c1 = runCatching { Color.parseColor(s.optString("c1", "#FFFFFF")) }.getOrDefault(Color.WHITE)
                val c2 = runCatching { Color.parseColor(s.optString("c2", "#FFFFFF")) }.getOrDefault(Color.WHITE)
                fillPaint.shader = LinearGradient(x, y, x, y + h, c1, c2, Shader.TileMode.CLAMP)
                canvas.drawRect(x, y, x + w, y + h, fillPaint)
                fillPaint.shader = null
                continue
            }

            val sw = s.optDouble("sw", 9.0).toFloat()
            val fillStr = s.optString("fill", "white")
            val hasFill = fillStr != "none" && type != "line" && type != "arc"
            val fillColor = when (fillStr) {
                "white", "#FFFFFF", "#ffffff" -> Color.WHITE
                "#111111", "black", "#000000" -> defaultStrokeColor
                else -> runCatching { Color.parseColor(fillStr) }.getOrDefault(Color.WHITE)
            }
            val strokeStr = s.optString("stroke", "")
            val strokeColor = if (strokeStr.isBlank()) {
                defaultStrokeColor
            } else {
                runCatching { Color.parseColor(strokeStr) }.getOrDefault(defaultStrokeColor)
            }
            fillPaint.color = fillColor
            strokePaint.color = strokeColor
            strokePaint.strokeWidth = sw

            when (type) {
                "oval" -> {
                    val cx = s.optDouble("cx").toFloat()
                    val cy = s.optDouble("cy").toFloat()
                    val rx = s.optDouble("rx").toFloat()
                    val ry = s.optDouble("ry").toFloat()
                    rectF.set(cx - rx, cy - ry, cx + rx, cy + ry)
                    if (hasFill) canvas.drawOval(rectF, fillPaint)
                    if (sw > 0f) canvas.drawOval(rectF, strokePaint)
                }

                "rrect" -> {
                    val x = s.optDouble("x").toFloat()
                    val y = s.optDouble("y").toFloat()
                    val w = s.optDouble("w").toFloat()
                    val h = s.optDouble("h").toFloat()
                    val r = s.optDouble("r").toFloat().coerceAtMost(minOf(w, h) / 2f)
                    rectF.set(x, y, x + w, y + h)
                    if (hasFill) canvas.drawRoundRect(rectF, r, r, fillPaint)
                    if (sw > 0f) canvas.drawRoundRect(rectF, r, r, strokePaint)
                }

                "poly" -> {
                    val pts = s.optJSONArray("pts") ?: continue
                    if (pts.length() < 2) continue
                    path.reset()
                    val first = pts.optJSONArray(0) ?: continue
                    path.moveTo(first.optDouble(0).toFloat(), first.optDouble(1).toFloat())
                    for (p in 1 until pts.length()) {
                        val pt = pts.optJSONArray(p) ?: continue
                        path.lineTo(pt.optDouble(0).toFloat(), pt.optDouble(1).toFloat())
                    }
                    path.close()
                    if (hasFill) canvas.drawPath(path, fillPaint)
                    if (sw > 0f) canvas.drawPath(path, strokePaint)
                }

                "line" -> {
                    if (sw > 0f) {
                        canvas.drawLine(
                            s.optDouble("x1").toFloat(),
                            s.optDouble("y1").toFloat(),
                            s.optDouble("x2").toFloat(),
                            s.optDouble("y2").toFloat(),
                            strokePaint
                        )
                    }
                }

                "arc" -> {
                    val cx = s.optDouble("cx").toFloat()
                    val cy = s.optDouble("cy").toFloat()
                    val rx = s.optDouble("rx").toFloat()
                    val ry = s.optDouble("ry").toFloat()
                    val sa = s.optDouble("sa").toFloat()
                    val swp = s.optDouble("swp").toFloat()
                    rectF.set(cx - rx, cy - ry, cx + rx, cy + ry)
                    if (sw > 0f) canvas.drawArc(rectF, sa, swp, false, strokePaint)
                }
            }
        }

        canvas.restore()
        return bitmap
    }
}
