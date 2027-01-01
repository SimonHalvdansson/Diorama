# Diorama

A library of illustrated, animated landscapes for Android. The initial collection contains 347 places, from an Alpine house to the ports of the Baltic. [Flux](https://github.com/SimonHalvdansson/Flux) and [Elsewhere](https://github.com/SimonHalvdansson/Elsewhere) consume the same library.

[**Explore all 347 scenes online**](https://simonhalvdansson.github.io/Diorama/) · [Amsterdam at night](https://simonhalvdansson.github.io/Diorama/#amsterdam/night)

Search by place or landmark, change the light, zoom in and share the URL of your view. The [public gallery](gallery/README.md) works in a browser with no installation.

<p><img src="viewer/thumbnails/alpine.webp" width="24%" alt="Alpine house"> <img src="viewer/thumbnails/amsterdam.webp" width="24%" alt="Amsterdam"> <img src="viewer/thumbnails/oulu.webp" width="24%" alt="Oulu"> <img src="viewer/thumbnails/offshore.webp" width="24%" alt="Offshore turbines"></p>

## Local studio

Clone with `git clone --depth 1 https://github.com/SimonHalvdansson/Diorama.git`. Allow roughly 5 GB for the current checkout and its Git objects. From this folder run `python viewer/serve.py --from-scripts` with Python 3.10+ and Blender on your PATH. The first run downloads the pinned Three.js modules. Only the first 3D visit to each uncached camera needs Blender. No Android SDK is needed to explore the collection.

* [Gallery](http://127.0.0.1:8765/) searches every collection. Type a city without diacritics and press Enter. Drag to orbit. Try the lens controls, light slider, motion, wireframe and both orientations.
* [Status](http://127.0.0.1:8765/status) follows the local render queue and shows the published catalog.
* [Review](http://127.0.0.1:8765/review) lists local before-and-after batches created with `python tools/studio/compare.py`. Generated comparisons stay on the machine where the review ran.

## Repository map

| Area | Where to look |
| --- | --- |
| Scene definitions | [Catalog](viewer/catalog.json), `tools/scene_<id>.py` and [shared Blender helpers](tools/blender_kit.py) |
| Painting and model pipeline | [Renderer guide](tools/RENDERING.md), [painting exporter](tools/export_landscape.py), [painting packer](tools/pack_landscapes.py) and [model packer](tools/pack_models.py) |
| Android | [Kotlin sources](app/src/main/java/io/github/simonhalvdansson/diorama/) including `SceneCanvas`, `SceneLight`, `PaintingRenderer`, `ModelRenderer` and `SceneStore` |
| Web | [Public gallery](gallery/README.md) and [local studio](viewer/README.md) |

Run `python tools/scene_paths.py amsterdam` to find a scene’s assets. The published files keep their original `assets/hillside/` paths for compatibility with existing Android downloads and packs.

## Create and maintain scenes

Start with [AGENTS.md](AGENTS.md) and the [scene handoff](docs/scenes/README.md). The [studio workflow](tools/studio/README.md) covers every step from checking the worker to reviewing details and publishing. [Drawing](docs/scenes/drawing.md), [city notes](docs/scenes/cities.md), [research](docs/scenes/research/README.md) and [asset formats](tools/RENDERING.md) explain the art and the renderers.

| Task | Starting point |
| --- | --- |
| Change a scene | `python tools/studio/brief.py oulu` and [change a scene](docs/scenes/README.md#change-a-scene) |
| Add a city | [Draft, draw and register](docs/scenes/README.md#add-a-city) |
| Create a collection or add a non-city landscape | [Collections](docs/scenes/collections.md) |
| Inspect or move a pack | [Delivery](scenes/README.md) |
| Run the render queue | [Scheduling on Windows and macOS](docs/scenes/throughput.md) |
| Check the published assets | `python tools/studio/screen.py --app --assets all` |

## Android

The Gradle project `:diorama` lives in `app/`. The library supports Android 12 (API 31) and up. Its paintings, model textures and previews use [native 8-bit AVIF decoding](https://developer.android.com/media/platform/supported-formats#image-formats). Keep the encoders on 8-bit 4:2:0. The scene tests check the files before release. Install JDK 21, a JDK 17 toolchain, and Android SDK 37.1. Set `JAVA_HOME` and `ANDROID_HOME`. Run `./gradlew assembleDebug testDebugUnitTest` or `.\gradlew.bat assembleDebug testDebugUnitTest`. The library includes the renderer, lighting, camera, Compose preview, wallpaper surface, pack loader, 29 base landscapes, 318 optional city previews and scene metadata. An application bundle adds 92 Play packs. No Android app checkout is needed here.

Each consumer keeps the full Git revision in `diorama.version`. Its Gradle settings use a matching sibling checkout or fetch the pinned commit once into the local Gradle user home. An explicit `-PdioramaDir=../Diorama` builds local edits. [Settings](android.settings.gradle) include the library and pack modules. The [application integration](android.app.gradle) attaches selected packs. The consumers use compatible Android and Kotlin plugins and version catalog aliases.

Publish a tested revision here first. Update the pin in each consumer deliberately. Scene edits stay in Diorama. The two applications own their own screens, preferences and release schedules.
