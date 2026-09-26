#!/usr/bin/env python3
"""Safely organize files into folders by type."""
import argparse
import shutil
from pathlib import Path

GROUPS = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg"},
    "Documents": {".pdf", ".doc", ".docx", ".txt", ".md", ".rtf"},
    "Archives": {".zip", ".rar", ".7z", ".tar", ".gz"},
    "Audio": {".mp3", ".wav", ".m4a", ".flac"},
    "Video": {".mp4", ".mov", ".mkv", ".webm"},
    "Code": {".py", ".js", ".ts", ".go", ".html", ".css", ".json"},
}

def group_for(path: Path) -> str:
    suffix = path.suffix.lower()
    return next((name for name, endings in GROUPS.items() if suffix in endings), "Other")

def unique_target(folder: Path, name: str) -> Path:
    target = folder / name
    counter = 1
    while target.exists():
        target = folder / f"{Path(name).stem}-{counter}{Path(name).suffix}"
        counter += 1
    return target

def organize(folder: Path, apply: bool) -> int:
    files = [item for item in folder.iterdir() if item.is_file() and not item.name.startswith(".")]
    for item in files:
        destination = folder / group_for(item)
        target = unique_target(destination, item.name)
        print(f"{item.name} -> {destination.name}/{target.name}")
        if apply:
            destination.mkdir(exist_ok=True)
            shutil.move(str(item), str(target))
    print(f"\n{'Moved' if apply else 'Previewed'}: {len(files)} file(s)")
    return len(files)

def main() -> None:
    parser = argparse.ArgumentParser(description="Preview and organize a folder by file type")
    parser.add_argument("folder", type=Path)
    parser.add_argument("--apply", action="store_true", help="move files; default is a safe preview")
    args = parser.parse_args()
    if not args.folder.is_dir():
        parser.error("folder does not exist")
    organize(args.folder.resolve(), args.apply)

if __name__ == "__main__":
    main()
