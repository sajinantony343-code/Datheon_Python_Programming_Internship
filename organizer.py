"""Safely preview or organize files in one explicitly selected folder."""

import argparse
import logging
import shutil
from pathlib import Path

CATEGORIES = {
    "Documents": {".pdf", ".doc", ".docx", ".txt", ".rtf", ".odt", ".xls", ".xlsx", ".csv", ".ppt", ".pptx"},
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp", ".tif", ".tiff"},
    "Videos": {".mp4", ".mov", ".mkv", ".avi", ".webm"},
    "Audio": {".mp3", ".wav", ".aac", ".flac", ".ogg", ".m4a"},
    "Archives": {".zip", ".tar", ".gz", ".bz2", ".xz", ".7z", ".rar"},
    "Code": {".py", ".js", ".ts", ".html", ".css", ".java", ".c", ".cpp", ".h", ".json", ".yaml", ".yml", ".sql", ".sh"},
}
LOG_NAME = "organizer.log"


def category_for(path: Path) -> str:
    return next((name for name, extensions in CATEGORIES.items() if path.suffix.lower() in extensions), "Other")


def unique_destination(path: Path) -> Path:
    if not path.exists():
        return path
    number = 1
    while True:
        candidate = path.with_name(f"{path.stem}_{number}{path.suffix}")
        if not candidate.exists():
            return candidate
        number += 1


def organize(folder: Path, apply: bool) -> int:
    folder = folder.expanduser().resolve()
    if not folder.is_dir():
        raise ValueError(f"Not a directory: {folder}")

    log_path = folder / LOG_NAME
    logging.basicConfig(filename=log_path, level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s", encoding="utf-8")
    files = sorted((item for item in folder.iterdir() if item.is_file() and item.name != LOG_NAME), key=lambda p: p.name.casefold())
    if not files:
        print("No files to organize in the selected folder.")
        return 0

    moved = 0
    errors = 0
    mode = "Moving" if apply else "Preview"
    print(f"{mode}: {len(files)} file(s) in {folder}")
    for source in files:
        category = category_for(source)
        destination = unique_destination(folder / category / source.name)
        if not apply:
            print(f"{source.name}  ->  {category}/{destination.name}")
            continue
        try:
            destination.parent.mkdir(exist_ok=True)
            shutil.move(str(source), str(destination))
            logging.info("Moved %s -> %s", source.name, destination.relative_to(folder))
            print(f"Moved {source.name} -> {category}/{destination.name}")
            moved += 1
        except (OSError, shutil.Error) as error:
            logging.exception("Could not move %s", source.name)
            print(f"Could not move {source.name}: {error}")
            errors += 1

    if apply:
        print(f"\nComplete: {moved} moved, {errors} error(s). Log: {log_path}")
    else:
        print("\nPreview only; add --apply to move these files. No files were changed.")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="folder whose top-level files should be organized")
    parser.add_argument("--apply", action="store_true", help="perform the moves (without this flag, only preview)")
    args = parser.parse_args()
    try:
        return 1 if organize(args.folder, args.apply) else 0
    except (OSError, ValueError) as error:
        parser.error(str(error))
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
