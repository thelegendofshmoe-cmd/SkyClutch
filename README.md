# Skyclutch

A dragon collecting game for your phone. Hatch an egg, tame wild dragons, battle across six lands, evolve each dragon through three forms, and merge two final forms into one dragon with both types.

## [Open Skyclutch](https://thelegendofshmoe-cmd.github.io/SkyClutch/)

## [Try the adventure](https://thelegendofshmoe-cmd.github.io/SkyClutch/adventure/)

**Skyclutch: The Borrowed Flame** is an early version of a creature adventure: pixel people and creatures walking through a lit 3D world. It keeps its own save, so it never touches your dragons in the battle game. Two people can play it on the same screen, with a second controller or by sharing a keyboard.

## Put it on your phone

**Android:** open the link in Chrome and tap **Install app** on the title screen. If that button isn't there, open Chrome's menu and tap **Add to Home screen**.

**iPhone or iPad:** open the link in Safari, tap the Share button, then **Add to Home Screen**.

**Computer:** open the link in Chrome or Edge and click the install icon in the address bar.

After the first open it also plays with no connection. It looks for the newest version each time you open it, and it never updates in the middle of a battle.

## Your saved game

The game saves by itself on the device you play on. Nothing is sent anywhere.

To carry a game to another phone or another copy of Skyclutch:

1. In the copy that has your dragons, tap **Move a saved game**, then **Copy my code**.
2. In the other copy, tap **Move a saved game**, paste the code, and tap **Load this game**.

The button is on the title screen and in Settings (the gear on the map). If you load a code over a game you already had, **Bring back the game I had before** undoes it.

## For builders

- `src/` and `fusion/` hold the game: plain JavaScript drawn on a canvas, no libraries. `CONTRACT.md` explains how the pieces fit.
- `python3 build.py` makes `index.html`, `battle/index.html`, `sw.js` and `manifest.webmanifest`. Edit the files in `src/`, not those four.
- The battle game's lasting address is `battle/`. The main page is a copy of it for now, so another game can become the main page later (see the top of `build.py`). `MULTIPLAYER.md` is the plan for playing together.
- `adventure/` is the playable adventure. Its source and pictures are in `adventure-source/`, with their own README. `python3 build.py release` adds the offline and update parts. Each version is one commit ("Add the adventure, version 1", and so on), so an earlier one is easy to go back to.
- `node test/icons.mjs` redraws the app icons from the game's own dragon art.
- Tests need `npm install jsdom @napi-rs/canvas`. Then run `node test/move_save.mjs`, `node test/worker.mjs`, `node test/old_saves.mjs`, `node test/merge.mjs`, `node test/saves.mjs`, or `node test/play_through.mjs 1 0 60` to watch it play itself.
- Old saves must keep loading. Never change a dragon family's id, the types of a merged pair, or the save's name. New families go at the end of the list.

The fonts, Grenze Gotisch and Alegreya Sans, are under the SIL Open Font License (`src/fonts/LICENSE.txt`). All art and sound is made by the game's own code.
