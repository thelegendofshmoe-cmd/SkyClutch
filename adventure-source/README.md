# Lanternkin: The Borrowed Flame (the adventure)

A creature adventure: pixel people and creatures walking through a lit 3D world. `index.html`, `art.js` and `art2.js` are the whole game (see `files.json`). `art2.js` holds only the merged creatures, and the game starts without waiting for it.

## Change a picture yourself
Every person and creature is a PNG in `sheets/`. Draw over it, keep the size and the grid, then run `python3 build.py`. The build packs the pictures as WebP, which looks the same and is about half the size. It needs Pillow (`pip install pillow`).

- **People** (`hero1.png`, `elder.png`, ...): cells of 48 x 56, 8 across, 3 down. Rows: facing you, facing right (mirrored for left), facing away. Columns: stand, breathe, four walking steps, arm raised, hurt. Feet stand 5 pixels above the bottom of the cell.
- **Creatures** (`b_coalkin0.png` is form 1, `1` is form 2, `2` is form 3): cells of 56, 80 and 112 (an Elder is form 4, with cells of 160), also 8 across and 3 down. Columns: stand, breathe, step, step, draw back, strike, breath, hurt. Feet stand 5, 6 and 8 pixels above the bottom.
- **Fourth forms** (`b_coalkin5.png` and ten more): cells of 144, 8 across and 3 down, feet 10 pixels above the bottom. `python3 art/crowns.py sheets` draws them. Files ending in 3 and 4 don't exist for ordinary families: 3 means a merged creature, 4 an Elder.
- **Merged creatures** (`merged/m_coalkin_cairnip.png`, the two names in alphabetical order): like a form 3 creature. `python3 art/make.py sheets/merged pairs new` draws the ones that are missing.
- **Ground, walls and roofs** (`t_grass.png`, ...): 128 x 128 and must repeat at the edges.
- **Plants, windows, doors** are all on `flora.png`; `flora.json` says where each one is.
- 32 pixels are one step in the world. A pixel saved at 250 opacity (instead of 255) glows in the dark.

If you change a picture by hand, don't run the scripts in `art/` for that one again, because they draw it anew.

## The parts
- `src/rules.js` battle rules, plain data in and out. `src/battle.js` only shows what the rules say.
- `src/data.js` types and creatures. `src/life.js` weather, birds and footprints. `src/areas*.js` places. `src/story*.js` people, scenes and quests (7 the side stories, 8 the shore, 9 the Kiln, 10 the fair, 11 the chapter after the ending, 12 the Highwood). `src/ride.js` riding, `src/second.js` the second player on the same screen. `src/rooms.js`, `src/homes.js` house insides. `src/extras.js` the to-do page and friends' team codes. `src/elders.js` the Elders. `src/spots-data.js`, `src/spots.js` hidden spots, nests and gathering. `src/charms.js` the basket, charms and eggs. `src/days.js` days and nights, sunbeams, the small clock. `src/game.js` walking around. `src/render.js`, `src/view.js`, `src/map.js`, `src/props.js` the 3D world. `src/ui.js`, `src/menu.js` words and buttons.
- `art/` draws every sheet: `python3 art/make.py sheets [name]`, `python3 art/elders.py sheets [name]`, `python3 art/people.py sheets [name]`, `python3 art/tex.py sheets [name]`, `python3 art/spots.py sheets`.
- `test/`: `node test/rules.mjs` for the rules; `test/page.mjs` opens the built page; `test/look.mjs` takes a picture of a place; `test/reach.mjs <place>` checks that everything there can be walked to; `test/journey.mjs <chapter>` plays a whole chapter with the real buttons and hands its save to the next one. All but the first need `npm i gl jsdom @napi-rs/canvas` and run under `xvfb-run -a`.

`MODS=<folder with those three> sh release.sh "note"` builds, tests, and copies a version that works to `good/`.

Saves are under `skyclutch.adventure.v1`. The battle game's saves are never touched. A creature's id, a place's id and the types never change once released.

