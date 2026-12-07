package com.example

import android.content.Context
import android.graphics.Bitmap
import android.graphics.Color
import androidx.test.core.app.ApplicationProvider
import com.example.engine.BitmapSnapshot
import com.example.engine.FloodFillEngine
import com.example.multiplayer.DrawableGameDescriptor
import com.example.multiplayer.DrawableGameRegistry
import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.annotation.Config

@RunWith(RobolectricTestRunner::class)
@Config(sdk = [36])
class ExampleRobolectricTest {

    @Test
    fun `app name matches Drawable and default multiplayer is 4 players`() {
        val context = ApplicationProvider.getApplicationContext<Context>()
        assertEquals("Drawable", context.getString(R.string.app_name))
        assertEquals(
            4,
            DrawableGameRegistry.fillTheColor.defaultPlayerCount
        )
        assertEquals(4, DrawableGameDescriptor.DEFAULT_SMART_BOARD_PLAYERS)
    }

    @Test
    fun `flood fill respects black outline barriers and undo restores cleanly`() {
        val size = 20
        val bmp = Bitmap.createBitmap(size, size, Bitmap.Config.ARGB_8888).apply {
            eraseColor(Color.WHITE)
        }
        val barrier = BooleanArray(size * size)
        // Draw a vertical black wall at x = 10 splitting the canvas into left and right regions
        for (y in 0 until size) {
            barrier[y * size + 10] = true
        }

        val before = BitmapSnapshot.capture(bmp)
        val changed = FloodFillEngine.floodFill(
            colorBitmap = bmp,
            barrierMask = barrier,
            startX = 3,
            startY = 5,
            fillColor = Color.RED
        )
        assertTrue(changed)
        assertEquals(Color.RED, bmp.getPixel(3, 5))
        // Right side across the barrier must remain untouched white
        assertEquals(Color.WHITE, bmp.getPixel(15, 5))

        // Undo snapshot restores the left side back to white
        before.restoreInto(bmp)
        assertEquals(Color.WHITE, bmp.getPixel(3, 5))
        bmp.recycle()
    }
}
