# Making a Domi hero pet

Start with one idle drawing. Shrink the body to about 53 dp tall, then look at the eyes and outline against a light background and a dark one. If the pose reads clearly there, keep that canvas and foot line for every animation. Leave room for the biggest gesture.

## Files for one hero

Use Python 3.10 or newer and Git. The pack tools use the Python standard library. Run the commands from the root of a full Git checkout. Replace `domi-example` with your pet's permanent ID.

```text
pets/domi-example/
  store.json
  src/
    build.json
    frames/idle/00.png
    frames/idle/01.png
    ...other frame folders and the original SVGs or drawing program
  preview.png
  motion.png     (optional)
  pack/
    pack.json
    idle.png
    ...other sheets
dist/domi-example.zip
```

Use lowercase letters, digits and single hyphens. Begin the ID with `domi-` and keep it within 40 characters. The directory, listing and pack must agree on this ID.

## Store listing

Use `CC-BY-NC-4.0` only for `domi-camen`. Every other ID requires `CC-BY-4.0`. The build checks the listing and pack against this rule.

Write `store.json` with your actual author credit. The [listing schema](schema/store.schema.json) accepts descriptions up to 300 characters. The tools fill in the link to this pet's folder.

```json
{
  "$schema": "../../schema/store.schema.json",
  "id": "domi-example",
  "name": "Example",
  "version": "1.0.0",
  "description": "Describe the animal and one gesture to look for.",
  "authors": [{"name": "Your public name"}],
  "license": "CC-BY-4.0",
  "tags": ["animal"]
}
```

## Frames and timing

Export non-interlaced 8-bit RGBA PNGs. Keep each side at 512 px or less and every frame the same size. Number the files with leading zeros. Draw a new pose when the action changes. For instance, a pet waiting for an answer might sit up and tilt its head. A finished turn calls for a different gesture.

Use these names for the required clips in `src/build.json`.

| Group | Names |
|---|---|
| Rest and sleep | `idle`, `sleeping`, `waking` |
| Agent activity | `thinking`, `working`, `juggling` for subagents, `sweeping` for compaction |
| Needs an answer, finished, failed | `notification`, `attention`, `error` |
| Touch | `tapLeft`, `tapRight`, `tickle`, `annoyed`, `drag` |
| Walking and tricks | `walk`, `dance`, `eat`, `special` |

### Optional reactions and skins

Keep the 19 required clips. A pack can include extra drawings, even when older clients do not know when to play them. The packer adds a matching entry to `antigem.moves` for each of these clips unless you specify another mapping.

| Clip | Playback |
|---|---|
| `grab`, `shake` | Surprise for the first 280 ms of a grab, then drag. Shake can interrupt either pose. |
| `thrown` | Loop in flight. Face the direction specified in `roam.faces`. |
| `impact` | Land and recoil over 320 ms. |
| `dizzy` | Play through recovery once. Domi stretches the timing to match the dizzy state. Use `error` for a failed turn. |
| `doubleTap` | React to two contacts. The user's assigned action stays available. |

Place variations in `idlePool.anims`. Each entry names an `anim` and can include `ms` and `weight`. A frame event in `antigem.events` refers to a zero-based **playback step**, so a repeated drawing can carry an effect on just one appearance. Keep dialogue short enough to read during the pose.

The unmodified artwork is the first skin. Give the alternatives stable IDs in `antigem.looks`. The first color should be the most visible coat or feather color.

```json
{"id":"sea-glass","name":"Sea glass","palette":{"#FFB343":"#6DD6BE","#F47B34":"#319C98"}}
```

Use up to eight alternatives, with 1–64 distinct hex RGB pairs per palette. Keep the eyes and outlines out of the list. Existing numeric looks still work. For the optional edge treatment during Android import, put the fixed paints in `src/paints.json` as an object such as `{"fixed":["#352334","#FFFFEE"]}`. All skins must use the same ordered source colors. The importer reserves the solids, samples the idle sheet for common edge blends and adds a matching recipe for each blend to every skin. This keeps the alpha channel intact and avoids shipping a second set of sheets.

### Animated store previews

Set `"animated_preview": true` in `store.json`. The packer writes both the first idle cell to `preview.png` and a second file, `motion.png`, with the looping idle sequence. Each PNG must fit within 512 × 512 pixels and 400,000 bytes. The second file stays outside the download ZIP. The tools pick an integer reduction factor and weight colors by alpha. They check for missing drawings, invalid timing and stale strips.

The optional `preview_motion` field in each [catalog entry](schema/index.schema.json) contains the PNG path, pinned commit, SHA-256, cell width and height, column count and matching lists of frame indices and durations. Use at most 64 cells and 128 playback steps, each 40–5000 ms. The row count follows from the highest frame index. Older clients can ignore this field and display the regular preview. Commit both images with the ZIP before generating the index.

