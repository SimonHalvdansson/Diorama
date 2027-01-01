"""Run python viewer/serve.py. No web framework, package manager or Android SDK required."""
import argparse
import re
import json
import lzma
import mimetypes
import shutil
import socket
import struct
import subprocess
import sys
import threading
from functools import lru_cache
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit
import vendor

here = Path(__file__).resolve().parent
root = here.parent
sys.path.insert(0, str(root/'tools'))
from scene_cache import CATALOG as catalog_file, DRAFTS as drafts_folder, catalog as read_catalog, source_blend, viewer_model
from scene_paths import APP, TABLE, art
import status

export_lock = threading.Lock()

def find_blender(args):
    exe = args.blender or shutil.which('blender')
    if not exe:
        exe = next(Path('C:/Program Files/Blender Foundation').glob('Blender */blender.exe'),None)
    return exe

def export_camera(exe, key, wide, from_scripts):
    source=source_blend(key,wide)
    command=[exe,'-b','-t','5','--python-exit-code','1']
    if source.exists() and not from_scripts:
        command.extend([source,'-P',here/'export.py'])
    else:
        # Fresh checkouts already carry the light bakes, so rebuild only the geometry.
        generator = 'blender_kit.py' if key=='alpine' else 'landscapes.py'
        command.extend(['--factory-startup','-P',root/'tools'/generator,'-P',here/'export.py',
                        '--','1536' if wide else '2600','27',key,'review'])
        if wide: command.append('wide')
    subprocess.run(command,check=True)

@lru_cache(maxsize=2)
def assets(revision, unfinished=True):
    models={}
    paths={'/'+name:here/name for name in ['index.html','app.js','style.css','catalog.json','dashboard.js','dashboard.css','status.js','status.css']}
    paths['/']=here/'index.html'
    paths['/status']=here/'status.html'
    font = 'font/google_sans_flex_rounded_variable.ttf'
    paths['/'+font]=here/font
    for path in vendor.files: paths['/three/'+path]=vendor.path/path
    for scene in read_catalog(unfinished):
        key=scene['id']
        folder=art(key)
        for kind in status.IMAGES: paths[f'/{kind}/{key}']=status.image_path(kind,key)
        for wide in (False,True):
            name=key+('-wide' if wide else '')
            paths['/model/'+name]=viewer_model(name)
            models['/model/'+name]=(key,wide)
            city = scene.get('collection') == 'Cities'
            lights = folder/'wide' if wide and not city else folder
            if city or key=='hydro':
                motion = 'motion.mask' if city else 'water.mask'
                paths[f'/map/{name}/motion'] = folder/('wide' if wide else '')/motion
            for phase in ('night','dawn','day','evening','dusk'):
                url = f'/map/{name}/{phase}'
                paths[url] = lights/(phase+'.avif')
                if not city and key != 'offshore':
                    paths[url+'-plants'] = lights/('wind_'+phase+'.webp'), lights/'canopy.alpha'

    return paths,models

def allowlist():
    # Refresh when a running studio picks up a changed catalog, a new draft or a scene that moved to another pack.
    revision=catalog_file.stat().st_mtime_ns,*map(status.modified,(drafts_folder,TABLE,root/APP))
    # A draft can be read half-written. The published scenes still work.
    try: return assets(revision)
    except status.UNREADABLE: return assets(revision,unfinished=False)

class StudioServer(ThreadingHTTPServer):
    # Windows otherwise lets a second server bind to the same port.
    if sys.platform == 'win32':
        allow_reuse_address = False

        def server_bind(self):
            self.socket.setsockopt(socket.SOL_SOCKET, socket.SO_EXCLUSIVEADDRUSE, 1)
            super().server_bind()

REVIEW = root/'build/studio/compare'
BATCH = r'[A-Za-z0-9][A-Za-z0-9_-]{0,63}'


def review_file(path):
    # Serve only comparison pages and images. Recheck the resolved path even for links.
    match = re.fullmatch(r'/review/('+BATCH+r')/((?:[a-zA-Z0-9_-]+/)?[a-zA-Z0-9_-]+\.(?:jpg|avif|webp))?', path)
    if not match:
        return None
    target = (REVIEW / match[1] / (match[2] or 'index.html')).resolve()
    return target if target.is_relative_to(REVIEW.resolve()) and target.is_file() else None


