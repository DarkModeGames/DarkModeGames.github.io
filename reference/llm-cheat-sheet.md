# LLM Cheat Sheet

The rules for writing Isometry campaign data on one page. It is written for AI assistants, and for anyone who wants the whole model at a glance. Each rule links to the page that explains it.

**For the complete spec, run `isometry --dump-schemas=schema.json`.** It writes every entity type, every field with its type and whether it is required, every action with its parameters, the asset fields, the dice fields and the key aliases. That JSON comes from the engine you run, so it is always right for that version. This page tells you how the pieces fit; the schema tells you exactly what each one accepts.

**Always validate.** After every change, pack the zip and run `isometry --headless --validate=MyCampaign.zip`. Exit code 0 means valid; otherwise each error names the entity and field. Fix what it reports instead of guessing.

## The data format

- A campaign is a `.zip` holding **one top folder named after the campaign**. Data files can sit anywhere inside it.
- Every `.yaml`, `.yml` and `.json` file is shaped `{Type: {key: {field: value}}}`. A file may hold several types.
- **Keys are global:** one namespace across all types, files and plugins. A duplicate key fails validation.
- **Exactly one `Main`**, which names the starting `map` and, optionally, the player's `actor`.
- Field names are clean: `name`, `if`, `else`, `min`, `max`. Never `name_`, `if_` or `else_`.
- A reference to another entity is its **key** as a string (a KeyRef); a list of references is a list of keys.
- **YAML:** keep every value on one line (no `|` or `>` blocks; use `\n` inside a double-quoted string). Keep flow lists `[a, b]` on one line. Quote strings that look like numbers or booleans: `'0'`, `'y'`, `'=='`, `'#ff0000'`.
- Asset paths are relative to the campaign's top folder. `Layer.source` must start with `/`.

See [Campaign structure](/manual/core-concepts/campaign-structure.html) and [Asset specifications](/manual/core-concepts/asset-specifications.html).

## The model

