#!/usr/bin/env python3
"""Write assets/llms.txt (https://llmstxt.org; served at /assets/llms.txt, as swb copies only assets/): the site's pages, by section, for AI assistants.

Run from the repo root after adding or renaming a page:  python3 tools/build_llms_txt.py
"""
import re
from pathlib import Path

SITE = "https://darkmodegames.github.io"
ROOT = Path(__file__).resolve().parent.parent

SECTIONS = [
    ("Start here", ["reference/llm-cheat-sheet.md", "manual/core-concepts/campaign-architecture.md",
                    "manual/core-concepts/asset-specifications.md"]),
    ("Reference", "reference"),
    ("Manual: getting started", "manual/getting-started"),
    ("Manual: core concepts", "manual/core-concepts"),
    ("Manual: guides", "manual/guides"),
    ("Manual: tutorials", "manual/tutorial"),
    ("Manual: multiplayer", "manual/multiplayer"),
    ("Recipes", "recipes"),
    ("Optional", ["guide/index.md", "updates/index.md"]),
]


def title_and_summary(path: Path) -> tuple[str, str]:
    title, summary = path.stem, ""
    lines = path.read_text(encoding="utf-8").splitlines()
    for i, line in enumerate(lines):
        if line.startswith("# "):
            title = line[2:].strip()
            for nxt in lines[i + 1:]:
                nxt = nxt.strip()
                if not nxt:
                    continue
                if nxt.startswith(("#", "```", "|", "<", ">", "-")):
                    break
                summary = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", nxt)
                summary = re.sub(r"\{%.*?%\}", "", summary)
                summary = re.sub(r"\{\{\s*product_name\s*\}\}", "Isometry", summary).replace("**", "").replace("`", "")
                summary = summary.split(". ")[0].rstrip(".") + "."
                break
            break
    return title, summary


def entry(rel: str) -> str:
    path = ROOT / rel
    title, summary = title_and_summary(path)
    url = f"{SITE}/{rel[:-3]}.html"
    return f"- [{title}]({url})" + (f": {summary}" if summary and len(summary) < 220 else "")


def main() -> None:
    out = [
        "# Isometry",
        "",
        "> Isometry is a data-driven isometric multiplayer RPG engine (Godot 4). A game is a campaign: a .zip of",
        "> YAML or JSON entity files plus images and sounds; no code. These docs explain the data model, every",
        "> entity and action, and tested patterns (recipes).",
        "",
        "Run `isometry --dump-schemas=schema.json` for the complete machine-readable spec of the engine you have",
        "(entities, fields, actions, parameters), and `isometry --headless --validate=Campaign.zip` after every change.",
        "",
    ]
    for heading, spec in SECTIONS:
        if isinstance(spec, str):
            files = sorted(p.relative_to(ROOT).as_posix() for p in (ROOT / spec).glob("*.md"))
            files = [f for f in files if not f.endswith("/index.md")] if spec != "reference" else files
        else:
            files = spec
        out.append(f"## {heading}")
        out.append("")
        out.extend(entry(f) for f in files if (ROOT / f).exists())
        out.append("")
    (ROOT / "assets" / "llms.txt").write_text("\n".join(out), encoding="utf-8")
    print(f"wrote assets/llms.txt ({sum(1 for l in out if l.startswith('- '))} pages)")


if __name__ == "__main__":
    main()
