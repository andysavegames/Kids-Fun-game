package com.example.data

import androidx.room.Dao
import androidx.room.Insert
import androidx.room.OnConflictStrategy
import androidx.room.Query
import kotlinx.coroutines.flow.Flow

@Dao
interface ColoringTemplateDao {
    @Query("SELECT * FROM coloring_templates ORDER BY isBuiltIn ASC, createdAt DESC")
    fun observeImportedFirst(): Flow<List<ColoringTemplateEntity>>

    @Query("SELECT * FROM coloring_templates ORDER BY isBuiltIn DESC, createdAt DESC")
    fun observeAllTemplates(): Flow<List<ColoringTemplateEntity>>

    @Insert(onConflict = OnConflictStrategy.REPLACE)
    suspend fun insertTemplate(template: ColoringTemplateEntity)

    @Insert(onConflict = OnConflictStrategy.REPLACE)
    suspend fun insertTemplates(templates: List<ColoringTemplateEntity>)

    @Query("SELECT * FROM coloring_templates WHERE bundleId = :bundleId")
    suspend fun getTemplatesByBundleId(bundleId: String): List<ColoringTemplateEntity>

    @Query("DELETE FROM coloring_templates WHERE bundleId = :bundleId AND isBuiltIn = 0")
    suspend fun deleteTemplatesByBundleId(bundleId: String)

    @Query("DELETE FROM coloring_templates WHERE id = :id AND isBuiltIn = 0")
    suspend fun deleteImportedTemplate(id: String)
}

@Dao
interface SavedArtworkDao {
    @Query("SELECT * FROM saved_artworks ORDER BY createdAt DESC")
    fun observeAllArtworks(): Flow<List<SavedArtworkEntity>>

    @Insert(onConflict = OnConflictStrategy.REPLACE)
    suspend fun insertArtwork(artwork: SavedArtworkEntity): Long

    @Query("DELETE FROM saved_artworks WHERE id = :id")
    suspend fun deleteArtworkById(id: Long)
}
