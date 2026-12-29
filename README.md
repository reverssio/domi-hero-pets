# Domi hero pets

Pick an animal companion to sit beside your chats in Domi. Watch its pose change when an agent starts a tool, needs an answer or finishes a turn.

## Add this store

1. In Domi, open **Settings → Pets → Pet Store**.
2. Tap **+ Add source**, paste `https://github.com/reverssio/domi-hero-pets` and tap **Add**.
3. Choose a pet, tap **Get**, then **Use**. You can switch back to a different companion in Pets.

The built-in store stays available. To check for changes, tap **Refresh** and look under **Updates**. Domi verifies the ZIP against the SHA-256 in [the catalog](index.json) before importing it. Downloaded pets work offline.

## Companions

<!-- pets:start -->
| Preview | Companion | Description | Version |
|---|---|---|---|
| <img src="pets/domi-wick/preview.png" width="64" alt=""> | [Wick](dist/domi-wick.zip) | Wick is a lantern moth who&#x27;s a little afraid of the dark. Watch those wings fold around a letter when a chat needs you. Try Lantern Trail to see how Wick gets home. | 1.0.1 |
<!-- pets:end -->

For a manual install, download the ZIP from the table and open **Settings → Pets → Import a pack**. Use the store link above if you want Domi to track updates. If you see **Get this one**, a pet with that ID already came from another source. Check which one you want to keep before replacing it.

## Make a pet

See [the author guide](FORMAT.md) for drawing sizes, speech, animation names and release steps. Each pet folder includes its source art. Keep the character and its costume original.

## Credits and reuse

The original artwork and dialogue in each pack use [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Credit the authors in the pet's `store.json`, link to its source and the license, and mention any changes. [Credits](CREDITS.md) covers the store format and the scope of the license.
