# Campaign Architecture

How to organise a campaign that grows past a few files: folders, key names, shared systems, generated content and the checks that keep it working. Nothing here is required by the engine, which merges every data file into one set whatever it is called. These are habits that keep a large campaign readable for you, your collaborators and any AI assistant you work with.

## Prerequisites

- [Campaign structure](/manual/core-concepts/campaign-structure.html): the archive, the file format, plugins.
- [Entities and KeyRefs](/manual/core-concepts/entities-and-keyrefs.html)

## Decide the model first

Everything in an Isometry game is one of a few kinds of entity. Before you write content, decide what each part of your game is made of. The usual answers:

| Your game has | Model it as |
|---|---|
| Health, mana, gold, XP, level | A [Resource](/reference/entities.html#resource) each |
| Attack power, armour, max health | A [Measure](/reference/entities.html#measure): a dice expression over Resources, worked out when read |
| An item in a bag | A Resource holding how many the actor owns, with a `menu` for Use / Equip / Drop ([recipe](/recipes/items-as-resources.html)) |
| Whether an item is worn | A second Resource, `0` or `1` |
| A quest's progress | One Resource whose value is the step, shown by a [Quest](/reference/entities.html#quest) ([recipe](/recipes/quest-steps.html)) |
| A cooldown, a flag, a tag such as "is an enemy" | A hidden Resource (`reveal: 999999`) |
| A hotbar ability | A [Skill](/reference/entities.html#skill) running an [Action](/reference/entities.html#action) |
| Regeneration, damage over time | A [Timer](/reference/entities.html#timer) |
| Death, level-up, "when X changes" | A [Trigger](/reference/entities.html#trigger) on that Resource |
| Monster AI | A [Strategy](/reference/entities.html#strategy) of Behaviors |
| A wall, tree, chest or building | An [Actor](/reference/entities.html#actor) with `targetable: false`, never a tile |
| A shop, a conversation | A [Menu](/reference/entities.html#menu) and [Dialogs](/reference/entities.html#dialog) on an NPC |

Two engine rules shape this model:

- **Every actor holds every Resource**, each at its `default`. A wolf has a gold count and a quest step too. Per-actor values such as "this is an enemy" are set when the actor spawns, with a [spawn hook](/recipes/spawn-hook.html).
- **Area effects reach everyone in range**, the caster and allies included. Tag actors with Resources and filter with an `if` ([recipe](/recipes/tags-and-area-filters.html)).

## Folders

Split by **area**, then by **topic**, one topic per file. A layout that scales:

```
MyCampaign/
  main.yaml                 the Main entity, nothing else
  content/
    core/                   systems every area uses
      stats.yaml            health, mana, XP, level, the Measures
      combat.yaml           damage, death, respawn
      items.yaml            the item Resources and their menus
      quests.yaml
    town/
      npcs.yaml             town actors, their dialogs and menus
      map.yaml              the Map, TileMap, Layers, Deployments, Vectors
    forest/
      mobs.yaml
      map.yaml
    generated/              files written by your own tools: never edit by hand
  maps/
    town/ground             layer grids (no extension)
    forest/ground
  assets/
    sprites/  tiles/  icons/  sounds/
  plugins/
    actors/goblin.zip       reusable packs: sprite, animations, sounds
  tools/                    your generators and checks (not needed in the zip)
```

- **Keep systems in `core/`.** An area's files use the core Resources and Actions; they never redefine them.
- **Keep an area's map, deployments and NPCs together**, so moving or removing an area touches one folder.
- **Leave out of the zip** what the engine doesn't read: tools, notes, design documents, source art.

## Key names

Keys share **one namespace** across the whole campaign and every plugin. A clash skips an entity and fails validation. Pick a scheme on day one:

```
<area>_<subject>_<type>
town_smith_actor
core_health_resource
forest_wolf_bite_action
item_iron_sword_resource
```

- The **type goes last**, so any key tells you what it is: `_actor`, `_resource`, `_action`, `_condition`, `_dialog`.
- The **area goes first**, so all of an area's keys sort together and a search finds them.
- Use lowercase snake case. Keep keys stable once saves exist: a save file stores Resource keys, so renaming one loses that value in players' saves.

## Generate repetitive content

Fifty items, each with a Resource, an equipped Resource, a menu, Equip / Unequip / Drop actions and conditions, is thousands of lines of near-identical YAML. Write it once as a table and generate the rest:

- Keep the table (`items.json`, a spreadsheet export) as the source of truth.
- A small script writes `content/generated/items.yaml` from it.
- Never edit the generated file; change the table or the script and run it again.
- Run every generator from one build script, before you pack the zip.

The same works for map deployments, skill ranks, loot tables and talent trees. The engine doesn't care how a file was made, and validation checks generated files like any other.

## Shared patterns

Build each system once, as a small pattern, then reuse it. The [recipes](/recipes/) hold tested versions of the common ones:

- Death and respawn: [respawn on death](/recipes/respawn-on-death.html), [respawning monsters](/recipes/respawning-monsters.html)
- Levels: [XP and levels](/recipes/xp-and-levels.html), [talent trees](/recipes/talent-trees.html)
- Combat: [skill cooldowns](/recipes/skill-cooldowns.html), [threat and taunt](/recipes/threat-and-taunt.html), [mob AI](/recipes/mob-ai-strategy.html)
- Items and money: [items as resources](/recipes/items-as-resources.html), [loot](/recipes/loot-drop-and-pickup.html), [vendors](/recipes/vendor-with-gold-check.html)
- Quests: [quest steps](/recipes/quest-steps.html), [quest log](/recipes/quest-log.html)

When you need a variation, copy the recipe into `core/` under your own key names and change it there.

## Hide what players shouldn't see

A Resource shows in the player's bag once its value reaches `reveal`. Give every internal Resource (cooldowns, flags, tags, quest steps) `reveal: 999999` so the bag shows only real items. Give every Resource explicit `min` and `max`: an empty `max` holds the value at 0.

## Check it at every step

Make these one command, and run it after every change:

1. Run your generators.
2. Pack the zip.
3. `isometry --headless --validate=MyCampaign.zip`: must exit 0.
4. Your own lint: rules the engine can't know, such as "every item has an icon" or "every area effect has a tag filter".
5. A scripted run with [UI scripts](/manual/guides/test-with-ui-scripts.html) for the paths players take.

See [Testing your campaign](/manual/guides/testing-your-campaign.html). A campaign that validates can still be unplayable; only running it shows that.

## Working with an AI assistant

An assistant writes good Isometry data when it has the rules, not guesses. Point it at:

- [The LLM cheat sheet](/reference/llm-cheat-sheet.html): the rules on one page.
- `isometry --dump-schemas`: every entity, field and action, machine-readable, from the engine you run.
- Your own conventions: a short file at the top of your campaign naming your folders, key scheme, generators and check command.

Have it validate after every change and fix what validation reports, rather than trusting what it wrote.

## See also

- [Asset specifications](/manual/core-concepts/asset-specifications.html)
- [Campaign structure](/manual/core-concepts/campaign-structure.html)
- [Recipes](/recipes/)
- [Shipping your campaign](/manual/guides/shipping-and-launchers.html)
