# Testing Your Campaign

A campaign is data, so most mistakes show up before anyone plays: a misspelled key, a missing image, a condition
that never passes. This page collects the ways to catch them, from a one-line check to a scripted two-player test.
Work down the list: each step is slower than the last, and catches things the earlier ones cannot.

## 1. Validate the archive

```bash
isometry --headless --validate=/path/to/MyCampaign.zip
```

Validation reads every entity, checks each field's type, follows every KeyRef, and checks that every image and sound
named in the data is really in the archive. It prints each problem and exits with `0` when the campaign passed.

- **Validate the zip, not just the folder.** Asset checks need the packed archive.
- Run it after every change. It takes seconds, and the messages name the entity and field at fault:
  `[INVALID_TYPE] Action.my_buy_action: time - Expected FLOAT, got int`.
- Put it in a script and stop on a non-zero exit, so a broken campaign never reaches a test run.

## 2. Load it headless, and read the log

```bash
isometry --headless --campaign=MyCampaign --dir=/path/to/campaigns \
  --network=host --username=qa --secret=qa --log-level=INFO
```

This builds the world and spawns your player with no window. Logging is off by default: pass `--log-level`
(`INFO` for a normal run, `DEBUG` or `TRACE` to see more).

- `isometry --print-paths` shows where the log, saves and options live on your machine (on macOS,
  `~/Library/Application Support/isometry/`).
- Every `echo` action writes its message to the log, and so do `echo_self` / `echo_target` (they also float the
  text in game). A few echoes in a chain are the quickest way to see which branch ran.
- Look for `ERROR` and `WARN` lines first.

> Tip: give each test run its own home folder (`HOME=/tmp/test1 isometry ...` on macOS and Linux). Its log, saves and
> options then stay apart from your own play and from other runs going at the same time.

## 3. Look at it: capture frames with Movie Maker

Godot's Movie Maker writes every rendered frame to disk, with no screen recording and no permissions needed:

```bash
isometry --campaign=MyCampaign --dir=/path/to/campaigns --network=host --username=qa --secret=qa \
  --write-movie /tmp/frames/f.png --fixed-fps 10 --quit-after 300 --resolution=1280x720
```

`--fixed-fps 10` with `--quit-after 300` gives 30 seconds of game time as 300 PNG files. The first few seconds are
loading and the fade-in. Open a late frame to check that art sits on the ground, props sort in front and behind
correctly, and the HUD shows what you expect.

> Tip: the camera follows the player only while the mouse is over the window, so in a capture it stays where the
> player started. Set the map's `spawn` to the spot you want to look at.

## 4. Script the behaviour with a test campaign

A [UI script](/manual/guides/test-with-ui-scripts.html) can press the player's keys (section 5). For rules with no buttons, your campaign can also act on its own. Make a copy of the campaign for the
test and add a small file that drives it:

- a **Timer** on the player that fires the action you want to test (a skill's start action, a menu option's action,
  a quest step), once or every few seconds;
- `set_resource_self` steps before it to set up the situation: a level, an attribute, some gold;
- `echo` lines that report what happened.

```yaml
Timer:
  test_buy_timer:
    interval: '4'
    total: '1'
    action: test_setup_action
Action:
  test_setup_action:
    do: set_resource_self
    parameters: [gold_parameter, test_gold_parameter]
    then: shop_buy_sword_action     # the real action under test
```

Add the Timer to the player Actor's `timers` in the test copy only, run it headless, and read the log. Testing the
real action, with only the setup faked, means the test breaks when the real chain breaks.

- Test each branch: run once where the purchase should work and once where each check should refuse it.
- Built-in values work in messages too: {% raw %}`{{$speed}}` or `{{$my_measure}}`{% endraw %} in an `echo_self` message prints the
  current value.
- Keep the scripts that build these test copies (unzip, patch, re-zip) beside your campaign so you can rerun them
  after every change.

## 5. Drive the interface with a UI script

For menus, keys and the HUD, `--ui-script` plays a list of key presses, clicks and checks against the real interface (headless or in a window) and
prints a `PASS` or `FAIL` line for each check. See
[Test your campaign with UI scripts](/manual/guides/test-with-ui-scripts.html).

## 6. Test with two players

Many bugs only appear when a second player is connected: things that work for the host but not for a client.
Start a host and a client on one machine, each with its own home folder and username:

