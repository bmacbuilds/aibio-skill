#!/usr/bin/env python3
"""Builds AI Bio's other form from the skill, and checks both.

    python3 build.py [OUT]

AI-Bio-instructions.md   the skill as one Markdown file, for ChatGPT, Gemini, Perplexity and any AI app without skills:
                         one opening line, then SKILL.md without its front matter. Pasted into a chat, or kept as a
                         project's, a Space's or a skill's instructions.
OUT/ai-bio.zip           the skill folder, for Claude's Customize, Skills, Upload (a release asset, never committed).

There is one text, so the two can't disagree. It stays under 10,000 characters: smaller AI models lost track of the 23,000 it
once was. Run this after any change to the skill, and commit AI-Bio-instructions.md. No dependencies.
"""
import json
import re
import sys
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
SKILL = HERE / "skills" / "aibio"
FORM = HERE / "AI-Bio-instructions.md"
ACTIVATE = "Follow these AI Bio instructions now. If I asked for nothing else, write my AI Bio.\n\n"
MOST = 10000             # characters
DESCRIPTION_MOST = 1024  # characters: the Agent Skills specification
FIELDS = {"name", "description"}  # the only front matter Claude's Skills upload takes from us
# What the skill must say: each is a way in, or the person's part in it.
MUST = ("propose_change", "get_my_ai_bio", "enabled_ops", "source_rev", "https://aibio.site/account#import",
        "ai_bio_change", "at most 300 characters", "Only they publish")
# What no file here may tell anyone: updates don't go by email (Brian, 12-20), and the AI never saves or publishes.
NEVER = ("publish@", "save_draft", "mcp.aibio.site")


def parts() -> tuple[dict[str, str], str]:
    head = (SKILL / "SKILL.md").read_text().split("---\n", 2)
    if len(head) != 3 or head[0]:
        raise SystemExit("SKILL.md must open with its front matter")
    return dict(re.findall(r"^([a-z-]+): (.+)$", head[1], re.M)), head[2].strip() + "\n"


def check(front: dict[str, str], form: str) -> list[str]:
    bad = []
    if set(front) != FIELDS:
        bad.append(f"front matter must hold {sorted(FIELDS)}, not {sorted(front)}")
    if front.get("name") != SKILL.name:
        bad.append(f"the skill's name must be its folder's, {SKILL.name}")
    if len(front.get("description", "")) > DESCRIPTION_MOST or re.search(r"[<>]", front.get("description", "")):
        bad.append(f"the description holds at most {DESCRIPTION_MOST} characters, and no angle brackets")
    if len(form) > MOST:
        bad.append(f"{FORM.name} is {len(form)} characters, over the {MOST} it may be")
    bad += [f"the skill must say {m!r}" for m in MUST if m not in form]
    # An AI app sent to this repository's address reads the README first: its link must open this version's instructions.
    version = json.loads((HERE / ".claude-plugin" / "plugin.json").read_text())["version"]
    links = re.findall(r"aibio-skill/([^/\s]+)/AI-Bio-instructions\.md", (HERE / "README.md").read_text())
    if links != [f"v{version}"]:
        bad.append(f"README.md must link v{version}/AI-Bio-instructions.md once, not {links}")
    for f in (*sorted(SKILL.iterdir()), HERE / "README.md", HERE / "MORE.md"):
        bad += [f"{f.relative_to(HERE)} must not say {n!r}" for n in NEVER if n in f.read_text()]
    return bad


def zip_to(out: Path) -> Path:
    out.mkdir(parents=True, exist_ok=True)
    path = out / "ai-bio.zip"
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(SKILL.iterdir()):
            z.write(f, f"{SKILL.name}/{f.name}")
    return path


if __name__ == "__main__":
    front, body = parts()
    form = ACTIVATE + body
    if bad := check(front, form):
        raise SystemExit("\n".join(bad))
    FORM.write_text(form)
    print(f"wrote {FORM.name}, {len(form)} of {MOST} characters")
    if len(sys.argv) > 1:
        print("wrote", zip_to(Path(sys.argv[1])))
