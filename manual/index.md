# Developer Manual

How to build an Isometry campaign — from the core data model to a complete, working game.
Read getting-started in order, then branch into guides and reference as needed.

## Getting started

1. [Introduction](/manual/getting-started/introduction.html)
2. [Install and run](/manual/getting-started/install-and-run.html)
3. [Your first campaign](/manual/getting-started/your-first-campaign.html)
4. [The Isometry Editor](/manual/getting-started/isometry-editor.html)
5. [Glossary](/manual/getting-started/glossary.html)

## Tutorials

Each one ends with a campaign that runs, and each can be downloaded finished.

1. [Build the demo](/manual/tutorial/build-the-demo.html): a walled map, a hero with skills, a guard. ([demo.zip](/assets/examples/demo.zip))
2. [Build a small RPG](/manual/tutorial/build-a-small-rpg.html): death, levels, loot, a shop, a quest, a fire bolt. ([smallrpg.zip](/assets/examples/smallrpg.zip))

Then take what you need from the [recipes](/recipes/).

## Core concepts

- [Entities and KeyRefs](/manual/core-concepts/entities-and-keyrefs.html)
- [Campaign structure](/manual/core-concepts/campaign-structure.html)
- [Validation](/manual/core-concepts/validation.html)
- [Dice expressions](/manual/core-concepts/dice-expressions.html): Isometry's own dice notation (whole numbers, never below zero, keep-highest filters)
- [Asset specifications](/manual/core-concepts/asset-specifications.html): image sizes, tile drawing, sprite sheets, icons, sounds
- [Campaign architecture](/manual/core-concepts/campaign-architecture.html): organising a large campaign

## Guides

- [Create an actor](/manual/guides/create-an-actor.html)
- [Add resources and measures](/manual/guides/add-resources-and-measures.html)
- [Define actions](/manual/guides/define-actions.html)
- [Conditions and logic](/manual/guides/conditions-and-logic.html)
- [Add skills](/manual/guides/add-skills.html)
- [Build a map](/manual/guides/build-a-map.html)
- [Add NPC AI](/manual/guides/add-npc-ai.html)
- [Minions and formations](/manual/guides/minions-and-formations.html)
- [Triggers and timers](/manual/guides/triggers-and-timers.html)
- [Visuals: sprites and animations](/manual/guides/visuals-sprites-animations.html)
- [Audio and backgrounds](/manual/guides/audio-and-backgrounds.html)
- [Screen effects and particles](/manual/guides/effects-overlays-particles.html)
- [Menus, dialogs, and waypoints](/manual/guides/menus-dialogs-waypoints.html)
- [Shipping your campaign and launchers](/manual/guides/shipping-and-launchers.html)

## Testing

Check your campaign at every step: validation catches broken data in seconds, and scripted runs show whether it
plays.

- [Testing your campaign](/manual/guides/testing-your-campaign.html): the full workflow, from `--validate` to a
  two-player run, with a checklist
- [Test with UI scripts](/manual/guides/test-with-ui-scripts.html): drive the game with key presses, clicks and
  checks that pass or fail
- [A test loop](/manual/guides/testing-your-campaign.html#a-test-loop): one command that runs every check

## Multiplayer

- [Hosting a session](/manual/multiplayer/hosting.html)
- [Networking and security](/manual/multiplayer/networking-and-security.html)
- [Server administration](/manual/multiplayer/server-administration.html)
- [LAN setups: host, server, and clients](/manual/multiplayer/lan-setup.html)

## Reference

The complete entity, action, and CLI reference lives under [Reference](/reference/). Working with an AI assistant? Start it on the [LLM cheat sheet](/reference/llm-cheat-sheet.html).
