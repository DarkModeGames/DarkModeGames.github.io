#!/usr/bin/env python3
"""Validate every recipe's YAML with the real engine.

Each recipe's ```yaml blocks go into a scratch campaign, one file per block (the engine merges any number of YAML
files), next to a small scaffold: a Main, an empty Map, and one placeholder texture. A recipe with its own Main keeps
it. The campaign is zipped and run through `isometry --headless --validate`.

Missing sprites, maps and art are expected (the recipes say "sprites and the map's tiles are left for you to
supply"). A first run collects those (an unresolved `sprite`, `map` or `tilemap` reference, a missing image); the
checker adds a stand-in for each and validates again. Whatever is left is a real error in the recipe.

Usage:
  python3 tools/check_recipes.py [--engine PATH] [recipe.md ...]     # default: every recipe
Exit code 1 when any recipe has a real error.
"""
import argparse
import os
import re
import struct
import subprocess
import sys
import tempfile
import zipfile
import zlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RECIPES = os.path.join(ROOT, "recipes")
DEFAULT_ENGINE = os.path.expanduser("~/Applications/Isometry/Isometry.app/Contents/MacOS/Isometry")
BLOCK = re.compile(r"```ya?ml\n(.*?)```", re.S)
NAME = "RecipeCheck"

SCAFFOLD_MAIN = """Main:
  zzRecipeMain:
    map: zzRecipeMap
"""
SCAFFOLD = """Map:
  zzRecipeMap:
    spawn: zzRecipeSpawnVector
    tilemap: zzRecipeTileMap
TileMap:
  zzRecipeTileMap:
    tileset: zzRecipeTileSet
    layers: []
TileSet:
  zzRecipeTileSet:
    columns: 1
    texture: /assets/placeholder.png
    tiles: []
Vector:
  zzRecipeSpawnVector:
    x: 0
    y: 0
"""


def png(size: int = 32) -> bytes:
    """A plain grey square, written with the standard library."""
    raw = b"".join(b"\x00" + b"\x80\x80\x80\xff" * size for _ in range(size))

    def chunk(kind: bytes, data: bytes) -> bytes:
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)

    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", size, size, 8, 6, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(raw)) + chunk(b"IEND", b""))


UNRESOLVED = re.compile(r"\[KEYREF_UNRESOLVED\] \w+\.\w+: (\w+) - KeyRef '(\w+)' does not exist")
MISSING = re.compile(r"\[ASSET_NOT_FOUND\] .*Asset '([^']+\.(?:png|mp3))' not found")
MAP_PARAM = re.compile(r"Parameter 'map' references no Map named '(\w+)'")
STUB_SPRITE = """  {key}:
    texture: /assets/placeholder.png
    size: zzRecipeSizeVector
    margin: zzRecipeInset
    animation_set: zzRecipeAnimationSet
"""
STUB_SPRITE_SUPPORT = """Vector:
  zzRecipeSizeVector:
    x: 32
    y: 32
Inset:
  zzRecipeInset:
    top: 0
    right: 0
    bottom: 0
    left: 0
AnimationSet:
  zzRecipeAnimationSet:
    animations: [zzRecipeIdleAnimation]
    idle: zzRecipeIdleAnimation
Animation:
  zzRecipeIdleAnimation:
    N: [0]
    NE: [0]
    E: [0]
    SE: [0]
    S: [0]
    SW: [0]
    W: [0]
    NW: [0]
"""


