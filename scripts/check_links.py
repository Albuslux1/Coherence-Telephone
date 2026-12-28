#!/usr/bin/env python3
"""Check that relative markdown and HTML links in the active tree resolve."""
import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
SKIP_DIRS = {".git", "archive", "__pycache__", ".pytest_cache"}
MD_LINK = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
HTML_LINK = re.compile(r"""(?:href|src)=["']([^"']+)["']""", re.I)
SRCSET = re.compile(r"""srcset=["']([^"']+)["']""", re.I)


def active_files():
    for path in ROOT.rglob("*"):
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if path.suffix.lower() in {".md", ".html"}:
            yield path


def targets(path: Path):
    text = path.read_text(encoding="utf-8", errors="replace")
    found = MD_LINK.findall(text) + HTML_LINK.findall(text)
    for srcset in SRCSET.findall(text):
        for candidate in srcset.split(","):
            url = candidate.strip().split()[0]
            if url:
                found.append(url)
    for raw in found:
        link = raw.strip().split()[0].strip("<>")
        if not link or link.startswith(("http://", "https://", "mailto:", "#")):
            continue
        yield link.split("#")[0]


def main():
    missing = []
    checked = 0
    for path in active_files():
        for link in targets(path):
            if not link:
                continue
            checked += 1
            dest = (path.parent / unquote(link)).resolve()
            try:
                dest.relative_to(ROOT)
            except ValueError:
                missing.append(f"{path.relative_to(ROOT)} -> {link} (escapes repo)")
                continue
            if not dest.exists():
                missing.append(f"{path.relative_to(ROOT)} -> {link}")
    print(f"checked {checked} internal links")
    if missing:
        print("BROKEN LINKS:")
        for item in missing:
            print(" ", item)
        return 1
    print("all internal links resolve")
    return 0


if __name__ == "__main__":
    sys.exit(main())
