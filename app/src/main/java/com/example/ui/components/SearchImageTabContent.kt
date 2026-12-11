package com.example.ui.components

import android.annotation.SuppressLint
import android.graphics.Bitmap
import android.graphics.BitmapFactory
import android.net.Uri
import android.util.Base64
import android.view.ViewGroup
import android.webkit.WebChromeClient
import android.webkit.WebResourceRequest
import android.webkit.WebSettings
import android.webkit.WebView
import android.webkit.WebViewClient
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.horizontalScroll
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.layout.widthIn
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.text.KeyboardActions
import androidx.compose.foundation.text.KeyboardOptions
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.rounded.ArrowBack
import androidx.compose.material.icons.rounded.Close
import androidx.compose.material.icons.rounded.Crop
import androidx.compose.material.icons.rounded.DownloadDone
import androidx.compose.material.icons.rounded.ImageSearch
import androidx.compose.material.icons.rounded.Refresh
import androidx.compose.material.icons.rounded.Search
import androidx.compose.material.icons.rounded.TouchApp
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.CircularProgressIndicator
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.LinearProgressIndicator
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedButton
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.DisposableEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.asImageBitmap
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.LocalSoftwareKeyboardController
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.input.ImeAction
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.compose.ui.window.Dialog
import androidx.compose.ui.window.DialogProperties
import androidx.compose.ui.viewinterop.AndroidView
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.launch
import kotlinx.coroutines.withContext
import okhttp3.OkHttpClient
import okhttp3.Request
import org.json.JSONArray
import java.util.concurrent.TimeUnit

private enum class ClipArtSearchEngine(val label: String) {
    GOOGLE_IMAGES("Google Images"),
    PINTEREST_CLIPART("Pinterest Clip Art"),
    PINTEREST_WEB("Pinterest Web")
}

private val QuickClipArtTopics = listOf(
    "butterfly",
    "dinosaur",
    "rocket",
    "cat",
    "castle",
    "car",
    "flower",
    "unicorn",
    "elephant",
    "train"
)

private val webImageHttpClient: OkHttpClient by lazy {
    OkHttpClient.Builder()
        .connectTimeout(12, TimeUnit.SECONDS)
        .readTimeout(15, TimeUnit.SECONDS)
        .followRedirects(true)
        .build()
}

private fun buildClipArtSearchUrl(query: String, engine: ClipArtSearchEngine): String {
    val clean = query.trim().ifEmpty { "butterfly" }
    val lower = clean.lowercase()
    val hasClipArtTerms = lower.contains("coloring") ||
        lower.contains("clip art") ||
        lower.contains("clipart") ||
        lower.contains("line art") ||
        lower.contains("black and white")

    val enriched = if (hasClipArtTerms) {
        clean
    } else {
        "$clean clip art black and white drawing coloring page"
    }

    return when (engine) {
        ClipArtSearchEngine.GOOGLE_IMAGES -> {
            val encoded = Uri.encode(enriched)
            "https://www.google.com/search?tbm=isch&udm=2&safe=active&tbs=ic:gray,itp:lineart&q=$encoded"
        }

        ClipArtSearchEngine.PINTEREST_CLIPART -> {
            val encoded = Uri.encode("$enriched site:pinterest.com")
            "https://www.google.com/search?tbm=isch&udm=2&safe=active&tbs=ic:gray,itp:lineart&q=$encoded"
        }

        ClipArtSearchEngine.PINTEREST_WEB -> {
            val encoded = Uri.encode(enriched)
            "https://www.pinterest.com/search/pins/?q=$encoded"
        }
    }
}

