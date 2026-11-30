# A trainer who sells new skills

**Problem.** Nine hotbar slots fill up fast. Players should be able to buy different skills from a trainer and
choose which one sits in a slot, with sensible barriers so a level 1 character can't buy the best one.

**Pattern.** The trainer's [Menu](/reference/entities.html#menu) has one option per skill for sale, with
`hide_unavailable: true`. Each option's Action checks the barriers one at a time (level, an attribute, gold), so a
refusal can say exactly what is missing. Buying takes the gold, marks the skill owned, and puts it in its slot with
`set_skill_self`. A second option, shown only once it's owned, switches the slot back and forth.

Menu actions run with the **player** as caller and the trainer as target, so `$` reads the buyer.

```yaml
Resource:
  goldResource:
    name: Gold
    default: 0
    min: '0'
    max: '99999'
  levelResource:
    name: Level
    default: 1
    min: '1'
    max: '20'
  strengthResource:
    name: Strength
    default: 15
    min: '0'
    max: '100'
  sunderOwnedResource:
    name: Knows Sunder
    default: 0
    min: '0'
    max: '1'
    reveal: 999999

Condition:
  sunderNotOwnedCondition:
    left: '$sunderOwnedResource'
    operator: '=='
    right: '0'
  sunderOwnedCondition:
    left: '$sunderOwnedResource'
    operator: '=='
    right: '1'
  sunderLevelCondition:
    left: '$levelResource'
    operator: '>='
    right: '3'
  sunderStrengthCondition:
    left: '$strengthResource'
    operator: '>='
    right: '21'
  sunderGoldCondition:
    left: '$goldResource'
    operator: '>='
    right: '60'

Parameter:
  goldParameter:
    key: resource
    value: goldResource
  sunderOwnedParameter:
    key: resource
    value: sunderOwnedResource
  sunderPriceParameter:
    key: expression
    value: '60'
  oneValueParameter:
    key: value
    value: '1'
  sunderSkillParameter:
    key: skill
    value: sunderSkill
  strikeSkillParameter:
    key: skill
    value: strikeSkill
  slotTwoParameter:
    key: slot
    value: '2'
  needLevelParameter:
    key: message
    value: Reach level 3 first
  needStrengthParameter:
    key: message
    value: Need 21 Strength
  needGoldParameter:
    key: message
    value: Not enough gold
  learnedParameter:
    key: message
    value: Learned Sunder
  privateParameter:
    key: audience
    value: private

Action:
  # --- Buy: shown until owned; each barrier says what's missing ---
  buySunderAction:
    name: Learn Sunder (60 gold)
    if: sunderNotOwnedCondition
    then: buySunderLevelAction
  buySunderLevelAction:
    if: sunderLevelCondition
    then: buySunderStrengthAction
    else: needLevelAction
  buySunderStrengthAction:
    if: sunderStrengthCondition
    then: buySunderGoldAction
    else: needStrengthAction
  buySunderGoldAction:
    if: sunderGoldCondition
    do: minus_resource_self
    parameters: [goldParameter, sunderPriceParameter]
    then: buySunderOwnAction
    else: needGoldAction
  buySunderOwnAction:
    do: set_resource_self
    parameters: [sunderOwnedParameter, oneValueParameter]
    then: buySunderSlotAction
  buySunderSlotAction:
    do: set_skill_self
    parameters: [sunderSkillParameter, slotTwoParameter]
    then: learnedAction
  learnedAction:
    do: echo_self
    parameters: [learnedParameter, privateParameter]
  needLevelAction:
    do: echo_self
    parameters: [needLevelParameter, privateParameter]
  needStrengthAction:
    do: echo_self
    parameters: [needStrengthParameter, privateParameter]
  needGoldAction:
    do: echo_self
    parameters: [needGoldParameter, privateParameter]
  # --- Switch: shown once owned ---
  useSunderAction:
    name: Use Sunder in slot 2
    if: sunderOwnedCondition
    do: set_skill_self
    parameters: [sunderSkillParameter, slotTwoParameter]
  useStrikeAction:
    name: Use Strike in slot 2
    if: sunderOwnedCondition
    do: set_skill_self
    parameters: [strikeSkillParameter, slotTwoParameter]
  sunderEffectAction:
    name: Sunder
    time: 1.0
  strikeEffectAction:
    name: Strike
    time: 0.8

Skill:
  strikeSkill:
    name: Strike
    description: A plain, quick blow.
    start: strikeEffectAction
  sunderSkill:
    name: Sunder
    description: A heavy blow that cracks armour.
    start: sunderEffectAction

Menu:
  trainerMenu:
    name: Training
    hide_unavailable: true
    actions: [buySunderAction, useSunderAction, useStrikeAction]

Dialog:
  trainerDialog:
    title: Sergeant Holt
    text: "Sunder takes slot 2, in place of Strike. You need level 3, 21 Strength and 60 gold. Once you know it, you can switch back any time."

Actor:
  trainerActor:
    name: Sergeant Holt
    sprite: trainerSprite
  warriorActor:
    name: Warrior
    sprite: heroSprite
    skills: [strikeSkill]
```

Open `trainerDialog` and `trainerMenu` from the trainer's `on_interact` (see
[Menus, dialogs, and waypoints](/manual/guides/menus-dialogs-waypoints.html)).

**Entities used.** [`Action`](/reference/entities.html#action), [`Actor`](/reference/entities.html#actor), [`Condition`](/reference/entities.html#condition), [`Dialog`](/reference/entities.html#dialog), [`Menu`](/reference/entities.html#menu), [`Parameter`](/reference/entities.html#parameter), [`Resource`](/reference/entities.html#resource), [`Skill`](/reference/entities.html#skill)

**Gotchas.**

- With `hide_unavailable`, only the option's **first** `if` decides whether it's listed. Keep that one about
  "should this show at all" (not owned yet), and check the barriers further down the chain, where a refusal can say
  what is missing. A hidden option tells the player nothing.
- If level-ups rebuild the hotbar (a skill unlocked at level 4, say), they must read which skill the player chose
  for each slot, or the next level-up quietly puts Strike back. Keep a `slot2ChoiceResource` and have the level-up
  chain deal from it.
- `set_skill_self` swaps are kept in the player's save, and survive a change of form.
- Say the barriers in the trainer's dialog too. Players should know what to work towards before they try.
- Barriers that grow with the slot work well: an early slot's alternative at level 3, a deeper one at 7 that also
  asks for talent points spent.
