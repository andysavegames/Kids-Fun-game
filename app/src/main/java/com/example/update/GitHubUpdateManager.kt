package com.example.update

import android.app.DownloadManager
import android.content.ContentValues
import android.content.Context
import android.content.Intent
import android.os.Build
import android.os.Environment
import android.provider.MediaStore
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext
import okhttp3.OkHttpClient
import okhttp3.Request
import org.json.JSONObject
import java.io.File
import java.io.FileOutputStream
import java.io.OutputStream
import java.util.concurrent.TimeUnit

data class GitHubVersionInfo(
    val versionCode: Int,
    val versionName: String,
    val tag: String,
    val apkFileName: String,
    val apkUrl: String,
    val releaseNotes: String,
    val publishedAt: String
)

sealed interface UpdateUiState {
    data object Idle : UpdateUiState
    data object Checking : UpdateUiState
    data class UpToDate(val currentVersionName: String, val latestCheckedVersion: String) : UpdateUiState
    data class UpdateAvailable(val releaseInfo: GitHubVersionInfo) : UpdateUiState
    data class Downloading(
        val releaseInfo: GitHubVersionInfo,
        val downloadedBytes: Long,
        val totalBytes: Long,
        val progressPercent: Int
    ) : UpdateUiState
    data class Downloaded(
        val releaseInfo: GitHubVersionInfo,
        val savedLocationLabel: String
    ) : UpdateUiState
    data class Error(val message: String) : UpdateUiState
}

object GitHubUpdateManager {
    const val GITHUB_REPO = "andysavegames/Kids-Fun-game"
    const val VERSION_JSON_URL =
        "https://raw.githubusercontent.com/andysavegames/Kids-Fun-game/main/version.json"

    private val client = OkHttpClient.Builder()
        .connectTimeout(20, TimeUnit.SECONDS)
        .readTimeout(60, TimeUnit.SECONDS)
        .followRedirects(true)
        .followSslRedirects(true)
        .build()

    suspend fun checkForUpdate(
        currentVersionCode: Int,
        currentVersionName: String
    ): UpdateUiState = withContext(Dispatchers.IO) {
        try {
            val request = Request.Builder()
                .url("$VERSION_JSON_URL?t=${System.currentTimeMillis()}")
                .header("Accept", "application/json")
                .header("User-Agent", "Drawable-Android-Updater/$currentVersionName")
                .build()

            client.newCall(request).execute().use { response ->
                if (!response.isSuccessful) {
                    val hint = if (response.code == 404) {
                        "version.json was not found yet in $GITHUB_REPO (push to main to publish v1.0.x)."
                    } else {
                        "GitHub returned HTTP ${response.code}."
                    }
                    return@withContext UpdateUiState.Error(hint)
                }

                val body = response.body?.string()?.trim().orEmpty()
                if (body.isEmpty()) {
                    return@withContext UpdateUiState.Error("Empty version.json received from GitHub.")
                }

                val json = JSONObject(body)
                val remoteCode = json.optInt("versionCode", 1)
                val remoteName = json.optString("versionName", "1.0.0").ifBlank { "1.0.0" }
                val tag = json.optString("tag", "v$remoteName").ifBlank { "v$remoteName" }
                val fileName = json.optString("apkFileName", "Drawable-$tag.apk")
                    .ifBlank { "Drawable-$tag.apk" }
                val apkUrl = json.optString("apkUrl", "").trim()
                val notes = json.optString("releaseNotes", "New update available from GitHub.")
                val publishedAt = json.optString("publishedAt", "")

                if (apkUrl.isBlank()) {
                    return@withContext UpdateUiState.Error("version.json is missing apkUrl.")
                }

                val info = GitHubVersionInfo(
                    versionCode = remoteCode,
                    versionName = remoteName,
                    tag = tag,
                    apkFileName = fileName,
                    apkUrl = apkUrl,
                    releaseNotes = notes,
                    publishedAt = publishedAt
                )

                val isNewer = remoteCode > currentVersionCode ||
                    compareSemVer(remoteName, currentVersionName) > 0

                if (isNewer) {
                    UpdateUiState.UpdateAvailable(info)
                } else {
                    UpdateUiState.UpToDate(
                        currentVersionName = currentVersionName,
                        latestCheckedVersion = remoteName
                    )
                }
            }
        } catch (e: Exception) {
            UpdateUiState.Error(
                e.localizedMessage ?: "Could not connect to GitHub. Check your internet connection."
            )
        }
    }