## How creatures grow, and their colours
- `GROW` in `src/data.js` holds the levels at which each family changes. One level: it goes from its first form (`st` 0) straight to its big one (`st` 2), and it's the strongest. Two levels: 0, 1, 2. Three levels: 0, 1, 2 and then 5, the fourth form, whose big breath is stronger. `stages(id)` lists a family's forms in order.
- A creature that somebody already has never goes back a form. An old middle form of a family that now grows once stays as it is, and goes on to the big form at its next change.
- `moon` in a creature is its colour: 1 moonlit, 2 dawnlit, 3 dusky, 4 snowy, 5 golden. The colours are made from the ordinary picture when they're needed (`moonlit` and `dyed` in `src/data.js`).
- `S.seen[id]` adds up what the player has had: 1 met, 2, 4, 8 and 512 for the forms, 16 to 256 for the colours. The battle screen, the Field book and the prizes in `src/colours.js` all read it.

## What a map holds, besides the story
Hidden spots, nests, things to gather, spots for two, campfires and landing places are **not** part of a map's drawing code. They're plain numbers in one list, `PLACES` in `src/spots-data.js`, one entry for each place id. `src/spots.js` reads the list, makes room in the ground and does the rest, so something new never means drawing a map again.

| In `PLACES[id]` | What it is | Fields |
|---|---|---|
| `door` | a hidden clearing in a hillside or a wood, with something in the way | `id`, `how`, `x, y, r` the clearing, `at` where you stand, `gift` |
| `isle` | an island in water, sky or fire. A friend carries you over | the same |
| `ledge` | high ground that nobody can walk to | `at` below, `to` above, `x, y` the chest |
| `stash` | something in the way, with a chest behind it, at the foot of a wall | `at` |
| `two` | a gate or chest for two heroes. `how` is `plates`, `hold` or `signs` | `at`, `plates`, `gift`, and `x, y, r` when there's a clearing |
| `nest` | where eggs turn up | `at`, and `sp` if the wild creatures there shouldn't decide |
| `pick` | berries `b0` to `b2` and stones `o0` to `o2` | `[kind, x, y]` |
| `camp` | a ring of stones to rest at. Also where the campfire talks happen | `[x, y]` |
| `land` | open ground, three steps across, kept free for a ship | `[x, y]` |

- **Skills.** `KIND` in `src/spots.js` says which types can clear what: ember burns thorns, stone and iron push boulders, star and shade see through mist, storm wakes gates, venom melts bars, tide and frost cross water, grove climbs, and gale or anybody who flies glides and climbs. Every family can do at least one, and a merged creature can do what both could.
- **Nobody gets stuck.** Nothing in `PLACES` stands on a road, blocks an exit or is needed for the story. Coming back from an island or a ledge never needs a creature. A saved hero who would be standing inside something new steps out beside it (`freeNear`).
- **The save** keeps only ids: `S.open["place.id"]` is 1 for open and 2 for emptied, `S.picked` and `S.nests` hold the number of battles won when something was taken (it grows back after 4, and 6), and `S.bag`, `S.charms`, `S.pats` and `S.eggs` are the basket. A charm that's worn is `ch` in the creature.
- **Two heroes.** `duoNow(place, spot, heroes, round)` takes where everybody stands and says what's open. It doesn't care whether the second hero is on the same screen or on another phone.
- **Check it** with `node test/spots.mjs`, which walks every place with everything shut and again with everything open.

### Later ideas, and why none of them needs a map change
- **Trading:** moves a creature record (its charm and colour are in the record) between two saves. It happens in a menu.
- **Tournaments:** battles in the arenas that are there, started by somebody who's already standing in a town. People are in `CAST`, not in the maps.
- **Photo mode:** moves the camera (`G.cam`) and hides the buttons.
- **Two phones:** sends each hero as `{ map, x, y, dir, mv, look }`, as in MULTIPLAYER.md. Doors for two use the list of heroes, and what's open belongs to each player's own save.
- **A ship:** lands on `land`. Islands of its own would be new places with new ids.
