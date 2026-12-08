# Install and Run

This page shows you how to download the Isometry engine, get it running, and load an example [campaign](/manual/getting-started/glossary.html#terms). It ends with the exact commands you use to confirm a campaign loads.

## Introduction

Isometry is a single program that loads game [campaigns](/manual/getting-started/glossary.html#terms) defined entirely in YAML. There is no separate server to install and nothing else to set up; the program is the whole product. To build campaigns you first need it on your machine, and you need a reliable way to check that a campaign you wrote actually loads.

This page covers downloading the engine, running it, and the headless verification boot you return to throughout the manual.

## Prerequisites

- You have read [What is Isometry](/manual/getting-started/introduction.html) and understand that a campaign is YAML data the engine loads.

## Download Isometry

Isometry ships as a ready-to-run binary from itch.io:

<https://dark-mode-games.itch.io/isometry>

Download the build for your platform and unzip it. The download contains the engine executable and nothing else to install: no separate installer, no runtime, and no extra dependencies. The binary is the whole product.

> Note: Isometry is in open beta, version {{ version }}. itch.io is the only official download source.

## Run the engine

Double-click the engine executable to open its launch form: pick a campaign, Host, Join or Server, and your username and password. Or run it with command-line flags that name the same things; see the [CLI reference](/reference/cli.html) and the host boot command below. Any flag skips the form. A campaign may also ship its own launcher; see [Shipping your campaign and launchers](/manual/guides/shipping-and-launchers.html).

<a id="where-files-go"></a>
### Where files go

Two locations matter, and they are different:

- **Campaigns** go in a folder named `campaigns` next to the engine executable (on macOS, next to `Isometry.app`). To use another folder, pass `--dir=/absolute/path/to/folder`.
- **The log, saves, and keys** go in the engine's data folder:
  - macOS: `~/Library/Application Support/isometry/`
  - Linux: `~/.local/share/isometry/`
  - Windows: `%APPDATA%\isometry\`

Not sure where the engine is looking? Run `isometry --print-paths`. It prints the data folder and every campaign folder it checks, then exits.

Throughout this manual, command examples call the engine as `isometry`; use the actual file name of the executable you downloaded for your platform.

## Load an example campaign

Download [smallrpg.zip](/assets/examples/smallrpg.zip), a small finished game with a shop, a quest and some wolves. Don't unzip it. Put it in the `campaigns` folder (see [Where files go](#where-files-go)), then open the engine, pick **smallrpg**, choose **Host** and enter any username and password. Or from the command line:

```bash
isometry --campaign=smallrpg --network=host --port=5000 --username=me --secret=me
```

To see how it is made, unzip a copy: every file in it is explained in [Build a small RPG](/manual/tutorial/build-a-small-rpg.html).

## Verify a campaign loads (headless)

When you write your own campaign, you need a fast way to confirm it loads and validates without opening a window. The engine offers two headless checks.

### Quick validate

The fastest check runs the campaign validator and exits with status `0` on success or `1` on failure, without building the world. Point it at a campaign directory or a `.zip`:

```bash
isometry --validate=mycampaign.zip
```

Use this in scripts and quick iteration: a zero exit code means every entity, KeyRef, and dice expression passed validation.

### Full host boot

To exercise the full load-and-validate pipeline, boot in host mode. The `--network` flag selects the multiplayer mode: `none`, `host`, `server`, or `client`. Host mode runs the pipeline you want to exercise.

> Warning: `--network=none` currently loads no campaign. The engine boots but does nothing. To play single-player or boot a campaign, use `--network=host`.

Put the campaign zip in the `campaigns` folder, then run the boot:

```bash
isometry --campaign=mycampaign --network=host --port=5000 --username=p --secret=p --log-level=INFO
```

The `--campaign` flag names the zip without its extension, so `--campaign=mycampaign` loads `campaigns/mycampaign.zip`.

> Note: The log level defaults to `NONE`, which produces an essentially empty log. You must pass `--log-level=INFO` (or higher) to see the verification lines. Valid levels, from quietest to loudest, are `NONE`, `FATAL`, `ERROR`, `WARN`, `INFO`, `DEBUG`, and `TRACE`.

The engine writes to `log.txt` in its data folder (see [Where files go](#where-files-go)). Open that file and look for two lines that confirm success:

- `Campaign validation passed`
- `Successfully created Entity`

If both appear, the campaign loaded and every entity was created. If validation fails instead, the log names the entity and field at fault.

## See also

- [What is Isometry](/manual/getting-started/introduction.html) — the big picture before you set up.
- [Your first campaign](/manual/getting-started/your-first-campaign.html) — build the smallest campaign that loads.
- [Glossary](/manual/getting-started/glossary.html) — definitions of every term used here.
- [Campaign structure](/manual/core-concepts/campaign-structure.html) — file layout and the merge model.
- [Validation](/manual/core-concepts/validation.html) — what the load check verifies and how errors read.
