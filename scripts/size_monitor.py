#!/usr/bin/env python3
"""
size_monitor.py — Monitor repository size against GitHub limits (section 10).
Run: python3 scripts/size_monitor.py

GitHub reference limits:
  - file (browser): 25 MB | file (hard): 100 MB | repo (recommended): <1 GB | repo (hard): 5 GB
"""
import subprocess
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
LIMITS = {"file_soft": 25 * 1024**2, "file_hard": 100 * 1024**2,
          "repo_soft": 1024**3, "repo_hard": 5 * 1024**3}


def sizeof_fmt(n):
    for unit in ("B", "KB", "MB", "GB"):
        if n < 1024:
            return f"{n:.1f} {unit}"
        n /= 1024
    return f"{n:.1f} TB"


def main():
    total = sum(p.stat().st_size for p in REPO.rglob("*") if p.is_file() and ".git" not in p.parts)
    biggest = sorted(((p.stat().st_size, p) for p in REPO.rglob("*")
                      if p.is_file() and ".git" not in p.parts), reverse=True)[:10]
    print(f"working-tree size (excl. .git): {sizeof_fmt(total)}")
    print(f"repo soft limit: {sizeof_fmt(LIMITS['repo_soft'])} — "
          f"usage {100 * total / LIMITS['repo_soft']:.1f}% "
          f"({'OK' if total < LIMITS['repo_soft'] else 'WARNING'})")
    print(f"repo hard limit: {sizeof_fmt(LIMITS['repo_hard'])} — "
          f"{'OK' if total < LIMITS['repo_hard'] else 'CRITICAL'}")
    print("largest files:")
    for size, p in biggest:
        flag = " (!)" if size > LIMITS["file_soft"] else ""
        print(f"  {sizeof_fmt(size):>10}  {p.relative_to(REPO).as_posix()}{flag}")
    try:
        out = subprocess.run(["git", "-C", str(REPO), "count-objects", "-vH"],
                             capture_output=True, text=True, check=True).stdout
        for line in out.splitlines():
            if line.startswith("size-pack"):
                print(f"git pack size: {line.split(':')[1].strip()}")
    except Exception:
        pass


if __name__ == "__main__":
    try:
        main()
    except BrokenPipeError:
        pass
