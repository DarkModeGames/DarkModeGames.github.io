# Skill shots: a bolt, a blast and a blink

**Problem.** You want skills that go where the player aims: a bolt that can hit whatever is in its way, a blast that
lands on a patch of ground, a blink that carries the player across the room.

**Pattern.** Three actions aim for you:

| Action | What it does |
|---|---|
| [`shoot_projectile`](/reference/actions.html#shoot_projectile) | A missile flies straight. It runs your action on the first actor it meets. |
| [`area_of_effect_at_aim`](/reference/actions.html#area_of_effect_at_aim) | A circle on the ground. It runs your action on everyone inside. |
| [`teleport_to_aim`](/reference/actions.html#teleport_to_aim) | The caller jumps there. |

They all aim the same way. **With a target**, they go at the target: the bolt flies toward it, the blast lands on it,
the blink stops just beside it. If it is further than `range`, they go as far as `range` allows. **With no target**,
they go the full `range` in the direction the player faces. So one skill works for someone who targets and for someone
who aims.

{% raw %}
```yaml
Resource:
  healthResource:
    name: Health
    default: 60
    min: '0'
    max: '60'
    combat_text: true

Group:
  heroesGroup:
    name: Heroes
    color: '#5DA9E9'
  enemiesGroup:
    name: Hostile
    color: '#B83A3A'

Parameter:
  healthParameter:
    key: resource
    value: healthResource
  # the bolt
  boltLookParameter:
    key: actor
    value: boltActor
  boltRangeParameter:
    key: range
    value: '260'
  boltSpeedParameter:
    key: speed
    value: '320'
  boltWidthParameter:
    key: width
    value: '18'
  enemiesOnlyParameter:
    key: group
    value: enemiesGroup
  boltHitParameter:
    key: action
    value: boltHitAction
  boltDamageParameter:
    key: expression
    value: '2d6+3'
  # the blast
  blastLookParameter:
    key: actor
    value: blastActor
  blastRangeParameter:
    key: range
    value: '200'
  blastRadiusParameter:
    key: radius
    value: '70'
  blastHitParameter:
    key: action
    value: blastHitAction
  blastDamageParameter:
    key: expression
    value: '3d6'
  # the blink
  blinkRangeParameter:
    key: range
    value: '160'

Condition:
  hitEnemyCondition:          # a blast reaches everyone: keep only enemies
    left: '@isEnemyResource'
    operator: '=='
    right: '1'

Action:
  boltAction:
    name: Fire Bolt
    time: 0.8
    do: shoot_projectile
    parameters: [boltLookParameter, boltRangeParameter, boltSpeedParameter, boltWidthParameter, enemiesOnlyParameter, boltHitParameter]
  boltHitAction:              # the caller is the shooter, the target is whoever was hit
    do: minus_resource_target
    parameters: [healthParameter, boltDamageParameter]
  blastAction:
    name: Fire Blast
    time: 1.2
    do: area_of_effect_at_aim
    parameters: [blastRangeParameter, blastRadiusParameter, blastLookParameter, blastHitParameter]
  blastHitAction:
    if: hitEnemyCondition
    do: minus_resource_target
    parameters: [healthParameter, blastDamageParameter]
  blastGoneAction:
    do: despawn_self
  blinkAction:
    name: Blink
    time: 0.2
    do: teleport_to_aim
    parameters: [blinkRangeParameter]

Skill:
  boltSkill:
    name: Fire Bolt
    description: 'Flies at your target and burns the first enemy in its way: {{range: 2d6+3}} damage.'
    start: boltAction
  blastSkill:
    name: Fire Blast
    description: 'Burns every enemy in a circle: {{range: 3d6}} damage.'
    start: blastAction
  blinkSkill:
    name: Blink
    description: Jump to your target, or the way you face.
    start: blinkAction

Timer:
  blastGoneTimer:
    interval: '1'
    total: '0'
    action: blastGoneAction

Actor:
  heroActor:
    name: Hero
    sprite: heroSprite
    group: heroesGroup
    skills: [boltSkill, blastSkill, blinkSkill]
  boltActor:                  # only the look: the engine moves it and removes it
    name: Fire Bolt
    sprite: boltSprite
    salience: 240
    targetable: false
  blastActor:                 # shown where the blast lands; it removes itself
    name: Fire Blast
    sprite: blastSprite
    salience: 240
    targetable: false
    timers: [blastGoneTimer]
  wolfActor:
    name: Grey Wolf
    sprite: wolfSprite
    group: enemiesGroup
    base: 8
    triggers: [becomeEnemyTrigger]
    public: [healthResource]

# The enemy tag, set by each wolf on its first frame.
Trigger:
  becomeEnemyTrigger:
    resource: isEnemyResource
    action: becomeEnemyAction
```

```yaml
Resource:
  isEnemyResource:
    name: Is Enemy
    default: 0
    min: '0'
    max: '1'
    reveal: 999999
Condition:
  untaggedCondition:
    left: '$isEnemyResource'
    operator: '=='
    right: '0'
Parameter:
  isEnemyParameter:
    key: resource
    value: isEnemyResource
  oneValueParameter:
    key: value
    value: '1'
Action:
  becomeEnemyAction:
    if: untaggedCondition
    do: set_resource_self
    parameters: [isEnemyParameter, oneValueParameter]
```
{% endraw %}

**Entities used.** [`Action`](/reference/entities.html#action), [`Actor`](/reference/entities.html#actor), [`Condition`](/reference/entities.html#condition), [`Group`](/reference/entities.html#group), [`Parameter`](/reference/entities.html#parameter), [`Resource`](/reference/entities.html#resource), [`Skill`](/reference/entities.html#skill), [`Timer`](/reference/entities.html#timer), [`Trigger`](/reference/entities.html#trigger)

**Gotchas.**

- **The bolt can hit something else.** It stops at the first actor it meets, not at the target. That is the point of a
  skill shot. `pierce: 'true'` makes it go on through, hitting each actor once.
- **Without `group`, a bolt hits friends and townsfolk too:** every targetable actor except the shooter. A blast has no
  `group`, so its action needs an `if`.
- Give the look actors a `salience`, or nobody sees them, and `targetable: false`. Give them no `base` and no Strategy.
- A missile's sprite is not turned to face the way it flies. Use a round one, or draw all eight directions.
- Walls stop a bolt. A blink lands on the furthest point on the way that can be stood on, so it never ends in a wall.
- All distances are isometric pixels: 200 reaches 200 px sideways but only 100 px up or down the screen. See
  [Ranges, sight and area sizes](/recipes/distances-and-areas.html).
- These skills need no target, so don't give them an `in_range`. Put costs and
  [cooldowns](/recipes/skill-cooldowns.html) on the skill's `start` action as usual.
