# The Isometry Editor

The Isometry Editor is a desktop app for building campaigns without writing YAML by hand. You paint maps, place characters and fill in fields, and it saves a normal campaign `.zip`.

[Get it on itch.io](https://dark-mode-games.itch.io/isometry-editor). It runs on **macOS with Apple Silicon** (M1 or newer). On Windows, Linux and Intel Macs, write the YAML yourself: start with [Your first campaign](/manual/getting-started/your-first-campaign.html).

## Editor or YAML?

You never have to choose. The editor opens and saves the same `.zip` the engine plays, and every field in it is a field in the [entity reference](/reference/entities.html). Everything in this manual applies to both.

- The **editor** is quickest for maps, for placing things, for picking animation frames and for finding what uses what.
- A **text editor** is quickest for copying a [recipe](/recipes/) in, and for large changes.

Don't have the same campaign open in both at once: whichever saves last wins.

## Install it

1. Open the downloaded `.dmg` and drag **Isometry Editor** onto **Applications**.
2. The editor needs its own copy of the engine, with the **same version number** as the editor. Open its engine folder from Terminal:

   ```sh
   mkdir -p ~/Library/Application\ Support/Isometry\ Editor/engine && open ~/Library/Application\ Support/Isometry\ Editor/engine
   ```

   Copy `Isometry.app` into that folder.
3. Open the editor. The first time, macOS warns that it can't verify the app. Click **Done**, open **System Settings › Privacy & Security**, and click **Open Anyway**.

## Start from a working campaign

**File › New** makes a completely empty campaign, without even a Main. It is easier to start from one that already runs:

1. Download [smallrpg.zip](/assets/examples/smallrpg.zip), a small finished game (or [demo.zip](/assets/examples/demo.zip), a simpler one).
2. Choose **File › Open Campaign…** and pick the zip.
3. Choose **Tools › Validate**. It should pass.

[Build a small RPG](/manual/tutorial/build-a-small-rpg.html) explains every entity you will find in there.

> Note: a campaign's zip and the folder inside it share one name. To keep your own copy, rename both, or make your changes first and rename later.

## Find your way around

The window has three tabs:

- **Inspector:** a list of every entity, with a search box, and the fields of the one you picked. Each field has the engine's own help text. Fields that point to another entity let you jump to it or create it. **+** makes a new entity.
- **Map:** the map, drawn as the engine draws it.
- **Assets:** the images, sounds and other files in the zip. Import new ones here.

### Paint a map

Pick a layer, pick a tile, and paint:

| Tool | What it does |
|---|---|
| Brush | Paints the active layer with the selected tile. |
| Eraser | Clears cells. |
| Bucket | Fills every connected matching cell. |
| Eyedropper | Picks up the tile you click. |
| Stamp | Paints a saved pattern, such as a hut or a bend in a road. |

**Tools › Resize Map…** changes its size.

### Place things

On the Map tab, the **Objects** panel lists what stands on the map. Add a **Deployment** (an actor), a **Waypoint** or a **Nav** point, then click the map. Drag a marker to move it. **Edit › Set as Spawn** makes a spot the place where players appear.

## Check, play and share

- **Tools › Validate** runs the real engine's validator and lists what it finds.
- To play, save, then start the zip as usual: see [Install and run](/manual/getting-started/install-and-run.html).
- **Tools › Build Launcher…** packs your campaign, the engine and a simple launcher into one download for your players. See also [Shipping your campaign](/manual/guides/shipping-and-launchers.html).

## If something goes wrong

- **"No engine binary found":** `Isometry.app` is not directly inside the engine folder from step 2.
- **An engine version mismatch:** the engine in that folder is not the version this editor was made for. Replace it.
- The editor's log is `~/Library/Application Support/Isometry Editor/isometry-editor.log`.
