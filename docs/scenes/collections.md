# Collections

## A new tab

The [public gallery](../../gallery/README.md) reads the same collection names as Android via `tools/scene_groups.py`. Include final art for both cameras and the thumbnail in the same push as each new catalog entry.

For a new collection of existing non-city landscapes, choose a short title and the IDs to move. Preview the edits first.

```sh
python tools/scene_groups.py --dry-run --set "Tidal Coast" wave beacon
python tools/scene_groups.py --set "Tidal Coast" wave beacon
python tools/scene_groups.py --check
./gradlew testDebugUnitTest
```

The first real command edits only the chosen rows in [catalog.json](../../viewer/catalog.json) and generates Android collection titles and grouping code. The two Android galleries and the studio read the resulting groups. The script keeps the scene order, IDs, preference keys, files and camera models intact. Reload the gallery and try both the new tab and global search. A grouping change alone needs no bake. Check the generated files into Git. Run `python tools/scene_groups.py` after manual catalog edits.

Use title case with ASCII letters and spaces. Keep Houses, Energy and Cities populated. To remove a custom collection, reassign its last landscape. For example, move `wave` back to Energy and `beacon` back to Houses. Cities share a camera and texture convention, a motion mask and a city index. Moving them across that boundary requires a format change. Register new cities through the [city workflow](README.md#add-a-city) instead. Include the new centre and market in [scene-cities.csv](../../app/src/main/assets/globe/scene-cities.csv).

## A new non-city landscape

1. Choose a stable lowercase ID. Read [the art guide](drawing.md) and compare a similar scene in [landscapes.py](../../tools/landscapes.py) and its helper modules. Use the existing camera rigs and material conventions. Keep Alpine’s special root paths intact.
2. Register the builder with the same lookup as the reference. Update [the catalog](../../viewer/catalog.json), the Scene enum in [AppearancePreferences.kt](../../app/src/main/java/io/github/simonhalvdansson/diorama/AppearancePreferences.kt) in the same order, and the label in [settings_strings.xml](../../app/src/main/res/values/settings_strings.xml). Use a matching collection, water flag and camera biases. Run the group generator. Keep a city as the final entry for the city registration tool.
3. Check the wide model rule in [model_layers.py](../../tools/model_layers.py) and [ModelCamera.kt](../../app/src/main/java/io/github/simonhalvdansson/diorama/ModelCamera.kt). Ensure the motion channels, foreground, masks and any moving features agree. Add landmark assertions in [SceneAssetsTest](../../app/src/test/java/io/github/simonhalvdansson/diorama/SceneAssetsTest.kt).
4. Follow [the manual bake](../../viewer/README.md) for a new installed landscape. Validate both Android paths, review the gallery thumbnail, both 3D views, motion and lighting, check compressed sizes and run the build checks. Use the stage and [comparison workflow](../../tools/studio/README.md#review-a-batch) for later revisions. Update progress and the per-scene record.
