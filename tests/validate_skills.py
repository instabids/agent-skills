#!/usr/bin/env python3
"""Validate Agent Skills frontmatter, Context7 manifest, and Cursor templates."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXPECTED_SKILLS = [
    "contractor-site-builder",
    "disaster-recovery-permit-kit",
    "hoa-3bid-rfp-builder",
    "home-energy-rebate-checker",
    "home-project-calculators",
    "ohqs-quote-form",
    "realtor-inspection-scope-sheet",
    "us-permit-lookup",
]


def parse_frontmatter(text: str) -> dict:
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        raise ValueError("Missing YAML frontmatter")
    data = {}
    for line in m.group(1).splitlines():
        if not line.strip() or line.startswith("  "):
            continue
        k, _, v = line.partition(":")
        data[k.strip()] = v.strip()
    return data


def main() -> int:
    skills_dir = ROOT / "skills"
    found = sorted(p.name for p in skills_dir.iterdir() if p.is_dir())
    assert found == EXPECTED_SKILLS, f"Expected {EXPECTED_SKILLS}, got {found}"

    for skill in found:
        skill_md = skills_dir / skill / "SKILL.md"
        assert skill_md.is_file(), f"Missing {skill_md}"
        txt = skill_md.read_text(encoding="utf-8")
        fm = parse_frontmatter(txt)
        assert fm.get("name") == skill, f"Frontmatter name mismatch in {skill}: {fm.get('name')}"
        assert re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", skill), f"Invalid skill slug: {skill}"
        desc = fm.get("description", "")
        assert 40 <= len(desc) <= 1024, f"Description length out of bounds in {skill}: {len(desc)}"
        assert fm.get("license") == "MIT", f"License must be MIT in {skill}"
        assert "## " in txt, f"Expected structured markdown headings in {skill}"

    c7 = json.loads((ROOT / "context7.json").read_text(encoding="utf-8"))
    assert c7.get("projectTitle") and c7.get("folders") == ["skills", "templates"]
    assert isinstance(c7.get("rules"), list) and len(c7["rules"]) >= 3

    for rel in (
        "templates/cursor/.cursorrules",
        "templates/cursor/instabids-home-utilities.mdc",
        "templates/AGENTS.md",
        "AGENTS.md",
        "README.md",
        "LICENSE",
    ):
        p = ROOT / rel
        assert p.is_file() and p.stat().st_size > 100, f"Missing or empty {rel}"

    print(f"SKILLS_VALIDATED count={len(found)} context7=ok templates=3")
    return 0


if __name__ == "__main__":
    sys.exit(main())
