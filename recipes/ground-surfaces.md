# Ground that changes pace and footsteps

**Problem.** Snow should crunch underfoot. A bog should slow you down and leave you wet. A paved road should be
quicker than the moor around it.

**Pattern.** Give a [`Tile`](/reference/entities.html#tile) a `surface`: a
[`Surface`](/reference/entities.html#surface) says what kind of ground it is.

- `speed` multiplies the pace of every actor standing on it: `0.5` is half pace, `1.25` a quarter faster. The
  actor's own `speed` never changes, so slows and speed buffs still work on top of it.
- `walk_sound` and `run_sound` replace the footsteps of the actor's walk and run clips while it is on this ground.
  Off it, the clips' own sounds come back.
- `on_enter` runs each time an actor steps onto the ground, and `on_exit` each time it steps off. Both run on the
  actor itself (caller and target are the actor), like a Trigger.
- Where layers stack, the highest layer whose tile has a surface wins. A road drawn over the bog is road.
- Flying actors stand on no surface. Taking off counts as stepping off.

```yaml
Sound:
  snowStepSound:
    source: assets/sound.mp3
    loop: true
  bogWalkSound:
    source: assets/sound.mp3
    loop: true
  bogRunSound:
    source: assets/sound.mp3
    loop: true

Resource:
  wetResource:
    name: Wet
    default: 0
    min: '0'
    max: '1'
    reveal: 999999

Parameter:
  wetResourceParameter:
    key: resource
    value: wetResource
  onParameter:
    key: value
    value: '1'
  offParameter:
    key: value
    value: '0'

Action:
  getWetAction:
    do: set_resource_self
    parameters: [wetResourceParameter, onParameter]
  dryOffAction:
    do: set_resource_self
    parameters: [wetResourceParameter, offParameter]

Surface:
  snowSurface:
    name: Snow
    speed: 0.85
    walk_sound: snowStepSound
    run_sound: snowStepSound
  bogSurface:
    name: Bog
    speed: 0.5
    walk_sound: bogWalkSound
    run_sound: bogRunSound
    on_enter: getWetAction
    on_exit: dryOffAction
  roadSurface:
    name: Road
    speed: 1.25

Face:
  allFace:
    northeast: true
    east: true
    southeast: true
    southwest: true
    west: true
    northwest: true

Tile:
  grassTile:
    symbol: g
    index: 0
    navigation: allFace
  snowTile:
    symbol: s
    index: 1
    navigation: allFace
    surface: snowSurface
  bogTile:
    symbol: b
    index: 2
    navigation: allFace
    surface: bogSurface
  roadTile:
    symbol: r
    index: 3
    navigation: allFace
    surface: roadSurface
```

To ask "am I on slow ground?" in a Condition, read the built-in measure `surface_speed`. It is the Surface's
`speed`, or `1` on plain ground. Multiply it, because a Condition compares whole numbers:

```yaml
Condition:
  onSlowGroundCondition:
    left: '$surface_speed*100'
    operator: '<'
    right: '100'
```

**Entities used.** [`Action`](/reference/entities.html#action), [`Condition`](/reference/entities.html#condition), [`Face`](/reference/entities.html#face), [`Parameter`](/reference/entities.html#parameter), [`Resource`](/reference/entities.html#resource), [`Sound`](/reference/entities.html#sound), [`Surface`](/reference/entities.html#surface), [`Tile`](/reference/entities.html#tile)

**Gotchas.**

- Make footstep sounds `loop: true`. They play for as long as the actor walks or runs, and fade when it stops or
  steps onto other ground.
- An actor without a walk or run sound on its clips still gets the Surface's footsteps.
- Write `speed` with a decimal point: `1.0`, not `1`. A whole number fails validation, as for an Actor's `speed`.
- `on_enter` and `on_exit` run for every actor, monsters and props included. Put an `if` on the action to pick who
  it is for (for example, only actors with a player tag).
- `on_exit` runs before the next ground's `on_enter`, so stepping from bog onto road dries you off first.
- The pace changes the moment the actor's feet cross into a new cell. Paths don't avoid slow ground; walkers take
  the same route and just go slower.
