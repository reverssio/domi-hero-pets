"""Prepare an optional selective palette from the same Android frames used in the pack.

No dither. Pick a single color table for every pose and reuse it for the whole
set. A blended pixel has a paint recipe, so it changes with its two neighbours
instead of leaving an outline in the original color. Alpha stays byte-exact.
"""
from collections import Counter
from functools import lru_cache
import re

from rgba import check


def nearest(p, table):
    r, g, b = p
    return min(table, key=lambda c: (r-c[0])**2 + (g-c[1])**2 + (b-c[2])**2)


def mix(a, b, n):
    return bytes((x*(5-n) + y*n + 2)//5 for x, y in zip(a, b))


def paint(value):
    check(re.fullmatch('#[a-fA-F0-9]{6}', value), 'use #RRGGBB for each ink and fill')
    return bytes.fromhex(value[1:])


def code(col):
    return '#' + col.hex().upper()


class PaintTable:
    def __init__(self, fixed, looks, sample):
        self.original = [paint(k) for k in looks[0]['palette']]
        self.fixed = [paint(k) for k in fixed]
        primary = self.original + self.fixed
        check(1 <= len(self.original) <= 32 and len(primary) <= 64 and len(set(primary)) == len(primary),
              'use distinct, non-overlapping paints')
        # Reserve every pure fill. Use the remaining slots for the most frequent blends.
        recipe = {}
        for i, a in enumerate(primary):
            for b in primary[i+1:]:
                for n in range(1, 5):
                    recipe.setdefault(mix(a, b, n), (a, b, n))
        for color in primary:
            recipe.pop(color, None)
        frequency = Counter()
        stride = len(sample) // 4
        colors = Counter(sample[i:i+3] for i in range(0, 4*stride, 4)
                         if sample[i+3] == 255 and sample[i:i+3] not in primary)
        for color, count in colors.items():
            if recipe:
                frequency[nearest(color, recipe)] += count
        self.blends = dict((rgb, recipe[rgb]) for rgb, _ in frequency.most_common(64 - len(self.original)))
        self.table = dict.fromkeys(primary + list(self.blends))
        for look in looks:
            mapping = {paint(k): paint(v) for k, v in look['palette'].items()}
            check(list(mapping) == self.original, 'use the same ordered roles for each skin')
            for rgb, (a, b, amount) in self.blends.items():
                if a in mapping or b in mapping:
                    look['palette'][code(rgb)] = code(mix(mapping.get(a, a), mapping.get(b, b), amount))
        self.translate = lru_cache(maxsize=32768)(lambda rgb: nearest(rgb, self.table))

    def apply(self, src):
        out = bytearray(src)
        for i in range(0, len(src), 4):
            if src[i+3] == 255:
                color = src[i:i+3]
                if color not in self.table:
                    out[i:i+3] = self.translate(color)
        return bytes(out)
