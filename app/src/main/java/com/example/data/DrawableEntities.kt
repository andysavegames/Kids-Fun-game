package com.example.data

import androidx.room.Entity
import androidx.room.PrimaryKey

@Entity(tableName = "coloring_templates")
data class ColoringTemplateEntity(
    @PrimaryKey val id: String,
    val title: String,
    val isBuiltIn: Boolean,
    val drawableResId: Int = 0,
    val localFilePath: String = "",
    val createdAt: Long = System.currentTimeMillis(),
    val bundleId: String = "",
    val category: String = ""
)

@Entity(tableName = "saved_artworks")
data class SavedArtworkEntity(
    @PrimaryKey(autoGenerate = true) val id: Long = 0,
    val gameId: String,
    val templateTitle: String,
    val playerIndex: Int,
    val playerCount: Int,
    val imageFilePath: String,
    val createdAt: Long = System.currentTimeMillis(),
    val studentName: String = ""
)
