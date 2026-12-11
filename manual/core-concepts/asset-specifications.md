# Asset Specifications

Every image, sound and grid file a campaign uses, with the sizes and formats the engine expects. Use this page when you draw or export art. The guides linked from each section show the files in use.

## Quick table

| Asset | Field | Formats | Size and layout |
|---|---|---|---|
| Tile atlas | `TileSet.texture` | PNG, JPEG | A grid of **32 × 32** cells, read left to right, then top to bottom |
| Actor sprite sheet | `Sprite.texture` | PNG, JPEG | A grid of equal frames; the frame size is the Sprite's `size` Vector |
| Particle sheet | `Particle.texture` | PNG, JPEG | A grid of equal frames; the frame size is the Particle's `size` Vector |
| Overlay sheet | `Overlay.texture` | PNG, JPEG | A grid of equal frames, stretched over the whole screen (or tiled, with `tile: true`) |
| Floor picture | `Floor.texture` | PNG, JPEG | Any size, drawn under the tiles at a Vector |
| Parallax background | `Parallax.texture` | PNG, JPEG | Any size; repeats to fill the view, so make its edges meet |
| Icon | `icon` on Resource, Measure, Skill, Waypoint, Group, Tree, Talent, Actor, Quest, Slot, Stat | PNG, JPEG | Square. Shown at about **28 × 28** at interface scale 1; draw it at **32 × 32** or **64 × 64** |
| Sound | `Sound.source` | **MP3**, **Ogg Vorbis** | 44,100 Hz. `.wav` passes validation but does not play reliably |
| Layer grid | `Layer.source` | Plain text, **no extension needed** | One character per cell; the path **starts with `/`** |

Use **PNG with transparency** for anything that sits on the map: tiles, sprites, particles, icons. JPEG has no transparency, so it suits only full-frame pictures such as a parallax sky or a floor. The engine reads the file's bytes to tell PNG from JPEG, so the file name's extension only has to pass validation.

All paths are relative to the campaign's top folder: `assets/hero.png` is read from `<campaign>/assets/hero.png` in the archive. Validation checks that each file exists at exactly that path, and that its extension is allowed for the field (see [Validation](/manual/core-concepts/validation.html#phase-3-asset-checks)).

<a id="tiles"></a>
## Tiles: how a 32 × 32 picture becomes a cell

The map is a grid of **diamond cells, 32 px wide and 16 px tall** on screen. A tile's picture is a **32 × 32** cell of the TileSet's atlas. The engine draws that picture **centred on its cell, as a small cube**:

```
   x: 0        16        32
 y 0  .  .  .  /\  .  .  .      top half (y 0-16): the ROOF,
      .  .  /        \  .  .    a 32 x 16 diamond.
 y 8  .  <      NW | NE   >     This is the ground people walk on.
      .  |  \        /  |  .
 y 16 .  |  W   \/    E |  .    bottom half (y 8-32): the SIDES
      .  |      |       |  .    W / SW on the left, E / SE on the right,
 y 24 .   \ SW  |  SE  /   .    16 px tall: the cube's walls.
      .      \  |   /      .
 y 32 .  .  .  \/  .  .  .
```

