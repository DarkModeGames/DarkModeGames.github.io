# Screen cues for low health and low mana

**Problem.** In a busy fight players don't watch their health bar. They should *feel* it when they're close to
dying or out of mana, without another line of text.

**Pattern.** A full-screen [Overlay](/reference/entities.html#overlay) drawn between the world and the HUD: a red
vignette that pulses at low health, a steady blue one at low mana. A [Trigger](/reference/entities.html#trigger) on
the resource runs on every change and decides whether the cue should be on.

Two details make it work:

- **A shown flag.** Showing an overlay that is already showing restarts it, so on every hit the pulse would jump
  back to its first frame. A `healthCueResource` remembers that the cue is up: show it once when it starts, hide it
  once when it ends, and in between only change its opacity (brighter when critical).
- **Whose screen.** `show_overlay` called by a player goes to that player's screen only, so each player sees only
  their own cues.

```yaml
Resource:
  healthResource:
    name: Health
    default: 100
    min: '0'
    max: '100'
  manaResource:
    name: Mana
    default: 100
    min: '0'
    max: '100'
  healthCueResource:
    name: Low health shown
    default: 0
    min: '0'
    max: '1'
    reveal: 999999
  manaCueResource:
    name: Low mana shown
    default: 0
    min: '0'
    max: '1'
    reveal: 999999

Condition:
  healthLowCondition:
    left: '$healthResource'
    operator: '<='
    right: '35'
  healthCriticalCondition:
    left: '$healthResource'
    operator: '<='
    right: '15'
  healthCueShownCondition:
    left: '$healthCueResource'
    operator: '=='
    right: '1'
  manaLowCondition:
    left: '$manaResource'
    operator: '<='
    right: '20'
  manaCueShownCondition:
    left: '$manaCueResource'
    operator: '=='
    right: '1'

Parameter:
  healthCueParameter:
    key: resource
    value: healthCueResource
  manaCueParameter:
    key: resource
    value: manaCueResource
  lowHealthOverlayParameter:
    key: overlay
    value: lowHealthOverlay
  lowManaOverlayParameter:
    key: overlay
    value: lowManaOverlay
  strongParameter:
    key: opacity
    value: '1.0'
  dimParameter:
    key: opacity
    value: '0.6'
  onParameter:
    key: value
    value: '1'
  offParameter:
    key: value
    value: '0'

Vector:
  screenSizeVector:
    x: 480
    y: 270

Overlay:
  lowHealthOverlay:
    texture: assets/low_health.png
    size: screenSizeVector
    frames: [0, 1, 2, 3, 4, 5]
    loop: true
    rate: 0.5
    opacity: 0.6
    tile: false
  lowManaOverlay:
    texture: assets/low_mana.png
    size: screenSizeVector
    frames: [0, 1]
    loop: true
    rate: 0.25
    opacity: 0.8
    tile: false

Action:
  # --- health: on, off, or just brighter/dimmer ---
  healthCueAction:
    if: healthLowCondition
    then: healthCueOnAction
    else: healthCueOffAction
  healthCueOnAction:
    if: healthCueShownCondition
    then: healthCueLevelAction
    else: healthCueFlagAction
  healthCueFlagAction:
    do: set_resource_self
    parameters: [healthCueParameter, onParameter]
    then: healthCueShowAction
  healthCueShowAction:
    do: show_overlay
    parameters: [lowHealthOverlayParameter]
    then: healthCueLevelAction
  healthCueLevelAction:
    if: healthCriticalCondition
    do: set_overlay_opacity
    parameters: [lowHealthOverlayParameter, strongParameter]
    else: healthCueDimAction
  healthCueDimAction:
    do: set_overlay_opacity
    parameters: [lowHealthOverlayParameter, dimParameter]
  healthCueOffAction:
    if: healthCueShownCondition
    do: set_resource_self
    parameters: [healthCueParameter, offParameter]
    then: healthCueHideAction
  healthCueHideAction:
    do: hide_overlay
    parameters: [lowHealthOverlayParameter]
  # --- mana: on or off ---
  manaCueAction:
    if: manaLowCondition
    then: manaCueOnAction
    else: manaCueOffAction
  manaCueOnAction:
    if: manaCueShownCondition
    else: manaCueFlagAction
  manaCueFlagAction:
    do: set_resource_self
    parameters: [manaCueParameter, onParameter]
    then: manaCueShowAction
  manaCueShowAction:
    do: show_overlay
    parameters: [lowManaOverlayParameter]
  manaCueOffAction:
    if: manaCueShownCondition
    do: set_resource_self
    parameters: [manaCueParameter, offParameter]
    then: manaCueHideAction
  manaCueHideAction:
    do: hide_overlay
    parameters: [lowManaOverlayParameter]

Trigger:
  healthCueTrigger:
    resource: healthResource
    action: healthCueAction
  manaCueTrigger:
    resource: manaResource
    action: manaCueAction

Actor:
  heroActor:
    name: Hero
    sprite: heroSprite
    triggers: [healthCueTrigger, manaCueTrigger]
```

**Entities used.** [`Action`](/reference/entities.html#action), [`Actor`](/reference/entities.html#actor), [`Condition`](/reference/entities.html#condition), [`Overlay`](/reference/entities.html#overlay), [`Parameter`](/reference/entities.html#parameter), [`Resource`](/reference/entities.html#resource), [`Trigger`](/reference/entities.html#trigger), [`Vector`](/reference/entities.html#vector)

**Gotchas.**

- Draw the art as a **vignette**: clear in the middle, colour only at the edges, so the fight stays readable. Tell
  the cues apart by colour and edge (a pulse for health, a smooth steady glow for mana), not by covering more screen.
- Overlays stack: the one shown last draws on top. Two cues at once blend at the edges, which reads fine when they
  are vignettes.
- When the body changes (a respawn, a change of form) the overlay layer is still showing but the new body's flag is
  `0`. Add a [spawn hook](/recipes/spawn-hook.html) that hides every cue and clears every flag; the next change of
  health or mana brings back any that still apply.
- For a "you have fallen" screen, show a dark wash from the death chain itself, before the body changes, and hide it
  when the player rises (see [Respawn on death](/recipes/respawn-on-death.html)).
- Compare against max health as a percentage when it changes with level:
  `left: '$healthResource*100'`, `right: '$maxHealthMeasure*35'`.
