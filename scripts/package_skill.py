#!/usr/bin/env python3
"""Build a reproducible ZIP-based .skill archive from this repository."""

import argparse
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
FILES = [
    Path("SKILL.md"),
    Path("references/design-principles.md"),
    Path("references/playable-scenes.md"),
    Path("references/rendering.md"),
    Path("scripts/render_quest.py"),
    Path("assets/quest.html"),
    Path("references/expression-precision.md"),
    Path("references/output-templates.md"),
    Path("references/review-checklist.md"),
    Path("references/review-workflow.md"),
    Path("references/player-experience-review.md"),
    Path("references/flow-engineering-review.md"),
]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", required=True, help="Package version, e.g. 3.1.0")
    args = parser.parse_args()
    parts = args.version.split(".")
    if len(parts) != 3 or not all(part.isdigit() for part in parts):
        parser.error("--version must be MAJOR.MINOR.PATCH")

    missing = [str(path) for path in FILES if not (ROOT / path).is_file()]
    if missing:
        parser.error("missing skill files: " + ", ".join(missing))

    destination = ROOT / "dist" / f"quest-design-bible-v{args.version}.skill"
    destination.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(destination, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for path in FILES:
            info = zipfile.ZipInfo(f"quest-design-bible/{path.as_posix()}")
            info.date_time = (1980, 1, 1, 0, 0, 0)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            archive.writestr(info, (ROOT / path).read_bytes(), compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
    print(destination)


if __name__ == "__main__":
    main()
