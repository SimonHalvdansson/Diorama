# Games

Elsewhere includes these eight original dioramas in **Library → Games**. Search by title, game or zone. Each has portrait and landscape framing, five lighting keys and an offline preview. The images below link to the evening thumbnails.

## White rooftops and canals

[Mirror’s Edge (2008) reference gallery](https://store.steampowered.com/app/17410/Mirrors_Edge/). Sun-bleached concrete, strong primary colours and rooftop machinery make the route through each frame legible.

| [![Relay Heights](../../viewer/thumbnails/relay.webp)](../../viewer/thumbnails/relay.webp) | [![Floodgate Nine](../../viewer/thumbnails/sluice.webp)](../../viewer/thumbnails/sluice.webp) |
| --- | --- |
| **Relay Heights** · Follow the scarlet stripes past the vents towards the crane. | **Floodgate Nine** · Look down the concrete spillway between the service walks. |

## Glass and rail

[Said Zamzad’s Mirror’s Edge Catalyst environments](https://diwan.artstation.com/projects/LElm5) informed the waterfront architecture, coloured glass and sharp silhouettes.

| [![Prism Bay](../../viewer/thumbnails/prismbay.webp)](../../viewer/thumbnails/prismbay.webp) | [![Orchid Line](../../viewer/thumbnails/orchidline.webp)](../../viewer/thumbnails/orchidline.webp) |
| --- | --- |
| **Prism Bay** · Split towers frame the loop above the water. | **Orchid Line** · A magnetic rail glows pink between the buildings after sunset. |

## Tau Ceti IV

[Bungie’s Marathon zone gallery](https://help.marathonthegame.com/hc/en-us/articles/56350837409300--8-Zones) guided the palette and industrial forms. The compositions, geometry and lighting are original. No game files, characters or logos are used.

| [![Sporefall](../../viewer/thumbnails/sporefall.webp)](../../viewer/thumbnails/sporefall.webp) | [![Fenlight](../../viewer/thumbnails/fenlight.webp)](../../viewer/thumbnails/fenlight.webp) |
| --- | --- |
| **Sporefall** · Perimeter. A lone receiver rises above a field of red spores. | **Fenlight** · Dire Marsh. Try night lighting for the flooded lab under the canopy. |
| [![Ember Port](../../viewer/thumbnails/emberport.webp)](../../viewer/thumbnails/emberport.webp) | [![Cold Vault](../../viewer/thumbnails/coldvault.webp)](../../viewer/thumbnails/coldvault.webp) |
| **Ember Port** · Outpost. Follow the cargo track through a volcanic cleft. | **Cold Vault** · Cryo Archive. A cold storage hall lit by banks of blue capsules. |

## Add a diorama

1. Follow the [studio workflow](../../tools/studio/README.md). For this format use the city camera and a fictional setting. Keep `collection` set to `Cities` in the draft catalog object and set `gallery` to `Games`. Use `description` in the form `Setting · Game`. Leave fictional places out of the city coordinates and price areas.
2. Start with [arcade.py](../../tools/arcade.py) for architectural details, [wind_ribbon.py](../../tools/wind_ribbon.py) for cloth and [tau_field.py](../../tools/tau_field.py) for terrain. Check silhouette, water, moving pieces and reflections in both cameras. Preview and screen before publishing.
3. Publish reviewed work with `python tools/studio/release.py ID --pack games`. Run `python tools/scene_groups.py` and `python tools/scene_groups.py --check`. Include the generated Android files, small previews, models and thumbnail. Update the [records](records.jsonl).
4. Elsewhere includes this pack and generates offline covers. Flux excludes it with `dioramaExcludedPacks=games` and limits its city picker to the Cities gallery. Pin each client to the published Diorama commit when updating.
