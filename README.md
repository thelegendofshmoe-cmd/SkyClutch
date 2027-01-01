# Lanternkin

A creature adventure for your phone. Carry a borrowed flame through lantern-lit towns and wild roads, befriend creatures, battle in turns, watch them evolve, and merge two of them into something new. Their skills open hidden places, nests hold eggs, and charms help in battle. Talk by the campfire, choose a calling for your hero, and in time board a ship that flies. Pixel people and creatures walk through a lit 3D world.

## [Play Lanternkin](https://thelegendofshmoe-cmd.github.io/SkyClutch/)

## Put it on your phone

**Android:** open the link in Chrome, wait for the title screen, and tap **Install app** in the corner. If that button isn't there, open Chrome's menu and tap **Add to Home screen**.

**iPhone or iPad:** open the link in Safari, tap the Share button, then **Add to Home Screen**.

**Computer:** open the link in Chrome or Edge and click the install icon in the address bar.

The icon can take a few minutes to show up after you tap Install. Look for **Lanternkin** in your app list before you install again, or you may end up with two copies.

The first open downloads about 23 MB, so use Wi-Fi. After that it also plays with no connection. It looks for the newest version each time you open it, downloads only what changed, and never updates in the middle of a battle or a talk.

## Your saved game

The game saves by itself on the device you play on. Nothing is sent anywhere.

To carry a game to another phone or another copy of Lanternkin:

1. In the copy that has your game, open the menu, then **Settings**, and tap **Copy a save code**.
2. In the other copy, on the title screen, open **Settings**, tap **Load a save code**, paste it, and tap **Load this game**.

The code replaces the game that is already in that copy.

**Before you uninstall a copy,** copy a save code and keep it somewhere safe. If Android offers to clear the app's data too, leave that unticked, because that can erase your save.

## Two players

Two people can play on the same screen, with a second controller or by sharing a keyboard. The second lantern hangs in the smithy. Some hidden doors open only for two heroes, and the story never needs them. Playing on two phones is planned, see `MULTIPLAYER.md`.

## For builders

- `adventure/` is the playable adventure, and the main page is the same game. Its source and pictures are in `adventure-source/`, with their own README, including how to draw over a creature yourself.
- `python3 build.py` makes `index.html`, `sw.js`, `manifest.webmanifest` and the install, offline and update parts of `adventure/index.html`. Edit the sources, not those files.
- Each version is one commit ("Add the adventure, version 1", and so on), so an earlier one is easy to go back to.
- `node test/icons.mjs` redraws the app icons from the game's own art. `node test/worker.mjs` checks the offline copy, the updates and every address in the main page. Both need `npm install @napi-rs/canvas jsdom`.
- Old saves must keep loading. A creature's id, a place's id and the save's name never change once released.
- This repo is still called SkyClutch, the game's first name, so that the link, installed apps and saves keep working. For the same reason the saves keep `skyclutch` in their names.
- The first Skyclutch, a dragon battle game, is kept safe in `src/`, `fusion/` and `battle/`. It isn't part of the app and nothing links to it. The top of `build.py` says how to bring it back.

The fonts, Grenze Gotisch and Alegreya Sans, are under the SIL Open Font License (`src/fonts/LICENSE.txt`). All art and sound is made by the game's own code.
