package io.github.simonhalvdansson.diorama

import java.io.File
import java.nio.ByteBuffer
import org.junit.Assert.assertEquals

/** Finds a scene's files in the app or in the pack that delivers it, as [SceneStore] does on the phone. */
internal object SceneFiles {
    val app = File("src/main/assets")
    val packs = app.resolve("scene_packs.txt").useLines { scenePacks(it) }
    private val packOf = packs.flatMap { (pack, scenes) -> scenes.map { it to pack } }.toMap()

    fun pack(name: String) = File("../scenes/$name/src/main/assets")

    fun resolve(path: String): File {
        val pack = packOf[path.removePrefix("hillside/").substringBefore('/')]
        return (if (pack == null) app else pack(pack)).resolve(path)
    }

    /** Every file below hillside/ in the app and in all packs, by its path on the phone. */
    fun paths(): List<String> = (packs.keys.map(::pack) + app).flatMap { root ->
        root.resolve("hillside").walk().filter { it.isFile }.map { it.relativeTo(root).invariantSeparatorsPath }.toList()
    }
}

/** The scene encoders write single-image, 8-bit 4:2:0 AVIF for Android 12's native decoder. */
internal fun File.avifDimensions(): Pair<Int, Int> {
    val header = inputStream().use { it.readNBytes(1024) }
    assertEquals(path, "ftypavif", header.decodeToString(4, 12))
    val meta = ByteBuffer.wrap(header)
    fun box(type: String): Int {
        val tag = ByteBuffer.wrap(type.toByteArray()).int
        return (0..header.size - 16).firstOrNull { meta.getInt(it) == tag }
            ?: error("Missing $type in $path")
    }
    val config = box("av1C")
    assertEquals("$path AV1 Main profile", 0, meta.get(config + 5).toInt() and 0xe0)
    // No high bit depth, 12-bit or monochrome flags. Both chroma subsampling flags set.
    assertEquals("$path 8-bit 4:2:0", 0x0c, meta.get(config + 6).toInt() and 0x7c)
    val ispe = box("ispe")
    return meta.getInt(ispe + 8) to meta.getInt(ispe + 12)
}
