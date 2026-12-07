package com.example.data

import android.content.Context
import android.graphics.Bitmap
import android.graphics.Canvas
import android.graphics.Color
import android.net.Uri
import com.example.R
import com.example.engine.LineArtProcessor
import com.example.engine.PreparedLineArt
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.map
import kotlinx.coroutines.withContext
import java.io.File
import java.io.FileOutputStream
import java.util.UUID

class DrawableRepository(
    private val context: Context,
    private val templateDao: ColoringTemplateDao,
    private val artworkDao: SavedArtworkDao
) {
    private val templatesDir: File
        get() = File(context.filesDir, "imported_templates").apply { mkdirs() }

    private val artworksDir: File
        get() = File(context.filesDir, "saved_artworks").apply { mkdirs() }

    val builtInTemplates: List<ColoringTemplateEntity> = listOf(
        ColoringTemplateEntity(
            id = "builtin_dino",
            title = context.getString(R.string.template_dino),
            isBuiltIn = true,
            drawableResId = R.drawable.img_template_dino_1796639558968,
            createdAt = 4L
        ),
        ColoringTemplateEntity(
            id = "builtin_rocket",
            title = context.getString(R.string.template_rocket),
            isBuiltIn = true,
            drawableResId = R.drawable.img_template_rocket_1796639561638,
            createdAt = 3L
        ),
        ColoringTemplateEntity(
            id = "builtin_castle",
            title = context.getString(R.string.template_castle),
            isBuiltIn = true,
            drawableResId = R.drawable.img_template_castle_1796639561355,
            createdAt = 2L
        ),
        ColoringTemplateEntity(
            id = "builtin_turtle",
            title = context.getString(R.string.template_turtle),
            isBuiltIn = true,
            drawableResId = R.drawable.img_template_turtle_1796639563143,
            createdAt = 1L
        )
    )

    /**
     * Reactive stream of all available coloring pages: teacher-imported sheets first,
     * followed by the 4 kid-friendly starter coloring pages.
     */
    val allTemplates: Flow<List<ColoringTemplateEntity>> =
        templateDao.observeImportedFirst().map { imported ->
            imported.filter { !it.isBuiltIn } + builtInTemplates
        }

    val allSavedArtworks: Flow<List<SavedArtworkEntity>> = artworkDao.observeAllArtworks()

    suspend fun loadPreparedLineArt(template: ColoringTemplateEntity): PreparedLineArt {
        return if (template.isBuiltIn) {
            LineArtProcessor.loadFromDrawableRes(context, template.drawableResId)
        } else {
            LineArtProcessor.loadFromLocalFile(template.localFilePath)
        }
    }

    suspend fun importTemplateFromUri(uri: Uri, title: String): ColoringTemplateEntity {
        val cleanTitle = title.trim().ifEmpty { "Imported Drawing" }
        val id = "imported_${UUID.randomUUID()}"
        val file = File(templatesDir, "$id.png")
        LineArtProcessor.importUriToNormalizedTemplateFile(context, uri, file)

        val entity = ColoringTemplateEntity(
            id = id,
            title = cleanTitle,
            isBuiltIn = false,
            drawableResId = 0,
            localFilePath = file.absolutePath,
            createdAt = System.currentTimeMillis()
        )
        templateDao.insertTemplate(entity)
        return entity
    }

    suspend fun importTemplateFromBitmap(
        bitmap: Bitmap,
        title: String,
        allowSmallCropped: Boolean = false
    ): ColoringTemplateEntity {
        val cleanTitle = title.trim().ifEmpty { "Coloring Drawing" }.take(36)
        val id = "imported_${UUID.randomUUID()}"
        val file = File(templatesDir, "$id.png")
        LineArtProcessor.importBitmapToNormalizedTemplateFile(
            source = bitmap,
            targetFile = file,
            allowSmallCropped = allowSmallCropped
        )

        val entity = ColoringTemplateEntity(
            id = id,
            title = cleanTitle,
            isBuiltIn = false,
            drawableResId = 0,
            localFilePath = file.absolutePath,
            createdAt = System.currentTimeMillis()
        )
        templateDao.insertTemplate(entity)
        return entity
    }

    fun getBundleDirectory(bundleId: String): File =
        File(File(context.filesDir, "bundle_templates"), bundleId).apply { mkdirs() }

    suspend fun insertBundleTemplates(templates: List<ColoringTemplateEntity>) {
        if (templates.isEmpty()) return
        templateDao.insertTemplates(templates)
    }

    suspend fun removeBundle(bundleId: String): Int {
        val existing = templateDao.getTemplatesByBundleId(bundleId)
        templateDao.deleteTemplatesByBundleId(bundleId)
        withContext(Dispatchers.IO) {
            existing.forEach { entity ->
                if (entity.localFilePath.isNotBlank()) {
                    runCatching { File(entity.localFilePath).delete() }
                }
            }
            val bundleDir = File(File(context.filesDir, "bundle_templates"), bundleId)
            if (bundleDir.exists()) {
                runCatching { bundleDir.deleteRecursively() }
            }
        }
        return existing.size
    }

    suspend fun deleteImportedTemplate(template: ColoringTemplateEntity) {
        if (template.isBuiltIn) return
        templateDao.deleteImportedTemplate(template.id)
        withContext(Dispatchers.IO) {
            if (template.localFilePath.isNotBlank()) {
                File(template.localFilePath).delete()
            }
        }
    }

    suspend fun saveCompositeArtwork(
        gameId: String,
        templateTitle: String,
        playerIndex: Int,
        playerCount: Int,
        studentName: String = "",
        colorBitmapCopy: Bitmap,
        outlineBitmap: Bitmap
    ): SavedArtworkEntity = withContext(Dispatchers.IO) {
        val composed = Bitmap.createBitmap(
            colorBitmapCopy.width,
            colorBitmapCopy.height,
            Bitmap.Config.ARGB_8888
        )
        val file = File(artworksDir, "art_${System.currentTimeMillis()}_p${playerIndex + 1}_${UUID.randomUUID().toString().take(6)}.png")
        try {
            val canvas = Canvas(composed)
            canvas.drawColor(Color.WHITE)
            canvas.drawBitmap(colorBitmapCopy, 0f, 0f, null)
            canvas.drawBitmap(outlineBitmap, 0f, 0f, null)

            FileOutputStream(file).use { out ->
                composed.compress(Bitmap.CompressFormat.PNG, 95, out)
            }
        } finally {
            if (!composed.isRecycled) composed.recycle()
            if (!colorBitmapCopy.isRecycled) colorBitmapCopy.recycle()
        }

        val entity = SavedArtworkEntity(
            gameId = gameId,
            templateTitle = templateTitle,
            playerIndex = playerIndex,
            playerCount = playerCount,
            imageFilePath = file.absolutePath,
            createdAt = System.currentTimeMillis(),
            studentName = studentName.trim()
        )
        val rowId = artworkDao.insertArtwork(entity)
        entity.copy(id = rowId)
    }

    suspend fun saveRenderedBitmapArtwork(
        gameId: String,
        templateTitle: String,
        playerIndex: Int,
        playerCount: Int,
        studentName: String = "",
        renderedBitmap: Bitmap
    ): SavedArtworkEntity = withContext(Dispatchers.IO) {
        val file = File(artworksDir, "art_${System.currentTimeMillis()}_p${playerIndex + 1}_${UUID.randomUUID().toString().take(6)}.png")
        try {
            FileOutputStream(file).use { out ->
                renderedBitmap.compress(Bitmap.CompressFormat.PNG, 95, out)
            }
        } finally {
            if (!renderedBitmap.isRecycled) renderedBitmap.recycle()
        }

        val entity = SavedArtworkEntity(
            gameId = gameId,
            templateTitle = templateTitle,
            playerIndex = playerIndex,
            playerCount = playerCount,
            imageFilePath = file.absolutePath,
            createdAt = System.currentTimeMillis(),
            studentName = studentName.trim()
        )
        val rowId = artworkDao.insertArtwork(entity)
        entity.copy(id = rowId)
    }

    suspend fun deleteArtwork(artwork: SavedArtworkEntity) {
        artworkDao.deleteArtworkById(artwork.id)
        withContext(Dispatchers.IO) {
            File(artwork.imageFilePath).delete()
        }
    }
}