private suspend fun fetchBitmapFromUrlOrDataUri(urlOrData: String): Bitmap? =
    withContext(Dispatchers.IO) {
        val trimmed = urlOrData.trim()
        if (trimmed.isEmpty()) return@withContext null

        if (trimmed.startsWith("data:image/", ignoreCase = true)) {
            val comma = trimmed.indexOf(',')
            if (comma <= 0) return@withContext null
            return@withContext runCatching {
                val bytes = Base64.decode(trimmed.substring(comma + 1), Base64.DEFAULT)
                BitmapFactory.decodeByteArray(bytes, 0, bytes.size)
            }.getOrNull()
        }

        if (!trimmed.startsWith("http://") && !trimmed.startsWith("https://")) {
            return@withContext null
        }

        runCatching {
            val req = Request.Builder()
                .url(trimmed)
                .header(
                    "User-Agent",
                    "Mozilla/5.0 (Linux; Android 13; Tablet) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
                )
                .header("Accept", "image/avif,image/webp,image/png,image/jpeg,image/*,*/*;q=0.8")
                .build()
            webImageHttpClient.newCall(req).execute().use { resp ->
                if (!resp.isSuccessful) return@use null
                val bytes = resp.body?.bytes() ?: return@use null
                BitmapFactory.decodeByteArray(bytes, 0, bytes.size)
            }
        }.getOrNull()
    }

/**
 * Google Images & Pinterest B&W Clip Art Search WebView:
 * - Automatically appends "clip art black and white drawing coloring page" + SafeSearch + line-art filter
 * - Supports Google Images, Pinterest Clip Art (zero login wall), and Pinterest Web
 * - Click & Hold (long-press) any preview image to open Direct Import or Interactive Crop & Import!
 */
