"""Package the public gallery using the published catalog, never the studio's stage."""
import json
from pathlib import Path
import re
import shutil
import struct
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
from scene_paths import art
from scene_groups import group

DEST = ROOT / 'build/pages/Diorama'
LIGHTS = ('dawn', 'day', 'evening', 'dusk', 'night')
STATIC = ('index.html', 'style.css', 'gallery.js', 'painting.js', 'mark.svg')
# The filmstrip wraps. Place a mix of subjects to either side of the opening view.
START = ('rome', 'venice', 'paris', 'bergen', 'amsterdam', 'prague', 'lisbon', 'beacon', 'alpine')


def copy(src, dest):
    if not src.is_file() or not src.stat().st_size:
        raise ValueError(f'Missing or empty gallery asset: {src}')
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, dest)


def camera(source, output, scene, wide):
    is_city = scene.get('collection') == 'Cities'
    source = source / ('wide' if wide else '')
    output = output / ('wide' if wide else '')
    mesh = source / 'villa.mesh'
    with mesh.open('rb') as f:
        magic, columns, rows = struct.unpack('<4sHH', f.read(8))
    if magic != b'FLX4' or mesh.stat().st_size < 40 + (columns+1)*(rows+1)*2:
        raise ValueError(f'Invalid depth grid: {mesh}')
    copy(mesh, output/'depth.bin')
    if wide and is_city:
        return
    for light in LIGHTS:
        copy(source/(light+'.avif'), output/(light+'.avif'))
        if (source/'canopy.alpha').is_file():
            # Rejoin the shared WebP alpha chunk with its encoded colour chunks.
            parts = (source/'canopy.alpha').read_bytes() + (source/f'wind_{light}.webp').read_bytes()[12:]
            (output/f'{light}.webp').write_bytes(b'RIFF' + struct.pack('<I', len(parts)+4) + b'WEBP' + parts)


def build(out):
    items = json.loads((ROOT/'viewer/catalog.json').read_text(encoding='utf8'))
    index = {}
    for scene in items:
        site = scene['id']
        if not re.fullmatch('[a-z0-9_]+', site) or site in index:
            raise ValueError(f'Invalid or duplicate scene ID: {site}')
        folder = art(site)
        copy(ROOT/f'viewer/thumbnails/{site}.webp', out/f'thumbs/{site}.webp')
        info = dict(id=site, name=scene['name'], description=scene.get('description',''), group=group(scene),
                    city=scene.get('collection') == 'Cities')
        for wide in (False, True):
            camera(folder, out/'art'/site, scene, wide)
        if (folder/'canopy.alpha').is_file():
            info['canopy'] = True
        for path, key in [('turbines.csv','hubs'), ('wide/turbines.csv','wideHubs')]:
            if (folder/path).is_file():
                info[key] = [list(map(float, row.split(','))) for row in (folder/path).read_text().splitlines() if row]
        index[site] = info
    order = [key for key in START if key in index]
    order.extend(sorted(index.keys()-set(order), key=lambda k: index[k]['name'].casefold()))
    (out/'scenes.json').write_text(json.dumps([index[key] for key in order], ensure_ascii=False,
                                         separators=(',', ':')), encoding='utf8')
    for name in STATIC:
        copy(ROOT/'gallery'/name, out/name)
    size = sum(f.stat().st_size for f in out.rglob('*') if f.is_file())
    if size >= 1_000_000_000:
        raise ValueError('Published gallery would exceed the Pages size limit')
    print(f'{len(index)} scenes, {size/1e6:.1f} MB')


if __name__ == '__main__':
    DEST.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=DEST.parent) as scratch:
        staging = Path(scratch)/'public'
        build(staging)
        # Swap only a previous generated site. Never include stale files in a deploy.
        if DEST.exists():
            if DEST.is_symlink() or not (DEST/'scenes.json').is_file():
                raise ValueError(f'Unexpected output directory: {DEST}')
            DEST.rename(Path(scratch)/'previous')
        staging.rename(DEST)
