#!/usr/bin/env python3
"""Check files against a SHA-256 manifest."""
import csv
import sys
from pathlib import Path

from make_manifest import sha256


def main():
    if len(sys.argv) != 3:
        sys.exit("Usage: verify.py <folder> <manifest.csv>")
    folder = Path(sys.argv[1])
    with open(sys.argv[2], newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        if not {"file", "sha256"} <= set(reader.fieldnames or []):
            sys.exit("The manifest needs the columns 'file' and 'sha256'")
        rows = list(reader)
    if not rows:
        sys.exit("The manifest lists no files")
    failed = 0
    root = folder.resolve()
    for row in rows:
        if not row["file"] or not row["sha256"]:
            sys.exit("Every manifest line needs a file name and a hash")
        path = folder / row["file"]
        if not path.resolve().is_relative_to(root):
            status = "OUTSIDE FOLDER"
        elif not path.is_file():
            status = "MISSING"
        elif sha256(path) != row["sha256"].strip().lower():
            status = "CHANGED"
        else:
            status = "OK"
        failed += status != "OK"
        print(f"{status}  {row['file']}")
    listed = {row["file"] for row in rows}
    manifest = Path(sys.argv[2]).resolve()
    for path in sorted(folder.rglob("*")):
        name = path.relative_to(folder).as_posix()
        if path.is_file() and name not in listed and path.resolve() != manifest:
            failed += 1
            print(f"EXTRA  {name}")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
