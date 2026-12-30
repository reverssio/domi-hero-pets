"""Pack full-canvas RGBA source frames into one sheet per animation."""

import argparse
import json
import math
from pathlib import Path
import re
import sys
import zlib

from build import OPTIONAL_MOVES, STATES, MOVES, REACTIONS, metadata, encode, validate_bindings, validate_pack
import filmstrip
import rgba
from rgba import check


def frame_paths(src, spec):
    source = spec["frames"]
    if isinstance(source, str):
        paths = sorted((src / source).glob("*.png"))
    else:
        paths = [src / file for file in source]
    check(0 < len(paths) <= 4096, f"expected frames in {source}")
    for path in paths:
        check(path.resolve().is_relative_to(src) and path.suffix == ".png",
              f"frames must be PNG files inside {src}")
    return paths


def times(spec, length, default_fps):
    ms = spec.get("ms")
    if ms is None:
        fps = spec.get("fps", default_fps)
        check(0 < fps <= 1000, "use 0 < fps <= 1000")
        ms = round(1000 / fps)
    if type(ms) is int:
        ms = [ms] * length
    check(isinstance(ms, list) and len(ms) == length and
          all(type(t) is int and 1 <= t <= 3600000 for t in ms), "check frame durations")
    return ms


def build_pet(pet):
    cfg = json.loads((pet / "src/build.json").read_bytes())
    store = metadata(pet)
    scale = cfg.get("scale", 1)
    check(type(scale) is int and 1 <= scale <= 4096, "scale must be a positive integer")
    clips, sheets = {}, {}
    size = preview = None
    for name, spec in cfg["animations"].items():
        check(re.fullmatch("[A-Za-z0-9_-]{1,116}", name), "bad animation name")
        paths = frame_paths(pet / "src", spec)
        unique = {}
        ids = []
        for path in paths:
            dims, cell = rgba.read(path)
            if size is None:
                w, h = size = dims
                check(max(w, h) <= 512 and not (w % scale or h % scale),
                      "use frames up to 512 px, divisible by scale")
                canvas = {"w": w // scale, "h": h // scale}
            check(size == dims, f"{path}: expected {size} px")
            check(any(cell[3::4]), f"{path}: completely transparent")
            ids.append(unique.setdefault(cell, len(unique)))
            check(len(unique) * w * h * 4 <= 24 * 1024**2, f"{name}: exceeds decoded limit")
        order = spec.get("order", list(range(len(ids))))
        check(order and all(type(i) is int and 0 <= i < len(ids) for i in order),
              f"{name}: invalid frame order")
        if name == "idle":
            preview = rgba.sheet(w, h, [list(unique)[ids[order[0]]]], 1)
        durations = times(spec, len(order), cfg.get("fps", 8))
        cols = min(len(unique), 4096 // w)
        # Avoid blank cells first, then choose the most compact sheet shape.
        options = [c for c in range(1, cols + 1) if math.ceil(len(unique) / c) * h <= 4096]
        check(options, f"{name}: cannot fit into a single sheet")
        cols = min(options, key=lambda c: (c * math.ceil(len(unique) / c), abs(c * w - math.ceil(len(unique) / c) * h)))
        file = f"{name}.png"
        sheets[file] = rgba.sheet(w, h, list(unique), cols)
        clips[name] = {
            "sheet": file, "frameW": w, "frameH": h, "cols": cols,
            "box": {"x": 0, "y": 0, **canvas},
            "loop": spec.get("loop", True),
            "frames": [{"i": ids[i], "ms": ms} for i, ms in zip(order, durations)],
        }
        print(f"{name}: {len(order)} frames, {len(unique)} unique")
    check(preview and len(preview) <= 400000, "need first idle frame up to 400 KB")
    check(set(STATES + REACTIONS + MOVES + ["walk"]) <= clips.keys(), "see FORMAT.md for required clips")
    ext = dict(cfg["antigem"])
    ext["version"] = 1
    ext.setdefault("moves", {}).update({name: name for name in MOVES})
    for name in OPTIONAL_MOVES:
        if name in clips:
            ext["moves"].setdefault(name, name)
    ext["special"].setdefault("anim", "special")
    manifest = {
        "schema": 1, "id": store["id"], "name": store["name"],
        "author": ", ".join(a["name"] for a in store["authors"]),
        "license": store["license"], "source": store["source"],
        "description": store["description"], "pixelArt": cfg.get("pixel_art", False),
        "scale": scale, "canvas": canvas, "anchor": cfg["anchor"], "contentBox": cfg["contentBox"],
        "animations": clips, "states": {state: [state] for state in STATES},
        "reactions": {name: name for name in REACTIONS},
        "roam": cfg.get("roam", {"anim": "walk", "faces": "right"}), "antigem": ext,
    }
    for attr in ("timings", "tiers", "sleep", "hitBoxes", "bonus", "idlePool"):
        if attr in cfg:
            manifest[attr] = cfg[attr]
    validate_bindings(manifest)
    out = pet / "pack"
    out.mkdir(exist_ok=True)
    for file, png in sheets.items():
        (out / file).write_bytes(png)
    (out / "pack.json").write_bytes(encode(manifest))
    (pet / "preview.png").write_bytes(preview)
    if store.get("animated_preview", False):
        png, _ = filmstrip.make(pet, manifest)
        (pet / "motion.png").write_bytes(png)
    validate_pack(pet, store)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pet", type=Path)
    try:
        build_pet(parser.parse_args().pet.resolve())
    except (OSError, ValueError, KeyError, TypeError, zlib.error) as error:
        sys.exit(f"Frame packing failed: {error}")
