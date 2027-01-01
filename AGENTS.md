# Diorama contributor guide

This repository owns the Blender scenes, all Android render assets and shaders, Play packs, cameras, scene metadata, tests and the local web studio. Work here without opening either client for a normal scene change.

## Start here

1. Read [the handoff](docs/scenes/README.md) and run `python tools/studio/brief.py` from the root. Add IDs for prior changes and outstanding issues. Keep any running workers alive. Use `--next 3` to wait for results.
2. Read [the batch guide](tools/studio/README.md#review-a-batch) and [drawing rules](docs/scenes/drawing.md). For cities consult the [research](docs/scenes/research/README.md), [directions](docs/scenes/cities.md) and [city registration](docs/scenes/README.md#add-a-city). For new collections or non-city subjects read [collections](docs/scenes/collections.md).
3. Check the draft, preview both cameras, then submit each scene once. Start a worker only if needed. On Windows use `python tools/scene_queue.py run --overlap` with enough spare RAM. On Mac use `python tools/scene_queue.py run` for Metal. Keep Windows optimizations optional.
4. Each art change needs both camera variants, the evening gallery image, Android paintings and model, and fresh studio exports. Follow [the viewer instructions](viewer/README.md) if working outside the queue. Shared Blender geometry, material or exporter changes require `python viewer/serve.py --export all`. Keep cached GLBs, blends and intermediates outside version control.
5. Run `python tools/studio/screen.py --stage ID` and `python tools/studio/compare.py ID`. Inspect flagged areas and the rest of the artwork in both cameras. Check framing, camera reset, orbit, motion, wireframe and the full lighting range in [the studio](http://127.0.0.1:8765/). Publish with the release tool. Include the thumbnail, and regenerate small previews for packed cities. Record intent, remaining flaws and next work with `python tools/studio/record.py ID`.
6. Never run a Gradle clean or Git clean here. The ignored build directory holds the original lossless renders. Commit only final versions of binary art. Push in batches below 2 GB. Client version pins belong in client repositories.

## Public gallery

The [Pages site](https://simonhalvdansson.github.io/Diorama/) is served from the [gallery build](gallery/README.md). It follows the published catalog on main. After changes to the site, catalog or packing formats run `python gallery/build.py` and `python -m unittest discover -s gallery`. Keep the local studio, staging area and queue data out of the deployment.

## Build check

Use JDK 21 and Android SDK 37.1. On Windows set `$env:JAVA_HOME` to the JDK and run `.\gradlew.bat assembleDebug testDebugUnitTest`. On Mac use the JDK under Android Studio’s Contents/jbr/Contents/Home and run `./gradlew assembleDebug testDebugUnitTest`. Rebuild after Android resource changes. Run `python tools/scene_groups.py --check` and `python -m unittest discover -s tools` for the tools. The nine Blender-only tests need Blender's Python. Use the asset, lighting and framing tests as well as visual review.

Never run or change a connected Android device without an explicit request. No emulator is required for scene work. For client integration, use the public Kotlin API under `app/src/main/java/io/github/simonhalvdansson/diorama/`. Open scene files through `Context.openScene`. Keep `SceneStore`, `SceneSurface`, `SceneCanvas`, sensors and light handling independent of any particular app.
