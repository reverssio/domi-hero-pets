# Domi hero pets

Pick an animal companion to sit beside your chats in Domi. Watch its pose change when an agent starts a tool, needs an answer or finishes a turn.

## Add this store

1. In Domi, open **Settings → Pets → Pet Store**.
2. Tap **+ Add source**, paste `https://github.com/reverssio/domi-hero-pets` and tap **Add**.
3. Choose a pet, tap **Get**, then **Use**. You can switch back to a different companion in Pets.

The built-in store stays available. To check for changes, tap **Refresh** and look under **Updates**. Domi verifies the ZIP against the SHA-256 in [the catalog](index.json) before importing it. Downloaded pets work offline.

## Version 2

Toss Ochre and watch those feet tuck in. A hard landing sends the compass spinning until the stars clear. Each companion has a new flight pose, a recovery sequence and a signature move.

Recent Domi builds can play the idle loop in the store and offer four paint schemes per hero. Open the pet and tap a swatch in **Skins**. If you adjusted the colors by hand, your settings stay in place until you pick a skin. Older builds can still use the packs with the standard poses and static previews.

## Companions

<!-- pets:start -->
| Preview | Companion | Description | Version |
|---|---|---|---|
| <img src="pets/domi-burr/preview.png" width="64" alt=""> | [Burr](dist/domi-burr.zip) | Burr grows a garden on his shoulders. He fusses over each new shoot. Bramble Bank brings up a tangle of roots to shelter his seedlings. | 2.0.0 |
| <img src="pets/domi-camen/preview.png" width="64" alt=""> | [Camén](dist/domi-camen.zip) | Camén would press his cheek into your hand and wait for a few strokes. Then came a tiny nip. That was his way of saying he was hungry. | 1.0.0 |
| <img src="pets/domi-nori/preview.png" width="64" alt=""> | [Nori](dist/domi-nori.zip) | Nori mends tide glass and listens for messages through a shell. In Sea Stitch she lifts a cracked drop into a bubble and seals it. | 2.0.0 |
| <img src="pets/domi-ochre/preview.png" width="64" alt=""> | [Ochre](dist/domi-ochre.zip) | Ochre maps the paths other birds fly over. After a hard landing, the compass spins. Sky Atlas draws a route between the stars. | 2.0.0 |
| <img src="pets/domi-rivet/preview.png" width="64" alt=""> | [Rivet](dist/domi-rivet.zip) | Rivet keeps time on the little clock in his shell. With Borrowed Second he can hold the rain in midair, just long enough to slip beneath a leaf. | 2.0.0 |
| <img src="pets/domi-tavi/preview.png" width="64" alt=""> | [Tavi](dist/domi-tavi.zip) | Tavi is a storm-kite fox with a satchel full of letters. A tailwind helps on the long routes. Watch what happens when a gust catches the mail. | 2.0.0 |
| <img src="pets/domi-wick/preview.png" width="64" alt=""> | [Wick](dist/domi-wick.zip) | Wick is a lantern moth who’s afraid of the dark. A letter tucked between those wings means someone needs you. Try Lantern Trail to meet the fireflies. | 2.0.0 |
<!-- pets:end -->

For a manual install, download the ZIP from the table and open **Settings → Pets → Import a pack**. Use the store link above if you want Domi to track updates. If you see **Get this one**, a pet with that ID already came from another source. Check which one you want to keep before replacing it.

## Make a pet

See [the author guide](FORMAT.md) for drawing sizes, speech, animation names and release steps. Each pet folder includes its source art. Keep the character and its costume original.

## Credits and reuse

Each pack lists its license in `store.json`. Camén’s original artwork, animation and dialogue use [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) for noncommercial use with credit. The other heroes use [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Credit the authors in the pet's `store.json`, link to its source and the license, and mention any changes. [Credits](CREDITS.md) covers the store format and the scope of the license.
