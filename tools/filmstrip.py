"""Build a small optional PNG strip from the actual idle sheet, including the timing."""
import math
import rgba
from rgba import check


def reduce_cell(source, stride, left, top, width, height, factor):
    # Only downsample by whole factors. Weight RGB by alpha so dark corners stay clean.
    result = bytearray()
    for y in range(top, top + height, factor):
        for x in range(left, left + width, factor):
            if factor == 1:
                offset = 4 * (y * stride + x)
                result.extend(source[offset:offset+4])
                continue
            r = g = b = a = 0
            for j in range(y, y + factor):
                off = 4 * (j * stride + x)
                for i in range(off, off + 4 * factor, 4):
                    alpha = source[i + 3]
                    r += source[i] * alpha
                    g += source[i + 1] * alpha
                    b += source[i + 2] * alpha
                    a += alpha
            weight = max(a, 1)
            result.extend(((r+a//2)//weight, (g+a//2)//weight, (b+a//2)//weight,
                           (a+factor*factor//2)//(factor*factor)))
    return bytes(result)


def make(pet, pack):
    clip = pack['animations']['idle']
    check(clip.get('loop', True), 'the preview needs a looping idle animation')
    ids = {}
    order = [ids.setdefault(f['i'], len(ids)) for f in clip['frames']]
    times = [f['ms'] for f in clip['frames']]
    check(1 <= len(order) <= 128 and all(40 <= t <= 5000 for t in times),
          'preview needs 1–128 steps at 40–5000 ms each')
    check(1 <= len(ids) <= 64, 'preview needs up to 64 different cells')
    w, h = clip['frameW'], clip['frameH']
    choices = []
    for cols in range(1, len(ids) + 1):
        rows = math.ceil(len(ids)/cols)
        if cols * rows > 64:
            continue
        for factor in range(1, 9):
            if w % factor == 0 and h % factor == 0 and max(cols*w, rows*h) <= 512*factor:
                choices.append((factor, abs(cols*w - rows*h), cols))
                break
    check(choices, 'preview cannot fit into a 512 px sheet without stretching')
    factor, _, cols = min(choices)
    (stride, _), src = rgba.read(pet / 'pack' / clip['sheet'])
    cells = [reduce_cell(src, stride, i % clip['cols'] * w, i // clip['cols'] * h,
                         w, h, factor) for i in ids]
    check(all(any(cell[3::4]) for cell in cells), 'preview has an empty frame')
    png = rgba.sheet(w//factor, h//factor, cells, cols)
    check(len(png) <= 400000, 'motion.png exceeds 400 KB')
    return png, dict(width=w//factor, height=h//factor, columns=cols,
                     frames=order, durations=times)
