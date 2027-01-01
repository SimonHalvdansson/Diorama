package io.github.simonhalvdansson.diorama

import android.content.Context
import androidx.compose.runtime.mutableStateOf
import java.io.File
import java.io.IOException
import java.net.URL
import java.security.MessageDigest
import java.util.UUID
import java.util.concurrent.ConcurrentHashMap
import javax.net.ssl.HttpsURLConnection
import kotlinx.coroutines.*

/** Optional sideload catalog. Never enabled in a Play build. */
internal class LocalCatalog(private val context: Context) {
    private val root = File(context.noBackupFilesDir, "landscapes")
    private val scope = CoroutineScope(SupervisorJob() + Dispatchers.IO)
    private val entries = ConcurrentHashMap<String, City>()

    private data class Picture(val url: String, val relative: String, val length: Long, val hash: String)
    private val revision: String
    private val files: Map<String, List<Picture>>
    init {
        val records = context.assets.open("diorama-index.tsv").bufferedReader().use { it.readLines() }
        revision = records.first()
        require(revision.matches(Regex("[0-9a-f]{40}")))
        files = records.drop(1).map { line ->
            val (url, length, digest) = line.split('\t')
            require(url.matches(PATH))
            Picture(url, url.substringAfter("/assets/"), length.toLong(), digest)
        }.groupBy { it.relative.split('/')[1] }
    }

    fun location(place: String) = city(place)?.location ?: throw IOException("Unavailable scene: $place")
    fun delivery(place: String) = city(place)?.state?.value
        ?: Delivery.Offered(problem = com.google.android.play.core.assetpacks.model.AssetPackErrorCode.PACK_UNAVAILABLE)
    fun size(place: String) = city(place)?.bytes ?: 0L
    fun remove(place: String) = city(place)?.remove()
    fun fetch(place: String) = city(place)?.start()
    fun cancel(place: String) = city(place)?.cancel()
    private fun city(place: String): City? {
        val parts = files[place] ?: return null
        return entries.computeIfAbsent(place) { City(it, parts) }
    }

    private inner class City(val id: String, val parts: List<Picture>) {
        val bytes = parts.sumOf { it.length }
        private val digest = MessageDigest.getInstance("SHA-256")
            .digest(parts.joinToString { it.hash }.toByteArray()).hex()
        val location = File(root, "$id-$digest")
        val state = mutableStateOf<Delivery>(if (location.isDirectory) Delivery.Here else Delivery.Offered(bytes))
        private var job: Job? = null

        @Synchronized fun remove() {
            if (state.value != Delivery.Here) return
            // Rename before allowing another fetch. A slow deletion cannot race
            // with the next download or remove its newly installed directory.
            val old = File(root, ".removed-" + UUID.randomUUID())
            if (!location.renameTo(old)) return
            state.value = Delivery.Offered(bytes)
            scope.launch { old.deleteRecursively() }
        }

        @Synchronized fun cancel() {
            job?.cancel()
            job = null
            if (state.value !is Delivery.Here) state.value = Delivery.Offered(bytes)
        }

        @Synchronized fun start() {
            if (job != null || state.value is Delivery.Here) return
            state.value = Delivery.Coming(0, bytes)
            job = scope.launch {
                val stage = File(root, ".$id-" + UUID.randomUUID())
                try {
                    var done = 0L
                    for (part in parts) {
                        ensureActive()
                        val target = File(stage, part.relative)
                        target.parentFile?.mkdirs()
                        download(part, target)
                        done += part.length
                        synchronized(this@City) {
                            ensureActive()
                            state.value = Delivery.Coming(done, bytes)
                        }
                    }
                    synchronized(this@City) {
                        ensureActive()
                        if (!stage.renameTo(location)) throw IOException("Cannot store landscape")
                        state.value = Delivery.Here
                        job = null
                    }
                } catch (failure: IOException) {
                    android.util.Log.w("LocalCatalog", "Cannot download $id", failure)
                    synchronized(this@City) {
                        ensureActive()
                        state.value = Delivery.Offered(bytes, com.google.android.play.core.assetpacks.model.AssetPackErrorCode.NETWORK_ERROR)
                        job = null
                    }
                } finally {
                    stage.deleteRecursively()
                }
            }
        }
    }

    private suspend fun download(part: Picture, target: File) {
        val base = "https://raw.githubusercontent.com/SimonHalvdansson/Diorama/$revision/scenes/"
        val connection = URL(base + part.url).openConnection() as HttpsURLConnection
        connection.connectTimeout = 15000
        connection.readTimeout = 20000
        connection.instanceFollowRedirects = false
        try {
            if (connection.responseCode != 200) throw IOException("Server returned ${connection.responseCode}")
            val digest = MessageDigest.getInstance("SHA-256")
            var size = 0L
            connection.inputStream.use { input ->
                target.outputStream().buffered().use { out ->
                    val buffer = ByteArray(64 * 1024)
                    while (true) {
                        currentCoroutineContext().ensureActive()
                        val n = input.read(buffer)
                        if (n < 0) break
                        size += n
                        if (size > part.length) throw IOException("Oversized image")
                        digest.update(buffer, 0, n)
                        out.write(buffer, 0, n)
                    }
                }
            }
            if (size != part.length || digest.digest().hex() != part.hash) throw IOException("Asset mismatch")
        } finally { connection.disconnect() }
    }

    private fun ByteArray.hex() = joinToString("") { ((it.toInt() and 255) + 256).toString(16).drop(1) }

    companion object {
        private val PATH = Regex("[a-z0-9_]+/src/main/assets/hillside/[a-z0-9_]+/(?:(?:wide|live)/)*[a-z0-9_]+[.][a-z0-9]+")
        fun find(context: Context) = if ("diorama-index.tsv" in context.assets.list("").orEmpty()) LocalCatalog(context) else null
    }
}
