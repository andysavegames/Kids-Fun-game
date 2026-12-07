package com.example.data

import android.content.Context
import androidx.room.Database
import androidx.room.Room
import androidx.room.RoomDatabase
import androidx.room.migration.Migration
import androidx.sqlite.db.SupportSQLiteDatabase

@Database(
    entities = [ColoringTemplateEntity::class, SavedArtworkEntity::class],
    version = 3,
    exportSchema = false
)
abstract class DrawableDatabase : RoomDatabase() {
    abstract fun templateDao(): ColoringTemplateDao
    abstract fun artworkDao(): SavedArtworkDao

    companion object {
        @Volatile
        private var INSTANCE: DrawableDatabase? = null

        private val MIGRATION_1_2 = object : Migration(1, 2) {
            override fun migrate(db: SupportSQLiteDatabase) {
                db.execSQL(
                    "ALTER TABLE saved_artworks ADD COLUMN studentName TEXT NOT NULL DEFAULT ''"
                )
            }
        }

        private val MIGRATION_2_3 = object : Migration(2, 3) {
            override fun migrate(db: SupportSQLiteDatabase) {
                db.execSQL(
                    "ALTER TABLE coloring_templates ADD COLUMN bundleId TEXT NOT NULL DEFAULT ''"
                )
                db.execSQL(
                    "ALTER TABLE coloring_templates ADD COLUMN category TEXT NOT NULL DEFAULT ''"
                )
            }
        }

        fun getInstance(context: Context): DrawableDatabase {
            return INSTANCE ?: synchronized(this) {
                INSTANCE ?: Room.databaseBuilder(
                    context.applicationContext,
                    DrawableDatabase::class.java,
                    "drawable_classroom.db"
                )
                    .addMigrations(MIGRATION_1_2, MIGRATION_2_3)
                    .build()
                    .also { INSTANCE = it }
            }
        }
    }
}
