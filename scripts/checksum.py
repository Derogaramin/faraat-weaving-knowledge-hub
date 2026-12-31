#!/usr/bin/env python3
"""
checksum.py — Compute SHA-256 for stored files (metadata/checksums.txt).
Run: python3 scripts/checksum.py
"""
import hashlib
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SKIP = {".git", ".gitkeep"}


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    out = []
    for p in sorted(REPO.rglob("*")):
        if p.is_file() and not any(part in SKIP for part in p.parts):
            rel = p.relative_to(REPO).as_posix()
            out.append(f"{sha256(p)}  {rel}")
    target = REPO / "metadata" / "checksums.txt"
    target.write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"checksummed {len(out)} files -> metadata/checksums.txt")


if __name__ == "__main__":
    main()
