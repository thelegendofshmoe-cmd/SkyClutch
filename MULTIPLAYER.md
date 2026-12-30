# Playing together: what the adventure must do from the start

For whoever builds `adventure/`. Nothing here asks for network code now. It says how to store and run things so that two players can be added later without a rebuild. **Must** items are cheap today and costly later.

## Where things stand
Since version 21 the adventure has a second player on the **same screen**, with a second controller or half of the keyboard. The second hero is plain data in `G.heroes`, `S.two` in the save says who it is, and `adventure-source/src/second.js` holds all of it. A friend on another phone would be one more entry in that list. Version 28 added friendly matches between the two players on that screen. A turn there is already two choices, one for each side, which is what a match between two phones needs. Nothing is sent over a network yet.

## What we are aiming for
Two people, each on their own phone, enter the same private code. They see each other walk around the same town and route. They can battle each other, battle side by side, and trade creatures. It has to be safe for younger players: private codes only, no list of players or rooms, no typed chat (a few fixed phrases and emotes), nobody can lose creatures or progress in a friendly battle.

## Must do now

### 1. Positions
- Every map has a fixed text id (`'town1'`) and never changes size or walls at random. If something is random, it comes from a seed stored in the map data.
- A character's place is plain data in map tiles, not pixels or camera units: `{ map: 'town1', x: 12.25, y: 7, dir: 's', mv: 1 }`. `dir` is `n e s w`, `mv` is 1 while walking.
- Heroes are drawn by one function that takes data, `drawHero({ look, map, x, y, dir, mv, t })`, not from a single global hero. A second hero must be able to stand in the scene today by adding one entry to the list of characters. Please try that once.
- The look is a small plain object of ids (`{ body: 2, hair: 5, coat: 'red' }`). No pictures or free text.
- A menu, a talk box or a battle never stops the clock for the rest of the world. Friends keep moving behind it.

### 2. Encounters
- Wild encounters belong to one player. They are rolled on that phone, and a friend nearby is not pulled in. The friend only sees "in a battle" over the other hero.
- Story flags, opened gates, picked-up items and beaten trainers belong to each player's own save. A friend is shown wherever they stand, even past a gate that is still closed for you.
- If wild creatures walk around visibly, each phone has its own.

### 3. Battles
The rules and the show are two separate parts. This is the most important item, because today's battle game mixes them and could not be shared without a rewrite.
- `startBattle({ kind, seed, sides })` returns a plain JSON `state`. `sides` is two lists of up to two active creatures, each with a bench. Today one per side is fine, but keep the list.
- `turn(state, choices)` returns `{ state, events }`. `choices` holds one choice for each active creature on **both** sides: `{ side, slot, do: 'move' | 'swap' | 'item' | 'tame' | 'run', ... }`. The computer's choice is made by a separate function and passed in the same way, so a friend can take its place.
- `events` is a list of plain objects the screen plays in order: `{ e: 'hit', from, to, move, amount, strong }`, `{ e: 'faint', who }`. The screen never works out a result itself.
- No `Math.random`, `Date`, timers, sound or drawing in the rules. Random numbers come from a small generator whose number is kept in `state`.
- Later, one phone runs `turn` and sends the `events` to the other, so tiny differences between phones can't matter.
- `kind: 'friend'` gives no lasting change: no XP loss, no items used up, everyone healed after.

### 4. Creatures and saves
- The save is its own key, `skyclutch.adventure.v1`, one JSON object with `v`, written in a single `setItem`. **Never read, write or clear `skyclutch.save.v1`** or `skyclutch.save.v1.before` (the battle game's). Other apps share this web address too, so every key starts with `skyclutch.` and nothing ever calls `localStorage.clear()`.
- At the first start, make `hid`, a random id for the player: `crypto.getRandomValues`, 16 letters. It never changes.
- Each creature is plain data with an id that is unique everywhere, not just on this phone: `{ uid: hid + '-' + n, sp: 'emberpup', st: 0, lv: 5, xp: 0, moves: [...], from: hid }`. A trade moves that record, and the `uid` is how a phone spots a copy it already has.
- Stats are worked out from the record, never stored. Species ids and move ids never change once released.
- One function, `cleanCreature(x)`, takes anything and returns a valid creature or null (known species, level in range, known moves for that species). The save loader uses it now. Later everything a friend sends goes through it.
- Keep an empty list `trades: []` in the save. A finished trade adds its id in the same `setItem` that swaps the creatures, so it can't happen twice.
- Save codes work like the battle game's (`src/6a-move.js`): `SKYA1.<base64>.<check>`, with the same "keep the old one" safety.
- Hero names: letters only, 12 at most, with a list of names to pick from first, so nobody needs to use a real one.

### 5. The page
- Relative addresses only, and `adventure/index.html` works on its own. It is the main page now, and `build.py` in the top folder adds the install, offline and update parts.
- Provide `window.SKY = { calm: () => true or false }`. It says whether the page may reload for an update (true on the title or while walking with nothing unsaved, false in battles, menus and trades).
- List every file it needs at runtime in `adventure/files.json` (`["index.html", "tiles.png"]`, paths inside `adventure/`), because the offline copy is made from it.

## How the network part will work (later)
Taken from Emberreach, where this already runs on Firebase's free plan:
- **Reused nearly as is:** `firebase-lite.js`, the bridge that turns Firebase into a "room" (`FireBridge.mkRoom`), sign-in without an account, private codes, removing a player when their phone drops off, sending only what changed at most five times a second, sliding a friend smoothly between updates, fixed phrases, and the two-sided trade check (both phones must agree on the exact same offer).
- **Not reused:** the shared live enemies (`Net`), because our battles take turns, and the free-text whispers and letters.
- **What each phone sends:** `{ v: 1, id: hid, n: name, lk: look, m: map, x, y, d: dir, mv, s: 'walk' | 'battle' | 'menu', e: [recent events] }`, under 1 KB.
- **New for Lanternkin:** a room has fixed seats, so the database itself refuses an extra player, and codes are longer than Emberreach's.

Order of building: see each other walk, phrases and emotes, friendly battle, trade, side by side battle.
