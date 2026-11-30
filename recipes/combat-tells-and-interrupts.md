# Combat tells and interruptible casts

**Problem.** If a monster's big hit and its spells land the moment they start, fights become "stand there and press
your rotation". Players should see the big ones coming and be able to do something about them: step away, block,
or cut a spell off.

**Pattern.** Both are a wind-up before the effect, built from a `wait` in the monster's action chain.

- **A tell** marks a heavy blow: the monster flares a [Particle](/reference/entities.html#particle) (a rune ring
  under its feet), waits 0.8 s, then lands the blow, but only if the target is still in reach. Stepping back counts
  as a dodge, and a timed [Block](/recipes/dodge-block-resist.html) meets it.
- **A cast** marks a spell: the monster flares a different ring, sets a `castingResource` to `1`, waits, and fires
  only if the mark is still `1`. A player's kick or silence sets the monster's `castingResource` back to `0`, so the
  spell fizzles with "Interrupted".

During either wind-up the monster's swing cooldown is held, so its AI doesn't start the same ability again on
every tick of the wait.

```yaml
Resource:
  healthResource:
    name: Health
    default: 100
    min: '0'
    max: '100'
  swingCooldownResource:
    name: Swing cooldown
    default: 0
    min: '0'
    max: '10'
    reveal: 999999
  castingResource:
    name: Casting
    default: 0
    min: '0'
    max: '1'
    reveal: 999999
  kickCooldownResource:
    name: Kick (cooldown)
    default: 0
    min: '0'
    max: '10'
    reveal: 1

Condition:
  stillInReachCondition:
    left: '$distance_to_target'
    operator: '<='
    right: '64'
  stillCastingCondition:
    left: '$castingResource'
    operator: '=='
    right: '1'
  kickReadyCondition:
    left: '$kickCooldownResource'
    operator: '=='
    right: '0'
  targetCastingCondition:
    left: '@castingResource'
    operator: '=='
    right: '1'

Parameter:
  healthParameter:
    key: resource
    value: healthResource
  swingCooldownParameter:
    key: resource
    value: swingCooldownResource
  castingParameter:
    key: resource
    value: castingResource
  kickCooldownParameter:
    key: resource
    value: kickCooldownResource
  holdValueParameter:
    key: value
    value: '2'
  swingValueParameter:
    key: value
    value: '3'
  oneValueParameter:
    key: value
    value: '1'
  zeroValueParameter:
    key: value
    value: '0'
  kickValueParameter:
    key: value
    value: '10'
  smashDamageParameter:
    key: expression
    value: '4d6'
  boltDamageParameter:
    key: expression
    value: '3d8'
  tellParticleParameter:
    key: particle
    value: tellRingParticle
  castParticleParameter:
    key: particle
    value: castRingParticle
  tellDurationParameter:
    key: duration
    value: '0.8'
  castDurationParameter:
    key: duration
    value: '1.5'
  missWordParameter:
    key: message
    value: Dodge
  interruptedWordParameter:
    key: message
    value: Interrupted
  greyParameter:
    key: color
    value: '#b8b2a6'
  publicParameter:
    key: audience
    value: public

Vector:
  ringSizeVector:
    x: 96
    y: 48

Particle:
  tellRingParticle:
    texture: /assets/tell_ring.png
    size: ringSizeVector
    frames: [0, 1, 2, 3]
    loop: true
  castRingParticle:
    texture: /assets/cast_ring.png
    size: ringSizeVector
    frames: [0, 1, 2, 3]
    loop: true

Action:
  # --- a tell: hold the swing, flare the ring, wait, then strike if still in reach ---
  smashAction:
    do: set_resource_self
    parameters: [swingCooldownParameter, holdValueParameter]
    then: smashRingAction
  smashRingAction:
    do: attach_particle_self
    parameters: [tellParticleParameter, tellDurationParameter]
    then: smashWaitAction
  smashWaitAction:
    do: wait
    time: 0.8
    parameters: []
    then: smashLandAction
  smashLandAction:
    if: stillInReachCondition
    do: minus_resource_target
    parameters: [healthParameter, smashDamageParameter]
    then: smashDoneAction
    else: smashMissedAction
  smashMissedAction:
    do: echo_target
    parameters: [missWordParameter, greyParameter, publicParameter]
    then: smashDoneAction
  smashDoneAction:
    do: set_resource_self
    parameters: [swingCooldownParameter, swingValueParameter]
  # --- a cast: hold the swing, flare, mark, wait, fire only if still marked ---
  boltAction:
    do: set_resource_self
    parameters: [swingCooldownParameter, holdValueParameter]
    then: boltRingAction
  boltRingAction:
    do: attach_particle_self
    parameters: [castParticleParameter, castDurationParameter]
    then: boltMarkAction
  boltMarkAction:
    do: set_resource_self
    parameters: [castingParameter, oneValueParameter]
    then: boltWaitAction
  boltWaitAction:
    do: wait
    time: 1.5
    parameters: []
    then: boltCheckAction
  boltCheckAction:
    if: stillCastingCondition
    do: set_resource_self
    parameters: [castingParameter, zeroValueParameter]
    then: boltFireAction
    else: boltFizzleAction
  boltFireAction:
    do: minus_resource_target
    parameters: [healthParameter, boltDamageParameter]
    then: smashDoneAction
  boltFizzleAction:
    do: echo_self
    parameters: [interruptedWordParameter, greyParameter, publicParameter]
    then: smashDoneAction
  # --- the player's Kick: clears a cast in progress ---
  kickAction:
    name: Kick
    time: 0.5
    if: kickReadyCondition
    do: set_resource_self
    parameters: [kickCooldownParameter, kickValueParameter]
    then: kickHitAction
  kickHitAction:
    if: targetCastingCondition
    do: set_resource_target
    parameters: [castingParameter, zeroValueParameter]

Skill:
  kickSkill:
    name: Kick
    description: Cut off a spell being cast. It fizzles.
    start: kickAction

Actor:
  heroActor:
    name: Hero
    sprite: heroSprite
    skills: [kickSkill]
  ogreActor:
    name: Ogre
    sprite: ogreSprite
```

The monster's AI picks `smashAction` or `boltAction` when its swing cooldown is `0` (see
[Monster AI](/recipes/mob-ai-strategy.html)). Held at `2` during the wind-up, it can't pick another.

**Entities used.** [`Action`](/reference/entities.html#action), [`Actor`](/reference/entities.html#actor), [`Condition`](/reference/entities.html#condition), [`Parameter`](/reference/entities.html#parameter), [`Particle`](/reference/entities.html#particle), [`Resource`](/reference/entities.html#resource), [`Skill`](/reference/entities.html#skill), [`Vector`](/reference/entities.html#vector)

**Gotchas.**

- Hold the swing **first**. Without it the AI sees the ability still ready during the `wait` and starts it again
  every tick: you get a dozen casts at once.
- Use two different looks: one ring for "a heavy blow is coming, move or block" and another for "a spell is coming,
  interrupt it". Players learn them in a fight or two.
- The reach check after a tell is what makes stepping away work. Keep it close to the blow's normal reach.
- `castingResource` is the monster's, so the Kick sets it with `set_resource_target`. Any skill can interrupt this
  way: a stun, a silence, a shield bash.
- 0.8 s for a tell and about 1.5 s for a cast leave time to react without dragging the fight. Make boss abilities a
  little slower and hit harder.
