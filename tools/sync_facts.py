#!/usr/bin/env python3
"""Write the product facts the pages quote (context/global.yaml) from the engine: its version and how many entity types
and action functions it has. site.yaml's version too.

Usage: python3 tools/sync_facts.py [--engine PATH]
"""
import argparse
import json
import os
import re
import subprocess
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_ENGINE = os.path.expanduser("~/Applications/Isometry/Isometry.app/Contents/MacOS/Isometry")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--engine", default=DEFAULT_ENGINE)
    engine = ap.parse_args().engine
    with tempfile.TemporaryDirectory() as home:
        env = dict(os.environ, HOME=home)
        out = subprocess.run([engine, "--headless", "--app-version"], env=env, capture_output=True, text=True).stdout
        version = out.strip().splitlines()[-1].strip()
        dump = os.path.join(home, "schema.json")
        subprocess.run([engine, "--headless", "--dump-schemas=" + dump], env=env, capture_output=True)
        spec = json.load(open(dump))
    entities, actions = len(spec["schemas"]), len(spec["action_functions"])
    for name, facts in (("context/global.yaml", {"version": f'"{version}"', "entity_count": entities, "action_count": actions}),
                        ("site.yaml", {"  version": f'"{version}"'})):
        path = os.path.join(ROOT, name)
        text = open(path).read()
        for key, value in facts.items():
            text, n = re.subn(rf"(?m)^({key}: ).*$", rf"\g<1>{value}", text)
            assert n == 1, (name, key)
        open(path, "w").write(text)
    print(f"version {version}, {entities} entity types, {actions} action functions")


if __name__ == "__main__":
    main()
