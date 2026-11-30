# Gathering nodes and a crafter

**Problem.** Players should be able to gather materials out in the world (an iron seam, a herb patch) and take them
to a smith to make gear. A node shouldn't be farmed forever by standing on it, and the smith's list shouldn't show
things the player can't make.

**Pattern.** A gathering node has two forms. The **full** form is a targetable Actor with one menu option, "Pry the
iron loose". Gathering adds materials to the gatherer and turns the node into its **depleted** form with
`change_actor_target`. The depleted form can't be targeted, and a [Timer](/reference/entities.html#timer) changes it
back after a few minutes.

The crafter's [Menu](/reference/entities.html#menu) uses `hide_unavailable: true` and one Condition per recipe that
holds only when **every** need is met: each factor is `(have + 1 - need)`. A factor in parentheses is never below
`0`, and it is above `0` only when the need is met, so the product of all of them is above `0` only when all hold.

```yaml
Resource:
  goldResource:
    name: Gold
    default: 0
    min: '0'
    max: '99999'
  bogIronResource:
    name: Bog-Iron
    description: Crafting material. Rust-red ore from the moor's seams.
    default: 0
    min: '0'
    max: '99'
    reveal: 1
  bogIronSwordResource:
    name: Bog-Iron Sword
    default: 0
    min: '0'
    max: '1'
    reveal: 1
  nodeAgeResource:
    name: Regrowing
    default: 0
    min: '0'
    max: '10'
    reveal: 999999

Condition:
  canMakeSwordCondition:
    left: '($bogIronResource+1-5)*($goldResource+1-30)*(1-$bogIronSwordResource)'
    operator: '>'
    right: '0'
  regrownCondition:
    left: '$nodeAgeResource'
    operator: '>='
    right: '5'

Parameter:
  goldParameter:
    key: resource
    value: goldResource
  bogIronParameter:
    key: resource
    value: bogIronResource
  swordParameter:
    key: resource
    value: bogIronSwordResource
  nodeAgeParameter:
    key: resource
    value: nodeAgeResource
  gatherAmountParameter:
    key: expression
    value: '1d2+1'
  swordIronParameter:
    key: expression
    value: '5'
  swordGoldParameter:
    key: expression
    value: '30'
  oneExpressionParameter:
    key: expression
    value: '1'
  zeroValueParameter:
    key: value
    value: '0'
  fullNodeParameter:
    key: actor
    value: bogIronNodeActor
  depletedNodeParameter:
    key: actor
    value: bogIronNodeDepletedActor

Action:
  # --- gather: caller = the player, target = the node ---
  gatherIronAction:
    name: Pry the iron loose
    do: plus_resource_self
    parameters: [bogIronParameter, gatherAmountParameter]
    then: depleteNodeAction
  depleteNodeAction:
    do: change_actor_target
    parameters: [depletedNodeParameter]
  # --- the depleted node's minute tick: regrow after 5 minutes ---
  nodeAgeAction:
    do: plus_resource_self
    parameters: [nodeAgeParameter, oneExpressionParameter]
    then: nodeRegrowAction
  nodeRegrowAction:
    if: regrownCondition
    do: set_resource_self
    parameters: [nodeAgeParameter, zeroValueParameter]
    then: nodeRestoreAction
  nodeRestoreAction:
    do: change_actor_self
    parameters: [fullNodeParameter]
  # --- craft: listed only when every need is met ---
  makeSwordAction:
    name: Make Bog-Iron Sword (5 Bog-Iron, 30 gold)
    if: canMakeSwordCondition
    do: minus_resource_self
    parameters: [bogIronParameter, swordIronParameter]
    then: makeSwordPayAction
  makeSwordPayAction:
    do: minus_resource_self
    parameters: [goldParameter, swordGoldParameter]
    then: makeSwordGiveAction
  makeSwordGiveAction:
    do: plus_resource_self
    parameters: [swordParameter, oneExpressionParameter]

Timer:
  nodeAgeTimer:
    interval: '60'
    total: '0'
    action: nodeAgeAction

Menu:
  bogIronNodeMenu:
    name: Bog-Iron Seam
    actions: [gatherIronAction]
  smithCraftMenu:
    name: Craft
    hide_unavailable: true
    actions: [makeSwordAction]

Actor:
  bogIronNodeActor:
    name: Bog-Iron Seam
    sprite: rockSprite
    speed: 0.0
    salience: 24
  bogIronNodeDepletedActor:
    name: Bog-Iron Seam (picked clean)
    sprite: rockSprite
    speed: 0.0
    salience: 24
    targetable: false
    timers: [nodeAgeTimer]
  smithActor:
    name: Brand the Smith
    sprite: smithSprite
```

Open `bogIronNodeMenu` from the node's `on_interact`, and `smithCraftMenu` from a "Craft" option in the smith's own
menu.

**Entities used.** [`Action`](/reference/entities.html#action), [`Actor`](/reference/entities.html#actor), [`Condition`](/reference/entities.html#condition), [`Menu`](/reference/entities.html#menu), [`Parameter`](/reference/entities.html#parameter), [`Resource`](/reference/entities.html#resource), [`Timer`](/reference/entities.html#timer)

**Gotchas.**

- The changed form keeps the node's resources, so reset `nodeAgeResource` before changing back, or the next
  depletion starts half-grown.
- `(1-$bogIronSwordResource)` is the "room for it" factor: with a `max` of `1` it hides the recipe once the player
  has one. Use `(max-$item)` for stackable items.
- Dice read `a-b+c` as `a-(b+c)`. `($have+1-5)` is fine (`+` first, then `-`), but keep each factor in its own
  parentheses.
- Gear the player can craft should beat a same-tier drop a little, or nobody bothers gathering.
- Roll a table for rarer finds: `1d100` into a resource, then give an uncommon material when it is above `70` (see
  [Loot drop and pickup](/recipes/loot-drop-and-pickup.html)).
- A tint set with `set_modulate_self` is lost when the actor fades into view, so mark a depleted node with its own
  sprite rather than a tint.
