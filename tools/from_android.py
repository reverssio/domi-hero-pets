"""Recover Android-rendered cells and timing from a Pets MCP export.

The input request comes from the trusted local drawing program. Only read pack.json
and the exact sprite sheets named in its manifest. Never extract arbitrary files.
"""
import argparse
import re

import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
from build import STATES, REACTIONS, MOVES, encode
from paints import PaintTable
import rgba
from rgba import check

def unpack(request, archive, pet):
    cfg = {k: request[k] for k in ('scale', 'pixel_art', 'anchor', 'contentBox', 'roam', 'antigem')}
    check(request['id'] == pet.name, 'Check the source request ID.')
    clips = cfg['animations'] = {}
    required = set(STATES + REACTIONS + ['walk'] + MOVES)
    names = list(request['animations'])
    check(required <= set(names), 'Missing hero clips')
    check(all(re.fullmatch(r'[A-Za-z0-9_-]{1,116}', name) for name in names), 'Invalid clip name')
    for key in ('timings', 'tiers', 'sleep', 'hitBoxes', 'bonus', 'idlePool'):
        if key in request:
            cfg[key] = request[key]
    palette = pet / 'src' / 'paints.json'
    table = None
    with ZipFile(archive) as z, TemporaryDirectory() as tmp:
        check(sum(t.file_size for t in z.infolist()) <= 96*1024**2, 'Too much uncompressed data.')
        manifest = json.loads(z.read('pack.json'))
        check(set(manifest['animations']) == set(request['animations']) == set(names), 'Unexpected clips.')
        for name in ['idle'] + [n for n in names if n != 'idle']:
            spec = manifest['animations'][name]
            artist = request['animations'][name]
            path = Path(tmp) / 'sheet.png'
            path.write_bytes(z.read(spec['sheet']))
            (w, h), decoded = rgba.read(path)
            fw, fh, cols = spec['frameW'], spec['frameH'], spec['cols']
            check((fw, fh) == (request['width']*cfg['scale'],request['height']*cfg['scale']), 'Wrong resolution')
            check(cols*fw == w and h%fh == 0, 'Check the sheet layout')
            if name == 'idle' and palette.exists():
                fixed = json.loads(palette.read_bytes())['fixed']
                table = PaintTable(fixed, cfg['antigem']['looks'], decoded)
            frames = spec['frames']
            indices = [f['i'] for f in frames]
            ticks = [f['ms'] for f in frames]
            order = artist.get('order', list(range(len(artist['svg']))))
            ms = artist['ms']
            check(ticks == (ms if isinstance(ms,list) else [ms]*len(order)), f'{name} timing mismatch')
            check(spec['loop'] == artist['loop'], f'{name} loop flag mismatch')
            folder = pet / 'src' / 'frames' / name
            folder.mkdir(parents=True, exist_ok=True)
            bank = {}
            files = []
            gap = min(fw,fh)
            for i in indices:
                if i in bank:
                    continue
                ox, oy = i%cols*fw,i//cols*fh
                check(0 <= i and oy+fh <= h, 'Invalid sheet position')
                cell = b''.join(decoded[4*(j*w+ox):4*(j*w+ox+fw)] for j in range(oy,oy+fh))
                if table:
                    cell = table.apply(cell)
                opaque = [j for j,alpha in enumerate(cell[3::4]) if alpha]
                check(opaque, f'Blank frame in {name}')
                margin = min(min(j%fw, fw-1-j%fw,j//fw,fh-1-j//fw) for j in opaque)
                check(margin > 0, f'{name} touches canvas edge in frame {i}')
                gap = min(gap,margin)
                f = folder / f'{len(bank):02d}.png'
                f.write_bytes(rgba.sheet(fw,fh,[cell],1))
                bank[i] = len(bank)
                files.append(f.relative_to(pet/'src').as_posix())
            clips[name] = dict(frames=files,order=[bank[i] for i in indices],ms=ticks,loop=spec['loop'])
            print(f'{name:15}  {len(files):2} cells  {len(ticks):2} beats  {gap:2}px minimum margin')
    (pet / 'src/build.json').write_bytes(encode(cfg))

if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ['request','archive','pet']:
        parser.add_argument(key,type=Path)
    args=parser.parse_args()
    unpack(json.loads(args.request.read_bytes()), args.archive, args.pet)
