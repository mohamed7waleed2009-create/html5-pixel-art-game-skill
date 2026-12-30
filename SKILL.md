---
name: pixel-game-studio
description: Build a complete 2D side-scrolling pixel-art action game (hero, enemies, boss, levels, shop, coins, stars, menus) as one HTML file by interviewing the user, giving image prompts, and assembling the uploaded art. Use when someone wants to make a game like this.
license: Apache-2.0
compatibility: Needs code execution with Python 3.10+, Pillow, numpy and scipy (Playwright for the bot test).
---

# Pixel Game Studio

Guide a non-programmer from an idea to a finished, playable game in one HTML file. Talk in the user's language. In-game text is English unless they ask otherwise (`"lang": "en"` or `"ar"`).

The engine is a side-view action platformer: run, jump, attack, potion; enemy waves; a boss with hammer swing, charge and leaping slam; shop upgrades; stars; records. If the user wants a different genre, say so before starting.

## Stage 1 - Interview
Ask in small rounds (use the question tool if there is one). Offer a suggestion for each, and accept "you choose".
1. **Story**: setting, who the hero is, what went wrong, who the villain is.
2. **Hero**: look, outfit, colors, weapon.
3. **Enemies**: how many kinds (1-3 plus the boss) and how each behaves: `melee`, `fast`, `tank`. **Boss**: look and name.
4. **Levels**: how many (1-5), the place and mood of each, weather (`leaf`, `fog`, `ember`), difficulty.
5. **Feel**: difficulty, double jump, shop or no shop, anything special they imagine.
6. **Art source**: `custom` (they generate images from your prompts and upload them), `code` (you build now with code-drawn art, simpler looking), or `mixed` (code now, swap in images one at a time).
7. **Title** and language.

Then show a one-screen plan (story, cast, level table, art list) and get a yes before building.

## Stage 2 - Set up
Copy nothing into the skill folder. Make a project folder with `game.json` and `art/`. Write `game.json`:

```json
{"title":"Kingdom Guard","lang":"en",
 "hero":{"weapon":"sword","colors":{"accent":"#d9414e"}},
 "enemies":{"grunt":{"type":"melee"},"runner":{"type":"fast"},"boss":{"type":"boss","name":"Undead King"}},
 "levels":[
  {"name":"Sunset Forest","story":"The dead walk the old road.","fx":"leaf","waves":[[600,["grunt"]],[1300,["grunt","runner"]]]},
  {"name":"Throne Hall","story":"End his reign.","fx":"ember","w":2200,"waves":[[600,["runner","grunt"]],[1500,["boss"]]]}]}
```
Rules: the key `boss` is required and must appear in the last level. A wave is `[x_position, [enemy keys]]`; keep x between 500 and `w`-400. Optional per enemy: `hp`, `dmg`, `sp`, `s` (size), `art` (reuse another sheet's file name), `colors`, `weapon` (`sword`, `axe`, `hammer`). Optional per level: `g` (ground height in pixels of a 480-high screen, default 432), `par` (seconds for the third star). Color keys: skin, armor, shade, dark, accent, trim, leather.

## Customization
After the first build, ask what they want to change and offer these. Put them under `"options"` in `game.json`:

| Ask | Option (default) |
|---|---|
| easier / harder | `difficulty`: `easy`, `normal`, `hard` |
| hero stronger, faster, jumps higher | `hp` (100), `damage` (20), `speed` (1), `jump` (1) |
| double jump | `doubleJump` (false) |
| starting potions and coins | `potions` (1), `coins` (0) |
| cheaper shop, or no shop | `priceScale` (1), `shop` (true) |

Also: their own music as `art/music.mp3` (all levels) or `art/music1.mp3`, `music2.mp3`... (only audio they have the right to use; large files make a large game). Rename any menu text with `"strings": {"play": "Start"}`.

**Anything else** (new attack, flying enemy, pickups, platforms, a new screen): say you can try, edit a copy of `assets/engine.html` in the project, build with that copy, look at screenshots and run the bot. Add one feature at a time and keep the last working version. If `build.py` needs to use the copy, copy the whole skill folder into the project and edit there.

## Stage 3 - Art
Read `references/prompts.md`. Give **one prompt at a time**, filled in with their story, and wait for the upload. Order: hero, enemies, boss, backgrounds, UI kit, icons. Save each upload in `art/` under these names: `hero.png`, one file per enemy key (`grunt.png`, `boss.png`), `bg_sheet.png` (or `bg1.png`, `bg2.png`...), `ui_kit.png`, `icons.png`. Anything missing is drawn by code, so the game is always playable.

After every upload, build and **look at** `frames_preview.png` before moving on. If the cutter stops with an error, tell the user which row or piece failed and give the prompt again with the fix.

## Stage 4 - Build and test
```bash
pip install pillow numpy scipy   # playwright too, for the bot test
python <skill>/scripts/build.py PROJECT
python <skill>/scripts/playtest.py PROJECT/game.html PROJECT/shots
```
Look at the screenshots. Check: feet touch the ground (else set `g`), text fits, enemies face the hero, no magenta fringes. The bot should clear every level; if it loses, lower enemy `hp`/`dmg` or thin the waves. Send `game.html`.

## Stage 5 - Polish
Ask them to play on their phone, then tune from what they report. State plainly what was not tested: real phones, and whether the difficulty is fun for a person. The bot only proves the levels can be won.

## Rules
- Original characters only. If asked for a known game, film or cartoon character, offer an original one instead.
- Progress is saved in the player's browser only; an online leaderboard would need a server.
- To change gameplay the config can't express, edit a **copy** of `assets/engine.html` inside the project and test again.
