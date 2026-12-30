#!/usr/bin/env python3
"""Replace every <img> tag in .html files with a placeholder image."""

from pathlib import Path
import re
import shutil

IMG_TAG = re.compile(r"<img\b[^>]*>", re.IGNORECASE | re.DOTALL)
PLACEHOLDER = '<img src="placeholder.jpg">'


def find_html_files(root: Path) -> list[Path]:
    """Return all .html files under root, sorted by path."""
    return sorted(
        p for p in root.rglob("*")
        if p.is_file() and p.suffix.lower() == ".html"
    )


def replace_images(text: str) -> tuple[str, int]:
    """Return (new_text, number_of_tags_replaced)."""
    return IMG_TAG.subn(PLACEHOLDER, text)


def main() -> None:
    root = Path.cwd()
    files = find_html_files(root)
    changed = 0
    tags = 0

    for path in files:
        text = path.read_text(encoding="utf-8")
        new_text, count = replace_images(text)
        if new_text == text:
            continue

        backup = path.with_suffix(path.suffix + ".bak")
        if not backup.exists():
            shutil.copy2(path, backup)

        path.write_text(new_text, encoding="utf-8")
        changed += 1
        tags += count
        print(f"{path}: replaced {count} tag(s)")

    print(f"Done. {changed} file(s), {tags} tag(s) replaced.")


if __name__ == "__main__":
    main()