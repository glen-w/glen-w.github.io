#!/usr/bin/env python3
"""
Prefix ~/Documents/collage folders and files to match website order.

Folders: NN + series.yml display name (true by priority, then more, then false).
Files: NN_slug.jpg from markdown importance. Offcuts/inbox unnumbered.

SOP: Untangle sops/lanes.md#collage-website
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path

DISK = Path("/Users/89298/Documents/collage")
SITE = Path(__file__).parent.parent
MD_ROOT = SITE / "_creative" / "collage"
SERIES_YML = SITE / "_data" / "series.yml"
ORDER_PREFIX = re.compile(r"^\d+[._\-\s]*")
IMAGES = {".jpg", ".jpeg", ".png", ".gif", ".webp", ".bmp"}
SKIP_FOLDERS = {"offcuts", "inbox", "*inbox"}
SKIP_SERIES_KEYS = {"short", "medium", "long"}


def strip_prefix(name: str) -> str:
    return ORDER_PREFIX.sub("", name)


def series_key(name: str) -> str:
    s = strip_prefix(name).lower().replace(" ", "_")
    s = re.sub(r"[^a-z0-9_-]", "", s)
    s = re.sub(r"_+", "_", s).strip("_")
    return s


def parse_series_yml(text: str) -> list[tuple[str, str, str, int]]:
    """Return (key, display_name, show, priority) for collage series."""
    rows = []
    key = None
    meta: dict = {}
    for line in text.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            if key and not line.strip():
                pass
            continue
        if re.match(r"^[a-z0-9_]+:\s*$", line):
            if key and key not in SKIP_SERIES_KEYS:
                rows.append(
                    (
                        key,
                        meta.get("name", key.replace("_", " ")),
                        str(meta.get("show", "true")),
                        int(meta.get("priority", 100)),
                    )
                )
            key = line.split(":", 1)[0]
            meta = {}
            continue
        if key is None:
            continue
        m = re.match(r"^\s+(name|show|priority):\s*(.+)$", line)
        if m:
            meta[m.group(1)] = m.group(2).strip()
    if key and key not in SKIP_SERIES_KEYS:
        rows.append(
            (
                key,
                meta.get("name", key.replace("_", " ")),
                str(meta.get("show", "true")),
                int(meta.get("priority", 100)),
            )
        )
    return rows


def page_order(rows: list[tuple[str, str, str, int]]) -> list[tuple[str, str]]:
    true_ = sorted([r for r in rows if r[2] == "true"], key=lambda r: (r[3], r[0]))
    more = sorted([r for r in rows if r[2] == "more"], key=lambda r: (r[3], r[0]))
    false_ = sorted([r for r in rows if r[2] == "false"], key=lambda r: (r[3], r[0]))
    return [(r[0], r[1]) for r in true_ + more + false_]


def importance_map(key: str) -> dict[str, int]:
    d = {}
    folder = MD_ROOT / key
    if not folder.is_dir():
        return d
    for md in folder.glob("*.md"):
        text = md.read_text(encoding="utf-8")
        m = re.search(r"^importance:\s*(\d+)", text, re.M)
        if m:
            d[md.stem] = int(m.group(1))
    return d


def find_disk_folder(display_name: str, key: str) -> Path | None:
    for folder in DISK.iterdir():
        if not folder.is_dir() or folder.name.startswith("."):
            continue
        raw = strip_prefix(folder.name)
        if raw.lower() in SKIP_FOLDERS:
            continue
        if raw == display_name or series_key(folder.name) == key:
            return folder
    return None


def two_phase_rename(moves: list[tuple[Path, Path]], dry_run: bool) -> None:
    if not moves:
        return
    tmps = []
    for i, (src, dest) in enumerate(moves):
        tmp = src.with_name(f".order-tmp-{i:03d}{src.suffix if src.is_file() else ''}")
        if src.is_dir():
            tmp = src.parent / f".order-tmp-dir-{i:03d}"
        if dry_run:
            print(f"  {src.name} -> {dest.name}")
            continue
        src.rename(tmp)
        tmps.append((tmp, dest))
    if dry_run:
        return
    for tmp, dest in tmps:
        if dest.exists():
            raise SystemExit(f"dest exists: {dest}")
        tmp.rename(dest)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    rows = parse_series_yml(SERIES_YML.read_text(encoding="utf-8"))
    order = page_order(rows)

    file_moves: list[tuple[Path, Path]] = []
    unmatched = []
    for key, display in order:
        folder = find_disk_folder(display, key)
        if folder is None:
            continue
        imps = importance_map(key)
        for img in folder.iterdir():
            if not img.is_file() or img.suffix.lower() not in IMAGES:
                continue
            slug = series_key(img.stem)
            n = imps.get(slug)
            if n is None:
                unmatched.append(f"{folder.name}/{img.name} slug={slug}")
                continue
            dest = folder / f"{n:02d}_{slug}{img.suffix.lower()}"
            if img.resolve() != dest.resolve():
                file_moves.append((img, dest))

    print(f"file moves: {len(file_moves)}")
    two_phase_rename(file_moves, args.dry_run)
    if unmatched:
        print("UNMATCHED:")
        for u in unmatched:
            print(" ", u)

    folder_moves: list[tuple[Path, Path]] = []
    n = 0
    for key, display in order:
        if key in {"offcuts"}:
            continue
        src = find_disk_folder(display, key)
        if src is None:
            continue
        n += 1
        dest = DISK / f"{n:02d} {display}"
        if src.resolve() != dest.resolve():
            folder_moves.append((src, dest))

    print(f"folder moves: {len(folder_moves)}")
    two_phase_rename(folder_moves, args.dry_run)
    if args.dry_run:
        print("dry-run; pass without --dry-run to apply")


if __name__ == "__main__":
    main()