```bash
HOME=/tmp/host isometry --headless --campaign=MyCampaign --dir=/path/to/campaigns \
  --network=host --port=5800 --username=qa1 --secret=qa --log-level=INFO &
sleep 10
HOME=/tmp/client isometry --campaign=MyCampaign --dir=/path/to/campaigns \
  --network=client --uri=127.0.0.1 --port=5800 --username=qa2 --secret=qa --log-level=INFO \
  --write-movie /tmp/client/f.png --fixed-fps 10 --quit-after 600
```

Then compare the two logs, and look at the client's frames: does the client see the same mobs, hear the same sounds,
and keep its progress when it reconnects?

<a id="test-character"></a>
## 7. Make a test character

To look at late-game content (rare gear, a high level, a quest half done) without playing up to it, make a save and
edit it:

1. Start a host in its own home folder with an admin port, as the player you want to create:

   ```bash
   HOME=/tmp/gear isometry --headless --campaign=MyCampaign --dir=/path/to/campaigns --network=host \
     --port=5900 --username=gearcheck --secret=colours --admin-port=5901 --admin-secret=qa
   ```

2. Once it has loaded, save and stop it from a second terminal. `shutdown` saves every player first:

   ```bash
   HOME=/tmp/gear isometry --headless --control=shutdown --uri=127.0.0.1 --admin-port=5901 --admin-secret=qa
   ```

3. Open the save, `<home>/…/isometry/data/<number>.MyCampaign.json` (`isometry --print-paths` shows the folder). Its
   `resources` object holds every Resource by key: set the values you want, such as `"swordResource": 1` or
   `"levelResource": 10`.
4. Start the host again with the same username and password, and the character has them. Check it kept them: shut it
   down again and read the save.

The file's number comes from the username and password, so the same save works in any home folder. Copy it into your
own data folder to play it from the normal game. It is a new file, so your own saves are untouched.

<a id="keep-runs-apart"></a>
## Keep test runs apart, and clean up

- **One home folder per run** (`HOME=/tmp/run1 isometry …`). Logs, saves, options and login records then stay out of
  your own game and out of each other's way, and two runs can go at once.
- **Use test usernames** (`qa`, `qa2`) and delete their saves between rounds, so each round starts fresh.
- **Delete frame captures when you are done.** Movie Maker writes one PNG per frame; long captures fill a disk fast.
- **Don't rebuild what someone is playing.** Replacing a running game's files can break it mid-session.

<a id="a-test-loop"></a>
## A test loop

Put the checks in one script and run it after every change. Stop at the first failure:

```bash
#!/usr/bin/env bash
set -euo pipefail
python3 tools/generate_all.py          # your generators, if you have any
(cd src && zip -qr ../build/MyCampaign.zip MyCampaign)
isometry --headless --validate="$PWD/build/MyCampaign.zip"
python3 tools/lint.py                  # your own rules (see below)
T=$(mktemp -d)
HOME=$T isometry --headless --campaign=MyCampaign --dir="$PWD/build" --network=host \
  --username=qa --secret=qa --ui-script=tests/smoke.txt
rm -rf "$T"
```

**Write your own lint.** Validation checks what the engine knows; your campaign has rules of its own. A short script
that reads your YAML can check them:

- every Resource has `min` and `max`, and every internal one has `reveal: 999999`;
- every area effect's action has an `if` that filters by tag;
- every Trigger's action has an `if`;
- every item has an icon, a description and a menu;
- every key follows your naming scheme.

## A testing checklist

- [ ] `--validate` passes on the zip.
- [ ] A headless host run shows no `ERROR` lines.
- [ ] Every new image and sound has been seen in a captured frame, or heard.
- [ ] Each new action has a scripted test for its success and for every refusal.
- [ ] New interface flows pass a UI script.
- [ ] Anything a client does has been tried with a client connected.
- [ ] Saves: log out and back in, and check the character kept what it should.
- [ ] Late content has been seen on a [test character](#test-character).
- [ ] Every place players should reach is walkable ground. The keys can't leave walkable ground, so a spot clicks can't reach is a spot the keys can't reach either.

## Related

- [Test your campaign with UI scripts](/manual/guides/test-with-ui-scripts.html)
- [Triggers and timers](/manual/guides/triggers-and-timers.html)
- [Define actions](/manual/guides/define-actions.html)
