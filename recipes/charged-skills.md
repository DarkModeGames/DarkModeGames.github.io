# Hold to charge: wind up, hold, let go

**Problem.** An archer should draw the bow while the key is held, stand there with the string back, and loose when the
key is let go. The longer the draw, the harder the hit.

**Pattern.** A skill has two actions: `start` runs on the press, `end` on the release.

1. **Wind up.** `start` plays the draw animation. Its `time` is how long the draw takes.
2. **Hold.** `charge` on the [Skill](/reference/entities.html#skill) turns charging on. While the key stays down the
   engine freezes the draw on its last frame.
3. **Let go.** `end` plays the loose animation with `play_keyframe_self` and does the damage. Put the bow's sound on
   *this* clip, so it is heard when the arrow leaves.

`charge` is the longest useful hold, **in seconds**. While the key is held, the built-in `$charge` counts up in
**hundredths of a second**: after one second it is 100, and with `charge: 2` it stops at 200. Use it in the damage.

Two clips, not one: cut the full "draw and shoot" animation where the arm is furthest back.

```yaml
Resource:
  healthResource:
    name: Health
    default: 60
    min: '0'
    max: '60'
    combat_text: true
  drawnResource:              # 1 from a good draw until the arrow leaves
    name: Drawn
    default: 0
    min: '0'
    max: '1'
    reveal: 999999

Condition:
  hasTargetCondition:
    left: '$has_target'
    operator: '=='
    right: '1'
  drawnCondition:
    left: '$drawnResource'
    operator: '=='
    right: '1'

Parameter:
  healthParameter:
    key: resource
    value: healthResource
  drawnParameter:
    key: resource
    value: drawnResource
  oneValueParameter:
    key: value
    value: '1'
  zeroValueParameter:
    key: value
    value: '0'
  looseClipParameter:
    key: animation
    value: bowLooseAnimation
  arrowDamageParameter:
    key: expression
    value: '1d6+$charge/10'   # up to 20 more for a full two-second draw

Action:
  drawAction:
    name: Long Shot
    time: 0.6
    animation: bowDrawAnimation
    if: hasTargetCondition
    do: set_resource_self
    parameters: [drawnParameter, oneValueParameter]
  looseAction:
    if: drawnCondition
    do: set_resource_self
    parameters: [drawnParameter, zeroValueParameter]
    then: looseClipAction
  looseClipAction:
    do: play_keyframe_self
    parameters: [looseClipParameter]
    then: looseHitAction
  looseHitAction:
    do: minus_resource_target
    parameters: [healthParameter, arrowDamageParameter]

Skill:
  longShotSkill:
    name: Long Shot
    description: 'Hold to draw, up to 2 seconds, and let go to shoot. The longer the draw, the harder it hits.'
    start: drawAction
    end: looseAction
    charge: 2

# The archer's sheet: frames 0 stand, 1-3 draw, 4-5 loose.
Animation:
  archerStandAnimation:
    N: [0]
    NE: [0]
    E: [0]
    SE: [0]
    S: [0]
    SW: [0]
    W: [0]
    NW: [0]
  bowDrawAnimation:
    N: [1, 2, 3]
    NE: [1, 2, 3]
    E: [1, 2, 3]
    SE: [1, 2, 3]
    S: [1, 2, 3]
    SW: [1, 2, 3]
    W: [1, 2, 3]
    NW: [1, 2, 3]
    loop: false
  bowLooseAnimation:
    N: [4, 5]
    NE: [4, 5]
    E: [4, 5]
    SE: [4, 5]
    S: [4, 5]
    SW: [4, 5]
    W: [4, 5]
    NW: [4, 5]
    loop: false

AnimationSet:
  archerAnimationSet:
    name: Archer
    animations: [archerStandAnimation, bowDrawAnimation, bowLooseAnimation]
    idle: archerStandAnimation

Sprite:
  archerSprite:
    animation_set: archerAnimationSet
    texture: assets/actor.png
    size: actorSizeVector
    margin: actorMarginInset

Actor:
  archerActor:
    name: Archer
    sprite: archerSprite
    skills: [longShotSkill]
```

`actorSizeVector` and `actorMarginInset` stand for your sheet's own frame size and margin. To make the arrow fly, let
`looseHitAction` run [`shoot_projectile`](/recipes/skill-shots.html) instead.

**Entities used.** [`Action`](/reference/entities.html#action), [`Actor`](/reference/entities.html#actor), [`Animation`](/reference/entities.html#animation), [`AnimationSet`](/reference/entities.html#animationset), [`Condition`](/reference/entities.html#condition), [`Parameter`](/reference/entities.html#parameter), [`Resource`](/reference/entities.html#resource), [`Skill`](/reference/entities.html#skill), [`Sprite`](/reference/entities.html#sprite)

**Gotchas.**

- **`end` always runs on release**, even when `start` was refused (no target, not ready). That is what `drawnResource`
  is for: no draw, no arrow.
- **A quick tap still shoots**, with almost no charge. That is usually what you want. To demand a minimum, add an `if` on
  `$charge` to `looseAction`, and set `drawnResource` back to 0 in its `else`.
- Put the cost and the cooldown in `end`, where the arrow leaves, so a draw that comes to nothing costs nothing. Check
  them in both, or the player draws a bow that won't shoot.
- The player can't walk while drawing or holding.
- Both clips must be listed in the AnimationSet's `animations`, or the actor stands idle instead.
- Never put the same action in `start` and `end`: it would run twice.
- The release goes to the actor the press was aimed at, even if the player has changed target since.
