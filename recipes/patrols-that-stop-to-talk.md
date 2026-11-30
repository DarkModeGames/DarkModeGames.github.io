# Patrols that walk a round and stop to talk

**Problem.** A town feels alive when its people walk about: a guard on his round, a lamplighter going lamp to lamp.
But a walker that keeps going while a player is reading what it said walks out of the conversation.

**Pattern.** A 1 second [Timer](/reference/entities.html#timer) calls `use_track` with the round's spots; each call
sends the actor on to its next spot once it has arrived, and the round loops. Before walking, the same tick looks for
the nearest player (`target_nearest_in_group`). If one is within talking distance it sets a short **hold** and stops
where it stands (`interrupt_self`). While the hold is above `0` the tick counts it down instead of walking, so the
patrol stays put while the player is close and walks on a couple of seconds after they leave.

For pace, give a walker a slow `speed` and an [AnimationSet](/reference/entities.html#animationset) whose `run` slot
holds its **walk** clip: monsters and townsfolk always play `run` when they move. A messenger who should run keeps
the normal run clip and full speed.

```yaml
Resource:
  holdResource:
    name: Holding
    default: 0
    min: '0'
    max: '3'
    reveal: 999999

Group:
  playersGroup:
    name: Adventurers
    color: '#5DA9E9'
  townsfolkGroup:
    name: Townsfolk
    color: '#C9A43B'

Condition:
  playerCloseCondition:
    left: '$distance_to_target+(1-$has_target)*9999'
    operator: '<='
    right: '96'
  holdingCondition:
    left: '$holdResource'
    operator: '>'
    right: '0'

Vector:
  gateVector:
    x: 120
    y: 40
  wellVector:
    x: 260
    y: 110
  chapelVector:
    x: 180
    y: 200

Parameter:
  holdParameter:
    key: resource
    value: holdResource
  holdValueParameter:
    key: value
    value: '2'
  oneExpressionParameter:
    key: expression
    value: '1'
  playersGroupParameter:
    key: group
    value: playersGroup
  roundStop0Parameter:
    key: '0'
    value: gateVector
  roundStop1Parameter:
    key: '1'
    value: wellVector
  roundStop2Parameter:
    key: '2'
    value: chapelVector

Action:
  watchTickAction:
    do: target_nearest_in_group
    parameters: [playersGroupParameter]
    then: watchPauseAction
  watchPauseAction:
    if: playerCloseCondition
    do: set_resource_self
    parameters: [holdParameter, holdValueParameter]
    then: watchStopAction
    else: watchWaitAction
  watchStopAction:
    do: interrupt_self
    parameters: []
  watchWaitAction:
    if: holdingCondition
    do: minus_resource_self
    parameters: [holdParameter, oneExpressionParameter]
    else: watchWalkAction
  watchWalkAction:
    do: use_track
    parameters: [roundStop0Parameter, roundStop1Parameter, roundStop2Parameter]

Timer:
  watchTickTimer:
    interval: '1'
    total: '0'
    action: watchTickAction

Animation:
  watchmanWalkAnimation:
    N: [0, 1, 2, 3]
    NE: [4, 5, 6, 7]
    E: [8, 9, 10, 11]
    SE: [12, 13, 14, 15]
    S: [16, 17, 18, 19]
    SW: [20, 21, 22, 23]
    W: [24, 25, 26, 27]
    NW: [28, 29, 30, 31]
  watchmanIdleAnimation:
    N: [0]
    NE: [4]
    E: [8]
    SE: [12]
    S: [16]
    SW: [20]
    W: [24]
    NW: [28]

AnimationSet:
  watchmanWalkerAnimationSet:
    animations: [watchmanIdleAnimation, watchmanWalkAnimation]
    idle: watchmanIdleAnimation
    walk: watchmanWalkAnimation
    run: watchmanWalkAnimation

Actor:
  watchmanActor:
    name: Watchman
    sprite: watchmanWalkerSprite
    group: townsfolkGroup
    speed: 0.55
    timers: [watchTickTimer]
```

The `watchmanWalkerSprite` is the watchman's normal sprite sheet with `animation_set: watchmanWalkerAnimationSet`.

**Entities used.** [`Action`](/reference/entities.html#action), [`Actor`](/reference/entities.html#actor), [`Animation`](/reference/entities.html#animation), [`AnimationSet`](/reference/entities.html#animationset), [`Condition`](/reference/entities.html#condition), [`Group`](/reference/entities.html#group), [`Parameter`](/reference/entities.html#parameter), [`Resource`](/reference/entities.html#resource), [`Timer`](/reference/entities.html#timer), [`Vector`](/reference/entities.html#vector)

**Gotchas.**

- `interrupt_self` clears the actor's target, so the next tick may see no player for a moment. A hold of `2` ticks
  covers that gap; a hold of `1` makes the patrol twitch.
- The `(1-$has_target)*9999` term pushes "no target" far out of range, so an empty search never counts as close.
- If your players start as a different body (a class-choosing [starter form](/recipes/starter-form.html) kept out of
  the players' group), search that group too, on alternate ticks.
- Don't stop a patrol by setting its speed to `0` with a renewed `temp_speed_self`: each renewal restores the speed
  it found, and overlapping ones leave the speed wrong.
- Put the round's spots on open ground, a little off walls and doors, so the walker can reach each one.
