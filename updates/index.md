# Updates

Release notes for Isometry, newest first.

> Adding a release: copy the most recent `## vX.Y — date` block to the top and fill in
> grouped bullets in plain language.

## v1.537 — Fix: letting go of a button no longer ends a skill you never started

Campaigns, saves and servers from 1.536 work as before.

- **Fixed: skills firing when you let go of a button.** A skill on a combo (on a gamepad, LT+Y and the like) ran its
  release action whenever any one of the combo's buttons was let go, even if the combo was never pressed: letting go
  of Y alone counted as letting go of LT+Y. A skill that does something on release (an aimed shot, say) fired on a
  plain Y press. Now a combo only counts as released after it was actually held.

## v1.536 — Fix: a face button alone acting like the trigger combo

Campaigns, saves and servers from 1.535 work as before.

- **Fixed: pad buttons firing skills on their own.** After a quick, light squeeze of a trigger, the engine could go on
  treating that trigger as held, so pressing Y alone fired the skill on LT+Y (and X, A and B their LT skills) until
  the trigger was pressed again. A press that comes and goes within a single frame now counts once and is never left
  held.

## v1.535 — Fix: keys and stick right after a big map loads

Campaigns, saves and servers from 1.534 work as before.

- **Moving by keys or stick works from the moment you arrive.** For a second or two after a map with a lot of
  walkable ground loaded, keys and stick could only walk you one way (toward the map's corner); other directions
  stopped dead. The same cause as 1.534's fix: the engine now ignores the walkable-ground answers it gets before a
  map's ground is ready, and never judges your steps against another map's ground.

## v1.534 — Fix: characters moved away just after a big map loads

Campaigns, saves and servers from 1.533 work as before.

- **Characters stay put while a big map loads.** In 1.533, for a moment after a map with a lot of walkable ground
  loaded, the new rescue for stuck characters could move characters, players included, to the map's corner, and
  from there onto another map. It now only puts a character back on its own map's walkable ground, and only once
  the engine has that ground ready.

## v1.533 — See through what hides you, no more stuck characters

Campaigns, saves and servers from 1.530 work as before.

- **Tall things can fade when they hide you.** Give an Actor or a Tile `see_through: true` and, while it stands in
  front of your own character and hides it, it fades to half on your screen, then back once you step out from behind
  it. Other players still see it solid. Use it on buildings, walls and trees; tiles fade on y-sorted layers. Nothing
  changes for campaigns that don't set it. It works on props whose click area you keep small (so they never get in
  the way of touches): what counts is the picture as drawn. See
  [trees, walls and other tall art](/recipes/tall-art-props.html).
- **Characters can't get stuck off the floor.** A walking character that ends up off the walkable ground (pushed,
  spawned inside a wall, squeezed into a corner) is put back on the nearest walkable ground after about a second.
  This applies to players and non-player characters alike; fliers are left alone.
- **Docs:** the [entity reference](/reference/entities.html) is regenerated from the engine and now lists every field
  added since November.

## v1.530 — Character page details, tidier item borders

Campaigns, saves and servers from 1.526 work as before.

- **The Character page describes items at its foot,** like the Resources page: the chosen slot or item's name (in
  its quality colour), description, and Equipped / Empty / how many you carry. Resting the mouse on a slot or item
  chooses it, so mouse and gamepad share one selection. No more floating tooltip over the other slots, and none left
  on screen after the page closes. See [a character page](/recipes/character-page.html).
- **Item quality borders match the other borders:** as thin, with the same rounded corners.

## v1.526 — Dice arithmetic, dialog item colours