- **The roof is the top half.** The diamond with corners at (16, 0), (32, 8), (16, 16) and (0, 8) is the cube's top. It is made of the two faces `northwest` and `northeast`.
- **The sides are below it.** `west`, `southwest`, `southeast` and `east` hang 16 px under the roof's edges.
- A [Face](/reference/entities.html#face) entity names which of these six faces are walkable (`navigation`), walls (`obstacle`) or a hard edge (`boundary`). Ordinary walkable ground is `northeast: true` and `northwest: true` in `navigation`.

**Flat ground:** paint only the roof diamond and leave the rest of the 32 × 32 cell transparent. Anything painted below the diamond draws over the cell beneath it on screen. That is right for a raised block or a ledge, and wrong for a floor.

**Raised blocks and cliffs:** paint the roof and the side faces. Mark the faces that should stop walkers as `obstacle`.

**Tall things don't go in tiles.** A cell's picture is only 32 px tall. Draw walls, trees, doors and buildings as their own actors so they sort in front of and behind walkers (see [Tall art as props](/recipes/tall-art-props.html)). Put an invisible `ghost` obstacle tile under each one if it should block movement.

**Larger ground art:** a 64 × 32 diamond covers a 2 × 2 block of cells. Cut it into four 32 × 32 tiles, each holding its own quarter of the diamond in its top half, and place the four symbols together in the grid.

### The atlas

- The atlas is a grid of 32 × 32 cells with no gaps. `TileSet.columns` is the image width ÷ 32.
- `Tile.index` counts cells left to right, then top to bottom, from 0.
- One map uses one TileSet. Several maps may share one.
- `Tile.symbol` is a single character. **Symbols are matched across the whole campaign**, so no two tiles in any TileSet may share one. Spaces, tabs and newlines are never symbols.

<a id="layer-grids"></a>
## Layer grids

A layer is a text file with one character per cell. Each character is matched to a tile's `symbol`; a space leaves the cell empty.

- **No extension is needed**, and grids are usually stored without one (`/maps/town/ground`). Validation skips the extension check for a file without one.
- **`Layer.source` must start with `/`.** The engine joins it to the campaign name as it is.
- The line number in the file is the cell's `x`, and the character's place on the line is its `y`, counted downward. [Build a map](/manual/guides/build-a-map.html#how-grid-characters-become-tile-positions) shows how cells map to world pixels.
- A map may stack several layers (ground, then a ghost layer of obstacles).

<a id="sprites"></a>
## Actor sprite sheets

- **One sheet, equal frames.** The engine cuts the sheet into frames of the Sprite's `size` (a Vector) and numbers them left to right, then top to bottom, from 0. A 512 px wide sheet of 64 px frames has 8 frames per row.
- **Eight directions.** Give every Animation frames for all of `N`, `NE`, `E`, `SE`, `S`, `SW`, `W` and `NW`. If your art has fewer directions, reuse frames: list the same frames for `NE` and `E`.
- **Speed.** Animations play at 5 frames a second × the Animation's `rate`.
- **Seat the feet with an Inset.** The Sprite's `margin` is an [Inset](/reference/entities.html#inset) of empty pixels around the art on each edge. `bottom` is the gap under the feet, so the feet stand on the ground; all four edges also set the clickable area. Without one, the art is taken to fill the whole frame.
- **Size.** Characters are commonly drawn in 64 × 64 frames, about two cells wide. Any frame size works.
- **Clips the engine looks for.** The AnimationSet names the `idle`, walking and running clips. An action's `animation` must name a clip of that actor's own set, or the actor plays idle instead.

See [Visuals: sprites and animations](/manual/guides/visuals-sprites-animations.html).

<a id="icons"></a>
## Icons

- Square PNG with a transparent background.
- Draw at 32 × 32 or 64 × 64. The interface shows icons at about 28 × 28, scaled up with the interface scale, so 64 × 64 stays sharp on large screens.
- An icon that is missing or can't be read shows a "?" placeholder instead of failing the load.
- A Resource with a `color` draws a border of that colour around its icon, so leave a pixel or two of margin.

<a id="sounds"></a>
## Sounds

- **MP3 or Ogg Vorbis, at 44,100 Hz.** Other sample rates play at the wrong pitch.
- `.wav` passes validation but does not play reliably. Convert it first, for example `ffmpeg -i in.wav -ar 44100 out.mp3`.
- Mono is fine for effects. Sounds placed in the world fade out over the Sound's `reach` (2,000 px by default).
- Map music and ambience loop with `loop: true`. Trim silence at the ends, or you'll hear a gap at each loop.

See [Audio and backgrounds](/manual/guides/audio-and-backgrounds.html).

## Backgrounds, floors and effects

- **Parallax:** a picture behind the whole map that scrolls slower than the world. It repeats in both directions, so make it seamless.
- **Floor:** one picture drawn under the tiles at a Vector, for painted ground that doesn't fit the tile grid.
- **Overlay:** a full-screen animated sheet (rain, fog) between the world and the interface, stretched to the screen or tiled.
- **Particle:** a small animated sheet attached to one actor (a glow, sparks). It uses the same frame layout as a sprite.

See [Backgrounds and floors](/recipes/backgrounds-and-floors.html) and [Screen effects and particles](/manual/guides/effects-overlays-particles.html).

## Licences and credits

Record where every asset came from and its licence in your campaign. The [campaign credits recipe](/recipes/campaign-credits.html) shows them in game.

## See also

- [Campaign structure](/manual/core-concepts/campaign-structure.html)
- [Campaign architecture](/manual/core-concepts/campaign-architecture.html)
- [Build a map](/manual/guides/build-a-map.html)
- [Entity reference](/reference/entities.html)
