package com.example.update

import android.app.DownloadManager
import android.content.ContentValues
import android.content.Context
import android.content.Intent
import android.net.Uri
import android.os.Build
import android.os.Environment
import android.provider.MediaStore
import android.provider.Settings
import androidx.core.content.FileProvider
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext
import okhttp3.OkHttpClient
import okhttp3.Request
import org.json.JSONObject
import java.io.File
import java.io.FileInputStream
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
    val publishedAt: String,
    val highlights: List<String> = emptyList()
)

data class DownloadedApkResult(
    val savedLocationLabel: String,
    val localApkPath: String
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
        val savedLocationLabel: String,
        val localApkPath: String = ""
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

    fun canRequestPackageInstalls(context: Context): Boolean {
        return Build.VERSION.SDK_INT < Build.VERSION_CODES.O ||
            context.packageManager.canRequestPackageInstalls()
    }

    fun openInstallUnknownAppsSettings(context: Context): Boolean {
        return try {
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
                val intent = Intent(
                    Settings.ACTION_MANAGE_UNKNOWN_APP_SOURCES,
                    Uri.parse("package:${context.packageName}")
                ).apply {
                    addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)
                }
                context.startActivity(intent)
                true
            } else {
                true
            }
        } catch (_: Exception) {
            false
        }
    }

    /**
     * Launches Android's package installer directly for the downloaded APK via FileProvider.
     * Returns true if the installer started, or false if the user was redirected to grant
     * "Install unknown apps" permission first.
     */
    fun launchApkInstaller(context: Context, apkFilePath: String): Boolean {
        if (!canRequestPackageInstalls(context)) {
            openInstallUnknownAppsSettings(context)
            return false
        }
        val apkFile = File(apkFilePath)
        if (!apkFile.exists()) {
            return openDownloadsFolder(context)
        }
        return try {
            val contentUri = FileProvider.getUriForFile(
                context,
                "${context.packageName}.fileprovider",
                apkFile
            )
            val installIntent = Intent(Intent.ACTION_VIEW).apply {
                setDataAndType(contentUri, "application/vnd.android.package-archive")
                addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION)
                addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)
            }
            context.startActivity(installIntent)
            true
        } catch (_: Exception) {
            openDownloadsFolder(context)
        }
    }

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
                val highlightsJson = json.optJSONArray("highlights")
                val parsedHighlights = buildList {
                    if (highlightsJson != null) {
                        for (i in 0 until highlightsJson.length()) {
                            val item = highlightsJson.optString(i).trim()
                            if (item.isNotEmpty()) add(item)
                        }
                    }
                    if (isEmpty() && notes.isNotBlank()) {
                        notes.split("\n", ";", "•")
                            .map { it.trim().removePrefix("-").removePrefix("*").trim() }
                            .filter { it.isNotBlank() }
                            .forEach { add(it) }
                    }
                }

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
                    publishedAt = publishedAt,
                    highlights = parsedHighlights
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
     * Downloads the release APK inside the app with live progress into a FileProvider-ready
     * cache file for immediate one-tap installation, and also copies it to Downloads (API 29+).
     */
    suspend fun downloadUpdateInApp(
        context: Context,
        releaseInfo: GitHubVersionInfo,
        onProgress: (downloadedBytes: Long, totalBytes: Long, percent: Int) -> Unit
    ): Result<DownloadedApkResult> = withContext(Dispatchers.IO) {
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

                val updatesDir = File(context.cacheDir, "apk_updates").apply { mkdirs() }
                val localApkFile = File(updatesDir, releaseInfo.apkFileName)
                FileOutputStream(localApkFile).use { out ->
                    copyWithProgress(input, out, totalBytes, onProgress)
                }

                // Best-effort copy to public Downloads folder for teacher convenience
                var locationLabel = releaseInfo.apkFileName
                if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.Q) {
                    try {
                        val resolver = context.contentResolver
                        val values = ContentValues().apply {
                            put(MediaStore.Downloads.DISPLAY_NAME, releaseInfo.apkFileName)
                            put(MediaStore.Downloads.MIME_TYPE, "application/vnd.android.package-archive")
                            put(MediaStore.Downloads.RELATIVE_PATH, Environment.DIRECTORY_DOWNLOADS)
                            put(MediaStore.Downloads.IS_PENDING, 1)
                        }
                        val uri = resolver.insert(MediaStore.Downloads.EXTERNAL_CONTENT_URI, values)
                        if (uri != null) {
                            resolver.openOutputStream(uri)?.use { out ->
                                FileInputStream(localApkFile).use { it.copyTo(out) }
                            }
                            resolver.update(
                                uri,
                                ContentValues().apply { put(MediaStore.Downloads.IS_PENDING, 0) },
                                null,
                                null
                            )
                            locationLabel = "Downloads/${releaseInfo.apkFileName}"
                        }
                    } catch (_: Exception) {
                        // Local FileProvider copy is still ready to install directly
                    }
                }

                Result.success(
                    DownloadedApkResult(
                        savedLocationLabel = locationLabel,
                        localApkPath = localApkFile.absolutePath
                    )
                )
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