### Timing example

This excerpt shows timing for two clips on a 256 × 256 px canvas. Add the remaining clips and speech before packing. At scale 2 the coordinates use a 128 × 128 grid. Put the anchor on the body's center line at foot level. The content box controls the body's size and default touch area. Exclude stray effects and shadows from that box.

```json
{
  "scale": 2,
  "pixel_art": false,
  "anchor": {"x": 64, "baseline": 108},
  "contentBox": {"x": 24, "y": 20, "w": 80, "h": 88},
  "animations": {
    "idle": {"frames": "frames/idle", "ms": [1300, 100]},
    "special": {"frames": "frames/special", "fps": 10, "loop": false}
  },
  "roam": {"anim": "walk", "faces": "right"},
  "antigem": {
    "special": {"name": "Move name", "anim": "special", "line": "Here goes!"},
    "motion": {"bob": 0.65, "breathe": 0.52, "tilt": 0.25, "squash": 0.2, "spin": false},
    "lines": {"waiting": ["Can you take a look at {chat}?"]}
  }
}
```

Each `frames` value names a folder relative to `src/` or lists individual relative paths. Files in a folder play in name order. To reuse poses, set `"order": [0,1,2,1]`. Give `ms` as one duration or a list with one value per step in that order. The default is 8 fps. Mark one-off reactions with `"loop": false`. Set the walking direction to `left`, `right` or `front` to match the art.

Give the pet short lines for `hello`, `name`, `work`, `waiting`, `done`, `error`, `wake`, `nap` and `bye`. Write each as a list of up to 20 strings, each at most 80 characters. Include `{chat}` in each waiting line so the user knows which conversation needs an answer. Keep the name of the special move within 24 characters.

## Render and check

```sh
python3 tools/frames_to_pack.py pets/domi-example
python3 tools/build.py --check
python3 tools/build.py --zips
```

The first command generates a PNG preview from the first idle frame and writes a schema 1 manifest with one sprite sheet per clip. It maps the names above to agent states, touch reactions, walking and moves. The `antigem` key keeps Domi compatible with existing packs. The checker validates the pack and measures the ZIP in memory. The last command writes the download.

Check the preview at phone size and step through every sheet. Watch for drifting feet, pale edges or clipped gestures. The store ZIP contains only `pack.json` and the sheets it names. A store install uses those PNGs. If you also send SVGs through Domi's Pets MCP, compare the Android preview with your export. SVG effects can render differently.

Keep the preview within 400 KB and aim for a ZIP below 2 MB. Domi limits each sheet to 4096 px on either side, 12 MiB encoded and 24 MiB decoded. A pack can have up to 96 sheets, 256 animations and 4096 total frames. The manifest limit is 512 KiB. The download limit is 64 MiB and the unpacked limit is 96 MiB.

## Reproduce Wick’s Android frames

The checked-in PNGs are the source for ordinary builds. To change a pose, edit `pets/domi-wick/src/draw.py` or `illustration.py`. Generate the inline SVG request on your own machine.

```sh
python3 pets/domi-wick/src/draw.py > wick-request.json
```

Read `pet_format` through Domi’s Pets MCP. Use `pet_create` with those arguments, a fresh temporary ID and `apply` set to false. Keep the original ID in the request file. Use `pet_preview` to check the poses and `pet_export` to save the temporary pack as `wick-android.zip`. Keep both temporary files outside the commit.

```sh
python3 tools/from_android.py wick-request.json wick-android.zip pets/domi-wick
python3 tools/frames_to_pack.py pets/domi-wick
python3 tools/build.py --check
```

The importer accepts additional named clips and checks frame times, dimensions, loop flags and clear margins before it writes the build description. Look through the diff for obsolete PNGs if you removed poses.

## Publish and update

Review the art and test the ZIP in Domi. Commit the pet folder and download before building the index. For a first publication, include the repository tools, workflow, schema and guides in that first commit too.

```sh
git add -- pets/domi-example dist/domi-example.zip
git commit -m "Add the hero pack and download"
python3 tools/build.py --index
git add -- index.json README.md
git commit -m "List the new hero in the store"
```

The publisher on `main` follows the same order. The catalog uses `antigem-pet-index` version 1. Each entry pins the last Git revision of its ZIP and its preview separately. The tools refuse to pin changed or uncommitted downloads. Running `python3 tools/build.py` rebuilds the downloads and index together when the previews and resulting ZIPs already match Git.

For an update, keep the same ID and source link, raise the version in `store.json`, change the pack and repeat the steps above. Domi offers **Update** when the downloaded ZIP's SHA-256 changes. Editing only the version leaves the ZIP unchanged.
