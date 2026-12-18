#!/usr/bin/env python3
import sys, re
from pathlib import Path

REQUIRED_FIELDS = ["project", "client", "topic", "author", "status", "created", "updated"]
PROJECTS_DIR = Path("projects")
ALLOWED_STATUS = {"Черновик", "В ревью", "Готово"}

def parse_frontmatter(text):
    match = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.DOTALL)
    if not match: return None
    data = {}
    for line in match.group(1).splitlines():
        if ":" not in line: continue
        key, _, value = line.partition(":")
        data[key.strip()] = value.strip().strip('"').strip("'")
    return data

def validate_file(path):
    problems = []
    fm = parse_frontmatter(path.read_text(encoding="utf-8"))
    if fm is None: return ["Отсутствует YAML-frontmatter"]
    for f in REQUIRED_FIELDS:
        if not fm.get(f): problems.append(f"Не заполнено поле: {f}")
    return problems

def main():
    total = failed = 0
    for md in PROJECTS_DIR.rglob("*.md"):
        total += 1
        probs = validate_file(md)
        if probs:
            failed += 1
            print(f"❌ {md}")
            for p in probs: print(f"   - {p}")
        else: print(f"✅ {md}")
    print(f"\nИтого: {total}, проблем: {failed}")
    sys.exit(1 if failed else 0)

if __name__ == "__main__": main()
