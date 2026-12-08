# Your First Campaign

This page builds the smallest campaign worth looking at: one character standing on a patch of grass, which you can walk around. It takes three YAML files, one text file and two images. Copy every block as it is and it will load.

You can also [download the finished campaign](/assets/examples/mycampaign.zip) and compare.

## Introduction

A [campaign](/manual/getting-started/glossary.html#terms) is a complete game definition written as data. You describe characters, maps, and rules in YAML files, package them as a `.zip`, and the Isometry binary loads them. No code changes are needed to make a game.

By the end of this page you will know the shape every entity file shares, the one entity a campaign cannot do without, and the loop you repeat from now on: edit, zip, validate, play.

> Tip: on a Mac you can do all of this in a visual editor instead. See [The Isometry Editor](/manual/getting-started/isometry-editor.html). It is still worth doing this page once by hand: the editor edits these same files.

## Prerequisites

- Follow [Install and run](/manual/getting-started/install-and-run.html) so the engine is downloaded and runs.

## Make the folder

Make a folder named `mycampaign`. Inside it make two more folders, `assets` and `maps`. Download these two images into `assets`:

- [ground.png](/assets/tutorial/ground.png): two ground tiles side by side. This page uses the first, grass.
- [hero.png](/assets/tutorial/hero.png): the hero, two frames. This page uses the first.

When you finish, the folder looks like this:

```text
mycampaign/
  main.yaml
  hero.yaml
  map.yaml
  assets/ground.png
  assets/hero.png
  maps/floor
```

## The entity file shape

Every file has the same nesting: a **type** name, then one or more **[entity keys](/manual/getting-started/glossary.html#terms)**, then the **fields** of each entity. An [entity](/manual/getting-started/glossary.html#terms) is a pure-data record. There are {{ entity_count }} entity types, and they hold data only.

`main.yaml`:

```yaml
Main:
  myMain:
    actor: heroActor
    map: meadowMap
```

Read this as: a [`Main`](/reference/entities.html#main) entity, keyed `myMain`, with two fields. `heroActor` and `meadowMap` are **[KeyRefs](/manual/getting-started/glossary.html#terms)**: the keys of other entities, which you write next. A key must be unique in the whole campaign, even between types.

Every campaign must contain **exactly one** Main. It says where the game starts:

| Field | Points to |
| --- | --- |
| `map` | the starting [Map](/reference/entities.html#map) (required) |
| `actor` | the [Actor](/reference/entities.html#actor) the player controls (optional: without one the player is an invisible [null actor](/manual/core-concepts/campaign-structure.html#the-main-entity)) |

> Note: one file may hold several entities of different types, and you may name and split files as you like. The engine reads every `.yaml` file in the campaign and merges them.

## Actor: a character in the world

An [Actor](/manual/getting-started/glossary.html#terms) is a character, played by a person or by the computer. To be seen it needs a [`Sprite`](/reference/entities.html#sprite): an image, the size of one frame, and the [`Animation`](/reference/entities.html#animation) to show in each state.

`hero.yaml`:

```yaml
Actor:
  heroActor:
    name: Hero
    sprite: heroSprite
    base: 8
    speed: 1.0
    perception: 250
    salience: 40
Sprite:
  heroSprite:
    texture: /assets/hero.png
    size: heroFrameSize
    margin: heroMargin
    animation_set: heroAnimSet
Vector:
  heroFrameSize:
    x: 32
    y: 32
Inset:
  heroMargin:
    top: 3
    right: 10
    bottom: 0
    left: 10
AnimationSet:
  heroAnimSet:
    name: Hero
    animations: [standAnim]
    idle: standAnim
Animation:
  standAnim:
    N: [0]
    NE: [0]
    E: [0]
    SE: [0]
    S: [0]
    SW: [0]
    W: [0]
    NW: [0]
```

- `base` is the actor's footprint, in pixels.
- `speed` is a multiplier: `1.0` is normal pace.
- `perception` is how far the actor sees, in pixels.
- `salience` is how far away others notice it, in pixels. At `0` the actor is never drawn.
- `margin` is the empty space around the art inside its frame, in pixels. It puts the feet on the ground and makes the character clickable, so always set it.
- An Animation lists frame numbers for all eight compass directions. `[0]` is the first frame, held still.

> Warning: `speed` is a Float field, so it needs a decimal point. Write `1.0`, not `1`.

## Map: where play happens

A [Map](/manual/getting-started/glossary.html#terms) is drawn from tiles. This one has a single tile, grass, and one layer.

`map.yaml`:

```yaml
Map:
  meadowMap:
    name: Meadow
    tilemap: meadowTileMap
    spawn: meadowSpawn
Vector:
  meadowSpawn:
    x: 112
    y: 0
TileMap:
  meadowTileMap:
    tileset: meadowTileSet
    layers: [floorLayer]
Layer:
  floorLayer:
    source: /maps/floor
    ysort: false
TileSet:
  meadowTileSet:
    columns: 2
    texture: /assets/ground.png
    tiles: [grassTile]
Tile:
  grassTile:
    symbol: G
    index: 0
    navigation: topFace
Face:
  topFace:
    northeast: true
    northwest: true
```

- `spawn` is where the player appears. It points to a [`Vector`](/reference/entities.html#vector), a position in world pixels.
- The layer's `source` is a plain text file. Each character in it is one tile's `symbol`.
- `navigation` is the part of the tile you can walk on: its top.

Make the layer file in the `maps` folder. Its name is `floor`, **with no extension** (not `floor.txt`).

`maps/floor`, seven lines of grass:

```
GGGGGGG
GGGGGGG
GGGGGGG
GGGGGGG
GGGGGGG
GGGGGGG
GGGGGGG
```

## Package the campaign

Isometry loads a campaign from a `.zip` whose single root folder is named after the campaign. From the folder that **contains** `mycampaign`:

```bash
zip -r mycampaign.zip mycampaign -x "*.DS_Store"
```

On Windows, right-click the `mycampaign` folder and choose **Compress to ZIP file**. Keep the name `mycampaign.zip`.

## Validate it

```bash
isometry --validate=mycampaign.zip
```

It prints `Campaign validation passed`. If it finds a mistake it names the entity and the field, for example:

```text
[KEYREF_UNRESOLVED] Actor.heroActor: sprite - KeyRef 'heroSprite' does not exist in campaign
```

That one means `heroActor` points to `heroSprite`, but no entity has that key: a missing file, or a typo. See [Validation](/manual/core-concepts/validation.html) for the rest.

## Play it

Put `mycampaign.zip` in the `campaigns` folder next to the engine (see [Where files go](/manual/getting-started/install-and-run.html#where-files-go)), then host a game:

```bash
isometry --campaign=mycampaign --network=host --port=5000 --username=me --secret=me
```

You are standing on the grass. Walk with **W A S D** or by right-clicking the ground.

> Tip: the engine only ever reads the zip. After **every** edit, zip again. Make a small script that zips, validates and starts the game; you will run it hundreds of times.

## Try a change

Open `hero.yaml`, set `speed` to `2.0`, zip, and play again. Then give `maps/floor` more lines. You are making a campaign.

## Where next

- [Build the demo](/manual/tutorial/build-the-demo.html): walls, skills, and a guard who fights you.
- [Build a small RPG](/manual/tutorial/build-a-small-rpg.html): death, levels, loot, a shop and a quest.
- [Entities and KeyRefs](/manual/core-concepts/entities-and-keyrefs.html): how references resolve.
- [Create an actor](/manual/guides/create-an-actor.html) and [Build a map](/manual/guides/build-a-map.html): every field.
