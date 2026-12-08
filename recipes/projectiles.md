# An arrow that always reaches its target

> For a missile that flies straight and hits whatever is in its way, use
> [`shoot_projectile`](/recipes/skill-shots.html): it needs far less data. This recipe is for a shot that is already
> decided, where the arrow is only there to be seen: it follows a moving target and never hits anyone else.

**Problem.** An archer's shot or a fire bolt should be seen crossing the gap, not just a number appearing on the
target.

**Pattern.** The missile is a small [Actor](/reference/entities.html#actor) of its own: very fast, `targetable: false`,
no `base` (so no area effect ever touches it). The shooter spawns it at itself with `spawn_actor_at_self`, which makes
the shooter its master. On its first frame a [spawn hook](/recipes/spawn-hook.html) gives it the master's target
(`target_master_target`). Its [Strategy](/reference/entities.html#strategy) then flies at that target every tick and
despawns on arrival, or at once if the target is gone. A 3 second [Timer](/reference/entities.html#timer) despawns it
whatever happens.

The missile is only the **look** of the shot. The shooter's own chain lands the damage a moment later (a `wait`
about as long as the flight), so defence rolls, threat and kill credit all stay with the shooter.

```yaml
Resource:
  healthResource:
    name: Health
    default: 40
    min: '0'
    max: '40'
  spawnedResource:
    name: Spawned
    default: 0
    min: '0'
    max: '1'
    reveal: 999999

Condition:
  unspawnedCondition:
    left: '$spawnedResource'
    operator: '=='
    right: '0'
  hasTargetCondition:
    left: '$has_target'
    operator: '=='
    right: '1'
  arrivedCondition:
    left: '$distance_to_target'
    operator: '<='
    right: '32'
  neverCondition:
    left: '0'
    operator: '=='
    right: '1'

Parameter:
  spawnedParameter:
    key: resource
    value: spawnedResource
  healthParameter:
    key: resource
    value: healthResource
  oneValueParameter:
    key: value
    value: '1'
  arrowActorParameter:
    key: actor
    value: arrowActor
  arrowDamageParameter:
    key: expression
    value: '1d8+2'

Action:
  # --- the archer's shot: loose the arrow, then land the blow as it arrives ---
  archerShootAction:
    name: Shoot
    time: 0.6
    do: spawn_actor_at_self
    parameters: [arrowActorParameter]
    then: archerFlightAction
  archerFlightAction:
    do: wait
    time: 0.35
    parameters: []
    then: archerHitAction
  archerHitAction:
    do: minus_resource_target
    parameters: [healthParameter, arrowDamageParameter]
  # --- the arrow: take the archer's target on the first frame ---
  arrowSpawnAction:
    if: unspawnedCondition
    do: target_master_target
    parameters: []
    then: arrowMarkSpawnedAction
  arrowMarkSpawnedAction:
    do: set_resource_self
    parameters: [spawnedParameter, oneValueParameter]
  # --- every tick: fly, arrive, or vanish ---
  arrowSeekAction:
    if: hasTargetCondition
    then: arrowFlyAction
    else: arrowGoneAction
  arrowFlyAction:
    if: arrivedCondition
    then: arrowGoneAction
    else: arrowMoveAction
  arrowMoveAction:
    do: move_to_target
    parameters: []
  arrowGoneAction:
    do: despawn_self
    parameters: []

Behavior:
  arrowFlyBehavior:
    goals: [neverCondition]
    action: arrowSeekAction

Strategy:
  arrowStrategy:
    behaviors: [arrowFlyBehavior]

Trigger:
  arrowSpawnTrigger:
    resource: spawnedResource
    action: arrowSpawnAction

Timer:
  arrowLifeTimer:
    interval: '3'
    total: '1'
    action: arrowGoneAction

Skill:
  shootSkill:
    name: Shoot
    description: Loose an arrow at your target.
    start: archerShootAction

Actor:
  archerActor:
    name: Archer
    sprite: heroSprite
    skills: [shootSkill]
  arrowActor:
    name: Arrow
    sprite: arrowSprite
    speed: 8.0
    base: 0
    perception: 16
    salience: 16
    targetable: false
    strategy: arrowStrategy
    triggers: [arrowSpawnTrigger]
    timers: [arrowLifeTimer]
```

**Entities used.** [`Action`](/reference/entities.html#action), [`Actor`](/reference/entities.html#actor), [`Behavior`](/reference/entities.html#behavior), [`Condition`](/reference/entities.html#condition), [`Parameter`](/reference/entities.html#parameter), [`Resource`](/reference/entities.html#resource), [`Skill`](/reference/entities.html#skill), [`Strategy`](/reference/entities.html#strategy), [`Timer`](/reference/entities.html#timer), [`Trigger`](/reference/entities.html#trigger)

**Gotchas.**

- Draw the missile once per heading: an [Animation](/reference/entities.html#animation) has all 8 directions, so
  rotate the arrow art for each row of the sheet and it always points the way it flies. Lift it with the Sprite's
  `margin` so it flies at chest height, not along the ground.
- `speed` is a multiplier of the normal walking pace: `8.0` crosses a 260 px shot in under half a second. Match the
  shooter's `wait` to that.
- Keep `base: 0` and `targetable: false`, or the arrow can be clicked, tab-targeted and hit by area spells.
- The life Timer matters: a target that runs off the map, or a shooter that dies mid-flight, would otherwise leave
  the arrow hanging in the air.
- Strategies run on the host only, which is what you want: clients just see the arrow move.
