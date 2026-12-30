# Skyclutch: what the merge module builds on

> The page is built twice from the same source: `index.html` for the web and `claude-page.html` for the Claude page (no install or offline parts). `6a-move.js` holds the save codes, `6b-app.js` the install button and updates.
>
> Version 2 notes (they win over the text below). Eleven types: ember, frost, grove, storm, tide, star, stone, iron, venom, gale, shade; each beats two (`EL[x].beats` is a list), star none. 21 families; new ones go at the END of `SP`. Never change the types of an existing pair or a family id, or saves break. Body plans: quad, wyv, serp, low, sky. Each species has `hit` (its body strike, see `HITS` in 5a-moves.js). `FEATURE` in 1-art.js draws the type feature from `els`, so merged dragons get both; `pal.of[type]` keeps each parent's colours. Movement: 5a-moves.js. Effects: 5b-effects.js.

The game is one HTML page drawn on a `<canvas>`. Plain scripts, no imports. `build.py` joins `src/1-art.js`, `src/2-data.js`, `fusion/fusion.js`, then the rest of `src/` into `index.html`, all in one scope. So the module can use every global below, and only uses them inside functions.

## What to deliver: `fusion/fusion.js`
One global and nothing else at top level:

```js
const FUSION = (() => { ...; return { canMerge, species, merge, ceremony, ceremonyTime }; })();
```

- `canMerge(a, b)` takes two owned dragons, returns `''` if fine or one short plain sentence saying why not. Both must be `st === 2` (final form), different owned dragons, neither already merged, and of different types.
- `species(idA, idB)` returns a species object (shape below) for that pair of families. Must be deterministic and the same for either order. The game caches it.
- `merge(a, b)` returns a new owned dragon (shape below), changing nothing. The game removes both parents and adds it, after a clear warning. Its `sp` is the two family ids sorted and joined with `+`, as in `brinelet+coalkin`. `st` is 3.
- `ceremony(g, w, h, t, a, b, d)` draws the merge scene on canvas context `g`, size `w` x `h` logical pixels (about 390 x 780, height varies), `t` in seconds from 0. `a`, `b` are the parents, `d` the new dragon. It draws the background too. The last frame should show the new dragon standing, because the game puts its name and stats in the bottom 34% of the screen after that. `ceremonyTime` is its length in seconds (4 to 6).
- No DOM, storage, sound, timers or listeners. The picking screen, buttons, sound and saving are mine.

## Types (`EL`)
`ember, frost, grove, storm, tide, star`. Ring: ember > frost > grove > storm > tide > ember. Star is neutral. Each has `name, beats, col, lite, sig, sigNote`.
`mult(attackType, defenderEls)` multiplies 1.5 (beats), .7 (beaten by) or 1 over the defender's one or two types.
A two-type dragon attacks with whichever of its types suits the target (`bestEl`), and its signature move gets both types' effects.

## Species (`SP`, `spOf(id)`)
```js
{ id, i /* index, also the pattern seed */, names: [form1, form2, form3], els: ['ember'] /* one or two */,
  plan: 'quad' | 'wyv' | 'serp', base: [hp, atk, def, spd] /* around [70, 15, 14, 12] */, rare: 0|1|2, about: 'one line',
  pal: { body, belly, pattern, wing, wing2, accent, horn, glow, eye }, // '#rrggbb'
  look: { horns, wings, tail, spikes, pattern, ... } }
```
A merged species needs one name in `names`, two `els` (no repeats), and a numeric `i` (say `100 + n`).

`look` choices: `horns` ram, candle, fins, whisk, antler, crown, bolt, swept, crystal. `wings` bat, fin, leaf, feather, none. `tail` spade, flame, fin, leaf, crystal, bolt, star. `spikes`, `mane`, `cheek`, `beard` leaf, flame, crystal, fin, plate, spike (or left out). `pattern` stripe, spot, saddle. Numbers: `bulk` .9 to 1.2, `snout` .9 to 1.08, `jaw` 0/1, `mask` 0/1, `wingSize`, `tailSize`, `spikeSize`, `headSize` around 1.
For merged dragons only: `look.twin` adds a second, lower pair of wings of that wing type, coloured `pal.twin` and `pal.twin2`; `pal.body2` colours the tail half and blends into `pal.body` at the chest.

## Owned dragon, as saved
```js
{ id: 'd12', sp: 'coalkin' | 'brinelet+coalkin', st: 0|1|2|3, lv: 1..40, xp: 0, spirit: 1..5, gild: 0|1 }
```
`id` for a merged one: leave `''`, the game sets it. `gild` recolours a dragon gold.

## Stats
`stats(d)` = `base * FORM[st] * (1 + .1 * (lv - 1)) * (1 + .03 * (spirit - 1))`, `FORM = [1, 1.22, 1.5, 1.85]`. Forms open at levels 8 and 18, cap 40.

## Drawing
`drawDragon(g, species, st, { t, mouth: 0..1, blink, faint, flap: -1..1, lean: -1..1, gild, lw })` draws at (0,0) = ground under the body, facing right, in units where form 1 is about 92 tall, form 2 about 155, form 3 and merged about 230 tall and 270 wide (wings add about 100 more above). Scale and flip with the context. Pen-and-ink outline (`INK`), warm flat colours.
Helpers: `mix(a,b,t)`, `alpha(hex,a)`, `spin(hex,deg)`, `lerp, clamp, ease, inOut, rng(seed), TAU`, `star(g,x,y,r,fill,lw,rot,n,inner)`, `shard(g,x,y,angle,len,w,fill,lw,type)`, `ink(g,width,color)`.

## Save
`localStorage['skyclutch.save.v1']` = `{ v: 1, dragons: [owned...], team: [id, id, id], book: {...}, ... }`. A merged dragon needs nothing extra, because its species is worked out from `sp`. So once shipped, `species()` for a pair must never change its types.

## Test without a browser
`@napi-rs/canvas` runs all of this in Node: join the files into one string with `;return {FUSION, SP, drawDragon}` and run it with `new Function`.
