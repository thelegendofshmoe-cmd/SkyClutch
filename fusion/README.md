# Merging two dragons

`fusion.js` follows `../CONTRACT.md`. `build.py` joins it after `src/2-data.js`. It has one global, `FUSION`, and touches no page, storage or sound.

## Rules
- Both dragons must be in their final form and of different types. A merged dragon can't merge again.
- Both parents are used up, so show a warning that names both dragons before calling `merge`.
- The order doesn't matter: the same two families always make the same dragon.
- The new dragon keeps the higher level, the higher spirit, and is golden if either parent was. XP toward the next level starts at 0.
- It is never weaker than either parent in any stat (three quarters of the better parent's base, one quarter of the other's, then the game's merged-form bonus).
- One parent gives the body, head and main wings. The other gives the tail half, markings, eyes and a second pair of wings.

## Plugging it in
1. While picking: `const why = FUSION.canMerge(a, b)`. If it isn't `''`, show it and keep the Merge button off.
2. For the preview: `const d = FUSION.merge(a, b)`, then `drawDragon(g, spOf(d.sp), 3, { t, gild: d.gild })` and `stats(d)`.
3. After the player says yes: give `d` an id, take both parents out of `dragons` and `team`, add `d`, save, then play `FUSION.ceremony(g, w, h, t, a, b, d)` until `t` reaches `FUSION.ceremonyTime`. Saving first means closing the app mid-scene loses nothing.

## Extra fields on a merged species, free to use
- `blend`: the name of the mixed type, such as `Steam`. Good as a label beside the two types.
- `move`: a name for its signature move, such as `Boiling Surge`, if you want it to replace `EL[...].sig`.
- `about`: one line for the dragon book.
