#!/usr/bin/env python3
"""Validate SKILL.md frontmatter, size, links, and Cursor aliases."""
import os
import re
import sys

MAX_SKILL_LINES = 80
MAX_DESC_CHARS = 240


def validate_repo(repo_path):
    errors = 0
    warnings = 0
    skills_dir = os.path.join(repo_path, "skills")

    if not os.path.isdir(skills_dir):
        print(f"ERROR: skills directory not found at {skills_dir}")
        return 1

    skill_folders = sorted(
        d for d in os.listdir(skills_dir) if os.path.isdir(os.path.join(skills_dir, d))
    )
    print(f"Validating {len(skill_folders)} skills in {os.path.basename(repo_path)}...")

    for sf in skill_folders:
        sf_path = os.path.join(skills_dir, sf)
        skill_md = os.path.join(sf_path, "SKILL.md")

        if not os.path.isfile(skill_md):
            print(f"ERROR: Missing SKILL.md in {sf}")
            errors += 1
            continue

        with open(skill_md, "r", encoding="utf-8") as handle:
            content = handle.read()

        lines = content.splitlines()
        if len(lines) > MAX_SKILL_LINES:
            print(f"WARN: {sf}/SKILL.md has {len(lines)} lines; keep the body compact")
            warnings += 1

        if not content.startswith("---"):
            print(f"ERROR: {sf}/SKILL.md does not start with YAML frontmatter")
            errors += 1
            continue

        parts = content.split("---", 2)
        if len(parts) < 3:
            print(f"ERROR: {sf}/SKILL.md has invalid YAML frontmatter")
            errors += 1
            continue

        fm = parts[1]
        name_match = re.search(r"^name:\s*(.+)$", fm, re.MULTILINE)
        desc_match = re.search(r"^description:\s*(.+)$", fm, re.MULTILINE)

        if not name_match:
            print(f"ERROR: {sf}/SKILL.md missing name")
            errors += 1
        else:
            declared = name_match.group(1).strip().strip("\"'")
            if declared != sf:
                print(f"ERROR: {sf}/SKILL.md name '{declared}' does not match directory")
                errors += 1

        if not desc_match:
            print(f"ERROR: {sf}/SKILL.md missing description")
            errors += 1
        else:
            desc = desc_match.group(1).strip().strip("\"'")
            if len(desc) < 40:
                print(f"WARN: {sf}/SKILL.md description is short ({len(desc)} chars)")
                warnings += 1
            if len(desc) > MAX_DESC_CHARS:
                print(f"WARN: {sf}/SKILL.md description is long ({len(desc)} chars)")
                warnings += 1
            if "Use when" not in desc and "Use only" not in desc:
                print(f"WARN: {sf}/SKILL.md description should say when to use the skill")
                warnings += 1

        for _text, href in re.findall(r"\[([^\]]+)\]\(([^)]+)\)", content):
            if href.startswith(("http://", "https://", "#", "mailto:")):
                continue
            clean = href.split("#")[0]
            if not clean:
                continue
            target = os.path.normpath(os.path.join(sf_path, clean))
            if not os.path.exists(target):
                print(f"ERROR: {sf}/SKILL.md broken link '{href}'")
                errors += 1

    cursor_skills = os.path.join(repo_path, ".cursor", "skills")
    if os.path.isdir(cursor_skills):
        for item in os.listdir(cursor_skills):
            full_item = os.path.join(cursor_skills, item)
            if os.path.islink(full_item):
                resolved = os.path.normpath(
                    os.path.join(cursor_skills, os.readlink(full_item))
                )
                if not os.path.exists(resolved):
                    print(f"ERROR: Broken symlink in .cursor/skills/{item}")
                    errors += 1
        for sf in skill_folders:
            if not os.path.exists(os.path.join(cursor_skills, sf)):
                print(f"WARN: Skill {sf} missing symlink in .cursor/skills/")
                warnings += 1

    print(f"Finished: {errors} error(s), {warnings} warning(s).")
    return 1 if errors else 0


if __name__ == "__main__":
    current_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    sys.exit(validate_repo(current_dir))
