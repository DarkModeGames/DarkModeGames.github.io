# Dodge, block and resist, with a timed Block skill

**Problem.** Fights feel flat when every blow lands. Players should sometimes dodge or block, stat-heavy characters
more often, and a well-timed defensive skill should beat a big hit outright, while a badly timed one costs them.

**Pattern.** Three chances live in [Measures](/reference/entities.html#measure) built from the defender's stats:
Dodge and Block for physical blows, Resist for spells (resisted spells land at half). The attacker's blow is a chain of
[Conditions](/reference/entities.html#condition) that roll `1d100` against the **target's** chance (`@`). The first
roll that passes ends the chain with a small grey word over the defender; if none pass, the damage lands.

An active **Block** skill opens a short window: it sets a `braceResource` to `1`, `wait`s one second, then sets it
back to `0`. A blow that arrives while the window is open rolls a much higher chance instead of the passive ones:

- **held:** no damage, a gold "Blocked!", the attacker's next swing is pushed back (it reels), and the defender gets
  a reward through a Trigger;
- **broken:** the blow lands, the defender is knocked back and stunned for a moment, and sees "Staggered!".

The window is short on purpose: the skill is a reaction to a visible wind-up (see
[Combat tells](/recipes/combat-tells-and-interrupts.html)), not a buff to keep up.

```yaml
Resource:
  healthResource:
    name: Health
    default: 100
    min: '0'
    max: '100'
  strengthResource:
    name: Strength
    default: 20
    min: '0'
    max: '100'
  dexterityResource:
    name: Dexterity
    default: 15
    min: '0'
    max: '100'
  wisdomResource:
    name: Wisdom
    default: 12
    min: '0'
    max: '100'
  rageResource:
    name: Rage
    default: 0
    min: '0'
    max: '100'
  swingCooldownResource:
    name: Swing cooldown
    default: 0
    min: '0'
    max: '10'
    reveal: 999999
  braceResource:
    name: Bracing
    default: 0
    min: '0'
    max: '1'
    reveal: 999999
  heldResource:
    name: Held a block
    default: 0
    min: '0'
    max: '1'
    reveal: 999999
  stunResource:
    name: Stunned
    default: 0
    min: '0'
    max: '5'
    reveal: 999999
  blockCooldownResource:
    name: Block (cooldown)
    default: 0
    min: '0'
    max: '6'
    reveal: 1

Measure:
  dodgeMeasure:
    name: Dodge
    description: Chance in percent that a blow misses you. One for every 3 Dexterity.
    expression: '$dexterityResource/3'
  blockMeasure:
    name: Block
    description: Chance in percent that you stop a blow. One for every 4 Strength.
    expression: '$strengthResource/4'
  resistMeasure:
    name: Resist
    description: Chance in percent that a spell lands at half. One for every 3 Wisdom.
    expression: '$wisdomResource/3'
  braceChanceMeasure:
    name: Held block chance
    expression: '60+$blockMeasure*2'

Condition:
  targetDodgesCondition:
    left: '1d100'
    operator: '<='
    right: '@dodgeMeasure'
  targetBlocksCondition:
    left: '1d100'
    operator: '<='
    right: '@blockMeasure'
  targetResistsCondition:
    left: '1d100'
    operator: '<='
    right: '@resistMeasure'
  targetBracedCondition:
    left: '@braceResource'
    operator: '>'
    right: '0'
  braceHoldsCondition:
    left: '1d100'
    operator: '<='
    right: '@braceChanceMeasure'
  heldDueCondition:
    left: '$heldResource'
    operator: '>'
    right: '0'
  notStunnedCondition:
    left: '$stunResource'
    operator: '=='
    right: '0'
  blockReadyCondition:
    left: '$blockCooldownResource'
    operator: '=='
    right: '0'

Parameter:
  healthParameter:
    key: resource
    value: healthResource
  rageParameter:
    key: resource
    value: rageResource
  swingCooldownParameter:
    key: resource
    value: swingCooldownResource
  braceParameter:
    key: resource
    value: braceResource
  heldParameter:
    key: resource
    value: heldResource
  stunParameter:
    key: resource
    value: stunResource
  blockCooldownParameter:
    key: resource
    value: blockCooldownResource
  clubDamageParameter:
    key: expression
    value: '2d6+4'
  hexDamageParameter:
    key: expression
    value: '3d6'
  hexHalfDamageParameter:
    key: expression
    value: '3d6/2'
  oneValueParameter:
    key: value
    value: '1'
  zeroValueParameter:
    key: value
    value: '0'
  twoValueParameter:
    key: value
    value: '2'
  sixValueParameter:
    key: value
    value: '6'
  oneExpressionParameter:
    key: expression
    value: '1'
  reelExpressionParameter:
    key: expression
    value: '2'
  tenExpressionParameter:
    key: expression
    value: '10'
  knockbackParameter:
    key: distance
    value: '48'
  rootSpeedParameter:
    key: speed
    value: '0.05'
  rootDurationParameter:
    key: duration
    value: '1.5'
  greyParameter:
    key: color
    value: '#b8b2a6'
  goldParameter:
    key: color
    value: '#ffd040'
  redParameter:
    key: color
    value: '#ff6a50'
  publicParameter:
    key: audience
    value: public
  privateParameter:
    key: audience
    value: private
  shortParameter:
    key: duration
    value: '0.9'
  longParameter:
    key: duration
    value: '1.4'
  dodgeWordParameter:
    key: message
    value: Dodge
  blockWordParameter:
    key: message
    value: Block
  resistWordParameter:
    key: message
    value: Resist
  blockedWordParameter:
    key: message
    value: Blocked!
  staggeredWordParameter:
    key: message
    value: Staggered!
  stunnedWordParameter:
    key: message
    value: Stunned

Action:
  # --- the monster's physical blow: an open window first, then dodge, then block, then the hit ---
  clubBlowAction:
    if: targetBracedCondition
    then: clubBraceAction
    else: clubDodgeAction
  clubDodgeAction:
    if: targetDodgesCondition
    do: echo_target
    parameters: [dodgeWordParameter, greyParameter, publicParameter, shortParameter]
    else: clubBlockAction
  clubBlockAction:
    if: targetBlocksCondition
    do: echo_target
    parameters: [blockWordParameter, greyParameter, publicParameter, shortParameter]
    else: clubHitAction
  clubHitAction:
    do: minus_resource_target
    parameters: [healthParameter, clubDamageParameter]
  # --- an open window: held, or broken ---
  clubBraceAction:
    if: braceHoldsCondition
    do: echo_target
    parameters: [blockedWordParameter, goldParameter, publicParameter, longParameter]
    then: blockHeldRewardAction
    else: clubBrokenAction
  blockHeldRewardAction:
    do: set_resource_target
    parameters: [heldParameter, oneValueParameter]
    then: blockHeldReelAction
  blockHeldReelAction:
    do: plus_resource_self
    parameters: [swingCooldownParameter, reelExpressionParameter]
  clubBrokenAction:
    do: minus_resource_target
    parameters: [healthParameter, clubDamageParameter]
    then: staggerPushAction
  staggerPushAction:
    do: push_target_away
    parameters: [knockbackParameter]
    then: staggerStunAction
  staggerStunAction:
    do: set_resource_target
    parameters: [stunParameter, twoValueParameter]
    then: staggerRootAction
  staggerRootAction:
    do: temp_speed_target
    parameters: [rootSpeedParameter, rootDurationParameter]
    then: staggerInterruptAction
  staggerInterruptAction:
    do: interrupt_target
    parameters: []
    then: staggerWordAction
  staggerWordAction:
    do: echo_target
    parameters: [staggeredWordParameter, redParameter, publicParameter, longParameter]
  # --- a spell: resist halves it ---
  hexBoltAction:
    if: targetResistsCondition
    do: minus_resource_target
    parameters: [healthParameter, hexHalfDamageParameter]
    then: hexResistWordAction
    else: hexHitAction
  hexResistWordAction:
    do: echo_target
    parameters: [resistWordParameter, greyParameter, publicParameter, shortParameter]
  hexHitAction:
    do: minus_resource_target
    parameters: [healthParameter, hexDamageParameter]
  # --- the player's Block skill: open the window for one second ---
  blockSkillAction:
    name: Block
    time: 0.5
    if: blockReadyCondition
    do: set_resource_self
    parameters: [blockCooldownParameter, sixValueParameter]
    then: blockOpenAction
  blockOpenAction:
    if: notStunnedCondition
    do: set_resource_self
    parameters: [braceParameter, oneValueParameter]
    then: blockWaitAction
    else: stunnedWordAction
  blockWaitAction:
    do: wait
    time: 1.0
    parameters: []
    then: blockCloseAction
  blockCloseAction:
    do: set_resource_self
    parameters: [braceParameter, zeroValueParameter]
  stunnedWordAction:
    do: echo_self
    parameters: [stunnedWordParameter, privateParameter]
  # --- the reward, paid by the defender's own Trigger ---
  blockRewardAction:
    if: heldDueCondition
    do: plus_resource_self
    parameters: [rageParameter, tenExpressionParameter]
    then: blockRewardDoneAction
  blockRewardDoneAction:
    do: set_resource_self
    parameters: [heldParameter, zeroValueParameter]
  # --- the player's 1 s tick ---
  playerTickAction:
    do: minus_resource_self
    parameters: [blockCooldownParameter, oneExpressionParameter]
    then: playerTickStunAction
  playerTickStunAction:
    do: minus_resource_self
    parameters: [stunParameter, oneExpressionParameter]

Trigger:
  blockRewardTrigger:
    resource: heldResource
    action: blockRewardAction

Timer:
  playerTickTimer:
    interval: '1'
    total: '0'
    action: playerTickAction

Skill:
  blockSkill:
    name: Block
    description: Get your shield up for one breath. A blow that lands while it is up is Blocked and you gain 10 Rage. Misjudge it and you are knocked back and stunned.
    start: blockSkillAction

Actor:
  heroActor:
    name: Hero
    sprite: heroSprite
    skills: [blockSkill]
    measures: [dodgeMeasure, blockMeasure, resistMeasure]
    triggers: [blockRewardTrigger]
    timers: [playerTickTimer]
```

The monster's AI calls `clubBlowAction` when its swing is ready (see [Monster AI](/recipes/mob-ai-strategy.html)),
and its caster cousin calls `hexBoltAction`.

**Entities used.** [`Action`](/reference/entities.html#action), [`Actor`](/reference/entities.html#actor), [`Condition`](/reference/entities.html#condition), [`Measure`](/reference/entities.html#measure), [`Parameter`](/reference/entities.html#parameter), [`Resource`](/reference/entities.html#resource), [`Skill`](/reference/entities.html#skill), [`Timer`](/reference/entities.html#timer), [`Trigger`](/reference/entities.html#trigger)

**Gotchas.**

- Roll against the **target**: `right: '@dodgeMeasure'`. The caller is the attacker, so `$dodgeMeasure` would roll
  the attacker's own chance.
- The reward runs on the defender's Trigger, not in the attacker's chain. In the chain the caller is the monster,
  so `plus_resource_self` there would give the monster the Rage.
- Every skill of the defender should check `notStunnedCondition`, or a stun only stops movement.
- Area blasts usually can't be blocked: roll only dodge (and an open window) for physical blasts, resist for magical
  ones.
- Monsters have no stats. Give each kind its own flat chances with bonus Resources set in its
  [spawn hook](/recipes/spawn-hook.html) (wolves dodge, shieldmen block, casters resist), and add them to the
  Measures.
- Use this sparingly with floating text: a small grey word for passive avoidance, a big coloured one only for the
  active skill, so the screen doesn't fill with words.
