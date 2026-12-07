package com.example.data

import android.content.Context
import androidx.room.Database
import androidx.room.Room
import androidx.room.RoomDatabase

@Database(
    entities = [ColoringTemplateEntity::class, SavedArtworkEntity::class],
    version = 1,
    exportSchema = false
)
abstract class DrawableDatabase : RoomDatabase() {
    abstract fun templateDao(): ColoringTemplateDao
    abstract fun artworkDao(): SavedArtworkDao

    companion object {
        @Volatile
        private var INSTANCE: DrawableDatabase? = null

        fun getInstance(context: Context): DrawableDatabase {
            return INSTANCE ?: synchronized(this) {
                INSTANCE ?: Room.databaseBuilder(
                    context.applicationContext,
                    DrawableDatabase::class.java,
                    "drawable_classroom.db"
                ).build().also { INSTANCE = it }
            }
        }
    }
}
