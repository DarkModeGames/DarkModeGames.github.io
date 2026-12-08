#!/usr/bin/env python3
"""Build the downloadable example campaigns from the tutorial pages, then check them with the real engine.

The page is the source. A file is a fenced block whose nearest line of text above names it: a line that starts with
the file name in backticks and ends with a colon (`hero.yaml`: or `hero.yaml`, the whole new file:). A later block with
the same name replaces the earlier one; a line "Delete `guard.yaml`." removes it. Every /assets/tutorial/*.png the page
links goes into the campaign's assets/. So a tutorial that can't be followed fails here.

For each example:
  1. the files are collected; a page marked `steps` is validated after every "## Step" heading;
  2. the zip is written to assets/examples/<name>.zip (same bytes every time), or with --check compared with it;
  3. tools/example_tests/<name>.ui, when there is one, is played with --ui-script.

Usage: python3 tools/build_examples.py [--check] [--engine PATH] [name ...]
"""
import argparse
import os
import re
import subprocess
import sys
import tempfile
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_ENGINE = os.path.expanduser("~/Applications/Isometry/Isometry.app/Contents/MacOS/Isometry")
TUTORIAL = "manual/tutorial/"
# name -> (pages read in order, validate after each step of the last page)
EXAMPLES = {
    "mycampaign": (["manual/getting-started/your-first-campaign.md"], False),
    "demo": ([TUTORIAL + "build-the-demo.md"], False),
    "smallrpg": ([TUTORIAL + "build-the-demo.md", TUTORIAL + "build-a-small-rpg.md"], True),
}
LABEL = re.compile(r"^`([\w./-]+)`.*:\s*$")
DELETE = re.compile(r"^Delete `([\w./-]+)`")
IMAGE = re.compile(r"\(/assets/tutorial/([\w-]+\.png)\)")


def read_page(path, files, on_step):
    label, fence, name = None, None, None
    step = None
    for line in open(os.path.join(ROOT, path), encoding="utf-8"):
        text = line.rstrip("\n")
        if fence is not None:
            if text == "```":
                if name:
                    files[name] = "".join(fence).encode()
                fence = None
            else:
                fence.append(line)
            continue
        if text.startswith("```"):
            fence, name, label = [], label, None
            continue
        if text.startswith("## "):
            if step:
                on_step(step)
            step = text[3:] if text.startswith("## Step") else None
        if text.strip() and not text.startswith("{%"):
            found = LABEL.match(text)
            label = found.group(1) if found else None
        if found := DELETE.match(text):
            if files.pop(found.group(1), None) is None:
                sys.exit(f"{path}: deletes {found.group(1)}, which isn't there")
        for image in IMAGE.findall(text):
            files["assets/" + image] = open(os.path.join(ROOT, "assets/tutorial", image), "rb").read()


def write_zip(path, name, files):
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as out:
        for key in sorted(files):
            info = zipfile.ZipInfo(f"{name}/{key}", (2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            out.writestr(info, files[key])


def engine(binary, home, *args):
    env = dict(os.environ, HOME=home)   # never the player's own saves and options
    return subprocess.run([binary, "--headless", *args], env=env, capture_output=True, text=True, timeout=400)


def validate(binary, home, name, files, where):
    path = os.path.join(home, name + ".zip")
    write_zip(path, name, files)
    run = engine(binary, home, "--validate=" + path)
    if run.returncode:
        lines = [l for l in run.stdout.splitlines() if l.startswith(("Validation", "  ["))]
        print(f"FAIL  {name}: {where}\n" + "\n".join(lines))
        return False
    print(f"ok    {name}: {where}")
    return True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="fail when a committed zip differs from its page")
    ap.add_argument("--engine", default=DEFAULT_ENGINE)
    ap.add_argument("names", nargs="*")
    args = ap.parse_args()
    good = True
    os.makedirs(os.path.join(ROOT, "assets/examples"), exist_ok=True)
    for name in args.names or EXAMPLES:
        pages, steps = EXAMPLES[name]
        files = {}
        with tempfile.TemporaryDirectory() as home:
            results = []
            for page in pages:
                last = steps and page == pages[-1]
                read_page(page, files, (lambda s: results.append(validate(args.engine, home, name, files, s))) if last
                          else (lambda s: None))
            results.append(validate(args.engine, home, name, files, "the finished campaign"))
            out = os.path.join(ROOT, "assets/examples", name + ".zip")
            if args.check:
                with zipfile.ZipFile(out) as z:
                    same = {i[len(name) + 1:]: z.read(i) for i in z.namelist()} == files
                print(f"{'ok   ' if same else 'FAIL '} {name}: the download matches the page")
                results.append(same)
            else:
                write_zip(out, name, files)
            script = os.path.join(ROOT, "tools/example_tests", name + ".ui")
            if all(results) and os.path.exists(script):
                run = engine(args.engine, home, "--campaign=" + name, "--network=host", "--port=5790", "--username=t",
                             "--secret=t", "--dir=" + home, "--ui-script=" + script)
                lines = [l for l in run.stdout.splitlines() if "UI-SCRIPT" in l]
                print("\n".join(l for l in lines if "FAIL" in l or "DONE" in l or "ERROR" in l) or run.stdout[-600:])
                results.append(run.returncode == 0)
        good = good and all(results)
    sys.exit(0 if good else 1)


if __name__ == "__main__":
    main()