@SuppressLint("SetJavaScriptEnabled")
@Composable
fun SearchImageTabContent(
    isImporting: Boolean,
    onDirectImportUrl: (urlOrDataUri: String, title: String) -> Unit,
    onImportCroppedBitmap: (bitmap: Bitmap, title: String) -> Unit
) {
    val keyboardController = LocalSoftwareKeyboardController.current
    val scope = rememberCoroutineScope()

    var query by remember { mutableStateOf("butterfly") }
    var activeEngine by remember { mutableStateOf(ClipArtSearchEngine.GOOGLE_IMAGES) }
    var webViewRef by remember { mutableStateOf<WebView?>(null) }
    var loadProgress by remember { mutableIntStateOf(0) }
    var canGoBack by remember { mutableStateOf(false) }

    // Captured image modal state (triggered by long-press OR Capture Preview button)
    var isFetchingCapturedBitmap by remember { mutableStateOf(false) }
    var capturedUrl by remember { mutableStateOf<String?>(null) }
    var capturedBitmap by remember { mutableStateOf<Bitmap?>(null) }
    var captureError by remember { mutableStateOf<String?>(null) }
    var showCropDialog by remember { mutableStateOf(false) }

    fun loadSearch(term: String, engine: ClipArtSearchEngine) {
        val clean = term.trim().ifEmpty { "butterfly" }
        query = clean
        activeEngine = engine
        keyboardController?.hide()
        webViewRef?.loadUrl(buildClipArtSearchUrl(clean, engine))
    }

    fun openCapturedImageCandidate(candidateUrl: String) {
        val trimmed = candidateUrl.trim()
        if (trimmed.isEmpty()) return
        capturedUrl = trimmed
        capturedBitmap = null
        captureError = null
        isFetchingCapturedBitmap = true

        scope.launch {
            val bmp = fetchBitmapFromUrlOrDataUri(trimmed)
            isFetchingCapturedBitmap = false
            if (bmp != null) {
                capturedBitmap = bmp
            } else {
                captureError = "Could not preview this thumbnail directly. Tap \"Direct Import\" or open the image preview first and press & hold again."
            }
        }
    }

    /**
     * Evaluates a small read-only JS snippet to find the largest visible high-res preview <img>
     * (works for Google Images side/modal preview drawer & Pinterest pin pages!).
     */
    fun captureBestVisibleImageFromWebView(fallbackHitUrl: String? = null) {
        val wv = webViewRef ?: return
        val js = """
            (function() {
              var imgs = Array.from(document.querySelectorAll('img'));
              var ranked = [];
              for (var i = 0; i < imgs.length; i++) {
                var img = imgs[i];
                var src = img.currentSrc || img.src || '';
                if (!src) continue;
                var rect = img.getBoundingClientRect();
                if (rect.width < 110 || rect.height < 110) continue;
                if (rect.bottom < 0 || rect.top > window.innerHeight) continue;
                var nw = img.naturalWidth || rect.width;
                var nh = img.naturalHeight || rect.height;
                var score = (nw * nh) + (src.indexOf('http') === 0 ? 500000 : 0);
                if (src.indexOf('gstatic.com/images?q=tbn') !== -1) score -= 250000;
                if (src.indexOf('googlelogo') !== -1 || src.indexOf('favicon') !== -1) continue;
                ranked.push({src: src, score: score});
              }
              ranked.sort(function(a, b) { return b.score - a.score; });
              return JSON.stringify(ranked.slice(0, 3).map(function(x) { return x.src; }));
            })();
        """.trimIndent()

        wv.evaluateJavascript(js) { rawResult ->
            val pickedFromJs = runCatching {
                val unescaped = if (rawResult != null && rawResult.startsWith("\"") && rawResult.endsWith("\"")) {
                    org.json.JSONTokener(rawResult).nextValue() as? String
                } else {
                    rawResult
                }
                val arr = JSONArray(unescaped.orEmpty())
                (0 until arr.length()).firstNotNullOfOrNull { idx ->
                    arr.optString(idx).takeIf { it.isNotBlank() }
                }
            }.getOrNull()

            val chosen = when {
                !fallbackHitUrl.isNullOrBlank() &&
                    fallbackHitUrl.startsWith("http") &&
                    !fallbackHitUrl.contains("encrypted-tbn0.gstatic.com") -> fallbackHitUrl
                !pickedFromJs.isNullOrBlank() -> pickedFromJs
                !fallbackHitUrl.isNullOrBlank() -> fallbackHitUrl
                else -> null
            }

            if (chosen != null) {
                openCapturedImageCandidate(chosen)
            } else {
                captureError = "Tap an image first to open its preview, then press and hold on the image!"
                capturedUrl = ""
            }
        }
    }

    DisposableEffect(Unit) {
        onDispose {
            webViewRef?.destroy()
            webViewRef = null
        }
    }

    Column(
        modifier = Modifier.fillMaxSize(),
        verticalArrangement = Arrangement.spacedBy(6.dp)
    ) {
        // Compact Top Search Bar + Source Tabs (Google Images | Pinterest Clip Art | Pinterest Web)
        Row(
            modifier = Modifier.fillMaxWidth(),
            verticalAlignment = Alignment.CenterVertically,
            horizontalArrangement = Arrangement.spacedBy(8.dp)
        ) {
            IconButton(
                onClick = { webViewRef?.goBack() },
                enabled = canGoBack,
                modifier = Modifier
                    .size(42.dp)
                    .testTag("webview_back_button")
            ) {
                Icon(Icons.AutoMirrored.Rounded.ArrowBack, contentDescription = "Back in search")
            }

            IconButton(
                onClick = { webViewRef?.reload() },
                modifier = Modifier
                    .size(42.dp)
                    .testTag("webview_reload_button")
            ) {
                Icon(Icons.Rounded.Refresh, contentDescription = "Reload search")
            }

            OutlinedTextField(
                value = query,
                onValueChange = { query = it },
                singleLine = true,
                placeholder = { Text("Search clip art (e.g. elephant, rocket)...") },
                leadingIcon = { Icon(Icons.Rounded.Search, contentDescription = null, modifier = Modifier.size(19.dp)) },
                keyboardOptions = KeyboardOptions(imeAction = ImeAction.Search),
                keyboardActions = KeyboardActions(onSearch = { loadSearch(query, activeEngine) }),
                shape = RoundedCornerShape(12.dp),
                modifier = Modifier
                    .weight(1f)
                    .heightIn(min = 46.dp)
                    .testTag("search_image_input")
            )

            Button(
                onClick = { loadSearch(query, activeEngine) },
                shape = RoundedCornerShape(12.dp),
                modifier = Modifier
                    .height(48.dp)
                    .testTag("search_image_submit_button")
            ) {
                Text("Search")
            }

            // Source switcher: Google Images | Pinterest Clip Art | Pinterest Web
            Surface(
                shape = RoundedCornerShape(12.dp),
                color = MaterialTheme.colorScheme.surface,
                border = BorderStroke(1.dp, MaterialTheme.colorScheme.outlineVariant)
            ) {
                Row(
                    modifier = Modifier.padding(3.dp),
                    horizontalArrangement = Arrangement.spacedBy(3.dp)
                ) {
                    ClipArtSearchEngine.entries.forEach { engine ->
                        val selected = activeEngine == engine
                        Surface(
                            shape = RoundedCornerShape(9.dp),
                            color = if (selected) MaterialTheme.colorScheme.secondary else Color.Transparent,
                            modifier = Modifier
                                .clip(RoundedCornerShape(9.dp))
                                .clickable { loadSearch(query, engine) }
                                .testTag("search_engine_${engine.name.lowercase()}")
                        ) {
                            Text(
                                text = engine.label,
                                style = MaterialTheme.typography.labelMedium,
                                fontWeight = if (selected) FontWeight.Bold else FontWeight.Medium,
                                color = if (selected) Color.White else MaterialTheme.colorScheme.onSurfaceVariant,
                                modifier = Modifier.padding(horizontal = 10.dp, vertical = 8.dp)
                            )
                        }
                    }
                }
            }
        }

        // Slim Quick Topics + Long-press Tip Strip
        Row(
            modifier = Modifier.fillMaxWidth(),
            verticalAlignment = Alignment.CenterVertically,
            horizontalArrangement = Arrangement.spacedBy(8.dp)
        ) {
            Row(
                modifier = Modifier
                    .weight(1f)
                    .horizontalScroll(rememberScrollState()),
                horizontalArrangement = Arrangement.spacedBy(6.dp)
            ) {
                QuickClipArtTopics.forEach { topic ->
                    val active = query.equals(topic, ignoreCase = true)
                    Surface(
                        shape = RoundedCornerShape(50),
                        color = if (active) MaterialTheme.colorScheme.primaryContainer
                        else MaterialTheme.colorScheme.surface,
                        border = BorderStroke(
                            1.dp,
                            if (active) MaterialTheme.colorScheme.primary else MaterialTheme.colorScheme.outlineVariant
                        ),
                        modifier = Modifier
                            .clip(RoundedCornerShape(50))
                            .clickable { loadSearch(topic, activeEngine) }
                            .testTag("quick_topic_$topic")
                    ) {
                        Text(
                            text = topic.replaceFirstChar { it.uppercase() },
                            style = MaterialTheme.typography.labelMedium,
                            color = if (active) MaterialTheme.colorScheme.onPrimaryContainer
                            else MaterialTheme.colorScheme.onSurface,
                            modifier = Modifier.padding(horizontal = 11.dp, vertical = 5.dp)
                        )
                    }
                }
            }

            Surface(
                shape = RoundedCornerShape(10.dp),
                color = MaterialTheme.colorScheme.tertiaryContainer
            ) {
                Row(
                    modifier = Modifier.padding(horizontal = 10.dp, vertical = 5.dp),
                    verticalAlignment = Alignment.CenterVertically,
                    horizontalArrangement = Arrangement.spacedBy(5.dp)
                ) {
                    Icon(
                        imageVector = Icons.Rounded.TouchApp,
                        contentDescription = null,
                        tint = MaterialTheme.colorScheme.onTertiaryContainer,
                        modifier = Modifier.size(16.dp)
                    )
                    Text(
                        text = "Press & Hold any preview image to Import or Crop",
                        style = MaterialTheme.typography.labelMedium,
                        fontWeight = FontWeight.SemiBold,
                        color = MaterialTheme.colorScheme.onTertiaryContainer,
                        maxLines = 1,
                        overflow = TextOverflow.Ellipsis
                    )
                }
            }
        }

        // Interactive Google Images / Pinterest WebView Canvas
        Box(
            modifier = Modifier
                .fillMaxWidth()
                .weight(1f)
                .clip(RoundedCornerShape(16.dp))
                .background(Color.White)
        ) {
            AndroidView(
                factory = { ctx ->
                    WebView(ctx).apply {
                        layoutParams = ViewGroup.LayoutParams(
                            ViewGroup.LayoutParams.MATCH_PARENT,
                            ViewGroup.LayoutParams.MATCH_PARENT
                        )
                        settings.javaScriptEnabled = true
                        settings.domStorageEnabled = true
                        settings.loadWithOverviewMode = true
                        settings.useWideViewPort = true
                        settings.builtInZoomControls = true
                        settings.displayZoomControls = false
                        settings.mixedContentMode = WebSettings.MIXED_CONTENT_COMPATIBILITY_MODE
                        settings.userAgentString =
                            "Mozilla/5.0 (Linux; Android 13; Tablet) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"

                        webViewClient = object : WebViewClient() {
                            override fun shouldOverrideUrlLoading(
                                view: WebView?,
                                request: WebResourceRequest?
                            ): Boolean {
                                val scheme = request?.url?.scheme?.lowercase()
                                return scheme != "http" && scheme != "https"
                            }

                            override fun onPageFinished(view: WebView?, url: String?) {
                                super.onPageFinished(view, url)
                                canGoBack = view?.canGoBack() == true
                            }
                        }
                        webChromeClient = object : WebChromeClient() {
                            override fun onProgressChanged(view: WebView?, newProgress: Int) {
                                loadProgress = newProgress
                            }
                        }

                        // Click & Hold (Long-Press) on any image in Google Images or Pinterest!
                        setOnLongClickListener { view ->
                            val wv = view as? WebView ?: return@setOnLongClickListener false
                            val hit = wv.hitTestResult
                            val hitUrl = when (hit.type) {
                                WebView.HitTestResult.IMAGE_TYPE,
                                WebView.HitTestResult.SRC_IMAGE_ANCHOR_TYPE -> hit.extra
                                else -> null
                            }
                            if (!hitUrl.isNullOrBlank()) {
                                captureBestVisibleImageFromWebView(fallbackHitUrl = hitUrl)
                                true
                            } else {
                                // Still try capturing an opened preview modal image on long-press!
                                captureBestVisibleImageFromWebView(fallbackHitUrl = null)
                                true
                            }
                        }

                        webViewRef = this
                        loadUrl(buildClipArtSearchUrl(query, activeEngine))
                    }
                },
                modifier = Modifier
                    .fillMaxSize()
                    .testTag("clipart_search_webview")
            )

            if (loadProgress in 1..99) {
                LinearProgressIndicator(
                    progress = { loadProgress / 100f },
                    modifier = Modifier
                        .fillMaxWidth()
                        .align(Alignment.TopCenter)
                )
            }

            // Handy 1-Tap Backup Capture Pill (great for smart-board styluses!)
            Button(
                onClick = { captureBestVisibleImageFromWebView(fallbackHitUrl = null) },
                enabled = !isImporting,
                shape = RoundedCornerShape(14.dp),
                colors = ButtonDefaults.buttonColors(
                    containerColor = MaterialTheme.colorScheme.primary,
                    contentColor = Color.White
                ),
                elevation = ButtonDefaults.buttonElevation(defaultElevation = 6.dp),
                modifier = Modifier
                    .align(Alignment.BottomEnd)
                    .padding(14.dp)
                    .height(48.dp)
                    .testTag("capture_preview_image_button")
            ) {
                Icon(Icons.Rounded.ImageSearch, contentDescription = null, modifier = Modifier.size(20.dp))
                Spacer(modifier = Modifier.width(6.dp))
                Text("Import Preview Image")
            }

            if (isImporting) {
                Box(
                    modifier = Modifier
                        .fillMaxSize()
                        .background(Color.Black.copy(alpha = 0.45f)),
                    contentAlignment = Alignment.Center
                ) {
                    Surface(
                        shape = RoundedCornerShape(18.dp),
                        color = MaterialTheme.colorScheme.surface
                    ) {
                        Row(
                            modifier = Modifier.padding(horizontal = 24.dp, vertical = 18.dp),
                            verticalAlignment = Alignment.CenterVertically,
                            horizontalArrangement = Arrangement.spacedBy(12.dp)
                        ) {
                            CircularProgressIndicator(modifier = Modifier.size(24.dp))
                            Text(
                                text = "Preparing drawing for coloring...",
                                style = MaterialTheme.typography.titleMedium
                            )
                        }
                    }
                }
            }
        }
    }

    // Hold-to-Import / Crop Action Dialog (spacious single-line button layout)
    if (capturedUrl != null && !showCropDialog) {
        val cleanTitle = query.trim().ifEmpty { "Web Clip Art" }.replaceFirstChar { it.uppercase() }
        val dismissImportDialog = {
            capturedUrl = null
            capturedBitmap = null
            captureError = null
        }
        Dialog(
            onDismissRequest = dismissImportDialog,
            properties = DialogProperties(usePlatformDefaultWidth = false)
        ) {
            Surface(
                shape = RoundedCornerShape(24.dp),
                color = MaterialTheme.colorScheme.surface,
                tonalElevation = 8.dp,
                modifier = Modifier
                    .fillMaxWidth(0.92f)
                    .widthIn(max = 540.dp)
                    .testTag("web_import_preview_dialog")
            ) {
                Column(
                    modifier = Modifier
                        .fillMaxWidth()
                        .padding(horizontal = 20.dp, vertical = 16.dp),
                    verticalArrangement = Arrangement.spacedBy(12.dp)
                ) {
                    // Header Row
                    Row(
                        modifier = Modifier.fillMaxWidth(),
                        verticalAlignment = Alignment.CenterVertically,
                        horizontalArrangement = Arrangement.SpaceBetween
                    ) {
                        Text(
                            text = "Import Drawing into Game",
                            style = MaterialTheme.typography.titleLarge,
                            fontWeight = FontWeight.Bold,
                            maxLines = 1,
                            overflow = TextOverflow.Ellipsis,
                            modifier = Modifier.weight(1f)
                        )
                        IconButton(
                            onClick = dismissImportDialog,
                            modifier = Modifier.size(40.dp)
                        ) {
                            Icon(
                                imageVector = Icons.Rounded.Close,
                                contentDescription = "Close import dialog"
                            )
                        }
                    }

                    // Preview Body
                    Column(
                        horizontalAlignment = Alignment.CenterHorizontally,
                        verticalArrangement = Arrangement.spacedBy(8.dp),
                        modifier = Modifier.fillMaxWidth()
                    ) {
                        if (isFetchingCapturedBitmap) {
                            Box(
                                modifier = Modifier
                                    .fillMaxWidth()
                                    .height(176.dp),
                                contentAlignment = Alignment.Center
                            ) {
                                Column(
                                    horizontalAlignment = Alignment.CenterHorizontally,
                                    verticalArrangement = Arrangement.spacedBy(8.dp)
                                ) {
                                    CircularProgressIndicator()
                                    Text("Loading image preview...")
                                }
                            }
                        } else if (capturedBitmap != null) {
                            val bmp = capturedBitmap!!
                            Surface(
                                shape = RoundedCornerShape(16.dp),
                                color = Color.White,
                                border = BorderStroke(1.dp, MaterialTheme.colorScheme.outlineVariant),
                                modifier = Modifier
                                    .fillMaxWidth()
                                    .height(180.dp)
                            ) {
                                Image(
                                    bitmap = bmp.asImageBitmap(),
                                    contentDescription = "Captured drawing preview",
                                    contentScale = ContentScale.Fit,
                                    modifier = Modifier
                                        .fillMaxSize()
                                        .padding(10.dp)
                                )
                            }
                            Text(
                                text = "Resolution: ${bmp.width} × ${bmp.height} px • Choose Crop or Direct Import",
                                style = MaterialTheme.typography.labelMedium,
                                color = MaterialTheme.colorScheme.onSurfaceVariant,
                                maxLines = 1,
                                overflow = TextOverflow.Ellipsis
                            )
                        } else {
                            Text(
                                text = captureError ?: "Ready to import image.",
                                style = MaterialTheme.typography.bodyMedium,
                                color = MaterialTheme.colorScheme.error
                            )
                        }
                    }

                    // Clean Single-Line Action Bar (Cancel | Crop & Import | Import to Game)
                    Row(
                        modifier = Modifier.fillMaxWidth(),
                        verticalAlignment = Alignment.CenterVertically,
                        horizontalArrangement = Arrangement.spacedBy(10.dp)
                    ) {
                        TextButton(
                            onClick = dismissImportDialog,
                            modifier = Modifier
                                .height(48.dp)
                                .testTag("web_import_cancel_button")
                        ) {
                            Text("Cancel", maxLines = 1, softWrap = false)
                        }

                        if (capturedBitmap != null) {
                            OutlinedButton(
                                onClick = { showCropDialog = true },
                                shape = RoundedCornerShape(14.dp),
                                contentPadding = PaddingValues(horizontal = 14.dp),
                                modifier = Modifier
                                    .weight(1f)
                                    .height(48.dp)
                                    .testTag("web_import_crop_button")
                            ) {
                                Icon(Icons.Rounded.Crop, contentDescription = null, modifier = Modifier.size(18.dp))
                                Spacer(modifier = Modifier.width(6.dp))
                                Text("Crop & Import", maxLines = 1, softWrap = false)
                            }
                            Button(
                                onClick = {
                                    val bmp = capturedBitmap
                                    capturedUrl = null
                                    capturedBitmap = null
                                    if (bmp != null) {
                                        onImportCroppedBitmap(bmp, cleanTitle)
                                    }
                                },
                                shape = RoundedCornerShape(14.dp),
                                contentPadding = PaddingValues(horizontal = 14.dp),
                                modifier = Modifier
                                    .weight(1f)
                                    .height(48.dp)
                                    .testTag("web_import_direct_button")
                            ) {
                                Icon(Icons.Rounded.DownloadDone, contentDescription = null, modifier = Modifier.size(18.dp))
                                Spacer(modifier = Modifier.width(6.dp))
                                Text("Import to Game", maxLines = 1, softWrap = false)
                            }
                        } else if (!capturedUrl.isNullOrBlank()) {
                            Spacer(modifier = Modifier.weight(1f))
                            Button(
                                onClick = {
                                    val url = capturedUrl!!
                                    capturedUrl = null
                                    onDirectImportUrl(url, cleanTitle)
                                },
                                shape = RoundedCornerShape(14.dp),
                                modifier = Modifier.height(48.dp)
                            ) {
                                Text("Direct Import", maxLines = 1, softWrap = false)
                            }
                        }
                    }
                }
            }
        }
    }

    // Interactive Cropper Dialog -> imports straight into game!
    val bmpToCrop = capturedBitmap
    if (showCropDialog && bmpToCrop != null) {
        val cleanTitle = query.trim().ifEmpty { "Cropped Drawing" }.replaceFirstChar { it.uppercase() }
        ImageCropDialog(
            sourceBitmap = bmpToCrop,
            title = cleanTitle,
            onConfirmCrop = { cropped ->
                showCropDialog = false
                capturedUrl = null
                capturedBitmap = null
                onImportCroppedBitmap(cropped, cleanTitle)
            },
            onDismiss = { showCropDialog = false }
        )
    }
}