    /**
     * Downloads the release APK completely inside the app (no browser opened) with live progress,
     * saving cleanly to the device's Downloads folder via MediaStore (API 29+) with zero storage permissions.
     */
    suspend fun downloadUpdateInApp(
        context: Context,
        releaseInfo: GitHubVersionInfo,
        onProgress: (downloadedBytes: Long, totalBytes: Long, percent: Int) -> Unit
    ): Result<String> = withContext(Dispatchers.IO) {
        try {
            val request = Request.Builder()
                .url(releaseInfo.apkUrl)
                .header("User-Agent", "Drawable-Android-Updater")
                .build()

            client.newCall(request).execute().use { response ->
                if (!response.isSuccessful) {
                    return@withContext Result.failure(
                        IllegalStateException("APK download failed with HTTP ${response.code}.")
                    )
                }

                val body = response.body
                    ?: return@withContext Result.failure(IllegalStateException("Empty APK download body."))
                val totalBytes = body.contentLength()
                val input = body.byteStream()

                if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.Q) {
                    val resolver = context.contentResolver
                    val values = ContentValues().apply {
                        put(MediaStore.Downloads.DISPLAY_NAME, releaseInfo.apkFileName)
                        put(MediaStore.Downloads.MIME_TYPE, "application/vnd.android.package-archive")
                        put(MediaStore.Downloads.RELATIVE_PATH, Environment.DIRECTORY_DOWNLOADS)
                        put(MediaStore.Downloads.IS_PENDING, 1)
                    }
                    val uri = resolver.insert(MediaStore.Downloads.EXTERNAL_CONTENT_URI, values)
                        ?: return@withContext Result.failure(
                            IllegalStateException("Unable to create file in Downloads.")
                        )

                    try {
                        resolver.openOutputStream(uri)?.use { out ->
                            copyWithProgress(input, out, totalBytes, onProgress)
                        } ?: return@withContext Result.failure(
                            IllegalStateException("Unable to write to Downloads.")
                        )
                        val doneValues = ContentValues().apply {
                            put(MediaStore.Downloads.IS_PENDING, 0)
                        }
                        resolver.update(uri, doneValues, null, null)
                    } catch (t: Throwable) {
                        resolver.delete(uri, null, null)
                        throw t
                    }
                    Result.success("Downloads/${releaseInfo.apkFileName}")
                } else {
                    val dir = context.getExternalFilesDir(Environment.DIRECTORY_DOWNLOADS)
                        ?: context.filesDir
                    dir.mkdirs()
                    val target = File(dir, releaseInfo.apkFileName)
                    FileOutputStream(target).use { out ->
                        copyWithProgress(input, out, totalBytes, onProgress)
                    }
                    Result.success(target.name)
                }
            }
        } catch (e: Exception) {
            Result.failure(e)
        }
    }

    fun openDownloadsFolder(context: Context): Boolean {
        return try {
            val intent = Intent(DownloadManager.ACTION_VIEW_DOWNLOADS).apply {
                addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)
            }
            context.startActivity(intent)
            true
        } catch (_: Exception) {
            false
        }
    }

    private fun copyWithProgress(
        input: java.io.InputStream,
        output: OutputStream,
        totalBytes: Long,
        onProgress: (Long, Long, Int) -> Unit
    ) {
        val buffer = ByteArray(8192)
        var downloaded = 0L
        var lastPercent = -1
        while (true) {
            val read = input.read(buffer)
            if (read == -1) break
            output.write(buffer, 0, read)
            downloaded += read
            val percent = if (totalBytes > 0L) {
                ((downloaded * 100L) / totalBytes).toInt().coerceIn(0, 100)
            } else {
                0
            }
            if (percent != lastPercent || totalBytes <= 0L) {
                lastPercent = percent
                onProgress(downloaded, totalBytes, percent)
            }
        }
        output.flush()
        onProgress(downloaded, if (totalBytes > 0L) totalBytes else downloaded, 100)
    }

    private fun compareSemVer(remote: String, local: String): Int {
        val rParts = remote.removePrefix("v").split(".").map { it.toIntOrNull() ?: 0 }
        val lParts = local.removePrefix("v").split(".").map { it.toIntOrNull() ?: 0 }
        val len = maxOf(rParts.size, lParts.size)
        for (i in 0 until len) {
            val r = rParts.getOrElse(i) { 0 }
            val l = lParts.getOrElse(i) { 0 }
            if (r != l) return r.compareTo(l)
        }
        return 0
    }
}
