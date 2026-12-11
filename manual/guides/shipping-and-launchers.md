# Shipping Your Campaign and Launchers

Players need two things to play your campaign: the {{ product_name }} engine and your campaign's `.zip`. This page
covers the easy way (the engine's own launch form), and how to build your own launcher if you want one.

## The built-in launch form

Start the engine with **no flags at all** (double-click it) and it opens a launch form instead of a game. The form
asks for everything the command line would:

- **Host**, **Join** or **Server**.
- The **campaign**: every `.zip` in the campaign folder. **Folder...** picks a different folder.
- **Username** and **Password** (the `?` next to it explains it to new players).
- **Address** (Join only), **Port**, and **Admin port** (Server only).
- **Window size**, **Interface scale** and **Fullscreen**. "Saved setting" keeps what the player chose in Options.
- **Log level**, for bug reports.

It also shows the matching **command line**, with the password hidden, and a **Copy** button. That is a quick way to
see exactly which flags a setup needs.

Pressing the button starts the engine again with those flags and closes the form. A **Server** starts with no
window. The form stays open with a **Stop server** button, which saves every player before shutting the server
down. Closing the form stops the server the same way.

The form remembers the last choices (never the password) in `launch_form.cfg`, in the engine's data folder.

Any flag at all skips the form, so scripts, shortcuts and custom launchers work exactly as before. Godot's own flags
such as `--fullscreen` don't count: `isometry --fullscreen` still shows the form, with Fullscreen ticked.

## Shipping with the form

The simplest release is a folder with the engine and your campaign beside it:

```
MyCampaign/
  Isometry.app            (or Isometry.exe, Isometry.x86_64)
  campaigns/
    MyCampaign.zip
```

The engine looks for a `campaigns` folder next to itself, so the form lists your campaign straight away. Run
`isometry --print-paths` to see every folder it checks. It uses the first of these that exists:

1. The folder given with `--dir`.
2. `campaigns/` next to the engine (next to the `.app` on macOS, not inside it).
3. `maps/target/` next to the engine.
4. `campaigns/` in the engine's data folder.

Every `.zip` in that folder is listed, except plugin archives ending in `.merged.zip`.

**macOS: clear the download quarantine.** A downloaded `.app` that still has the quarantine mark runs from a
temporary copy (Gatekeeper's "translocation"), so the `campaigns` folder beside it is not found and the log warns
about it. Tell players to run `xattr -dr com.apple.quarantine Isometry.app` once, or move the app with Finder first.
A launcher can avoid the problem by passing an absolute `--dir`.

## Building your own launcher

A launcher is any program that runs the engine with flags. Build one when you want your own look, a news panel, a
server list, or a download step. The engine doesn't care what the launcher is written in.

1. **Find the engine.** Ship it beside the launcher, or download the release that matches your campaign.
2. **Collect the settings** in your own UI: the same fields as the form above.
3. **Run the engine** with them:

   ```
   isometry --campaign=MyCampaign --network=host --port=5000 --username=wren --secret=... --dir=/path/to/campaigns
   ```

   Use `--network=client --uri=<address>` to join, or `--headless --network=server` for a dedicated server.
   `--resolution`, `--interface_scale` and `--fullscreen` set up the window. The [CLI reference](/reference/cli.html)
   lists every flag.
4. **Keep the secret out of logs and saved settings.** Pass it on the command line; don't store it.

**Values with `=` in them.** `--key=value` keeps only the text up to the next `=`, so `--secret=a=b` reads as `a`.
Pass such a value as its own argument instead (`--secret` then `a=b`), or don't allow `=` (the built-in form
refuses a password with `=`). A value that starts with `--` can't be passed either way.

### Running a server from a launcher

Start the server with a fresh admin secret (`--admin-secret=<random>`, kept in memory only). Then talk to it on the
admin port (game port + 1, this computer only):

- `info`: who is playing, and on which map.
- `shutdown`: saves every player, then exits.
- `restart`: saves every player and starts a fresh server.

[Server administration](/manual/multiplayer/server-administration.html) describes the protocol. Stop a server with
`shutdown` rather than killing the process, or players lose what they did since their last save. If you do have to
force it, kill only the process ID your launcher started.

### Check it

- Validate the campaign the launcher ships: `isometry --headless --validate=MyCampaign.zip`.
- Start each mode once from the launcher, and compare its command line with the one the built-in form shows.
