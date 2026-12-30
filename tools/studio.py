"""Assemble the original key drawings into a Pets MCP request. Stdout is JSON."""
from pathlib import Path
import argparse
import json
import re
import sys

from rgba import check

# Frame durations in ms. Physical and outcome clips follow the simulation's deadline in Domi.
SCHEDULE = {
    'idle': [220, 190, 170, 180, 170, 150, 110, 110, 110, 130, 190, 185, 190, 145, 165, 210],
    'thinking': [240, 155, 180, 170, 215, 165, 180],
    'working': [130, 110, 95, 90, 110, 105, 90, 110],
    'juggling': [110] * 9,
    'sweeping': [130, 115, 95, 115] * 2,
    'notification': [170, 135, 120, 145, 185, 160, 145, 180],
    'attention': [140, 125, 120, 145, 220, 235, 280, 435, 500],
    'error': [220, 225, 260, 335, 460, 500, 345, 255],
    'sleeping': [410, 380, 380, 410, 380, 380],
    'waking': [260, 195, 180, 225, 290, 260, 190, 200],
    'tapLeft': [85, 105, 155, 195, 180],
    'tapRight': [85, 105, 155, 195, 180],
    'tickle': [110, 105, 110, 95, 95, 130, 155],
    'annoyed': [150, 145, 195, 270, 410, 365, 210],
    'drag': [130, 125, 155, 126, 120, 160, 134],
    'walk': [104] * 8,
    'dance': [125, 102, 115, 108, 125, 105, 115, 105],
    'eat': [230, 235, 240, 315, 410, 350, 320],
    'special': [180, 185, 130, 120, 130, 135, 150, 185, 230, 275, 195, 170, 160, 185],
    'grab': [60, 60, 70, 90],
    'shake': [85, 78, 88, 85, 80, 87],
    'thrown': [85, 65, 60, 65, 88, 67, 63, 57],
    'impact': [42, 63, 58, 72, 85],
    'dizzy': [110] * 19 + [210],
    'doubleTap': [95, 100, 125, 165, 130, 135],
    'look': [220, 155, 195, 330, 240, 190, 235],
}
LOOPS = set('idle thinking working juggling sweeping notification sleeping drag walk dance shake thrown'.split())
MOVES = 'dance eat special grab shake thrown impact dizzy doubleTap look'.split()


def frame(body):
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="160" height="160" viewBox="0 0 200 200" '
            'stroke-linecap="round" stroke-linejoin="round">' + body + '</svg>')


def request(src, art, folder=None):
    """The optional folder holds SVGs on the phone to avoid a multi-megabyte tool argument."""
    folder = folder.resolve() if folder else None
    if folder:
        folder.mkdir(parents=True, exist_ok=True)
    store = json.loads((src.parent / 'store.json').read_bytes())
    notes = json.loads((src / 'character.json').read_bytes())
    anims = {}
    for key, base in SCHEDULE.items():
        loop = key in LOOPS
        n = len(base)
        cells = []
        for i in range(n):
            data = frame(art.draw(key, i, i / (n if loop else n - 1)))
            if folder:
                target = folder / f'{key}-{i:02}.svg'
                target.write_text(data)
                data = str(target)
            cells.append(data)
        anims[key] = dict(svg=cells, ms=notes.get('timing', {}).get(key, base), loop=loop)
    for key, spec in getattr(art, 'extra', lambda: {})().items():
        images, order, times, loop = spec
        cells = []
        for i, body in enumerate(images):
            data = frame(body)
            if folder:
                target = folder / f'{key}-{i:02}.svg'
                target.write_text(data)
                data = str(target)
            cells.append(data)
        anims[key] = dict(svg=cells, order=order, ms=times, loop=loop)
    skins = []
    check(len(art.SKINS) == 4, 'one original and three extra skins')
    for name, values in art.SKINS[1:]:
        roles = art.SKINS[0][1]
        check(len(roles) == len(values) and len(set(roles)) == len(roles), 'skin paint count')
        sid = re.sub('[^a-z0-9]+', '-', name.lower()).strip('-')
        skins.append(dict(id=sid, name=name, palette=dict(zip(roles, values))))
    ext = notes['antigem']
    ext.update(moves={k: k for k in MOVES}, looks=skins,
               motion=dict(bob=.68, breathe=.58, tilt=.16, squash=.13, shadow=.26, spin=False, size=1))
    ext.setdefault('events', dict(attention=[dict(frame=3, fx='stars', count=3)],
                                  doubleTap=[dict(frame=2, fx='hearts', count=2)]))
    return dict(id=store['id'], name=store['name'], description=store['description'],
                author=store['authors'][0]['name'], license=store['license'], width=160, height=160,
                scale=1, pixel_art=False, apply=False, anchor=notes['anchor'], contentBox=notes['contentBox'],
                animations=anims, roam=dict(anim='walk', faces='right'),
                idlePool=dict(anims=[dict(anim='look', ms=sum(anims['look']['ms']), weight=1)]),
                antigem=ext)


def main(file):
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--frames', type=Path, help='write the individual SVGs here and return their absolute paths')
    args = cli.parse_args()
    src = Path(file).resolve().parent
    import illustration
    json.dump(request(src, illustration, args.frames), sys.stdout, ensure_ascii=False)