class Handler(BaseHTTPRequestHandler):
    def review_index(self):
        links = []
        for page in sorted(REVIEW.glob('*/index.html'), key=status.modified, reverse=True):
            name = page.parent.name
            if re.fullmatch(BATCH, name) and review_file('/review/'+name+'/'):
                links.append(f'<li><a href="/review/{name}/">{name} ↗</a></li>')
        body = '<ul>'+''.join(links)+'</ul>' if links else (
            '<p>Saved comparisons appear here. After a bake, run '
            '<code>python tools/studio/compare.py ID</code> with the scene ID.</p>')
        data = ("""<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Diorama · Review</title><link rel="icon" href="data:,"><link rel="stylesheet" href="/style.css">
<main id="gallery"><header><a class="brand" href="/"><i></i>Diorama</a>
<div class="links"><a href="/">Gallery</a><a href="/status">Status</a></div></header>
<div class="intro"><h1>Scene comparisons</h1></div>"""+body+'</main></html>').encode()
        self.send_response(200)
        self.send_header('Content-Type','text/html; charset=utf-8')
        self.send_header('Cache-Control','no-store')
        self.send_header('Content-Length',str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def needs_export(self, file, key, wide):
        if not file.is_file():
            return True
        if not self.server.from_scripts:
            return False
        # A pull can replace both the camera and the artwork while the local
        # studio still has a model from a previous bake, including legacy gzip.
        mesh = art(key)/('wide' if wide else '')/'villa.mesh'
        return mesh.is_file() and mesh.stat().st_mtime_ns > file.stat().st_mtime_ns

    def do_GET(self):
        path=urlsplit(self.path).path
        if path=='/status.json':
            self.send_status()
            return
        if path in ('/review','/review/'):
            self.review_index()
            return
        routes,models=allowlist()
        route=review_file(path) if path.startswith('/review/') else routes.get(path)
        if self.server.icons and path in ('/icons','/icons.js','/icons.css'):
            route=self.server.icons/('icons.html' if path=='/icons' else path[1:])
        file,mask=route if isinstance(route,tuple) else (route,None)
        model=path in models
        # A new export may have replaced the file since the routes were built.
        if model: file=viewer_model(path.removeprefix('/model/'))
        if model and self.server.blender and self.needs_export(file, *models[path]):
            # Only the local studio may trigger Blender, never third-party embeds.
            if self.headers.get('Sec-Fetch-Site') != 'same-origin':
                self.send_error(403)
                return
            # Blender uses substantial memory and publishes each file atomically.
            with export_lock:
                file=viewer_model(path.removeprefix('/model/'))
                if self.needs_export(file, *models[path]):
                    self.log_message('Generating %s', path)
                    try:
                        export_camera(self.server.blender, *models[path], self.server.from_scripts)
                    except (OSError, subprocess.CalledProcessError) as error:
                        self.log_error('Export failed: %s', error)
                        self.send_error(500, 'Model export failed')
                        return
                    file=viewer_model(path.removeprefix('/model/'))
        if not file or not file.is_file() or (mask and not mask.is_file()):
            self.send_error(404)
            return
        tag=f'"{file.stat().st_mtime_ns}-{mask.stat().st_mtime_ns if mask else 0}"'
        length=file.stat().st_size+(mask.stat().st_size if mask else 0)
        if self.headers.get('If-None-Match')==tag:
            self.send_response(304)
            self.end_headers()
            return
        packed=file.suffix=='.xz'
        if packed:
            # A GLB starts with its own length, so it can be unpacked on the way out.
            with lzma.open(file) as src: length=struct.unpack('<4sII',src.read(12))[2]
        self.send_response(200)
        self.send_header('Content-Type','model/gltf-binary' if model else
            'image/avif' if file.suffix=='.avif' else
            'text/javascript' if file.suffix=='.js' else mimetypes.guess_type(file)[0] or 'application/octet-stream')
        if model and not packed: self.send_header('Content-Encoding','gzip')
        if file.suffix=='.mask': self.send_header('Content-Encoding','deflate')
        self.send_header('Content-Length',str(length))
        self.send_header('Cache-Control','no-cache')
        self.send_header('ETag',tag)
        self.end_headers()
        try:
            with (lzma.open(file) if packed else file.open('rb')) as src:
                if mask:
                    # Restore the two shared foreground chunks exactly as on
                    # Android, without decoding images or needing Pillow here.
                    self.wfile.write(b'RIFF'+struct.pack('<I',length-8)+b'WEBP')
                    with mask.open('rb') as coverage:
                        shutil.copyfileobj(coverage,self.wfile,262144)
                    src.seek(12)
                shutil.copyfileobj(src,self.wfile,262144)
        except (ConnectionAbortedError,ConnectionResetError,BrokenPipeError): pass

    def send_status(self):
        try:
            data=json.dumps(status.snapshot(),ensure_ascii=False).encode()
        except Exception:
            self.send_error(500,'Could not merge the status files')
            raise
        # Asked for every few seconds, so keep it out of the log.
        self.send_response_only(200)
        self.send_header('Content-Type','application/json; charset=utf-8')
        self.send_header('Content-Length',str(len(data)))
        self.send_header('Cache-Control','no-store')
        self.end_headers()
        try: self.wfile.write(data)
        except (ConnectionAbortedError,ConnectionResetError,BrokenPipeError): pass

if __name__=='__main__':
    try: catalog=read_catalog()
    except status.UNREADABLE: catalog=read_catalog(unfinished=False)
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--port',type=int,default=8765)
    parser.add_argument('--blender')
    parser.add_argument('--icons', type=Path, help='Optional directory of icon studies')
    parser.add_argument('--from-scripts',action='store_true',help='Regenerate geometry from the procedural sources even when a .blend exists')
    parser.add_argument('--export',choices=['all']+[s['id'] for s in catalog])
    args=parser.parse_args()
    if args.export:
        exe=find_blender(args)
        if not exe:
            sys.exit('Blender is required for export. Specify the executable with --blender.')
        # Drafts may have no script yet, so "all" leaves them out.
        for scene in read_catalog(unfinished=False) if args.export=='all' else catalog:
            key=scene['id']
            if args.export in ('all',key):
                for wide in (False,True):
                    export_camera(exe,key,wide,args.from_scripts)
    else:
        vendor.setup()
        routes,models=allowlist()
        server=StudioServer(('127.0.0.1',args.port),Handler)
        server.icons=args.icons
        server.blender=find_blender(args)
        server.from_scripts=args.from_scripts
        if not server.blender and any(not routes[url].is_file() for url in models):
            print('Missing models. Start with --blender PATH to generate them on demand.')
        print(f'Diorama at http://127.0.0.1:{args.port}/',flush=True)
        server.serve_forever()
