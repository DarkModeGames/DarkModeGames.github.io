# Tutorial: Build a Small RPG

The [demo](/manual/tutorial/build-the-demo.html) has a hero, a skill and a guard, but no rules: nobody can win or lose. This tutorial turns it into a small, complete game. You hunt wolves, fall and get up again, gain levels, pick up loot, buy a sword, finish a quest and learn a fire bolt.

Each step adds one system and ends with a campaign that works, so **zip and play after every step**. You can also [download the finished game](/assets/examples/smallrpg.zip).

The [recipes](/recipes/) show each of these systems alone, with more options. This page shows how they fit **together**.

## Before you start

Finish [Build the demo](/manual/tutorial/build-the-demo.html), or [download it](/assets/examples/demo.zip) and unzip it. Then:

1. Copy the `demo` folder and name the copy `smallrpg`.
2. Download these images into `smallrpg/assets/`:
   - [wolf.png](/assets/tutorial/wolf.png), [fallen.png](/assets/tutorial/fallen.png), [bag.png](/assets/tutorial/bag.png), [merchant.png](/assets/tutorial/merchant.png) and [bolt.png](/assets/tutorial/bolt.png)
   - [icon_level.png](/assets/tutorial/icon_level.png), [icon_sword.png](/assets/tutorial/icon_sword.png), [icon_bread.png](/assets/tutorial/icon_bread.png), [icon_quest.png](/assets/tutorial/icon_quest.png) and [icon_bolt.png](/assets/tutorial/icon_bolt.png)

Where a file name is followed by "the whole new file", replace everything in it.

> Tip: start each play test with a new `--username`. The engine saves each player's position and numbers, so an old character keeps its old values.

## Step 1: A bigger field, with wolves in it

The guard goes. He will come back in Step 6 with a better job.

Delete `guard.yaml`.

The field grows to 28 by 28 cells.

`maps/floor`, the whole new file:

```
GGGGGGGGGGGGGGGGGGGGGGGGGGGG
GGGGGGGGGGGGGGGGGGGGGGGGGGGG
GGGGGGGGGGGGGGGGGGGGGGGGGGGG
GGGGGGGGGGGGGGGGGGGGGGGGGGGG
GGGGGGGGGGGGGGGGGGGGGGGGGGGG
GGGGGGGGGGGGGGGGGGGGGGGGGGGG
GGGGGGGGGGGGGGGGGGGGGGGGGGGG
GGGGGGGGGGGGGGGGGGGGGGGGGGGG
GGGGGGGGGGGGGGGGGGGGGGGGGGGG
GGGGGGGGGGGGGGGGGGGGGGGGGGGG
GGGGGGGGGGGGGGGGGGGGGGGGGGGG
GGGGGGGGGGGGGGGGGGGGGGGGGGGG
GGGGGGGGGGGGGGGGGGGGGGGGGGGG
GGGGGGGGGGGGGGGGGGGGGGGGGGGG
GGGGGGGGGGGGGGGGGGGGGGGGGGGG
GGGGGGGGGGGGGGGGGGGGGGGGGGGG
GGGGGGGGGGGGGGGGGGGGGGGGGGGG
GGGGGGGGGGGGGGGGGGGGGGGGGGGG
GGGGGGGGGGGGGGGGGGGGGGGGGGGG
GGGGGGGGGGGGGGGGGGGGGGGGGGGG
GGGGGGGGGGGGGGGGGGGGGGGGGGGG
GGGGGGGGGGGGGGGGGGGGGGGGGGGG
GGGGGGGGGGGGGGGGGGGGGGGGGGGG
GGGGGGGGGGGGGGGGGGGGGGGGGGGG
GGGGGGGGGGGGGGGGGGGGGGGGGGGG
GGGGGGGGGGGGGGGGGGGGGGGGGGGG
GGGGGGGGGGGGGGGGGGGGGGGGGGGG
GGGGGGGGGGGGGGGGGGGGGGGGGGGG
```

`maps/walls`, the whole new file (each middle line is an `X`, 26 spaces and an `X`):

```
XXXXXXXXXXXXXXXXXXXXXXXXXXXX
X                          X
X                          X
X                          X
X                          X
X                          X
X                          X
X                          X
X                          X
X                          X
X                          X
X                          X
X                          X
X                          X
X                          X
X                          X
X                          X
X                          X
X                          X
X                          X
X                          X
X                          X
X                          X
X                          X
X                          X
X                          X
X                          X
XXXXXXXXXXXXXXXXXXXXXXXXXXXX
```

A cell on line `L`, character `C` (both counted from 0) is at world position `x = 16 × (L + C) + 16`, `y = 8 × (L − C)`. The hero starts at the west end and the wolves live in the east.

`map.yaml`, the whole new file:

```yaml
Map:
  demoMap:
    name: The Wolf Field
    tilemap: demoTileMap
    spawn: heroStart
    deployments: [wolfOneDeploy, wolfTwoDeploy, wolfThreeDeploy]
Vector:
  heroStart:
    x: 144
    y: 0
  wolfOnePos:
    x: 624
    y: -24
  wolfTwoPos:
    x: 672
    y: 32
  wolfThreePos:
    x: 752
    y: 0
Deployment:
  wolfOneDeploy:
    actor: wolfActor
    location: wolfOnePos
    respawn: 30
  wolfTwoDeploy:
    actor: wolfActor
    location: wolfTwoPos
    respawn: 30
  wolfThreeDeploy:
    actor: wolfActor
    location: wolfThreePos
    respawn: 30
```

