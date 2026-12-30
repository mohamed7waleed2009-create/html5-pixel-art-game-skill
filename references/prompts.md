# Image prompts
Replace the {BRACES}. Ask the user to attach the hero sheet as a style reference for every prompt after the first, and to upload results at full size.

## Character sheet (hero, each enemy, boss)
```text
Create ONE sprite sheet for a 2D side-scrolling action game.
CHARACTER (identical in every frame): {DETAILED LOOK: body shape, outfit, colors, one weapon held in the same hand}. Do not use magenta or pink on the character.
STYLE: high-quality HD pixel art, crisp hard edges, clean dark outline, limited palette, light from the top right. No blur or soft gradients. Same style as the attached reference.
LAYOUT: square image, strict grid of 6 columns x 6 rows, 36 equal cells, one full pose per cell. Pure side view, facing RIGHT in every frame. Same scale in every cell. Feet on the same ground line in each row except airborne frames. Wide empty margins: nothing touches or crosses a cell edge. Frames read left to right.
BACKGROUND: flat solid #FF00FF magenta. No grid lines, text, numbers, shadows or floor.
ROW 1 IDLE: subtle breathing loop.
ROW 2 WALK: full cycle, legs clearly alternating, far leg darker.
ROW 3 RUN (boss: heavy charge): strong lean, long strides.
ROW 4 JUMP (boss: jump slam): crouch, take-off, rising, apex, falling, landing.
ROW 5 ATTACK: ready, weapon raised high, start of swing, full extension, follow-through, recovery. No slash effects.
ROW 6 HURT AND DEATH: flinch, stagger, to one knee, falling, hitting the ground, lying still.
```
If the tool breaks the grid: retry, or ask for more space between cells.

## Backgrounds (all levels in one image, up to 3)
```text
Create ONE square image containing {N} separate 2D side-scrolling game backgrounds, stacked vertically as equal wide horizontal strips, separated by a thin solid #FF00FF magenta line. HD pixel art matching the attached characters.
EVERY STRIP: pure side view, flat level ground in the bottom 10-20%, muted and darker than the characters, calm behind the fighting area. No characters, text or UI.
STRIP 1: {PLACE AND MOOD}. STRIP 2: {...}. STRIP 3: {...}.
```
For 4-5 levels, or for sharper pictures, ask for one 2:1 image per level (`bg1.png`, ...).

## UI kit
```text
Game UI kit in HD pixel art matching the attached game art, themed for {SETTING}. Flat solid #FF00FF magenta background, wide gaps, nothing touching, no text, letters or numbers. Exactly 13 pieces:
Top row: one tall ornate panel with empty center, one wide victory banner.
Second row: three wide buttons (red, green, grey), one square item slot.
Third row: one long empty health bar frame.
Bottom row: filled gold star, empty grey star, padlock, round level node, square pause button, gold crown.
```

## Icons
```text
16 game item icons in HD pixel art matching the attached game art, strict 4x4 grid on flat solid #FF00FF magenta, one centered icon per cell with wide margins, no text or frames. Row 1: gold coin, coin pile, closed chest, open chest. Row 2: red potion, big heart, sword, flaming sword. Row 3: wooden shield, golden shield, plate armor, winged boots. Row 4: left arrow, right arrow, up arrow, crossed swords. No magenta or pink in any icon.
```
