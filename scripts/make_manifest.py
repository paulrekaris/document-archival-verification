#!/usr/bin/env python3
"""Write a SHA-256 manifest for every file in a folder."""
import csv
import hashlib
import sys
from pathlib import Path


def sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def main():
    if len(sys.argv) != 3:
        sys.exit("Usage: make_manifest.py <folder> <manifest.csv>")
    folder, out = Path(sys.argv[1]), Path(sys.argv[2])
    if not folder.is_dir():
        sys.exit(f"Not a folder: {folder}")
    files = sorted(p for p in folder.rglob("*") if p.is_file() and p.resolve() != out.resolve())
    with open(out, "w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["file", "sha256", "bytes"])
        for p in files:
            writer.writerow([p.relative_to(folder).as_posix(), sha256(p), p.stat().st_size])
    print(f"{len(files)} file(s) written to {out}")


if __name__ == "__main__":
    main()
