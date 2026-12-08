# Drop loot on death and let a player claim it

**Problem.** A defeated monster should leave a bag behind, and the first player to walk onto it gets the gold.

**Pattern.** A health [`Trigger`](/reference/entities.html#trigger) on the monster, guarded by "health is 0", **turns the monster into**
a bag actor with `change_actor_self`. The bag's `on_touch` action runs when a player walks into it. The bag is the
caller and the player is the target, so the action pays the target and removes the bag. A bag nobody takes removes
itself after a minute.

```yaml
Resource:
  healthResource:
    name: Health
    default: 30
    min: '0'
    max: '30'
  goldResource:
    name: Gold
    default: 0
    min: '0'
    max: '99999'
  isPlayerResource:
    name: Is Player
    default: 0
    min: '0'
    max: '1'
    reveal: 999999

Condition:
  deadCondition:
    left: '$healthResource'
    operator: '<='
    right: '0'
  targetIsPlayerCondition:
    left: '@isPlayerResource'
    operator: '=='
    right: '1'

Parameter:
  goldParameter:
    key: resource
    value: goldResource
  bagActorParameter:
    key: actor
    value: lootBagActor
  bagGoldParameter:
    key: expression
    value: '2d6+3'

Action:
  wolfDeathAction:
    if: deadCondition
    do: change_actor_self
    parameters: [bagActorParameter]
  claimLootAction:
    if: targetIsPlayerCondition
    do: plus_resource_target
    parameters: [goldParameter, bagGoldParameter]
    then: bagRemoveAction
  bagRemoveAction:
    do: despawn_self

Trigger:
  wolfDeathTrigger:
    resource: healthResource
    action: wolfDeathAction

Timer:
  bagRotTimer:
    interval: '60'
    total: '0'
    action: bagRemoveAction

Actor:
  wolfActor:
    name: Grey Wolf
    sprite: wolfSprite
    triggers: [wolfDeathTrigger]
    public: [healthResource]
  lootBagActor:
    name: Loot Bag
    sprite: bagSprite
    base: 6
    salience: 240
    speed: 0.0
    targetable: false
    on_touch: claimLootAction
    timers: [bagRotTimer]
```

**Entities used.** [`Action`](/reference/entities.html#action), [`Actor`](/reference/entities.html#actor), [`Condition`](/reference/entities.html#condition), [`Parameter`](/reference/entities.html#parameter), [`Resource`](/reference/entities.html#resource), [`Trigger`](/reference/entities.html#trigger)

**Gotchas.**

- `on_touch` fires only when the toucher is a player's own character, so monsters never pick up bags.
- The health Trigger fires on every hit. The `if` makes only the killing blow count.
- **Don't spawn the bag and then despawn the monster.** Whatever an actor spawns is its
  [minion](/manual/guides/minions-and-formations.html), and minions vanish with their master: the bag would go in the
  same instant. The same goes for anything a body spawns before it rots.
- Pay XP and quest credit **before** the change, while the monster is still a monster.
- Set [`respawn`](/recipes/respawning-monsters.html) on the monster's Deployment to bring it back. The clock starts when
  the bag is gone, which is another reason for the bag's Timer.
- To show a death animation, make the bag's sprite a body ([Leave a corpse](/recipes/monster-corpse.html)) and let the
  player take the gold from that.