- **Dice follow ordinary arithmetic.** `*`, `/` and `%` come first, then `+` and `-`, each worked left to right:
  `10-2+3` is `11` and `8/2*2` is `8`. Before, every operator had its own step (`+` before `-`, `*` before `/`), so
  `10-2+3` was `5`. An expression that kept its subtractions last, or used parentheses, gives the same result as
  before. See [dice expressions](/manual/core-concepts/dice-expressions.html#at-a-glance).
- **Item names in dialog match the bag.** An item link in dialog text shows the item's quality colour, or plain text
  for an item without one (it was always the theme's accent colour).
- **Docs:** testing has its own section in the [manual](/manual/), with new parts on
  [test characters](/manual/guides/testing-your-campaign.html#test-character) and a
  [test loop](/manual/guides/testing-your-campaign.html#a-test-loop). The
  [dice page](/manual/core-concepts/dice-expressions.html#at-a-glance) opens with how Isometry's notation differs
  from tabletop dice.

## v1.524 — Item quality, JPEG images, new guides

Campaigns, saves and servers from 1.522 work as before.

### For players
- **Item quality colours.** A campaign can colour an item: its tile gets a border in that colour, and its name shows
  in it in tooltips, the bag, the item's menu and the Character page.
- **The launch form accepts any password,** including one with `=` in it.

### For campaign makers
- **New: Resource `color`** (a hex code or colour name) for item quality. Items without one look as before. See
  [items as resources](/recipes/items-as-resources.html).
- **Fixed: JPEG images load.** `.jpg` and `.jpeg` always passed validation but showed as "?" (or not at all). Every
  image field now reads PNG and JPEG.
- **Fixed:** a flag value with `=` in it is kept whole: `--secret=a=b` reads as `a=b`, not `a`.
- **New guides:** [Asset specifications](/manual/core-concepts/asset-specifications.html) (image sizes, how a tile is
  drawn, sprite sheets, icons, sounds), [Campaign architecture](/manual/core-concepts/campaign-architecture.html)
  (organising a large campaign), and an [LLM cheat sheet](/reference/llm-cheat-sheet.html) with an
  [`llms.txt`](/assets/llms.txt) index for AI assistants.
- The [reference index](/reference/) lists all 44 entity types, and the asset-field lists name every icon field.

### Isometry Editor
- **Build Launcher is gone.** The engine's built-in launch form replaces it: see
  [shipping and launchers](/manual/guides/shipping-and-launchers.html).

## v1.522 — Bug bash

A full sweep of the engine for bugs: over forty fixes. Campaigns, saves and servers from 1.480 work as before.

### For players
- **Settings stick.** Changing something on the Options page no longer undoes keybinds, volume or zoom you set
  elsewhere. A display mode you turn down at "Keep these display settings?" is no longer saved anyway. Rebinds made
  in your first session are no longer undone the next time you start.
- **Rebinding keys:** letting go of Ctrl (or Shift, Alt) before the other key no longer leaves the capture stuck, and
  Esc always cancels. On a gamepad, combos with LT or RT can be bound again.
- **A dialog or menu from the game waits** while you are in a menu or answering a question, instead of pulling you out.
- **Speed:** a slow or haste no longer gets stuck when two overlap, carries through a gate, or survives logging out.
- **Instant skills don't lock you** for a second any more.
- **Tab** no longer goes back to a target it just visited.
- **Walking into a gate** right after brushing past a prop takes you through.
- The launch form's Interface Scale matches the Options page (60% to 300%, steps of 20%).

### For server hosts
- **Autosave:** a host or server saves every player every 5 minutes. Stop a server with `--control=shutdown` to save
  everyone at once (see [hosting](/guide/hosting.html)).
- A server whose port is taken now says so and exits, instead of hanging.
- Players who connect while the server is still loading are asked to log in.
- **Logins are safer:** a client can no longer change its own body's form, map or login on the host. Each connection
  gets one login try (and an address at most 20 a minute); a bad one is disconnected. A player who quits mid-login no
  longer locks their name.
- A username's capitals no longer decide which save it loads.
- A bad username or secret says so on the client instead of waiting forever.

### For campaign makers
- **Fixed:** each map shows its own overlays (rain, fog), not the last map's everywhere.
- **Fixed:** a Timer's newly rolled interval takes effect at once, not one tick late. An interval of 0 waits 0.05 s,
  and `interval` is required. `total` counts ticks (the docs said seconds).
- **Fixed:** `on_start` runs only on a player's first login, not again when they respawn. `on_map_exited` now fires.
- **Fixed:** `time: 0` on a skill no longer locks the caster for one second.
- **Fixed:** `change_strategy` keeps the actor's target. `use_track` no longer skips a point after a detour.
- **`.ogg` sounds load and play.**
- **The validator catches more:** a Behavior whose `action` isn't an Action, an unknown Condition operator (it used to
  pass), and a negative Resource `default`. Whole numbers like `time: 2` are accepted where a decimal is expected.
- **Fixed:** `value: '1e3'` set 13; tooltip dice ranges like `d6+2d6` showed wrong numbers.
- **Faster:** assets already loaded are no longer read from the campaign zip again on every use.
- Interrupting an actor still ends its AI for good; the docs now say so.

## v1.480 — Big area effects reach everyone

### For campaign makers
- **Fixed:** an area effect with a big radius (1000 px or more, such as one that reaches every player on the map)
  could silently skip actors on a busy map: past about 2048 physics shapes (props, walls, sight and click areas)
  the rest were never looked at. A big area now finds every actor with a `base` in it, however full the map is.
  Smaller areas work as before.

## v1.479 — Isometry is version 1

Isometry leaves its beta. Campaigns, saves and servers from 0.477 work as before.

### For players
- **The mouse cursor disappears** in full screen while you play with a gamepad. Move the mouse or click to bring it back.
- **D-pad up / down pick the previous / next target,** and left / right change the target group. Your controls change
  over by themselves, unless you had rebound any of the four.
- **Interface Scale** goes from 60% to 300% in steps of 20%.

### For campaign makers
- **[Build a small RPG](/manual/tutorial/build-a-small-rpg.html):** a new tutorial that ends in a small, complete game
  with fighting, levels, loot, a shop, a quest and a fire bolt.
- **Example campaigns to download:** [the small RPG](/assets/examples/smallrpg.zip), [the demo](/assets/examples/demo.zip)
  and [the smallest campaign](/assets/examples/mycampaign.zip).
- **[Your first campaign](/manual/getting-started/your-first-campaign.html)** is rewritten, and there is a page about
  [the Isometry Editor](/manual/getting-started/isometry-editor.html).
- New recipes: [skill shots](/recipes/skill-shots.html) and [hold to charge](/recipes/charged-skills.html). The
  [loot recipe](/recipes/loot-drop-and-pickup.html) is corrected: its bag vanished with the monster.
- **Fixed:** an actor whose sprite has no `margin` couldn't be clicked.
- **Fixed:** a dialog or menu opened by a skill closed at once unless the player stood beside their target.

## v0.477 — Settings and plate fixes (still beta)

### For players
- **Key icons no longer overlap their labels** in the settings hint bar and other menus, and they follow a change of
  Interface Scale or input icons.
- **The settings screen shows a full page of rows the first time it opens** (it showed one until the scale changed).
- **Target and focus plates have a little room above the name.**

## v0.476 — A new settings screen, card plates, ready stances, and skill shots that aim at your target (still beta)

### For players
- **One settings screen.** Display, Gameplay, Sound, Keyboard and Gamepad are tabs (LB / RB, Q / E). Each page is
  one named section (LT / RT, Page Up / Down), nothing scrolls, and a line under the rows says what the selected one
  does. Bindings show as keycaps and pad buttons; one used twice is red. A bar at the bottom lists what the buttons do
  there (A rebinds, X clears, Y resets the page, Start saves, B goes back).
- **Target and focus plates are cards.** The group's colour runs along the top; icons say whether it is targeting
  you, can see you, is behind cover or out of sight, and crosshairs name whom it targets. Resources a campaign marks
  as bars show as slim bars with their icon and value; the rest stay tiles. A focus corner shows its key, and the one
  holding your target is outlined; while you have a target, an empty corner shows the key that pins it there.
- **Your character faces its target** while standing still. **Skill shots aim at your target**: a blast lands on it,
  a blink lands beside it, a projectile flies at it (as far as the skill reaches). With no target, the full range in
  the direction you face.
- **A ready stance:** characters stand ready between blows in a fight, where the campaign gives them a `ready` clip.
- **A lightly pushed stick walks;** pushed further, it runs.
- **The bar's resource tiles and the minion orders show their keys.**
- **The on-screen keyboard follows the Interface Scale,** and the bottom HUD steps aside while it is docked there.
- **Fixes:** a hidden resource no longer flashes on a new plate; Esc / B on the bindings tabs asks before dropping
  unsaved changes.

### For campaign makers
- Resource `bar` and `bar_color`; AnimationSet `ready`.
- `area_of_effect_at_aim`, `teleport_to_aim` and `shoot_projectile` aim at the caller's target when there is one.

### Aurelia
- Health and the class resources show as bars on plates; 36 characters have a ready stance.
- The Druid's hides: **Unshift** on the hide's own key; no shifting straight from one hide to another.
- **Charge skills wind up, hold and let go:** The Long Draw pulls back and holds, then looses with its sound on
  release (Hearthfire too).
- The Unsworn's lesson keys are gone. Every skill has a tag.

## v0.461 — A bumper alone no longer sets two focus corners (still beta)

### For players
- **Gamepad focus corners fixed.** Pressing and letting go of LB or RB on its own set your target into both of that
  side's focus corners. Now only LB / RB + D-pad Up or Down sets a corner, and only the one you pressed.

## v0.459 — Exit saves your hero, and Yes / No boxes answer your buttons (still beta)

### For players
- **Exit saves your hero.** Leaving through the System menu's Exit now saves every hero first, as closing the
  window always did. Before, a hero hosted on your own machine (every single-player game) lost what it had done
  since the last save.
- **Yes / No boxes answer your buttons.** A or Enter is Yes and B or Esc is No, even over the Keybinds and Gamepad
  pages (the reset box there only closed with a click).
- **Cleaner buttons.** Back, Reset, Save, Yes and No show the button that presses them and no longer wear a selection
  outline; the D-pad moves only through the rows.

### Aurelia
- Every skill now carries at least one tag, so the Skills page's filter finds all of them.

## v0.458 — A skills page for every body, a gamepad that reaches everything, and rules for campaigns (still beta)

### For players
- **The Skills page shows everything your body knows.** Each skill is in a grid, with a search box and a tag
  filter (Q / E). A skill you can't use yet is greyed out and says why ("Level 4", "Talent: …"). Pick one up and
  put it on a key; pick up a key's skill and press it again to take it off. Each form (a Druid's wolf, a
  specialty) keeps its own bar. While you are in a fight the bar can't change: the page says "Not while engaged".
- **Gamepads reach every page.** The skills are now a trigger and a face button: hold **LT** for skills 1–4 or
  **RT** for 5–8 and press **X / Y / A / B**; both triggers for skill 9. The resource tiles moved to a trigger and
  the **D-pad**. The D-pad on its own only targets, so picking a target never fires a skill. Saved pad bindings that
  were still on the old defaults move over by themselves.
- **Buttons show their button.** Yes / No boxes take **A** for Yes and **B** for No. The Keybinds and Gamepad pages
  save with **Start** and reset with **Y**. On a keyboard: Enter, Esc, Ctrl+S and Backspace.
- **Hold to scroll.** Hold a direction in any menu and the selection keeps moving.
- **The Character page works with a gamepad**: pick a slot, then an item, and read its tooltip.
- **Rewards you can read before you choose.** A quest reward's icon and name sit in the dialog; hover one, or step
  through them with **Q / E** (the shoulders), to see its tooltip.
- **Picking a target is not attacking it.** You fight back on your own only at an enemy you have already hit.
- **Talent trees are tabs of icons**, and a tree can be reset from the Talents page (**Y**). Menus with nothing to
  show are hidden.
- **The confirmation box** is centred, with even space around it.

### Aurelia
- **The story up front.** The welcome note opens with what happened to the king and his heir, lists the Callings by
  what they do, and names each teacher's place as the map does. New map labels for the town's teachers, and every
  place has a short description. Each quest tells you who to see next.
- **Clearer names.** One name for each thing: Brother-Knight Eskil, the Old Gate, the Moot Stone, the Town Scroll,
  the church. Description in dialogs is set in italic, apart from what people say.
- **Hardcore.** Swear it from your resources: if you fall, nobody reads your name back. A fallen hardcore hero can
  begin again as a fresh Unsworn.
- **Bosses** warn before their worst blows, call adds with a job, and have one cast you can interrupt.
- **Balance.** Healers' damage cooldowns, a cheaper Frost-Count, sturdier Warriors and Rogues, and a reworked
  Druid: Nightmare, and the Wolfskin, Bearskin and Crowskin specialties.
- **The launcher** has a Fullscreen box.

### For campaign makers
- **Main rules.** New optional Main fields set the campaign's global rules; every default plays as before:
  `show_talents`, `show_map`, `show_resources`, `show_character`, `show_skills`, `show_quests`, `allow_chat`,
  `allow_bar_changes`, `lock_bar_while_engaged`, `engaged_seconds`, `allow_talent_changes`, `travel_from_anywhere`,
  `allow_minion_renaming`, `combat_text`, `default_react_automatically`, `default_mouse_over_casting`,
  `default_walk`, `respawn_scale` and `max_players`. See the [Main reference](/reference/entities.html#main).
- **Known skills.** `Actor.skills` lists every skill the body knows. A Skill's `if` locks it until the condition
  holds, with `locked` as the reason; the engine fills empty keys as skills unlock. Skills take `tags` for the
  Skills page's filter.
- **Previews in dialogs.** {% raw %}`{{preview:key}}`{% endraw %} shows a Resource's, Measure's or Skill's icon and name, with its tooltip.
- **`@acted_on`** is 1 when the caller's last act landed on the target, for reactions that should only answer a
  fight the player started.
- **Fixes.** NPC Timer start delays and Strategy ticks are spread by spawn order, so NPCs no longer bunch onto the
  same frames.

## v0.441 — Footsteps in time, pets that wait for you, and quieter steps (still beta)

### For players
- **Footsteps in time.** Every person, Calling and humanoid monster puts its feet down as often as its steps sound,
  walking or running. Footsteps are also much quieter.
- **Pets and minions wait for you.** Clicking an enemy to look at it no longer starts a fight. Your pet goes in once
  you attack, or once the enemy does. The Attack order (Ctrl+1) sends it in first.
- **Beast's Eyes** (Hunter, from Kettil): steer your pet by hand for 15 seconds. Use it again to come back.
- **Tame and Pet on the bar.** A Hunter with no pet sees Tame on the resource bar; once tamed, Pet takes its place.
- **Arrive in front of the gate.** Walking from Lantern's Rest to the moor puts you on the road outside the Mud Gate,
  and the Cathedral's portcullis lands you straight in front of it.
- **The Portal Scroll** shows a casting animation through its 10 seconds.
- **Health has a menu:** drink a Healing Draught from it (Shift+1).
- **Small changes.** Lie Still is now called Hide. Releasing a pet closes the menu. A fallen hero's skill bar is empty.
  Skill cooldowns show the skill's own icon. The focus-corner pin buttons are gone (the focus keys still pin).
  Utilities have their own chip in the resources view.

- **Scrolls for places.** The Scroll of Lantern's Rest (sold by Widow Pell) takes you to Tallow Square; the Scroll of the
  Vigil Lamps (sold by Brother-Knight Osk) takes you to his lamps before the Vigil Gate. Each is sold only where it
  leads. Your old Portal Scrolls are now Scrolls of Lantern's Rest.
- **The moor's wanderers react to the dead.** The Road Warden fights monsters that come close; the Wick Lamp-Tender
  runs from them.

### For campaign makers
- **NPC Timers stay staggered in long sessions.** A timer's start delay used the actor's instance id as a float,
  which lost its fraction once ids grew large, so every NPC ticked together again.

## v0.438 — Skill shots, ground you can feel, and keys for every tile (still beta)

### For players
- **Aim where you mean.** Your aim is called your heading. The mouse aims, or the arrow keys, or the right stick:
  whichever you used last. Casting at a target no longer steals the aim you set.
- **Skill shots.** Skills that fly along your aim and hit what they meet, blasts that land where the mouse points, and
  blinks to where you aim. A projectile shows at once, so you can watch it fly.
- **Keys for the tiles above your skill bar.** Shift+1–9 use the first nine (on a gamepad, hold RT: the D-pad for 1–4,
  X/Y/B/A for 5–8, R3 for 9). A tile's tooltip names its key. On the gamepad, skill 9 moves to LT+R3.
- **Minion orders on Ctrl+1–4** (were F1–F4). If you never changed those keys, your settings move over by themselves.
- **Shift+1 is not 1.** A key held with Shift or Ctrl no longer also does what the plain key does.
- **Ground you can feel.** Footsteps change with the ground, and some ground slows you or does something as you step on
  it. Fliers are above it all.
- **No more getting stuck.** Keyboard and stick movement stay on ground you can walk on.
- **Smoother dialogs.** Moving to a new page in a dialog shows the finished page, with no flash of the old one.
- **Faster map changes.** Entering a crowded map no longer freezes for seconds.
- **Small fixes.** Sending a character again to a spot it fell short of now walks there. HUD tooltips say what a
  button is. The Minions button on the left is gone (the minion strip still shows and hides with I). The launch form
  calls the secret a Password.

### For campaign makers
- **`heading`** replaces `bearing` everywhere: the Actor field, the radial actions, particle drift. Built-in measures
  `heading` and `aim_reach` (how far the mouse points, while it aims).
- **Skill-shot actions:** `shoot_projectile` (a look actor flies along the heading; the first actor it meets, or every
  one with `pierce`, gets the action with the shooter as caller), `area_of_effect_at_aim` and `teleport_to_aim`.
- **Ground surfaces:** a `Surface` entity and `Tile.surface` give footsteps, pace and enter/exit actions by tile;
  measure `surface_speed`.
- **New actions from earlier this cycle:** `rename_target` (players name their pets), `control_target` /
  `release_control_self` (mind control, possession), vision sources for minions, and `open_waypoints` with `anywhere`.

## v0.423 — New target keys and screen effects that reach every player (still beta)

### For players
- **New target keys.** Q and E change the target group; Z picks the nearest target, C the previous one. Tab still
  cycles to the next. If you never changed these keys, your settings move over by themselves; if you rebound any of
  them, all four are left as you set them.
- **Smaller target-group icons** on the HUD, and the crossed swords that show you are auto-attacking are now white,
  like the plate's other icons.

### For campaign makers
- **Screen effects reach the right player.** `show_overlay`, `hide_overlay`, `clear_overlays` and
  `set_overlay_opacity` now change the screen of the player they are about: the caller's player, or the target's
  when the caller isn't a player. With no player involved (weather from a prop or a timer), every player sees it.
  Before, only the host's screen changed. Effects stack, the one shown last on top.

## v0.418 — Waypoints, gamepads and a clearer map (still beta)

### For players
- **Volume controls.** Options sets the master volume, music and ambience, and effects.
- **Gamepad defaults like FFXIV.** Hold a trigger to open a cross hotbar of skills. B talks to and opens things;
  each button does everything bound to it.
- **Waypoints you stand at.** Walk up to a lit waypoint to remember it, then use it to travel to any other you've
  found.
- **Your explored map is saved when you play as a client.** Before, only the host's was kept.
- **Party plates.** A player you pin in a focus corner stays there, even on another map.
- **Place names on the map.** Areas are named on the map page. Names never cover icons or each other; a short line
  points to a name that had to move. Waypoint icons grow and shrink with the zoom.
- **Small HUD touches.** The target-group row's "All" is now a circle icon with a tooltip. Plates show crossed swords
  while you're auto-interacting with that actor. Minion bar icons are smaller.
- **Fixes.** Enemy attack animations now play for clients. Walking up to a target stops at its edge. The loading
  screen waits for your own character.

### For campaign makers
- **`open_waypoints`** opens the waypoint list from any action, for example a lamp you talk to.
- A Waypoint with no `menu` is a **place name**: it labels the map and can't be travelled to.
- New page: [Testing your campaign](/manual/guides/testing-your-campaign.html), from `--validate` to scripted
  two-player tests.

## v0.410 — An easier map (still beta)

### For players
- **Map controls you can click.** A d-pad in the corner pans the map (its middle button brings you back), and
  + / − zoom. Each button's tooltip shows its key.
- **Group filters on the map.** The icons at the top of the map are the same group icons as on the HUD. Click one
  to hide or show that group's dots; it also tells you what each colour means.
- **Click a waypoint to use it.** Before, only Enter worked. Rest the mouse on a waypoint to read its name and
  description.
- **The map no longer disappears** when a waypoint is selected.

## v0.408 — Auto-interact, reactions and haste (still beta)

### For players
- **Your character fights back.** When an enemy hits you and you're standing still with no other target (or it
  *is* your target), your character swings back on its own. It never switches a target you picked, never pulls a
  healer off an ally, and never turns you around while you run. Turn it off in Options: **React Automatically**.
- **Clicking an enemy you're standing on works.** Up close your own character could be "in front" of the enemy, so
  a right-click hit you and stopped your attack. A click now picks the enemy.

### For campaign makers
- **Auto-attack is now auto-interact** (it repeats any interaction: a swing, a heal, tending a crop). Renamed with
  no aliases while we're in beta: `auto_attack` → `auto_interact`, `auto_attack_range` → `auto_interact_range`,
  `auto_attack_interval` → `auto_interact_interval`, `start_auto_attack` → `start_auto_interact`,
  `stop_auto_attack_self` → `stop_auto_interact_self`. Rename these in your campaign.
- **`reaction`** on an Actor runs whenever another actor's action lands on it (the counterpart of `on_interact`),
  filtered by its own `if`.
- **`auto_interact_speed`**: a dice percentage, read before each repeat. Point it at a stat for haste and slows.
- `start_auto_interact` takes an optional `chase: false`; new built-in values `auto_interacting`, `moving` and
  `@is_target`.
- The [Auto-attack recipe](/recipes/auto-attack.html) shows all of it: right-click to attack, fight back, haste.

## v0.407 — Character page and HUD fixes (still beta)

A small update on top of the 0.405 release candidate.

### For players
- **One target plate, always.** An old target's plate could stay at the top of the screen beside the new one
  after you changed form or map, or talked to someone. Now there is only ever one.
- **Character page items are icons.** Pick a slot and what fits it shows as a grid of icons. Rest the mouse on an
  item (or on a slot) to see its name and what it does. The item you're wearing has a gold border.
- **New focus corner icon.** The corners show a small figure in crosshairs instead of a pin.

### For campaign makers
- **`paired` slots.** A Slot with `paired: true` says that `worn[i]` goes with `choices[i]`, so the Character page
  can mark the worn item. Both lists must be the same length. See the [Slot reference](/reference/entities.html#slot)
  and the [Character page recipe](/recipes/character-page.html). Campaigns that use it need 0.407 or newer.

## v0.405 — Release candidate (still beta)

**Isometry 0.405 is a release candidate.** It is still a beta, but everything below is finished, tested (1,990
automated tests, all passing) and played in a full campaign, **Aurelia**. This is
everything since 0.401.

### For players
- **Quests page (J).** Every quest you've started, what to do now, and the steps you've done. Tick
  *Show completed* to see finished ones.
- **Character page (U).** What you wear in each slot and your key stats. Pick a slot to swap gear.
- **Talent trees (P).** Spend points from the bottom row up; each talent shows what it does.
- **Auto-attack.** Right-click an enemy and your character keeps swinging until it dies, you change target or you
  walk away. Casting a skill in between doesn't reset your swing.
- **Tab cycles targets**, **E** picks the nearest, and **hold Alt** (or the new eye button) to outline everything
  you can target, as in Diablo.
- **Focus corners (R T F G)** keep a character's plate in a corner of the screen. Each corner now shows a pin:
  click it to pin your target, right-click to clear it, and press **H** to clear them all. A pinned character who
  leaves the world now leaves its corner too.
- **Click the icon on any plate** to interact with that character.
- **Skill tooltips show real numbers**, worked out from your own stats ("12–17 damage"), and skills you can't use
  right now (no resource, on cooldown, out of range) are darkened on the hotbar.
- **Conversations are a list of spoken replies**, with stat checks such as `[CHA 12]` shown up front.
- Minions: a strip under your target shows them with their orders (F1–F4).
- Smaller things: a walk/run toggle (N), a follow key (V), dimmer HUD icons, five HUD buttons a side, an Interact
  flag, an on-screen keyboard for gamepads, long names that fit their plates, and campaign credits in the System
  menu.

### For campaign creators
- **New entities:** `Quest` and `Step` (the Quests page), `Sheet`, `Slot` and `Stat` (the Character page),
  `Tree` and `Talent` (talent trees) and `Nav` (extra pathfinding points).
- **New fields:** `Actor.auto_attack` / `auto_attack_interval` / `auto_attack_range`, `Actor.on_interact`,
  `Actor.icon` and `Group.icon` (shown on plates), `Deployment.respawn` (monsters come back), `Skill.ready` and
  `Skill.in_range` (hotbar readiness), `Condition.all`, `Menu.hide_unavailable`, `Resource.combat_text` and
  `tags`, `Sound.volume` and `range`, and `Main.credits`.
- **New actions:** `start_auto_attack`, `stop_auto_attack_self`, `play_sound_self` / `play_sound_target`,
  `move_home_self`, minion commands (`follow_master` with formations, `each_minion`, `target_master`), and
  `echo_*` gained a public/private audience, a colour and a duration.
- Skill descriptions accept {% raw %}`{{range: <dice>}}` and `{{dice: <dice>}}`{% endraw %}.
- **Test your campaign with scripts:** `--ui-script` plays keys and clicks and checks the screen, with PASS/FAIL
  lines. See [Test your campaign with UI scripts](/manual/guides/test-with-ui-scripts.html).
- The validator now rejects a map without a tilemap, a tilemap without a tileset, and an incomplete tileset.
- **Seven new recipes:** [quest log](/recipes/quest-log.html), [talent trees](/recipes/talent-trees.html),
  [character page](/recipes/character-page.html), [auto-attack](/recipes/auto-attack.html),
  [monsters that come back](/recipes/respawning-monsters.html),
  [skill tooltips and readiness](/recipes/skill-tooltips-and-readiness.html) and
  [credits](/recipes/campaign-credits.html). Every recipe's example is validated against this release.

### Multiplayer
- Tested end to end with real processes: host alone, host with two clients, a dedicated server with two clients,
  a client quitting and rejoining, and a client crashing mid-fight (the others carry on and the lost player is
  removed).
- Fixed: late joiners now see current values; appearance changes reach every player; a change of form no longer
  leaves ghost bodies or hides the world; discovered waypoints survive a respawn; any-peer messages check who sent
  them.

### Performance
Measured on an Apple M5 with the full Aurelia campaign (about 1,000 actors over three maps), per frame at 60 fps
(the budget is 16.7 ms): idle 0.4 ms, walking the moor 2.5 ms, a four-player fight 4.5 ms. On average a host stays
under budget with 8 players in one fight (8.7 ms) and with 500 monsters awake at once (14 ms).

### Isometry Editor
The editor now matches this release: every new entity and field appears in the inspector, options with a fixed
set of words (such as a message's audience) are drop-downs, and `Nav` points can be placed on the map painter.

## v0.401 — Open beta

**Isometry is now in open beta.** This release covers roughly three months of work bringing
the framework to a public, playable state — gameplay, multiplayer, authoring, and a brand-new
documentation site.

### Gameplay &amp; controls
- Click to select an actor, click the ground to move, and click again to act — mouse-driven
  play throughout.
- Movement keys and the facing keys now update an actor's bearing and heading, so you face
  the way you move or aim.
- The cursor reacts to what's under it (move, target, interact).
- Actor-to-actor interactions now resolve edge-to-edge ("base to base") instead of from
  centers, so reach feels right.
- You can move while a dialog or menu is open; talking to someone and then walking away (or
  clicking empty ground) closes the conversation cleanly.
- **Flying actors**: actors can be set to fly over walls and obstacles, stopped only by a
  new impassable **boundary** terrain — with fly/land actions and a flying state you can
  check in your own logic.
- **Null actor**: leave a campaign's starting actor unset and players begin as an invisible,
  immovable spectator — ideal for letting players pick their hero. See
  [Campaign structure](/manual/core-concepts/campaign-structure.html#the-main-entity).

### Camera &amp; map view
- A pop-out **map view** that opens from the bottom of the screen with its own zoom, pan
  (movement/look keys), and recenter-on-player.
- The world camera remembers your zoom level between sessions.
- Left-click on the map view centers the camera there.

### Skills &amp; actions
- Click to use skills from the hotbar.
- A skill's **charge** time can now affect action dice (e.g. scale damage by how long you held
  it), and the cast animation holds on its final frame while charging.
- Action parameters accept **dice expressions**, and resource minimums/maximums can be dice
  too — so values can roll at runtime.
- New **particle-effect** actions to attach and remove cosmetic effects on actors.
- Movement tracks accept ordered, numbered waypoints; teleport resumes travel to your
  original destination after the jump.

### Multiplayer
- Teleports and facing now reach and replicate to the owning client correctly, so what you
  do shows up the same for everyone.
- A first-login hook and per-player login statistics.
- Stability fixes to actors updating correctly on everyone's screen, and joining a game while
  it's still loading.

### Interface
- Menus (resources, skills, system, and more) now have outlined, keyboard-navigable slots, a
  dedicated description panel, and a theme-aware selection outline; keybind and gamepad
  screens are fully keyboard-navigable.
- Focus plates show an actor's group name in the group's color.
- The system info screen scrolls with the arrow keys.
- Reworked the validation-error screen and added syntax highlighting to the error log.
- Resource icons fit their slots, a placeholder shows for missing icons, and various spacing
  and theme-opacity polish.
- Timed-hold keybinds with a configurable hold time.

### Campaign authoring
- Stronger validation: full dice-notation checking and per-action parameter checking, so
  mistakes surface before the game runs.
- Actions may omit their function to be animation-only or chain-only.
- Bad or missing campaign names now fail gracefully instead of crashing.
- Tiles can carry isolated navigation, and unused optional fields dissolve away on load.

### Platform
- Engine upgraded for performance and stability.
- Adopted a `major.commit-count` version scheme.
- All documentation moved to this website; the player log is written to `log.txt`.
