# html5-pixel-art-game-skill
An AI-powered skill for creating, customizing, and expanding HTML5 pixel art games through natural language instructions.


A skill that turns an idea into a 2D pixel-art side-scrolling action game in a single HTML file.
It interviews you, gives you image prompts (or draws simple art with code), then builds and bot-tests the game.

## Contents
- `pixel-game-studio/SKILL.md` - the steps the assistant follows
- `pixel-game-studio/assets/engine.html` - the game engine
- `pixel-game-studio/references/prompts.md` - image prompts
- `pixel-game-studio/scripts/` - art cutter, builder, code-drawn art, play-test bot

## Requirements
An assistant that can run code, with Python, Pillow, numpy and scipy (Playwright for the bot test).

## Use
Zip the `pixel-game-studio` folder and add it as a skill, then say: "Use the pixel-game-studio skill. I want to make my own game."
