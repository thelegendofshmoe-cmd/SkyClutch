# Skyclutch: The Borrowed Flame (the adventure)

A creature adventure: pixel people and creatures walking through a lit 3D world. `index.html` and `art.js` are the whole game (see `files.json`).

## Change a picture yourself
Every person and creature is a PNG in `sheets/`. Draw over it, keep the size and the grid, then run `python3 build.py`.

- **People** (`hero1.png`, `elder.png`, ...): cells of 48 x 56, 8 across, 3 down. Rows: facing you, facing right (mirrored for left), facing away. Columns: stand, breathe, four walking steps, arm raised, hurt. Feet stand 5 pixels above the bottom of the cell.
- **Creatures** (`b_coalkin0.png` is form 1, `1` is form 2, `2` is form 3): cells of 56, 80 and 112, also 8 across and 3 down. Columns: stand, breathe, step, step, draw back, strike, breath, hurt. Feet stand 5, 6 and 8 pixels above the bottom.
- **Ground, walls and roofs** (`t_grass.png`, ...): 128 x 128 and must repeat at the edges.
- **Plants, windows, doors** are all on `flora.png`; `flora.json` says where each one is.
- 32 pixels are one step in the world. A pixel saved at 250 opacity (instead of 255) glows in the dark.

If you change a picture by hand, don't run the scripts in `art/` for that one again, because they draw it anew.

## The parts
- `src/rules.js` battle rules, plain data in and out. `src/battle.js` only shows what the rules say.
- `src/data.js` types and creatures. `src/areas*.js` places. `src/story*.js` people, scenes and quests. `src/game.js` walking around. `src/render.js`, `src/view.js`, `src/map.js`, `src/props.js` the 3D world. `src/ui.js`, `src/menu.js` words and buttons.
- `art/` draws every sheet: `python3 art/make.py sheets [name]`, `python3 art/people.py sheets [name]`, `python3 art/tex.py sheets [name]`.
- `test/`: `node test/rules.mjs` for the rules; `test/page.mjs` opens the built page; `test/look.mjs` takes a picture of a place. The last two need `npm i gl jsdom @napi-rs/canvas` and run under `xvfb-run -a`.

Saves are under `skyclutch.adventure.v1`. The battle game's saves are never touched. A creature's id, a place's id and the types never change once released.
