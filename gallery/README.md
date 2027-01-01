# Public gallery

[Open Diorama](https://simonhalvdansson.github.io/Diorama/) · [Amsterdam at night](https://simonhalvdansson.github.io/Diorama/#amsterdam/night)

Browse by collection or search for a name or landmark. The URL keeps both the scene and the light setting. Copy it to share the same view. The gallery uses the Android paintings and camera depth grids, with slight pointer parallax on WebGL 2 devices and a flat image fallback. For free orbit, wireframes and motion review, use the [local studio](../viewer/README.md).

| Action | Touch or mouse | Keyboard |
| --- | --- | --- |
| Browse | Browse, then pick a card | `/`, type a name, Enter |
| Change scene | Swipe or select a thumbnail | ← or → |
| Change light | Select a time of day | ↑ or ↓ |
| Zoom and pan | Pinch, use the wheel or double-tap. Drag while zoomed | `+`, `-`, `0` to reset |
| Hide or show controls | Tap the artwork | Space |
| Full screen where supported | Expand icon, then tap to restore controls | F, Escape |

## Build and preview

Run from the Diorama root with Python 3.10+ and a checkout containing the published art.

```sh
python gallery/build.py
python -m unittest discover -s gallery
python -m http.server 8791 --bind 127.0.0.1 --directory build/pages
```

Open [the local preview](http://127.0.0.1:8791/Diorama/). Check a city and a house at phone and desktop sizes. Try changing light while zoomed, rotating the viewport, searching a name without accents, and using Back to restore the previous view.

## Publishing

[The Pages workflow](../.github/workflows/gallery.yml) runs on pushes to main or by manual dispatch. GitHub Pages uses the GitHub Actions source. Only `build/pages/Diorama` is uploaded. The builder reads [the published catalog](../viewer/catalog.json), thumbnails, the pack map, and final paintings and depth grids. It reconstructs standalone foliage layers where needed. Cities share one set of paintings across both cameras. The build verifies the asset list and stops at 1 GB.

New scenes appear automatically once their entry and final art ship together. The site needs no Blender, Android SDK, queues, studio endpoints or runtime API keys.
