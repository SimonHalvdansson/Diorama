# Games

Elsewhere includes these eight original dioramas in **Library → Games**. Search by title, game or zone. Each has portrait and landscape framing, five lighting keys and an offline preview. The images below link to the evening thumbnails.

The camera is close to the route through each scene. Start with a railing, access door or vent in the foreground. Use a crossing or a lift in the middle distance and leave room for a third layer behind it. Keep the scale of bolts, stairs, windows and handrails consistent within a scene. Let tall buildings continue beyond the frame when that reinforces the height of the view.

## White rooftops and canals

[Mirror’s Edge (2008) reference gallery](https://store.steampowered.com/app/17410/Mirrors_Edge/). The [storm drain route in GamesRadar’s walkthrough](https://dl.gamesradar.com/guides/mirrorsedgeguide.pdf#page=14) also helped place the service walks and crossings at different heights. Sun-bleached concrete, primary colours and rooftop machinery make the route legible.

| [![Relay Heights](../../viewer/thumbnails/relay.webp)](../../viewer/thumbnails/relay.webp) | [![Floodgate Nine](../../viewer/thumbnails/sluice.webp)](../../viewer/thumbnails/sluice.webp) |
| --- | --- |
| **Relay Heights** · Follow the red jump ramp across the street canyon towards the orange lattice crane. | **Floodgate Nine** · Take the low walkway beneath two bridges to the mouth of the storm drain. |

## Glass and rail

[Said Zamzad’s Mirror’s Edge Catalyst environments](https://diwan.artstation.com/projects/LElm5) informed the waterfront architecture, coloured glass and sharp silhouettes. [Fabien Christin’s lighting studies](https://fabienchristin.artstation.com/projects/8Romw) guided the contrast between white terraces, dark towers and luminous signs.

| [![Prism Bay](../../viewer/thumbnails/prismbay.webp)](../../viewer/thumbnails/prismbay.webp) | [![Orchid Line](../../viewer/thumbnails/orchidline.webp)](../../viewer/thumbnails/orchidline.webp) |
| --- | --- |
| **Prism Bay** · Look across the terraced lagoon to two folded glass towers and a high crossing. | **Orchid Line** · Watch the elevated train curve between the sign towers from a blossom terrace. |

## Tau Ceti IV

[Bungie’s Marathon zone gallery](https://help.marathonthegame.com/hc/en-us/articles/56350837409300--8-Zones) guided the palette and industrial forms. The compositions, geometry and lighting are original. No game files, characters or logos are used.

* **Perimeter** draws on [Karakter’s environment studies](https://karakter.artstation.com/projects/b0X52v) and [North Relay](https://www.artstation.com/artwork/lG3gBk) for the horizon and industrial colours.
* **Dire Marsh** uses [Dylan Teter’s Algae Ponds](https://dylanteter.artstation.com/projects/NqYxx5) as a reference for turquoise tanks and raised paths above the water.
* **Outpost** takes the scale of its loading bays and overhead machinery from [Processing](https://www.artstation.com/artwork/P6z8P1).
* **Cryo Archive** draws on [Eve Astra’s Preservation chambers](https://ninehydras.artstation.com/projects/y499Px) for pale walls, hanging equipment and overhead light.

| [![Sporefall](../../viewer/thumbnails/sporefall.webp)](../../viewer/thumbnails/sporefall.webp) | [![Fenlight](../../viewer/thumbnails/fenlight.webp)](../../viewer/thumbnails/fenlight.webp) |
| --- | --- |
| **Sporefall** · Perimeter. Follow a winding road through the rust-coloured valley to a green relay mast. | **Fenlight** · Dire Marsh. Cross the flooded filtration plant beneath giant umbrella trees. |
| [![Ember Port](../../viewer/thumbnails/emberport.webp)](../../viewer/thumbnails/emberport.webp) | [![Cold Vault](../../viewer/thumbnails/coldvault.webp)](../../viewer/thumbnails/coldvault.webp) |
| **Ember Port** · Outpost. A red freight lift hangs above a wet loading yard between numbered silos. | **Cold Vault** · Cryo Archive. A narrow catwalk passes under suspended blue cryostats in a skylit chamber. |

## Camera and motion checks

The Games cameras use a perspective distance of 34–46 metres. Place meaningful framing landmarks on the architecture and check both phone crops. Keep the lower edge covered even when a terrace hides it in the portrait view. Run the Android tests after the studio checks. The lightweight depth grid and the live mesh move differently, especially near a tree against a distant skyline.

A full bake may remove a layer from a previous version. The visibility pass uses the current Blender groups, and the packer uses the layers listed in `view.json`. A cached `land.npy` alone does not mean there is a ground layer in the new scene.

## Add a diorama

1. Follow the [studio workflow](../../tools/studio/README.md). For this format use the city camera and a fictional setting. Keep `collection` set to `Cities` in the draft catalog object and set `gallery` to `Games`. Use `description` in the form `Setting · Game`. Leave fictional places out of the city coordinates and price areas.
2. Start with [glass_city.py](../../tools/glass_city.py) for city skylines, [bay_gardens.py](../../tools/bay_gardens.py) for blossom trees and [colony.py](../../tools/colony.py) for industrial modules, signs, stairs, cables and terrain. Use [wind_ribbon.py](../../tools/wind_ribbon.py) for cloth. Check silhouette, water, moving pieces and reflections in both cameras. Preview and screen before publishing.
3. Publish reviewed work with `python tools/studio/release.py ID --pack games`. Run `python tools/scene_groups.py` and `python tools/scene_groups.py --check`. Include the generated Android files, small previews, models and thumbnail. Update the [records](records.jsonl).
4. Elsewhere includes this pack and generates offline covers. Flux excludes it with `dioramaExcludedPacks=games` and limits its city picker to the Cities gallery. Pin each client to the published Diorama commit when updating.
