<div align="center">

# 🎮 HTML5 Pixel Art Game Skill

**Turn a story idea into a playable pixel-art action game in a single HTML file.**

![License](https://img.shields.io/badge/license-Apache%202.0-blue)
![HTML5](https://img.shields.io/badge/game-HTML5%20Canvas-orange)
![Python](https://img.shields.io/badge/python-3.10%2B-yellow)

[English](#english) · [العربية](#العربية)

![Boss fight](docs/images/boss.png)

</div>

---

## English

**Pixel Game Studio** ([SKILL.md](SKILL.md)) is a skill for AI assistants that can run code. It interviews you, gives you ready image prompts (or draws simple art with code), cuts your sprite sheets, builds the game, and play-tests it with a bot.

### Screenshots

| Title screen | Level select |
|---|---|
| ![Title](docs/images/title.png) | ![Map](docs/images/map.png) |
| **Forest level** | **Graveyard level** |
| ![Forest](docs/images/level-forest.png) | ![Graveyard](docs/images/level-graveyard.png) |
| **Shop** | **Victory** |
| ![Shop](docs/images/shop.png) | ![Victory](docs/images/victory.png) |

The screenshots use AI-generated art made with the prompts in this repo. With no images at all you get code-drawn art:

<img src="docs/images/code-art.png" alt="Code-drawn art" width="480">

### Features
- Run, jump, attack, healing potion, optional double jump
- Enemy waves (`melee`, `fast`, `tank`) and a boss with three attacks
- 1 to 5 levels, each with its own background, weather and story line
- Shop upgrades, coins, three-star rating, best times, saved progress
- Touch buttons and keyboard controls
- English or Arabic menus
- Options for difficulty, hero stats, prices and your own music

### How it works
1. **Interview:** story, hero, enemies, boss, levels, title.
2. **Art:** your own generated images, code-drawn art, or a mix.
3. **Plan:** you approve it before anything is built.
4. **Build and test:** one `game.html`, checked by a bot.
5. **Polish:** you play it and ask for changes.

### Install
**Claude Code**
```bash
git clone https://github.com/mohamed7waleed2009-create/html5-pixel-art-game-skill ~/.claude/skills/pixel-game-studio
```

**Claude app:** use **Code → Download ZIP**, extract it, rename the folder to `pixel-game-studio`, zip that folder, and upload it in the Skills settings (availability depends on your plan and organization).

Then say:

```text
Use the pixel-game-studio skill. I want to make my own game.
```

### Build the example by hand
Run from the repository root:

```bash
pip install -r requirements.txt
mkdir -p ../my-game/art
cp examples/game.json ../my-game/
python scripts/build.py ../my-game
```

Open `../my-game/game.html`. Put your images in `../my-game/art/` (`hero.png`, `grunt.png`, `boss.png`, `bg_sheet.png`, `ui_kit.png`, `icons.png`) and build again. Prompts: [prompts.md](references/prompts.md).

Optional bot test:

```bash
pip install playwright && playwright install chromium
python scripts/playtest.py ../my-game/game.html ../my-game/shots
```

### Controls
| Key | Action |
|---|---|
| ← → | Move |
| ↑ | Jump |
| Space | Attack |
| H | Potion |
| P / Esc | Pause |

### Project structure
```text
.
├── SKILL.md              instructions the assistant follows
├── assets/engine.html    game engine
├── references/prompts.md image prompts
├── scripts/
│   ├── build.py          assembles the game
│   ├── cut.py            cuts sprite sheets and removes the background
│   ├── placeholders.py   code-drawn art
│   └── playtest.py       bot tester
├── examples/game.json    sample game config
├── docs/images/          README screenshots
└── requirements.txt
```

### Limits
- One genre: side-scrolling combat.
- Tested in headless Chromium, not yet on real phones.
- The `tank` enemy and the Arabic menus of this engine are not tested yet.
- Progress is stored in the player's browser. There is no online leaderboard.

---

## العربية

<div dir="rtl">

**حوّل فكرة قصتك إلى لعبة أكشن بيكسل آرت في ملف HTML واحد.**

مهارة `pixel-game-studio` مخصصة لمساعدات الذكاء الاصطناعي اللي تقدر تشغّل كود:

1. **تسألك** عن القصة والبطل والأعداء والزعيم والمراحل.
2. **تعطيك برومبتات** لتوليد الصور، أو ترسم بالكود.
3. **تعرض الخطة** وتنتظر موافقتك.
4. **تبني اللعبة** ويجربها لاعب آلي.
5. **تعدّل** حسب طلبك: الصعوبة، القفزة المزدوجة، المتجر، الموسيقى وغيرها.

**طريقة الاستخدام:** نزّل المستودع، وسمِّ المجلد `pixel-game-studio`، واضغطه كملف zip، وأضفه في إعدادات المهارات، ثم اكتب:

</div>

```text
Use the pixel-game-studio skill. I want to make my own game. Talk to me in Arabic.
```

---

## License
[Apache 2.0](LICENSE)