`respawn: 30` brings a dead wolf back after 30 seconds, once every player is more than 400 pixels from its spot. That is why the wolves live far from the start.

Now the wolf. Its strategy is a checklist like the guard's, with one more line so it gives up a long chase:

1. Until my target is alive, look for the nearest player.
2. Until my target is within 200 pixels, forget it and walk home.
3. Until I am within 40 pixels, run at it.
4. Bite, for ever. (`never` is a goal that is never met.)

`wolf.yaml`:

```yaml
Actor:
  wolfActor:
    name: Grey Wolf
    sprite: wolfSprite
    group: enemyGroup
    base: 8
    speed: 0.8
    perception: 80
    salience: 60
    public: [health]
    strategy: wolfStrategy
Sprite:
  wolfSprite:
    texture: /assets/wolf.png
    animation_set: personAnimSet
    size: frameSize
    margin: wolfMargin
Inset:
  wolfMargin:
    top: 7
    right: 3
    bottom: 1
    left: 3
Strategy:
  wolfStrategy:
    behaviors: [wolfFindBehavior, wolfGiveUpBehavior, wolfChaseBehavior, wolfBiteBehavior]
Behavior:
  wolfFindBehavior:
    goals: [targetAlive]
    action: wolfFindAction
  wolfGiveUpBehavior:
    goals: [targetNear]
    action: wolfGiveUpAction
  wolfChaseBehavior:
    goals: [targetClose]
    action: wolfChaseAction
  wolfBiteBehavior:
    goals: [never]
    action: wolfBiteAction
Condition:
  targetAlive:
    left: '@health'
    operator: '>'
    right: '0'
  targetNear:
    left: $distance_to_target
    operator: <=
    right: '200'
  targetClose:
    left: $distance_to_target
    operator: <=
    right: '40'
  never:
    left: '0'
    operator: '=='
    right: '1'
Action:
  wolfFindAction:
    do: target_nearest_in_group
    parameters: [playerGroupParam]
  wolfGiveUpAction:
    do: clear_target_self
    then: wolfGoHomeAction
  wolfGoHomeAction:
    do: move_home_self
  wolfChaseAction:
    do: move_to_target
  wolfBiteAction:
    name: Bite
    time: 1.5
    do: minus_resource_target
    parameters: [healthParam, wolfBiteParam]
Parameter:
  playerGroupParam:
    key: group
    value: playerGroup
  wolfBiteParam:
    key: expression
    value: 1d3
```

The wolf notices you at about 120 pixels: its `perception` (80) plus your `salience` (40). That sum is every monster's aggro range.

**Play it.** Walk east. A wolf runs at you and bites. Run back west and it gives up.

## Step 2: Fighting

The demo's punch reaches any distance. Give it a reach, and let the player fight the usual way: right-click an enemy and keep swinging.

`actions.yaml`, the whole new file:

{% raw %}
```yaml
Skill:
  punchSkill:
    name: Punch
    description: 'Hit what you have targeted: {{range: 1d6+1}} damage.'
    icon: /assets/icon_punch.png
    start: punchAction
    in_range: inReach
  restSkill:
    name: Rest
    description: 'Sit for a moment and get back {{range: 1d4}} health.'
    icon: /assets/icon_rest.png
    start: restAction
Condition:
  inReach:
    left: $distance_to_target
    operator: <=
    right: '48'
  targetIsEnemy:
    left: '@isEnemy'
    operator: '=='
    right: '1'
Action:
  punchAction:
    name: Punch
    time: 0.6
    if: targetIsEnemy
    then: punchReachAction
  punchReachAction:
    if: inReach
    do: minus_resource_target
    parameters: [healthParam, punchDamageParam]
    else: tooFarAction
  tooFarAction:
    do: echo_self
    parameters: [tooFarParam, privateParam]
  restAction:
    name: Rest
    time: 3.0
    do: plus_resource_self
    parameters: [healthParam, restParam]
  attackItAction:
    do: start_auto_interact
Parameter:
  healthParam:
    key: resource
    value: health
  punchDamageParam:
    key: expression
    value: 1d6+1
  tooFarParam:
    key: message
    value: Too far away
  privateParam:
    key: audience
    value: private
  restParam:
    key: expression
    value: 1d4
Dialog:
  statusDialog:
    title: Status
    text: "Health: {{$health}} of 20\nGold: {{$gold}}"
```
{% endraw %}

