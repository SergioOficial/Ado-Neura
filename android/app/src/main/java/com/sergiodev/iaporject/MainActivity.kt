package com.sergiodev.iaporject

import android.app.Activity
import android.app.DownloadManager
import android.content.BroadcastReceiver
import android.content.Context
import android.content.Intent
import android.content.IntentFilter
import android.net.Uri
import android.os.Bundle
import android.os.Environment
import android.provider.Settings
import android.webkit.JavascriptInterface
import android.webkit.WebChromeClient
import android.webkit.WebView
import android.webkit.WebViewClient
import androidx.core.content.FileProvider
import org.json.JSONObject
import java.io.File
import java.net.HttpURLConnection
import java.net.URL
import kotlin.concurrent.thread

class MainActivity : Activity() {
    private lateinit var web: WebView
    private var downloadedApkId: Long = -1L
    private val prefs by lazy { getSharedPreferences("ia_porject", MODE_PRIVATE) }

    private val downloadReceiver = object : BroadcastReceiver() {
        override fun onReceive(context: Context?, intent: Intent?) {
            val id = intent?.getLongExtra(DownloadManager.EXTRA_DOWNLOAD_ID, -1L) ?: -1L
            if (id != downloadedApkId) return
            val manager = getSystemService(DOWNLOAD_SERVICE) as DownloadManager
            val apkUri = manager.getUriForDownloadedFile(id) ?: return
            openInstaller(apkUri)
        }
    }

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        web = WebView(this)
        web.settings.javaScriptEnabled = true
        web.settings.domStorageEnabled = true
        web.webViewClient = WebViewClient()
        web.webChromeClient = WebChromeClient()
        web.addJavascriptInterface(AppBridge(), "AndroidApp")
        setContentView(web)
        web.loadUrl("file:///android_asset/index.html")
        registerReceiver(downloadReceiver, IntentFilter(DownloadManager.ACTION_DOWNLOAD_COMPLETE))
        checkForUpdates()
    }

    inner class AppBridge {
        @JavascriptInterface fun getApiUrl(): String = prefs.getString("api_url", "") ?: ""
        @JavascriptInterface fun setApiUrl(value: String) {
            prefs.edit().putString("api_url", value.trim().trimEnd('/')).apply()
        }
        @JavascriptInterface fun installUpdate() {
            runOnUiThread { downloadUpdate() }
        }
    }

    private fun checkForUpdates() {
        thread {
            try {
                val connection = URL("https://api.github.com/repos/SergioOficial/IA-Porject/releases/tags/latest")
                    .openConnection() as HttpURLConnection
                connection.connectTimeout = 10000
                connection.readTimeout = 10000
                connection.setRequestProperty("Accept", "application/vnd.github+json")
                val json = connection.inputStream.bufferedReader().use { it.readText() }
                connection.disconnect()
                val release = JSONObject(json)
                val remoteCode = Regex("versionCode\\s*=\\s*(\\d+)")
                    .find(release.optString("body"))?.groupValues?.get(1)?.toLongOrNull() ?: 0L
                val localCode = packageManager.getPackageInfo(packageName, 0).let {
                    if (android.os.Build.VERSION.SDK_INT >= 28) it.longVersionCode else it.versionCode.toLong()
                }
                if (remoteCode > localCode) {
                    runOnUiThread {
                        web.evaluateJavascript("if(window.showUpdateNotice)showUpdateNotice('$remoteCode')", null)
                    }
                }
            } catch (_: Exception) {
                // La comprobación es silenciosa si no hay conexión.
            }
        }
    }

    private fun downloadUpdate() {
        val url = "https://github.com/SergioOficial/IA-Porject/releases/download/latest/app-release.apk"
        val request = DownloadManager.Request(Uri.parse(url))
            .setTitle("Actualización de Ado IA")
            .setDescription("Descargando la nueva versión…")
            .setNotificationVisibility(DownloadManager.Request.VISIBILITY_VISIBLE_NOTIFY_COMPLETED)
            .setDestinationInExternalFilesDir(this, Environment.DIRECTORY_DOWNLOADS, "ado-ia-update.apk")
            .setMimeType("application/vnd.android.package-archive")
        downloadedApkId = (getSystemService(DOWNLOAD_SERVICE) as DownloadManager).enqueue(request)
    }

    private fun openInstaller(uri: Uri) {
        if (android.os.Build.VERSION.SDK_INT >= 26 && !packageManager.canRequestPackageInstalls()) {
            val settingsIntent = Intent(Settings.ACTION_MANAGE_UNKNOWN_APP_SOURCES,
                Uri.parse("package:$packageName"))
            startActivity(settingsIntent)
            web.evaluateJavascript("if(window.updateStatus)updateStatus('Permite instalar aplicaciones de esta fuente y vuelve a tocar Actualizar.')", null)
            return
        }
        val intent = Intent(Intent.ACTION_VIEW).apply {
            setDataAndType(uri, "application/vnd.android.package-archive")
            addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION or Intent.FLAG_ACTIVITY_NEW_TASK)
        }
        startActivity(intent)
    }

    override fun onDestroy() {
        try { unregisterReceiver(downloadReceiver) } catch (_: Exception) {}
        super.onDestroy()
    }

    @Deprecated("Deprecated in Android")
    override fun onBackPressed() {
        if (::web.isInitialized && web.canGoBack()) web.goBack() else super.onBackPressed()
    }
}
