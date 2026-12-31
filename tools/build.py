"""Check Domi hero packs and publish reproducible downloads and a pinned catalog."""

import argparse
from hashlib import sha256
from html import escape
import io
import json
from pathlib import Path
import re
import subprocess
import sys
import zipfile
import zlib

import filmstrip
import rgba
from rgba import check

ROOT = Path(__file__).resolve().parents[1]
REPOSITORY = "reverssio/domi-hero-pets"
STATES = "idle thinking working juggling sweeping notification attention error sleeping waking".split()
REACTIONS = "tapLeft tapRight tickle annoyed drag".split()
MOVES = "dance eat special".split()
OPTIONAL_MOVES = "grab shake thrown impact dizzy doubleTap love happy surprised angry wave hop spin yawn look".split()
LINES = "hello name work waiting done error wake nap bye".split()
MIB = 1024**2


def encode(data):
    return (json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False) + "\n").encode()


def text(value, limit):
    return isinstance(value, str) and value.strip() and len(value.encode("utf-16-le")) <= limit * 2


def metadata(pet):
    pid = pet.name
    check(len(pid) <= 40 and re.fullmatch(r"domi-[a-z0-9]+(?:-[a-z0-9]+)*", pid),
          f"invalid folder name {pid}")
    data = json.loads((pet / "store.json").read_bytes())
    required_license = "CC-BY-NC-4.0" if pid == "domi-camen" else "CC-BY-4.0"
    check(data["id"] == pid and data["license"] == required_license, f"{pid} requires {required_license}")
    check(re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", data["version"]), "expected a version like 1.0.0")
    check(text(data["name"], 40) and text(data["description"], 300), "check name or description length")
    check(data["authors"] and isinstance(data["authors"], list), "supply an author")
    for author in data["authors"]:
        check(text(author["name"], 80), "missing author name")
        if "github" in author:
            check(re.fullmatch("[A-Za-z0-9-]{1,39}", author["github"]), "invalid GitHub handle")
    tags = data.get("tags", [])
    check(isinstance(tags, list) and len(tags) <= 8 and all(text(tag, 24) for tag in tags),
          "use up to 8 short tags")
    if "emoji" in data:
        check(text(data["emoji"], 8), "invalid emoji")
    check(type(data.get("animated_preview", False)) is bool, "animated_preview must be boolean")
    check(set(data) <= {"$schema", "id", "name", "license", "version", "authors", "description",
                        "emoji", "tags", "source", "animated_preview"}, "unexpected store.json field")
    source = f"https://github.com/{REPOSITORY}/tree/main/pets/{pid}"
    check(data.setdefault("source", source) == source, "incorrect source URL")
    data.pop("$schema", None)
    return data


def validate_bindings(p):
    names = set(p["animations"])
    ext = p["antigem"]
    for bindings, required in [(p["states"], STATES), (p["reactions"], REACTIONS), (ext["moves"], MOVES)]:
        check(set(required) <= bindings.keys(), f"missing bindings {sorted(set(required) - bindings.keys())}")
        for key, target in bindings.items():
            targets = [target] if isinstance(target, str) else target
            check(isinstance(targets, list) and targets and set(targets) <= names, f"bad binding {key}")
    check(p["roam"]["anim"] in names and p["roam"]["faces"] in {"front", "left", "right"},
          "missing walk animation or direction")
    for key, events in ext.get("events", {}).items():
        check(key in names and isinstance(events, list), f"unknown clip in events: {key}")
        for e in events:
            i = e.get("frame", 0)
            check(type(i) is int and 0 <= i < len(p["animations"][key]["frames"]), f"{key}: invalid event frame")
            check(e.get("fx") in (None, "stars", "hearts", "sparkles", "z"), f"{key}: invalid effect")
            check(e.get("haptic") in (None, "light", "strong"), f"{key}: invalid haptic")
            check("say" not in e or text(e["say"], 80), f"{key}: invalid speech")
    for idle in p.get("idlePool", {}).get("anims", []):
        check(idle.get("anim") in names, "unknown idlePool clip")
    skin_ids = set()
    looks = ext.get("looks", [])
    check(isinstance(looks, list) and len(looks) <= 8, "up to eight looks")
    for skin in looks:
        check(text(skin["name"], 24), "check look name")
        if "palette" not in skin and "id" not in skin:
            continue  # older numeric color filters
        sid, paints = skin["id"], skin["palette"]
        check(re.fullmatch(r"[a-z0-9-]{1,32}", sid) and sid not in skin_ids, "invalid or repeated skin id")
        skin_ids.add(sid)
        check(isinstance(paints, dict) and 1 <= len(paints) <= 64 and
              all(re.fullmatch("#[a-fA-F0-9]{6}", c) for c in [*paints, *paints.values()]) and
              len({c.lower() for c in paints}) == len(paints), "use 1 to 64 distinct #RRGGBB roles")
    special = ext["special"]
    check(special["anim"] in names and text(special["name"], 24), "missing special move")
    lines = ext["lines"]
    for key in LINES:
        check(key in lines, f"missing speech for {key}")
    for key, group in lines.items():
        check(isinstance(group, list) and 1 <= len(group) <= 20 and all(text(s, 80) for s in group),
              f"use short speech lines for {key}")
    check(all("{chat}" in line for line in lines["waiting"]), "waiting needs {chat}")


def validate_pack(pet, store):
    manifest = pet / "pack" / "pack.json"
    check(manifest.stat().st_size <= 512 * 1024, "pack.json exceeds 512 KiB")
    p = json.loads(manifest.read_bytes())
    check(p["schema"] == 1 and all(p[key] == store[key] for key in ("id", "name", "source", "license")),
          "pack metadata differs from store.json")
    check(p["author"] == ", ".join(a["name"] for a in store["authors"]), "check pack credits")
    check(type(p["scale"]) is int and 1 <= p["scale"] <= 4096 and type(p["pixelArt"]) is bool,
          "invalid art scale or pixelArt")
    w, h = p["canvas"]["w"], p["canvas"]["h"]
    check(0 < w <= 65536 and 0 < h <= 65536, "invalid canvas")
    check(0 <= p["anchor"]["x"] <= w and 0 <= p["anchor"]["baseline"] <= h, "invalid anchor")
    box = p["contentBox"]
    check(0 <= box["x"] < box["x"] + box["w"] <= w and 0 <= box["y"] < box["y"] + box["h"] <= h,
          "body box exceeds canvas")
    validate_bindings(p)
    check(1 <= len(p["animations"]) <= 256, "invalid animation count")
    dimensions = {}
    count = 0
    for name, anim in p["animations"].items():
        file = anim["sheet"]
        check(re.fullmatch(r"[A-Za-z0-9_-]{1,116}\.png", file), f"{name}: invalid sheet name")
        if file not in dimensions:
            dimensions[file] = rgba.read(pet / "pack" / file, decode=False)
        fw, fh, cols = anim["frameW"], anim["frameH"], anim["cols"]
        sw, sh = dimensions[file]
        check(all(type(n) is int and n > 0 for n in (fw, fh, cols)) and cols * fw <= sw,
              f"{name}: bad grid")
        b = anim["box"]
        check(0 <= b["x"] < b["x"] + b["w"] <= w and 0 <= b["y"] < b["y"] + b["h"] <= h,
              f"{name}: frame outside canvas")
        check(type(anim.get("loop", True)) is bool and anim["frames"], f"{name}: empty clip or bad loop")
        for frame in anim["frames"]:
            cell, ms = frame["i"], frame["ms"]
            check(type(cell) is int and 0 <= cell < cols * (sh // fh), f"{name}: cell outside sheet")
            check(type(ms) is int and 1 <= ms <= 3600000, f"{name}: bad frame time")
            count += 1
    check(count <= 4096 and len(dimensions) <= 96, "too many frames or sheets")
    files = [manifest] + [manifest.parent / f for f in sorted(dimensions)]
    check(sum(f.stat().st_size for f in files) <= 96 * MIB, "oversized unpacked pet")
    preview = pet / "preview.png"
    check(preview.stat().st_size <= 400000, "preview exceeds 400 KB")
    (pw, ph), color = rgba.read(preview)
    check(max(pw, ph) <= 512 and any(color[3::4]), "preview is empty or exceeds 512px")
    if store.get("animated_preview", False):
        expected, _ = filmstrip.make(pet, p)
        motion = pet / "motion.png"
        check(motion.stat().st_size <= 400000 and rgba.read(motion) == rgba.read_bytes(expected, motion),
              "motion.png is stale or corrupt, rebuild the pet")
    return p, count, files


def archive(files):
    # PNGs are compressed already. Fixed timestamps and stored entries avoid
    # changing the store SHA when the host, clock or zlib version changes.
    result = io.BytesIO()
    with zipfile.ZipFile(result, "w") as package:
        for file in files:
            info = zipfile.ZipInfo(file.name)
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            package.writestr(info, file.read_bytes())
    check(result.tell() <= 64 * MIB, "ZIP exceeds 64 MiB")
    return result.getvalue()


def revision(path):
    rel = path.relative_to(ROOT).as_posix()

    def git(*args):
        return subprocess.check_output(["git", *args], cwd=ROOT).decode().strip()

    sha = git("log", "-1", "--format=%H", "--", rel)
    check(re.fullmatch("[0-9a-f]{40}", sha), f"commit {rel} before generating the index")
    check(git("rev-parse", f"{sha}:{rel}") == git("hash-object", "--no-filters", "--", rel),
          f"{rel} has changed since its last commit")
    return sha


def entry(store, p, count, preview, download):
    store = dict(store)
    animated = store.pop("animated_preview", False)
    item = dict(store,
                pixel_art=p["pixelArt"], animations=len(p["animations"]), frames=count,
                states=sorted(p["states"]), reactions=sorted(p["reactions"]),
                preview=preview.relative_to(ROOT).as_posix(), preview_commit=revision(preview),
                preview_sha256=sha256(preview.read_bytes()).hexdigest(),
                zip=download.relative_to(ROOT).as_posix(), commit=revision(download),
                sha256=sha256(download.read_bytes()).hexdigest(), size=download.stat().st_size)

    if animated:
        motion = preview.with_name("motion.png")
        _, spec = filmstrip.make(motion.parent, p)
        item["preview_motion"] = dict(path=motion.relative_to(ROOT).as_posix(),
                                      commit=revision(motion), sha256=sha256(motion.read_bytes()).hexdigest(), **spec)
    return item


def publish(entries):
    catalog = {"format": "antigem-pet-index", "format_version": 1, "repository": REPOSITORY,
               "name": "Domi hero pets", "description": "Original animal companions for Domi.",
               "pets": entries}
    readme = ROOT / "README.md"
    old = readme.read_text(encoding="utf-8")
    start, end = "<!-- pets:start -->", "<!-- pets:end -->"
    check(old.count(start) == old.count(end) == 1 and old.index(start) < old.index(end),
          "restore the pet table markers in README.md")
    rows = ["| Preview | Companion | Description | Version |", "|---|---|---|---|"]

    def md(value):
        return escape(" ".join(value.split())).replace("|", "&#124;")

    for item in entries:
        rows.append(f'| <img src="{item["preview"]}" width="64" alt=""> | '
                    f'[{md(item["name"])}]({item["zip"]}) | {md(item["description"])} | {item["version"]} |')
    if not entries:
        rows = ["No pets have been published yet."]
    (ROOT / "index.json").write_bytes(encode(catalog))
    new = old.split(start)[0] + start + "\n" + "\n".join(rows) + "\n" + end + old.split(end)[1]
    readme.write_text(new, encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="validate and calculate sizes in memory")
    mode.add_argument("--zips", action="store_true", help="write downloads only")
    mode.add_argument("--index", action="store_true", help="index committed downloads and previews")
    args = parser.parse_args()
    entries = []
    pets = sorted(p for p in (ROOT / "pets").glob("*") if p.is_dir())
    for pet in pets:
        print(pet.name, flush=True)
        check(not pet.is_symlink() and not any(f.is_symlink() for f in pet.rglob("*")), "no symlinks")
        store = metadata(pet)
        pack, count, files = validate_pack(pet, store)
        data = archive(files)
        print(f"  {count} frames, {len(data)} bytes" + (" (above 2 MB target)" if len(data) > 2000000 else ""))
        if args.check:
            continue
        zip_path = ROOT / "dist" / f"{pet.name}.zip"
        if args.index:
            check(zip_path.is_file() and zip_path.read_bytes() == data, "rebuild and commit the ZIP")
        else:
            zip_path.parent.mkdir(exist_ok=True)
            zip_path.write_bytes(data)
        if not args.zips:
            entries.append(entry(store, pack, count, pet / "preview.png", zip_path))
    if not args.check and not args.zips:
        publish(entries)
    print(f"Checked {len(pets)} pets.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, TypeError, zlib.error, subprocess.CalledProcessError) as error:
        sys.exit(f"Pet store build failed: {error}")