- **All state is Resources.** Health, gold, XP, each item count, each flag, cooldown, tag and quest step is a [Resource](/reference/entities.html#resource): an integer with `default`, `min`, `max`.
- **Every actor holds every Resource**, each at its `default`. Per-actor values are set at spawn ([spawn hook](/recipes/spawn-hook.html)).
- **Always give `min` and `max`.** An empty `max` holds the value at 0.
- **Hide internal Resources** with `reveal: 999999`; a Resource appears in the bag once its value reaches `reveal`.
- **Derived numbers are Measures**: a dice `expression` over Resources, worked out each time it is read.
- **Items** are Resources with a `menu` of actions (Use, Equip, Drop); a second Resource (0/1) records whether it is worn ([recipe](/recipes/items-as-resources.html)).
- **Tall art is an Actor** with `targetable: false`, never a tile. Tiles are flat ground.

## Actions

An [Action](/reference/entities.html#action) is one step of logic:

```
if (Condition) -> do (function, parameters) -> then (Action)
             \-> else (Action), when the condition fails
```

- `do` names one of the engine's action functions; see the [action reference](/reference/actions.html).
- `parameters` is a list of [Parameter](/reference/entities.html#parameter) keys. Each Parameter is a `key` (the function's parameter name) and a `value` (a string: a KeyRef, a number or a dice expression).
- Functions ending `_self` act on the **caller**; `_target` on the caller's **target**.
- `time` (seconds) locks the caller while a skill runs. `animation` names a clip of the caller's own sprite.
- In a `then` / `else` chain the target stays the same, even after a retarget action.

```yaml
Parameter:
  healthParameter:
    key: resource
    value: healthResource
  strikeDamageParameter:
    key: expression
    value: '2d6+3'
Action:
  strikeAction:
    name: Strike
    time: 0.8
    if: inRangeCondition
    do: minus_resource_target
    parameters: [healthParameter, strikeDamageParameter]
```

## Conditions

A [Condition](/reference/entities.html#condition) compares `left` and `right` (both dice) with `operator`: `==`, `!=`, `<`, `>`, `<=`, `>=`. Or it lists other Conditions in `all`, which must all hold.

## Dice

- `NdM` rolls N M-sided dice. `4d6>3` keeps the highest 3, and `4d6<3` the lowest 3.
- `$key` reads the **caller's** Resource or Measure, and `@key` the **target's**. A missing value reads 0.
- Allowed characters: `0-9 ( ) * / % + - d D < >`, plus `$key` and `@key`. **Integers only:** no `.`.
- Order: parentheses, filters, dice, then `*` `/` `%` left to right, then `+` `-` left to right: `10-2+3` is `11` (since 1.526; before, `+` ran first and it was `5`).
- Each subtraction stops at `0` on its own, so `3-5+10` is `10`. Parenthesise where that matters.
- Division rounds toward zero. Subtraction and the result never go below 0.

See [Dice expressions](/manual/core-concepts/dice-expressions.html).

## What runs actions

| Source | Fires | Caller / target |
|---|---|---|
| [Skill](/reference/entities.html#skill) `start` / `end` | On key press / release (hotbar keys 1–9) | the player / their target |
| [Trigger](/reference/entities.html#trigger) | On **every** change to its Resource, so always guard it with an `if` | self / self |
| [Timer](/reference/entities.html#timer) | Every `interval` seconds, `total` times (`'0'` = forever) | self / current target, or self |
| [Strategy](/reference/entities.html#strategy) | Each tick, on the host: the first Behavior whose `goals` are not all met runs its `action` | the NPC / its target |
| Menu action | When the player picks it | the player / the NPC (an item menu: the player / the player) |
| `on_start` | The player's own character, **first login only** | the player / self |
| `on_touch` | When the local player touches the actor | the touched actor / the player |

Triggers, Timers and the Strategy belong to an Actor: list them in its `triggers`, `timers` and `strategy`. Skills go in its `skills`.

## Space and distance

- Map cells are isometric diamonds, 32 px wide and 16 px tall. Positions ([Vector](/reference/entities.html#vector)) are in pixels.
- Distances are isometric: `sqrt(dx² + (2·dy)²)`, so a vertical pixel counts double. Perception, salience, ranges and radii all use it ([units](/reference/units.html)).
- Area effects (`area_of_effect_*`) hit **every** actor in the radius, the caller included. Filter with an `if` on tag Resources ([recipe](/recipes/tags-and-area-filters.html)).
- An actor with `base: 0` (the default) has no body, so area effects never reach it. Give anything that area effects should hit a `base`.

## Interface

- An actor's `private` Resources show on its own health plate; `public` ones on the plate others see. A Measure needs `private: true` and a place in the actor's `measures`.
- Dialog `text` shows live values with `{% raw %}{{$key}}{% endraw %}` (caller) and `{% raw %}{{@key}}{% endraw %}` (target).
- `echo` writes to the log only. `echo_self` / `echo_target` show floating text above an actor.

## Common mistakes

1. Inventing a field or action. Check the schema dump; unknown fields are ignored, so a misspelled field silently does nothing.
2. A Resource without `max`: its value is stuck at 0.
3. A Trigger whose action changes its own Resource, with no `if` to stop it: it fires again and loops.
4. Expecting `on_start` to run for monsters: use a spawn hook.
5. `$a-$b+$c` when `$b` can exceed `$a`: the subtraction stops at `0` first, so it reads `$c`, not `$a-$b+$c`.
6. Walls drawn as tiles: they don't sort in front of actors. Make them Actors.
7. A layer `source` without a leading `/`.
8. Two tiles with the same `symbol` in different TileSets: symbols are matched campaign-wide.
9. An `animation` naming a clip the actor's sprite doesn't have: the actor plays idle.
10. Trusting a campaign that validates. Run it too: [UI scripts](/manual/guides/test-with-ui-scripts.html) play it headless and check the result.

## Machine-readable index

[`/assets/llms.txt`](/assets/llms.txt) lists this site's pages for tools that read the [llms.txt](https://llmstxt.org) format.

## See also

- [Campaign architecture](/manual/core-concepts/campaign-architecture.html)
- [Entity reference](/reference/entities.html) and [action reference](/reference/actions.html)
- [Recipes](/recipes/): tested patterns to copy
- [Troubleshooting](/reference/troubleshooting.html)
