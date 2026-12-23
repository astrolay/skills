#!/usr/bin/env python3
"""Build every form the skills are used in, from the one source in skills/.

Usage: pack.py [--out DIR]      default: dist/

  <skill>.zip             one skill, for claude.ai's skill upload
  website-skills.zip      all four as one Claude plugin
  website-skills.md       the four SKILL.md in one file, for any chat that takes a file
  site/                   put in a website's folder so any AI that opens it gets the skills:
                          AGENTS.md, CLAUDE.md, .agents/skills, .claude/skills
  index.json              every skill, file and section with its summary, for an MCP server or an app
"""
import hashlib
import json
import re
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SKILLS = REPO / "skills"
CREDITS = ("LICENSE", "NOTICE.md", "LICENSES/Apache-2.0.txt")


def version():
    """Date and commit of the last change to the skills, so people can say which one they have."""
    try:
        out = subprocess.run(["git", "-C", str(REPO), "log", "-1", "--format=%cs %h", "--", "skills", "AGENTS.md"],
                             capture_output=True, text=True, check=True).stdout.strip()
        return out or "unversioned"
    except (OSError, subprocess.CalledProcessError):
        return "unversioned"


def files(root):
    return sorted(p for p in root.rglob("*") if p.is_file() and not p.name.startswith("._") and p.name != ".DS_Store")


def add(z, name, data):
    """Fixed time stamps: the same content always gives the same zip."""
    info = zipfile.ZipInfo(name, (2026, 1, 1, 0, 0, 0))
    info.compress_type = zipfile.ZIP_DEFLATED
    info.external_attr = 0o644 << 16
    z.writestr(info, data)


def front(text):
    m = re.match(r"---\n(.*?)\n---\n+(.*)", text, re.S)
    return dict(re.findall(r"^(\w+): (.*)$", m.group(1), re.M)), m.group(2)


def headings(text):
    out, fence = [], False
    for n, line in enumerate(text.splitlines(), 1):
        if line.startswith("```"):
            fence = not fence
        elif not fence and re.match(r"#{2,3} ", line):
            out.append({"line": n, "heading": line.lstrip("# ").strip()})
    return out


def main():
    args = sys.argv[1:]
    if args and args[0] != "--out" or len(args) == 1:
        sys.exit(__doc__)
    out = Path(args[1]).resolve() if args else REPO / "dist"
    out.mkdir(parents=True, exist_ok=True)
    skills = sorted(p.parent for p in SKILLS.glob("*/SKILL.md"))
    ver = version()

    for s in skills:
        with zipfile.ZipFile(out / f"{s.name}.zip", "w") as z:
            for f in files(s):
                add(z, f.relative_to(SKILLS).as_posix(), f.read_bytes())
    with zipfile.ZipFile(out / "website-skills.zip", "w") as z:
        add(z, ".claude-plugin/plugin.json", (REPO / ".claude-plugin/plugin.json").read_bytes())
        for f in files(SKILLS):
            add(z, f"skills/{f.relative_to(SKILLS).as_posix()}", f.read_bytes())
        for name in CREDITS:
            add(z, name, (REPO / name).read_bytes())

    agents = (REPO / "AGENTS.md").read_text()
    # One file for chats. It can't open references, so it says so.
    parts = [agents[agents.index("## Rules that always apply"):].rstrip()]
    index = {"version": ver, "skills": []}
    for s in skills:
        meta, body = front((s / "SKILL.md").read_text())
        parts.append(body.strip())
        entry = {"name": meta["name"], "description": meta["description"], "files": []}
        rows = dict(re.findall(r"^\| `references/([\w.-]+\.md)` \| (.*?) \|$", body, re.M))
        for f in files(s):
            text = f.read_text()
            rel = f.relative_to(SKILLS).as_posix()
            entry["files"].append({"path": rel, "when": rows.get(f.name, ""), "sections": headings(text),
                                   "sha256": hashlib.sha256(text.encode()).hexdigest()})
        index["skills"].append(entry)
    (out / "website-skills.md").write_text(
        f"# Website skills, in one file\n\nVersion {ver}. Read all of it before working on a website. "
        "It holds the rules that always apply, then the main rules of four skills: website-ai-features, website-build, "
        "website-design and website-launch-check. A skill named in the text is a part of this file.\n\n"
        "Files named `references/…` and scripts are not included. Work without them: in a report, leave the item number "
        "empty and say which checks you couldn't do. If you can't open or render the page, say so instead of ticking a check.\n\n" + "\n\n---\n\n".join(parts) + "\n")
    (out / "index.json").write_text(json.dumps(index, indent=1, ensure_ascii=False) + "\n")

    site = out / "site"
    if site.exists():
        shutil.rmtree(site)
    for home in (".agents", ".claude"):
        for f in files(SKILLS):
            to = site / home / "skills" / f.relative_to(SKILLS)
            to.parent.mkdir(parents=True, exist_ok=True)
            to.write_text(f.read_text())
        # Beside the skills, not at the top: the site's own code isn't under these licences.
        for name in CREDITS:
            to = site / home / "skills" / name
            to.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(REPO / name, to)
    (site / "AGENTS.md").write_text(
        agents.replace("`skills/website-", "`.agents/skills/website-").replace("skills in `skills/`", "skills in `.agents/skills/`")
        .rstrip() + f"\n\nSkills version: {ver}. `.claude/skills` is the same set for tools that look there; when updating, replace both.\n")
    (site / "CLAUDE.md").write_text("@AGENTS.md\n")
    print(f"Version {ver} in {out}: " + ", ".join(sorted(p.name for p in out.iterdir() if not p.name.startswith("."))))


if __name__ == "__main__":
    main()
