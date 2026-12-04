# Galaxies Reborn launcher media

The panel videos, posters and music that the [Galaxies Reborn launcher](https://github.com/Galaxies-Reborn/galaxies-reborn-launcher-releases) downloads after it is installed. Keeping them here keeps the installer at about 2 MB.

- `panel/<game>-<scene>.mp4` is one panel shot. `<game>` is `tcg`, `survivors`, `arena` or `swg`. Each shot has a `.jpg` poster of the same name. Shots are 1772 × 524 H.264 without audio.
- `audio/*.mp3` is the launcher's music playlist, played in name order.
- `media.json` lists every file with its size and SHA-256, and the places to download it from. Each file is pinned to the commit that holds it: [jsDelivr](https://www.jsdelivr.com/) first, then `raw.githubusercontent.com`.

The launcher reads `media.json` from this repository's `main` branch when it starts. It downloads what it does not have yet into its local data folder and checks each file's SHA-256. It plays the files from there and removes files that are no longer listed. Until a shot has arrived, its panel shows the drawn art.

## Change the media

1. Add, replace or remove files under `panel/` or `audio/`. Names are lowercase letters, digits, `.`, `_` and `-`.
2. Commit and push the files.
3. Run `python make_manifest.py <that commit>`, then commit and push `media.json`.

Launchers pick the change up the next time they start. Only the changed files download again.
