package io.github.simonhalvdansson.diorama

import android.content.Context
import android.graphics.SurfaceTexture
import android.opengl.EGL14.*
import android.opengl.EGLConfig
import android.opengl.GLES30
import android.opengl.GLES30.*
import android.opengl.GLUtils
import androidx.compose.ui.graphics.asAndroidBitmap
import android.os.Handler
import android.os.HandlerThread
import android.view.Choreographer
import android.util.Log
import androidx.compose.ui.geometry.Offset
import kotlin.math.roundToInt

/**
 * Rendering session shared by the Compose preview and live wallpaper.
 * A TextureView transfers its texture to the worker. A WallpaperService always
 * retains ownership of its Surface and waits for the worker to detach.
 */
class SceneSurface internal constructor(
    private val context: Context,
    private val surface: Any,
    private val landscape: AppearancePreferences.Scene,
    private val wide: Boolean,
    private val model: Boolean,
    lowMemory: Boolean,
    private val onFailure: (SceneSurface) -> Unit,
) : Choreographer.FrameCallback {
    constructor(
        context: Context,
        surface: android.view.Surface,
        scene: AppearancePreferences.Scene,
        wide: Boolean,
        model: Boolean = true,
        onFailure: (SceneSurface) -> Unit,
    ) : this(context.applicationContext, surface, scene, wide, model, true, onFailure)

    private companion object {
        // Never warm two sets of GPU textures concurrently.
        val firstFrame = Any()
    }

    private class EglFailure(code: Int) : IllegalStateException("EGL error 0x${code.toString(16)}")
    private val main = Handler(android.os.Looper.getMainLooper())
    private val detached = java.util.concurrent.CountDownLatch(1)
    private val thread = HandlerThread("Hillside").apply { start() }
    private val queue = Handler(thread.looper)
    @Volatile private var closing = false
    private var display = EGL_NO_DISPLAY
    private var eglContext = EGL_NO_CONTEXT
    private var window = EGL_NO_SURFACE
    private var scene: SceneRenderer? = null
    private var light: HillsideLight? = null
    private var angle = 0f
    private var orientation = Offset.Zero
    private var projection = SceneCrop()
    private var aspect = .47f
    private var bufferWidth = 0
    private var bufferHeight = 0
    private var failed = false
    private var moving = false
    private var software = false
    private var reduced = lowMemory
    private var retried = false
    private val vsync by lazy { Choreographer.getInstance() }
    private var queued = false
    private var idleFrame = false
    private var interactiveUntil = 0L
    private var lastTilt = Offset.Zero
    private var lastTime = 0L
    private var seconds = 0f

    fun update(
        newLight: HillsideLight, newAngle: Float, crop: SceneCrop, motion: Offset,
        w: Int, h: Int, active: Boolean, animate: Boolean,
    ) {
        queue.post {
            if (closing || failed) return@post
            // Don't let tiny changes from a resting accelerometer drive
            // the full model at the panel's maximum refresh rate.
            if (newAngle != angle || crop != projection || newLight != light ||
                (motion - lastTilt).getDistanceSquared() > .0009f) {
                interactiveUntil = System.nanoTime() + 200_000_000L
                lastTilt = motion
                if (idleFrame && !software) {
                    vsync.removeFrameCallback(this)
                    idleFrame = false
                    queued = false
                }
            }
            aspect = w.toFloat() / h.coerceAtLeast(1)
            if (w != bufferWidth || h != bufferHeight) {
                bufferWidth = w
                bufferHeight = h
                resizeBuffer()
            }
            light = newLight
            angle = newAngle
            orientation = motion
            projection = crop
            moving = animate
            if (!active || w <= 0 || h <= 0) {
                vsync.removeFrameCallback(this)
                queued = false
                idleFrame = false
                lastTime = 0L
            } else if (!queued) {
                queued = true
                vsync.postFrameCallback(this)
            }
        }
    }

    private fun resizeBuffer() {
        val limit = when {
            software -> 1080f
            reduced -> 1440f
            model -> 2160f
            else -> 2600f
        }
        val ratio = minOf(1f, limit / maxOf(bufferWidth, bufferHeight, 1))
        if (surface is SurfaceTexture) surface.setDefaultBufferSize(
            (bufferWidth * ratio).roundToInt().coerceAtLeast(1),
            (bufferHeight * ratio).roundToInt().coerceAtLeast(1),
        )
    }

    private fun requireEgl(success: Boolean) {
        if (!success) throw EglFailure(eglGetError())
    }

    // Wallpaper windows have no Compose layer behind them. Post a small
    // painting while the detailed mesh and atlases are still being decoded.
    private fun firstPainting() {
        val exposure = light?.nearest ?: return
        val bitmap = landscape.still(context, exposure, 4, wide)?.asAndroidBitmap() ?: return
        val texture = IntArray(1)
        val program = glCreateProgram()
        fun attach(type: Int, text: String) {
            val shader = glCreateShader(type)
            glShaderSource(shader, "#version 300 es\nprecision highp float;\n$text")
            glCompileShader(shader)
            glAttachShader(program, shader)
            glDeleteShader(shader)
        }
        try {
            attach(GL_VERTEX_SHADER, """
                out vec2 uv;
                void main() {
                    vec2 p = vec2(gl_VertexID == 1 ? 2. : 0., gl_VertexID == 2 ? 2. : 0.);
                    uv = vec2(p.x, 1. - p.y);
                    gl_Position = vec4(2. * p - 1., 0., 1.);
                }
            """)
            attach(GL_FRAGMENT_SHADER, """
                uniform sampler2D image;
                uniform vec4 crop;
                in vec2 uv;
                out vec4 color;
                void main() { color = texture(image, (uv - .5) * crop.xy + crop.zw); }
            """)
            glLinkProgram(program)
            val status = IntArray(1)
            glGetProgramiv(program, GL_LINK_STATUS, status, 0)
            if (status[0] == 0) return
            glUseProgram(program)
            glGenTextures(1, texture, 0)
            glBindTexture(GL_TEXTURE_2D, texture[0])
            glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER, GL_LINEAR)
            glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MAG_FILTER, GL_LINEAR)
            GLUtils.texImage2D(GL_TEXTURE_2D, 0, bitmap, 0)
            val ratio = aspect * bitmap.height / bitmap.width
            val x = minOf(1f, ratio)
            val y = minOf(1f, 1f / ratio)
            val frame = projection
            glUniform4f(glGetUniformLocation(program, "crop"), x / frame.scale, y / frame.scale,
                .5f + (1 - x) * frame.bias.x / 2 - frame.shift.x * x / frame.scale,
                .5f + (1 - y) * frame.bias.y / 2 - frame.shift.y * y / frame.scale)
            glViewport(0, 0, bufferWidth, bufferHeight)
            glDrawArrays(GL_TRIANGLES, 0, 3)
            if (!closing && glGetError() == GL_NO_ERROR) eglSwapBuffers(display, window)
        } finally {
            glUseProgram(0)
            glDeleteProgram(program)
            glDeleteTextures(1, texture, 0)
            bitmap.recycle()
        }
    }

    private fun createScene(): SceneRenderer {
        val device = eglGetDisplay(EGL_DEFAULT_DISPLAY)
        requireEgl(device != EGL_NO_DISPLAY && eglInitialize(device, null, 0, null, 0))
        display = device
        val configs = arrayOfNulls<EGLConfig>(1)
        // Thin rigging benefits from MSAA. Keep a non-multisampled path
        // for drivers with fewer window configurations.
        fun choose(depth: Int, samples: Int): Boolean {
            val attributes = intArrayOf(EGL_RED_SIZE, 8, EGL_GREEN_SIZE, 8, EGL_BLUE_SIZE, 8,
                EGL_DEPTH_SIZE, depth, EGL_SAMPLES, samples, EGL_RENDERABLE_TYPE, 0x40,
                EGL_SURFACE_TYPE, EGL_WINDOW_BIT, EGL_NONE)
            val count = IntArray(1)
            return eglChooseConfig(display, attributes, 0, configs, 0, 1, count, 0) && count[0] > 0
        }
        requireEgl((model && ((!reduced && (choose(24, 4) || choose(24, 2))) || choose(24, 0))) || choose(16, 0))
        eglContext = eglCreateContext(display, configs[0], EGL_NO_CONTEXT,
            intArrayOf(EGL_CONTEXT_CLIENT_VERSION, 3, EGL_NONE), 0)
        requireEgl(eglContext != EGL_NO_CONTEXT)
        window = eglCreateWindowSurface(display, configs[0], surface, intArrayOf(EGL_NONE), 0)
        requireEgl(window != EGL_NO_SURFACE && eglMakeCurrent(display, window, window, eglContext))
        // Software rasterization shares CPU time with input and Compose.
        software = GLES30.glGetString(GLES30.GL_RENDERER)?.contains("SwiftShader", true) == true
        if (software) resizeBuffer()
        if (surface is android.view.Surface) firstPainting()
        return if (model) ModelRenderer(context.applicationContext, landscape, wide, reduced)
               else HillsideScene(context.applicationContext, landscape, wide, reduced)
    }

    // Follow the active display's vsync, including adaptive refresh changes.
    private val dimensions = IntArray(2)
    override fun doFrame(frameTimeNanos: Long) {
        queued = false
        idleFrame = false
        if (closing) return
        val sun = light ?: return
        val elapsed = frameTimeNanos - lastTime
        if (moving && elapsed in 1L..14_999_999L) {
            queued = true
            vsync.postFrameCallback(this)
            return
        }
        if (lastTime != 0L && moving) seconds += elapsed.coerceAtMost(120_000_000L) * 1e-9f
        lastTime = frameTimeNanos
        try {
            val renderer = scene
            if (renderer == null) {
                synchronized(firstFrame) {
                    if (closing) return
                    val initial = createScene()
                    scene = initial
                    if (closing) return
                    if (!draw(initial, sun)) return
                }
            } else {
                if (!draw(renderer, sun)) return
            }
            if (closing) return
            requireEgl(eglSwapBuffers(display, window))
            if (moving) {
                queued = true
                idleFrame = frameTimeNanos > interactiveUntil
                if (software) vsync.postFrameCallbackDelayed(this, 66L)
                else if (idleFrame) vsync.postFrameCallbackDelayed(this, 36L)
                else vsync.postFrameCallback(this)
            }
        } catch (failure: Exception) {
            fail(failure)
        } catch (failure: OutOfMemoryError) {
            // Direct vertex buffers and native bitmap allocation can
            // exhaust a small heap before GL reports a driver error.
            fail(failure)
        }
    }

    private fun draw(renderer: SceneRenderer, sun: HillsideLight): Boolean {
        requireEgl(eglQuerySurface(display, window, EGL_WIDTH, dimensions, 0))
        requireEgl(eglQuerySurface(display, window, EGL_HEIGHT, dimensions, 1))
        if (dimensions[0] == 0 || dimensions[1] == 0) return false
        renderer.draw(sun, seconds, angle, orientation, projection, aspect, dimensions[0], dimensions[1], moving)
        return true
    }

    private fun fail(failure: Throwable) {
        if (closing) return
        // A driver may advertise MSAA but fail to allocate the actual
        // window. Retry on this same texture with a smaller buffer and
        // two sampled maps before passing the scene to the depth path.
        if (!retried && (failure is EglFailure || (!reduced && failure is OutOfMemoryError))) {
            retried = true
            reduced = true
            releaseEgl()
            if (closing) return
            resizeBuffer()
            queued = true
            vsync.postFrameCallback(this)
            return
        }
        failed = true
        Log.e("Hillside", "Live scene unavailable, using fallback", failure)
        main.post { if (!closing) onFailure(this) }
    }

    private fun releaseEgl() {
        scene = null
        if (display == EGL_NO_DISPLAY) return
        eglMakeCurrent(display, EGL_NO_SURFACE, EGL_NO_SURFACE, EGL_NO_CONTEXT)
        if (window != EGL_NO_SURFACE) eglDestroySurface(display, window)
        if (eglContext != EGL_NO_CONTEXT) eglDestroyContext(display, eglContext)
        eglTerminate(display)
        window = EGL_NO_SURFACE
        eglContext = EGL_NO_CONTEXT
        display = EGL_NO_DISPLAY
    }

    fun close() {
        if (closing) return
        closing = true
        queue.removeCallbacksAndMessages(null)
        queue.post {
            try {
                if (queued) vsync.removeFrameCallback(this)
                releaseEgl()
            } finally {
                eglReleaseThread()
                if (surface is SurfaceTexture) surface.release()
                thread.quit()
                detached.countDown()
            }
        }
    }

    /** Android may reuse a wallpaper surface as soon as onSurfaceDestroyed returns. */
    fun detach() {
        close()
        detached.await()
    }
}