def stubs(errors: str) -> tuple[str, list[str]]:
    """Stand-ins for the placeholders a recipe leaves to the reader, from a first validation's errors."""
    sprites, maps, tilemaps, vectors, insets = set(), set(MAP_PARAM.findall(errors)), set(), set(), set()
    for field, key in UNRESOLVED.findall(errors):
        if field == "sprite":
            sprites.add(key)
        elif field == "map":
            maps.add(key)
        elif field == "tilemap":
            tilemaps.add(key)
        elif field in ("size", "spawn"):
            vectors.add(key)
        elif field == "margin":
            insets.add(key)
    images = sorted(set(MISSING.findall(errors)))
    out = []
    if sprites:
        out.append("Sprite:\n" + "".join(STUB_SPRITE.format(key=k) for k in sorted(sprites)) + STUB_SPRITE_SUPPORT)
    if maps:
        out.append("Map:\n" + "".join(f"  {k}:\n    spawn: zzRecipeSpawnVector\n    tilemap: zzRecipeTileMap\n"
                                       for k in sorted(maps)))
    if tilemaps:
        out.append("TileMap:\n" + "".join(f"  {k}:\n    tileset: zzRecipeTileSet\n    layers: []\n"
                                           for k in sorted(tilemaps)))
    if vectors:
        out.append("Vector:\n" + "".join(f"  {k}:\n    x: 32\n    y: 32\n" for k in sorted(vectors)))
    if insets:
        out.append("Inset:\n" + "".join(f"  {k}:\n    top: 0\n    right: 0\n    bottom: 0\n    left: 0\n"
                                         for k in sorted(insets)))
    return "\n\x00".join(out), images


def build(zpath: str, blocks: list[str], extra: str, images: list[str]) -> None:
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        has_main = any(re.search(r"^Main:", b, re.M) for b in blocks)
        z.writestr(f"{NAME}/zz_scaffold.yaml", (SCAFFOLD if has_main else SCAFFOLD_MAIN + SCAFFOLD))
        for i, part in enumerate(p for p in extra.split("\n\x00") if p):
            z.writestr(f"{NAME}/zz_stubs_{i}.yaml", part)
        for i, b in enumerate(blocks):
            z.writestr(f"{NAME}/recipe_{i:02d}.yaml", b)
        for name in {"assets/placeholder.png", *[i.lstrip("/") for i in images]}:
            # validation checks that a sound file is there, not what it holds
            z.writestr(f"{NAME}/{name}", png() if name.endswith(".png") else b"ID3")


def check(path: str, engine: str, work: str) -> tuple[int, str]:
    text = open(path, encoding="utf-8").read()
    blocks = BLOCK.findall(text)
    if not blocks:
        return 0, "(no YAML)"
    zpath = os.path.join(work, NAME + ".zip")
    build(zpath, blocks, "", [])
    code, out = validate(zpath, engine, work)
    if code == 0:
        return code, out
    extra, images = stubs(out)
    if not extra and not images:
        return code, out
    build(zpath, blocks, extra, images)
    return validate(zpath, engine, work)


def validate(zpath: str, engine: str, work: str) -> tuple[int, str]:
    home = os.path.join(work, "home")
    os.makedirs(home, exist_ok=True)
    run = subprocess.run([engine, "--headless", f"--validate={zpath}"], capture_output=True, text=True,
                         env=dict(os.environ, HOME=home), timeout=120)
    out = (run.stdout + run.stderr).strip()
    return run.returncode, out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--engine", default=os.environ.get("ISOMETRY", DEFAULT_ENGINE))
    ap.add_argument("recipes", nargs="*")
    args = ap.parse_args()
    files = args.recipes or sorted(os.path.join(RECIPES, f) for f in os.listdir(RECIPES)
                                   if f.endswith(".md") and f != "index.md")
    failed = 0
    with tempfile.TemporaryDirectory() as work:
        for f in files:
            code, out = check(f, args.engine, work)
            name = os.path.basename(f)
            if code == 0:
                print(f"ok    {name}")
                continue
            failed += 1
            lines = [l for l in out.splitlines() if l.strip() and not l.startswith(("Godot Engine", "OpenGL"))]
            print(f"FAIL  {name}")
            for l in lines[:40]:
                print(f"      {l}")
    print(f"\n{len(files) - failed} of {len(files)} recipes validate")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
