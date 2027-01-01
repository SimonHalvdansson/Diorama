package io.github.simonhalvdansson.diorama

import android.app.ActivityManager
import android.content.Context
import android.graphics.SurfaceTexture
import android.view.TextureView
import androidx.compose.ui.geometry.Offset

/** A TextureView participates in normal HWUI compositing, including the Haze source.
 * Only the render thread owns EGL and the GPU resources belonging to that context. */
internal class HillsideView(
    context: Context,
    private val landscape: AppearancePreferences.Scene,
    private val wide: Boolean,
    private val model: Boolean,
    fallback: Boolean,
    private val onReady: (Boolean) -> Unit,
    private val onFailure: () -> Unit,
) : TextureView(context), TextureView.SurfaceTextureListener {
    private var worker: SceneSurface? = null
    private var visible = false
    private var paused = false
    private var animate = false
    private val lowMemory = fallback || context.getSystemService(ActivityManager::class.java)?.isLowRamDevice == true
    private var lighting: HillsideLight? = null
    private var pan = 0f
    private var framing = SceneCrop()
    private var tilt = Offset.Zero
    private var ready = false

    init {
        isOpaque = false
        surfaceTextureListener = this
        importantForAccessibility = IMPORTANT_FOR_ACCESSIBILITY_NO
    }

    fun show(light: HillsideLight, angle: Float, crop: SceneCrop, motion: Offset, paused: Boolean, animate: Boolean) {
        if (paused && this.paused) return
        this.paused = paused
        this.animate = animate
        tilt = motion
        lighting = light
        pan = angle
        framing = crop
        submit()
    }

    private fun submit() {
        val thread = worker ?: return
        thread.update(lighting ?: return, pan, framing, tilt, width, height, visible && !paused, animate)
    }

    override fun onVisibilityAggregated(isVisible: Boolean) {
        super.onVisibilityAggregated(isVisible)
        visible = isVisible
        submit()
    }

    override fun onSurfaceTextureAvailable(surface: SurfaceTexture, width: Int, height: Int) {
        worker = SceneSurface(context, surface, landscape, wide, model, lowMemory) { failed ->
            if (worker === failed) onFailure()
        }
        submit()
    }

    override fun onSurfaceTextureSizeChanged(surface: SurfaceTexture, width: Int, height: Int) = submit()
    override fun onSurfaceTextureUpdated(surface: SurfaceTexture) {
        if (!ready) {
            ready = true
            onReady(true)
        }
    }
    override fun onSurfaceTextureDestroyed(surface: SurfaceTexture): Boolean {
        worker?.close()
        worker = null
        ready = false
        onReady(false)
        return false // The worker releases the texture after the last EGL swap.
    }
}