The punch asks "is my target an enemy?" by reading `isEnemy`, a number that is 1 on wolves and 0 on everyone else. A number used like this is called a **tag**. Every actor starts with every Resource at its default, so each wolf has to set its own tag when it appears. It does that with a [`Trigger`](/reference/entities.html#trigger), which runs its action on the actor's first frame and again whenever its resource changes. The `if` makes sure it only acts once.

`tags.yaml`:

```yaml
Resource:
  isEnemy:
    name: Enemy
    default: 0
    min: '0'
    max: '1'
    reveal: 999999
Condition:
  notTagged:
    left: $isEnemy
    operator: '=='
    right: '0'
Action:
  becomeEnemyAction:
    if: notTagged
    do: set_resource_self
    parameters: [isEnemyParam, oneValueParam]
Trigger:
  becomeEnemyTrigger:
    resource: isEnemy
    action: becomeEnemyAction
Parameter:
  isEnemyParam:
    key: resource
    value: isEnemy
  oneValueParam:
    key: value
    value: '1'
```

`reveal: 999999` hides the tag from the player: a resource is only shown once it reaches its `reveal`.

Wolves need to die, too. A second Trigger watches their health.

`wolf-death.yaml`:

```yaml
Trigger:
  wolfDeathTrigger:
    resource: health
    action: wolfDeathAction
Condition:
  isDead:
    left: $health
    operator: <=
    right: '0'
Action:
  wolfDeathAction:
    if: isDead
    then: wolfGoneAction
  wolfGoneAction:
    do: despawn_self
```

Now tell the wolf about both Triggers, and about `on_interact`, the action that runs when a player right-clicks it. In `wolf.yaml`, add three lines to `wolfActor`. Here is the file again, the parts below `Actor` unchanged:

`wolf.yaml`, the whole new file:

```yaml
Actor:
  wolfActor:
    name: Grey Wolf
    sprite: wolfSprite
    group: enemyGroup
    base: 8
    speed: 0.8
    perception: 80
    salience: 60
    public: [health]
    strategy: wolfStrategy
    triggers: [becomeEnemyTrigger, wolfDeathTrigger]
    on_interact: attackItAction
Sprite:
  wolfSprite:
    texture: /assets/wolf.png
    animation_set: personAnimSet
    size: frameSize
    margin: wolfMargin
Inset:
  wolfMargin:
    top: 7
    right: 3
    bottom: 1
    left: 3
Strategy:
  wolfStrategy:
    behaviors: [wolfFindBehavior, wolfGiveUpBehavior, wolfChaseBehavior, wolfBiteBehavior]
Behavior:
  wolfFindBehavior:
    goals: [targetAlive]
    action: wolfFindAction
  wolfGiveUpBehavior:
    goals: [targetNear]
    action: wolfGiveUpAction
  wolfChaseBehavior:
    goals: [targetClose]
    action: wolfChaseAction
  wolfBiteBehavior:
    goals: [never]
    action: wolfBiteAction
Condition:
  targetAlive:
    left: '@health'
    operator: '>'
    right: '0'
  targetNear:
    left: $distance_to_target
    operator: <=
    right: '200'
  targetClose:
    left: $distance_to_target
    operator: <=
    right: '40'
  never:
    left: '0'
    operator: '=='
    right: '1'
Action:
  wolfFindAction:
    do: target_nearest_in_group
    parameters: [playerGroupParam]
  wolfGiveUpAction:
    do: clear_target_self
    then: wolfGoHomeAction
  wolfGoHomeAction:
    do: move_home_self
  wolfChaseAction:
    do: move_to_target
  wolfBiteAction:
    name: Bite
    time: 1.5
    do: minus_resource_target
    parameters: [healthParam, wolfBiteParam]
Parameter:
  playerGroupParam:
    key: group
    value: playerGroup
  wolfBiteParam:
    key: expression
    value: 1d3
```

And tell the hero which skill to repeat.

`hero.yaml`, the whole new file:

```yaml
Actor:
  heroActor:
    name: Hero
    sprite: heroSprite
    group: playerGroup
    base: 8
    speed: 1.0
    perception: 250
    salience: 40
    public: [health]
    private: [health, gold]
    skills: [punchSkill, restSkill]
    auto_interact: punchSkill
    auto_interact_interval: 1.5
    auto_interact_range: 40
```

Last, show damage as floating numbers: `combat_text: true` on health.

`resources.yaml`, the whole new file:

```yaml
Resource:
  health:
    name: Health
    icon: /assets/icon_health.png
    dialog: statusDialog
    default: 20
    min: '0'
    max: '20'
    combat_text: true
    bar: true
    bar_color: '#c83c3c'
  gold:
    name: Gold
    icon: /assets/icon_gold.png
    default: 5
    min: '0'
    max: '999'
Group:
  playerGroup:
    name: Players
    color: '#4080ff'
  enemyGroup:
    name: Enemies
    color: '#ff4040'
```

**Play it.** Right-click a wolf. You walk up and keep punching until it falls. Go back to the start, and half a minute later there is a new one.

## Step 3: Falling, and getting up again

At 0 health the hero should fall, lie there for five seconds, and get up at the start of the map.

The trick is a second actor. [`change_actor_self`](/reference/actions.html#change_actor_self) swaps the hero for **another body** and keeps everything else: the position, the name, every number. The fallen body can't move, has no skills, and belongs to no group a wolf looks for.

`falling.yaml`:

```yaml
Actor:
  fallenActor:
    name: Hero (fallen)
    sprite: fallenSprite
    group: fallenGroup
    base: 8
    speed: 0.0
    perception: 250
    salience: 40
    targetable: false
    private: [fallenSeconds, health]
    timers: [fallenTimer]
Group:
  fallenGroup:
    name: Fallen
    color: '#808080'
Sprite:
  fallenSprite:
    texture: /assets/fallen.png
    animation_set: fallenAnimSet
    size: frameSize
    margin: fallenMargin
Inset:
  fallenMargin:
    top: 20
    right: 0
    bottom: 0
    left: 3
AnimationSet:
  fallenAnimSet:
    name: Fallen
    animations: [standAnim]
    idle: standAnim
Resource:
  fallenSeconds:
    name: Getting up in
    icon: /assets/icon_health.png
    default: 0
    min: '0'
    max: '5'
    reveal: 1
Trigger:
  heroDeathTrigger:
    resource: health
    action: heroFallAction
Timer:
  fallenTimer:
    interval: '1'
    total: '0'
    action: fallenTickAction
Condition:
  stillDown:
    left: $fallenSeconds
    operator: '>'
    right: '0'
  downIsOver:
    left: $fallenSeconds
    operator: '=='
    right: '0'
Action:
  heroFallAction:
    if: isDead
    do: set_resource_self
    parameters: [fallenSecondsParam, fiveValueParam]
    then: heroFallSwapAction
  heroFallSwapAction:
    do: change_actor_self
    parameters: [fallenBodyParam]
  fallenTickAction:
    if: stillDown
    do: minus_resource_self
    parameters: [fallenSecondsParam, oneParam]
    then: fallenHomeAction
    else: riseAction
  fallenHomeAction:
    if: downIsOver
    do: teleport_self_to_vector
    parameters: [heroStartParam]
    then: fallenHealAction
  fallenHealAction:
    do: set_resource_self
    parameters: [healthParam, fullValueParam]
  riseAction:
    do: change_actor_self
    parameters: [heroBodyParam]
Parameter:
  fallenSecondsParam:
    key: resource
    value: fallenSeconds
  fiveValueParam:
    key: value
    value: '5'
  fullValueParam:
    key: value
    value: '9999'
  oneParam:
    key: expression
    value: '1'
  fallenBodyParam:
    key: actor
    value: fallenActor
  heroBodyParam:
    key: actor
    value: heroActor
  heroStartParam:
    key: location
    value: heroStart
```

Follow the chain: health hits 0, the Trigger starts the countdown and swaps the body. The fallen body's [`Timer`](/reference/entities.html#timer) ticks every second (`total: '0'` means for ever). When the countdown reaches 0 it goes home and heals. On the next tick it swaps back.

> Note: setting health to `9999` fills it, because a resource never goes past its `max`.

Add the Trigger to the hero.

`hero.yaml`, the whole new file:

```yaml
Actor:
  heroActor:
    name: Hero
    sprite: heroSprite
    group: playerGroup
    base: 8
    speed: 1.0
    perception: 250
    salience: 40
    public: [health]
    private: [health, gold]
    skills: [punchSkill, restSkill]
    auto_interact: punchSkill
    auto_interact_interval: 1.5
    auto_interact_range: 40
    triggers: [heroDeathTrigger]
```

**Play it.** Stand among the wolves and lose.

## Step 4: Experience and levels

A dying wolf gives experience to every hero nearby. It finds them with an area effect, which runs an action on **everyone** in a circle: heroes, other wolves and itself. So the action it runs must check who it hit. Heroes get their own tag, `isHero`.

A player's actor has an easier place to set a tag than a Trigger: `on_start`, which runs once, the first time that player joins.

`levels.yaml`:

```yaml
Resource:
  isHero:
    name: Hero
    default: 0
    min: '0'
    max: '1'
    reveal: 999999
  xp:
    name: Experience
    icon: /assets/icon_level.png
    default: 0
    min: '0'
    max: '99999'
  level:
    name: Level
    icon: /assets/icon_level.png
    default: 1
    min: '1'
    max: '10'
Measure:
  xpNeeded:
    name: Next level
    expression: $level*50
  maxHealth:
    name: Most health
    expression: 15+$level*5
Condition:
  enoughXp:
    left: $xp
    operator: '>='
    right: $xpNeeded
  belowTopLevel:
    left: $level
    operator: <
    right: '10'
  hitAHero:
    left: '@isHero'
    operator: '=='
    right: '1'
Trigger:
  levelUpTrigger:
    resource: xp
    action: levelUpAction
Action:
  beginAction:
    do: set_resource_self
    parameters: [isHeroParam, oneValueParam]
  levelUpAction:
    if: enoughXp
    then: levelUpPayAction
  levelUpPayAction:
    if: belowTopLevel
    do: minus_resource_self
    parameters: [xpParam, xpNeededParam]
    then: levelUpRaiseAction
  levelUpRaiseAction:
    do: plus_resource_self
    parameters: [levelParam, oneParam]
    then: levelUpHealAction
  levelUpHealAction:
    do: set_resource_self
    parameters: [healthParam, fullValueParam]
    then: levelUpSayAction
  levelUpSayAction:
    do: echo_self
    parameters: [levelUpMessageParam]
  rewardAction:
    do: area_of_effect_at_self
    parameters: [rewardRadiusParam, rewardEachParam]
    then: wolfGoneAction
  rewardOneAction:
    if: hitAHero
    do: plus_resource_target
    parameters: [xpParam, wolfXpParam]
Parameter:
  isHeroParam:
    key: resource
    value: isHero
  xpParam:
    key: resource
    value: xp
  levelParam:
    key: resource
    value: level
  xpNeededParam:
    key: expression
    value: $xpNeeded
  wolfXpParam:
    key: expression
    value: '20'
  levelUpMessageParam:
    key: message
    value: Level up!
  rewardRadiusParam:
    key: radius
    value: '300'
  rewardEachParam:
    key: action
    value: rewardOneAction
```

A [`Measure`](/reference/entities.html#measure) is a number worked out from others, always up to date. `maxHealth` is 20 at level 1 and 5 more each level.

The order in the level-up chain matters: **pay** the experience first, then raise the level, because the price reads the level.

Put the reward into the wolf's death.

`wolf-death.yaml`, the whole new file:

```yaml
Trigger:
  wolfDeathTrigger:
    resource: health
    action: wolfDeathAction
Condition:
  isDead:
    left: $health
    operator: <=
    right: '0'
Action:
  wolfDeathAction:
    if: isDead
    then: rewardAction
  wolfGoneAction:
    do: despawn_self
```

Health now uses `maxHealth`. Wolves have the Measure too, and they stay at level 1, so they keep 20.

`resources.yaml`, the whole new file:

```yaml
Resource:
  health:
    name: Health
    icon: /assets/icon_health.png
    dialog: statusDialog
    default: 20
    min: '0'
    max: $maxHealth
    combat_text: true
    bar: true
    bar_color: '#c83c3c'
  gold:
    name: Gold
    icon: /assets/icon_gold.png
    default: 5
    min: '0'
    max: '999'
Group:
  playerGroup:
    name: Players
    color: '#4080ff'
  enemyGroup:
    name: Enemies
    color: '#ff4040'
```

`hero.yaml`, the whole new file:

```yaml
Actor:
  heroActor:
    name: Hero
    sprite: heroSprite
    group: playerGroup
    base: 8
    speed: 1.0
    perception: 250
    salience: 40
    public: [health, level]
    private: [health, gold, level, xp]
    skills: [punchSkill, restSkill]
    auto_interact: punchSkill
    auto_interact_interval: 1.5
    auto_interact_range: 40
    on_start: beginAction
    triggers: [heroDeathTrigger, levelUpTrigger]
```

**Play it** with a new username (`on_start` runs only the first time a player joins). Three wolves make level 2.

## Step 5: Loot

A dead wolf leaves a bag. Walk over it to take the gold. The bag is an actor with an `on_touch` action: the bag is the caller, and the player who touched it is the target.

The wolf doesn't drop the bag: it **turns into** it, with the same `change_actor_self` that made the hero fall. (Spawning one wouldn't work. Whatever an actor spawns belongs to it, and vanishes when it does.)

`loot.yaml`:

```yaml
Actor:
  bagActor:
    name: Loot
    sprite: bagSprite
    base: 8
    speed: 0.0
    salience: 120
    targetable: false
    on_touch: takeBagAction
    timers: [bagRotTimer]
Timer:
  bagRotTimer:
    interval: '60'
    total: '0'
    action: bagGoneAction
Sprite:
  bagSprite:
    texture: /assets/bag.png
    animation_set: bagAnimSet
    size: frameSize
    margin: bagMargin
Inset:
  bagMargin:
    top: 12
    right: 9
    bottom: 1
    left: 9
AnimationSet:
  bagAnimSet:
    name: Bag
    animations: [standAnim]
    idle: standAnim
Action:
  takeBagAction:
    do: plus_resource_target
    parameters: [goldParam, bagGoldParam]
    then: bagGoneAction
  bagGoneAction:
    do: despawn_self
Parameter:
  bagParam:
    key: actor
    value: bagActor
  goldParam:
    key: resource
    value: gold
  bagGoldParam:
    key: expression
    value: 1d6+4
```

A bag nobody wants goes after 60 seconds. That matters: the wolf's `respawn` only starts counting when the actor is really gone, bag and all.

Now the last link of the death chain makes a bag instead of vanishing. It has to stay **last**: the reward must be paid while the wolf is still a wolf.

`wolf-death.yaml`, the whole new file:

```yaml
Trigger:
  wolfDeathTrigger:
    resource: health
    action: wolfDeathAction
Condition:
  isDead:
    left: $health
    operator: <=
    right: '0'
Action:
  wolfDeathAction:
    if: isDead
    then: rewardAction
  wolfGoneAction:
    do: change_actor_self
    parameters: [bagParam]
```

**Play it.** Kill a wolf and walk over the bag.

## Step 6: A shop

Gold needs something to buy. The merchant sells bread, which heals, and one sword, which hits harder.

An item is a Resource that counts how many you own. What you can do with it goes in its own `menu`, which opens from the resources page (**O**).

`shop.yaml`:

```yaml
Resource:
  bread:
    name: Bread
    description: Heals 10.
    icon: /assets/icon_bread.png
    default: 0
    min: '0'
    max: '10'
    reveal: 1
    menu: breadMenu
  sword:
    name: Sword
    description: Your blows do 3 more damage.
    icon: /assets/icon_sword.png
    default: 0
    min: '0'
    max: '1'
    reveal: 1
Menu:
  breadMenu:
    name: Bread
    actions: [eatBreadAction]
  merchantMenu:
    name: Merchant
    actions: [buyBreadAction, buySwordAction]
Dialog:
  merchantDialog:
    title: Merchant
    text: Bread for the road, or a sword for the wolves?
Condition:
  hasBread:
    left: $bread
    operator: '>='
    right: '1'
  breadRoom:
    left: $bread
    operator: <
    right: '10'
  noSword:
    left: $sword
    operator: '=='
    right: '0'
  canPayBread:
    left: $gold
    operator: '>='
    right: '4'
  canPaySword:
    left: $gold
    operator: '>='
    right: '20'
Action:
  eatBreadAction:
    name: Eat
    if: hasBread
    do: minus_resource_self
    parameters: [breadParam, oneParam]
    then: eatBreadHealAction
  eatBreadHealAction:
    do: plus_resource_self
    parameters: [healthParam, breadHealParam]
  buyBreadAction:
    name: Buy bread (4 gold)
    if: breadRoom
    then: buyBreadPayAction
  buyBreadPayAction:
    if: canPayBread
    do: minus_resource_self
    parameters: [goldParam, breadPriceParam]
    then: buyBreadTakeAction
    else: tooPoorAction
  buyBreadTakeAction:
    do: plus_resource_self
    parameters: [breadParam, oneParam]
  buySwordAction:
    name: Buy the sword (20 gold)
    if: noSword
    then: buySwordPayAction
    else: oneIsEnoughAction
  buySwordPayAction:
    if: canPaySword
    do: minus_resource_self
    parameters: [goldParam, swordPriceParam]
    then: buySwordTakeAction
    else: tooPoorAction
  buySwordTakeAction:
    do: plus_resource_self
    parameters: [swordParam, oneParam]
  tooPoorAction:
    do: echo_self
    parameters: [tooPoorParam, privateParam]
  oneIsEnoughAction:
    do: echo_self
    parameters: [oneIsEnoughParam, privateParam]
Parameter:
  breadParam:
    key: resource
    value: bread
  swordParam:
    key: resource
    value: sword
  breadHealParam:
    key: expression
    value: '10'
  breadPriceParam:
    key: expression
    value: '4'
  swordPriceParam:
    key: expression
    value: '20'
  tooPoorParam:
    key: message
    value: Not enough gold
  oneIsEnoughParam:
    key: message
    value: You have one already
Actor:
  merchantActor:
    name: Merchant
    sprite: merchantSprite
    base: 8
    salience: 120
    dialog: merchantDialog
    menu: merchantMenu
Sprite:
  merchantSprite:
    texture: /assets/merchant.png
    animation_set: personAnimSet
    size: frameSize
    margin: personMargin
```

When a player picks an option in an NPC's menu, the **player** is the caller. So every step of buying is a `_self` action, and `$gold` is the player's gold. Each purchase checks everything first, then takes the gold, then hands over the item.

The sword does nothing until something reads it. Make the punch's damage count your level and your sword.

`actions.yaml`, the whole new file:

{% raw %}
```yaml
Skill:
  punchSkill:
    name: Punch
    description: 'Hit what you have targeted: {{range: 1d6+$level+$sword*3}} damage.'
    icon: /assets/icon_punch.png
    start: punchAction
    in_range: inReach
  restSkill:
    name: Rest
    description: 'Sit for a moment and get back {{range: 1d4}} health.'
    icon: /assets/icon_rest.png
    start: restAction
Condition:
  inReach:
    left: $distance_to_target
    operator: <=
    right: '48'
  targetIsEnemy:
    left: '@isEnemy'
    operator: '=='
    right: '1'
Action:
  punchAction:
    name: Punch
    time: 0.6
    if: targetIsEnemy
    then: punchReachAction
  punchReachAction:
    if: inReach
    do: minus_resource_target
    parameters: [healthParam, punchDamageParam]
    else: tooFarAction
  tooFarAction:
    do: echo_self
    parameters: [tooFarParam, privateParam]
  restAction:
    name: Rest
    time: 3.0
    do: plus_resource_self
    parameters: [healthParam, restParam]
  attackItAction:
    do: start_auto_interact
Parameter:
  healthParam:
    key: resource
    value: health
  punchDamageParam:
    key: expression
    value: 1d6+$level+$sword*3
  tooFarParam:
    key: message
    value: Too far away
  privateParam:
    key: audience
    value: private
  restParam:
    key: expression
    value: 1d4
Dialog:
  statusDialog:
    title: Status
    text: "Health: {{$health}} of {{$maxHealth}}\nLevel: {{$level}}\nGold: {{$gold}}"
```
{% endraw %}

Put the merchant on the map.

`map.yaml`, the whole new file:

```yaml
Map:
  demoMap:
    name: The Wolf Field
    tilemap: demoTileMap
    spawn: heroStart
    deployments: [wolfOneDeploy, wolfTwoDeploy, wolfThreeDeploy, merchantDeploy]
Vector:
  heroStart:
    x: 144
    y: 0
  wolfOnePos:
    x: 624
    y: -24
  wolfTwoPos:
    x: 672
    y: 32
  wolfThreePos:
    x: 752
    y: 0
  merchantPos:
    x: 144
    y: -48
Deployment:
  wolfOneDeploy:
    actor: wolfActor
    location: wolfOnePos
    respawn: 30
  wolfTwoDeploy:
    actor: wolfActor
    location: wolfTwoPos
    respawn: 30
  wolfThreeDeploy:
    actor: wolfActor
    location: wolfThreePos
    respawn: 30
  merchantDeploy:
    actor: merchantActor
    location: merchantPos
```

**Play it.** Right-click the merchant to talk. Buy bread, get bitten, then press **O** and eat it.

## Step 7: A quest

The guard returns as the Captain. He wants three wolves dead.

A quest is a number that counts its stage: 0 not taken, 1 hunting, 2 go back and report, 3 done. Everything else reads that one number: what the Captain offers, whether a kill counts, and what the Quests page (**J**) says.

`quest.yaml`:

{% raw %}
```yaml
Resource:
  huntStage:
    name: The Wolf Hunt
    default: 0
    min: '0'
    max: '3'
    reveal: 999999
  wolvesKilled:
    name: Wolves killed
    default: 0
    min: '0'
    max: '3'
    reveal: 999999
Quest:
  huntQuest:
    name: The Wolf Hunt
    icon: /assets/icon_quest.png
    description: The Captain wants the field safe.
    resource: huntStage
    steps: [huntKillStep, huntReportStep, huntDoneStep]
Step:
  huntKillStep:
    value: 1
    text: 'Kill three wolves in the east. ({{$wolvesKilled}} of 3)'
  huntReportStep:
    value: 2
    text: Go back to the Captain.
  huntDoneStep:
    value: 3
    done: true
    text: The Captain paid you. The field is safe, for now.
Actor:
  captainActor:
    name: Captain
    sprite: guardSprite
    base: 8
    salience: 120
    dialog: captainDialog
    menu: captainMenu
Dialog:
  captainDialog:
    title: Captain
    text: The wolves come closer every night.
  huntTakenDialog:
    title: Captain
    text: Three of them, in the east. Come back when it is done.
  huntPaidDialog:
    title: Captain
    text: Good work. You have earned this.
Menu:
  captainMenu:
    name: Captain
    hide_unavailable: true
    actions: [takeHuntAction, reportHuntAction]
Condition:
  huntNotTaken:
    left: $huntStage
    operator: '=='
    right: '0'
  huntReady:
    left: $huntStage
    operator: '=='
    right: '2'
  hunting:
    left: $huntStage
    operator: '=='
    right: '1'
  targetHunting:
    left: '@huntStage'
    operator: '=='
    right: '1'
  threeKilled:
    left: $wolvesKilled
    operator: '>='
    right: '3'
Trigger:
  huntCountTrigger:
    resource: wolvesKilled
    action: huntCountAction
Action:
  takeHuntAction:
    name: I will hunt them.
    if: huntNotTaken
    do: set_resource_self
    parameters: [huntStageParam, oneValueParam]
    then: huntTakenAction
  huntTakenAction:
    do: open_dialog
    parameters: [huntTakenParam]
  huntKillAction:
    if: targetHunting
    do: plus_resource_target
    parameters: [wolvesKilledParam, oneParam]
  huntCountAction:
    if: hunting
    then: huntCountDoneAction
  huntCountDoneAction:
    if: threeKilled
    do: set_resource_self
    parameters: [huntStageParam, twoValueParam]
  reportHuntAction:
    name: The wolves are dead.
    if: huntReady
    do: set_resource_self
    parameters: [huntStageParam, threeValueParam]
    then: huntGoldAction
  huntGoldAction:
    do: plus_resource_self
    parameters: [goldParam, huntGoldParam]
    then: huntXpAction
  huntXpAction:
    do: plus_resource_self
    parameters: [xpParam, huntXpParam]
    then: huntPaidAction
  huntPaidAction:
    do: open_dialog
    parameters: [huntPaidParam]
Parameter:
  huntStageParam:
    key: resource
    value: huntStage
  wolvesKilledParam:
    key: resource
    value: wolvesKilled
  twoValueParam:
    key: value
    value: '2'
  threeValueParam:
    key: value
    value: '3'
  huntGoldParam:
    key: expression
    value: '25'
  huntXpParam:
    key: expression
    value: '50'
  huntTakenParam:
    key: dialog
    value: huntTakenDialog
  huntPaidParam:
    key: dialog
    value: huntPaidDialog
```
{% endraw %}

- `hide_unavailable: true` leaves out options whose `if` fails, so the Captain offers the hunt once and takes the report once.
- `huntCountTrigger` is on the hero. It moves the quest on at the third kill.
- The [`Quest`](/reference/entities.html#quest) and its [`Step`](/reference/entities.html#step) entities only **show** the stage. They change nothing.

A kill counts in the same place experience is given: the reward each hero gets from a dying wolf.

`levels.yaml`, the whole new file (only `rewardOneAction` changed, with a `then`):

```yaml
Resource:
  isHero:
    name: Hero
    default: 0
    min: '0'
    max: '1'
    reveal: 999999
  xp:
    name: Experience
    icon: /assets/icon_level.png
    default: 0
    min: '0'
    max: '99999'
  level:
    name: Level
    icon: /assets/icon_level.png
    default: 1
    min: '1'
    max: '10'
Measure:
  xpNeeded:
    name: Next level
    expression: $level*50
  maxHealth:
    name: Most health
    expression: 15+$level*5
Condition:
  enoughXp:
    left: $xp
    operator: '>='
    right: $xpNeeded
  belowTopLevel:
    left: $level
    operator: <
    right: '10'
  hitAHero:
    left: '@isHero'
    operator: '=='
    right: '1'
Trigger:
  levelUpTrigger:
    resource: xp
    action: levelUpAction
Action:
  beginAction:
    do: set_resource_self
    parameters: [isHeroParam, oneValueParam]
  levelUpAction:
    if: enoughXp
    then: levelUpPayAction
  levelUpPayAction:
    if: belowTopLevel
    do: minus_resource_self
    parameters: [xpParam, xpNeededParam]
    then: levelUpRaiseAction
  levelUpRaiseAction:
    do: plus_resource_self
    parameters: [levelParam, oneParam]
    then: levelUpHealAction
  levelUpHealAction:
    do: set_resource_self
    parameters: [healthParam, fullValueParam]
    then: levelUpSayAction
  levelUpSayAction:
    do: echo_self
    parameters: [levelUpMessageParam]
  rewardAction:
    do: area_of_effect_at_self
    parameters: [rewardRadiusParam, rewardEachParam]
    then: wolfGoneAction
  rewardOneAction:
    if: hitAHero
    do: plus_resource_target
    parameters: [xpParam, wolfXpParam]
    then: huntKillAction
Parameter:
  isHeroParam:
    key: resource
    value: isHero
  xpParam:
    key: resource
    value: xp
  levelParam:
    key: resource
    value: level
  xpNeededParam:
    key: expression
    value: $xpNeeded
  wolfXpParam:
    key: expression
    value: '20'
  levelUpMessageParam:
    key: message
    value: Level up!
  rewardRadiusParam:
    key: radius
    value: '300'
  rewardEachParam:
    key: action
    value: rewardOneAction
```

Put the Captain on the map and the new Trigger on the hero.

`map.yaml`, the whole new file:

```yaml
Map:
  demoMap:
    name: The Wolf Field
    tilemap: demoTileMap
    spawn: heroStart
    deployments: [wolfOneDeploy, wolfTwoDeploy, wolfThreeDeploy, merchantDeploy, captainDeploy]
Vector:
  heroStart:
    x: 144
    y: 0
  wolfOnePos:
    x: 624
    y: -24
  wolfTwoPos:
    x: 672
    y: 32
  wolfThreePos:
    x: 752
    y: 0
  merchantPos:
    x: 144
    y: -48
  captainPos:
    x: 144
    y: 48
Deployment:
  wolfOneDeploy:
    actor: wolfActor
    location: wolfOnePos
    respawn: 30
  wolfTwoDeploy:
    actor: wolfActor
    location: wolfTwoPos
    respawn: 30
  wolfThreeDeploy:
    actor: wolfActor
    location: wolfThreePos
    respawn: 30
  merchantDeploy:
    actor: merchantActor
    location: merchantPos
  captainDeploy:
    actor: captainActor
    location: captainPos
```

`hero.yaml`, the whole new file:

```yaml
Actor:
  heroActor:
    name: Hero
    sprite: heroSprite
    group: playerGroup
    base: 8
    speed: 1.0
    perception: 250
    salience: 40
    public: [health, level]
    private: [health, gold, level, xp]
    skills: [punchSkill, restSkill]
    auto_interact: punchSkill
    auto_interact_interval: 1.5
    auto_interact_range: 40
    on_start: beginAction
    triggers: [heroDeathTrigger, levelUpTrigger, huntCountTrigger]
```

**Play it.** Take the hunt, press **J**, kill three wolves, and report back.

## Step 8: A new skill at level 2

Levels should bring something new. At level 2 the hero learns a fire bolt, which flies at the target and hits the first enemy in its way.

`bolt.yaml`:

{% raw %}
```yaml
Skill:
  boltSkill:
    name: Fire Bolt
    description: 'A bolt of fire that flies at your target: {{range: 2d6+$level}} damage.'
    icon: /assets/icon_bolt.png
    start: boltAction
    if: levelTwo
    locked: Level 2
Condition:
  levelTwo:
    left: $level
    operator: '>='
    right: '2'
Action:
  boltAction:
    name: Fire Bolt
    time: 1.2
    do: shoot_projectile
    parameters: [boltLookParam, boltRangeParam, boltSpeedParam, boltGroupParam, boltHitParam]
  boltHitAction:
    do: minus_resource_target
    parameters: [healthParam, boltDamageParam]
Parameter:
  boltLookParam:
    key: actor
    value: boltActor
  boltRangeParam:
    key: range
    value: '220'
  boltSpeedParam:
    key: speed
    value: '300'
  boltGroupParam:
    key: group
    value: enemyGroup
  boltHitParam:
    key: action
    value: boltHitAction
  boltDamageParam:
    key: expression
    value: 2d6+$level
Actor:
  boltActor:
    name: Fire Bolt
    sprite: boltSprite
    salience: 200
    targetable: false
Sprite:
  boltSprite:
    texture: /assets/bolt.png
    animation_set: personAnimSet
    size: frameSize
    margin: boltMargin
Inset:
  boltMargin:
    top: 10
    right: 10
    bottom: 0
    left: 10
```
{% endraw %}

`boltActor` is only what the bolt looks like. The engine moves it, finds what it hits, and runs `boltHitAction` with you as the caller. A skill whose `if` fails is **locked**: it can't be cast, and `locked` says why.

`hero.yaml`, the whole new file:

```yaml
Actor:
  heroActor:
    name: Hero
    sprite: heroSprite
    group: playerGroup
    base: 8
    speed: 1.0
    perception: 250
    salience: 40
    public: [health, level]
    private: [health, gold, level, xp]
    skills: [punchSkill, restSkill, boltSkill]
    auto_interact: punchSkill
    auto_interact_interval: 1.5
    auto_interact_range: 40
    on_start: beginAction
    triggers: [heroDeathTrigger, levelUpTrigger, huntCountTrigger]
```

**Play it.** Reach level 2, target a wolf and press **3**.

## You have a game

It has a goal, danger, rewards and growth, and it already works for several players at once. Some things to try, each with a recipe:

- [A cooldown](/recipes/skill-cooldowns.html) or a [mana cost](/recipes/regen-and-decay.html) for the fire bolt.
- [More skill shots](/recipes/skill-shots.html): a blast on the ground, a blink.
- [A second map](/recipes/map-gates.html) behind a gate, with a [boss](/recipes/boss-phases.html).
- [Healing when the fight is over](/recipes/out-of-combat-regen.html).
- [Equipment you put on and take off](/recipes/items-as-resources.html), on a [character page](/recipes/character-page.html).
- [Talent trees](/recipes/talent-trees.html) for the points a level gives.

Before you share it, read [Testing your campaign](/manual/guides/testing-your-campaign.html) and [Shipping your campaign](/manual/guides/shipping-and-launchers.html).
