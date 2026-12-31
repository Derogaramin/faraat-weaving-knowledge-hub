#!/usr/bin/env python3
"""
classify_images.py — VLM classification of archive images for relevance filtering.

Categories:
  PERSON        — any photograph containing a human (kept; feeds face pipeline)
  FARAT_TEXTILE — handwoven Faraat-family textiles: striped/checked towels,
                  shawls, fabrics (kept — product reference)
  LOOM_TOOL     — looms, shuttles, combs/reeds, spinning tools (kept — craft tools)
  ICON_JUNK     — logos, icons, UI screenshots, text-only images, cartoons,
                  unrelated objects (removed from the repository)

Small (<70px min side or <4KB) files are pre-filtered as junk without a VLM call.
Images that already produced a VLM-verified REAL_FACE crop are auto-kept.

Resumable; writes classification CSV and prunes rejected files when --apply.

Usage:
  python3 scripts/classify_images.py [--src images/har-sweep] [--apply]
"""
import argparse
import csv
import json
import subprocess
import time
from pathlib import Path

import cv2

REPO = Path(__file__).resolve().parents[1]
PROMPT = ("Classify this image into exactly one category. Answer with ONLY one token on the "
          "first line: PERSON (a photograph containing one or more humans), FARAT_TEXTILE "
          "(handwoven striped/checked towels, shawls or fabric), LOOM_TOOL (weaving loom, "
          "shuttle, comb/reed, spinning wheel or other weaving equipment), or ICON_JUNK "
          "(logo, icon, meme, cartoon, UI/text screenshot, food, landscape, or any unrelated "
          "subject). On the second line give a <=15-word description.")


def vlm_classify(img: Path):
    out = Path("/tmp") / f"cls-{img.stem}.json"
    for attempt in range(4):
        try:
            subprocess.run(["z-ai", "vision", "-p", PROMPT, "-i", str(img), "-o", str(out)],
                           capture_output=True, timeout=180, check=True)
            content = json.loads(out.read_text(encoding="utf-8"))["choices"][0]["message"]["content"]
            first = content.strip().splitlines()[0].strip().upper()
            for cat in ("PERSON", "FARAT_TEXTILE", "LOOM_TOOL", "ICON_JUNK"):
                if cat in first:
                    desc = " ".join(content.strip().splitlines()[1:])[:160]
                    time.sleep(1.5)
                    return cat, desc
            return "ICON_JUNK", "unparseable"
        except subprocess.CalledProcessError:
            wait = 20 * (attempt + 1)
            print(f"  rate-limit {img.name}, wait {wait}s", flush=True)
            time.sleep(wait)
        except Exception as e:
            return "ERROR", str(e)[:100]
        finally:
            out.unlink(missing_ok=True)
    return "ERROR", "API failed after retries"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", default="images/har-sweep")
    ap.add_argument("--csv", default="images/har-sweep/_classification.csv")
    ap.add_argument("--apply", action="store_true", help="prune rejected files (move to workspace)")
    args = ap.parse_args()

    src = REPO / args.src
    csv_path = REPO / args.csv

    # faces whose parents must be kept regardless of classification
    keep_parents = set()
    faces_csv = REPO / "faces" / "_faces.csv"
    if faces_csv.exists():
        for r in csv.DictReader(open(faces_csv, encoding="utf-8-sig")):
            if r.get("vlm_status") == "REAL_FACE":
                keep_parents.add(Path(r["parent_image"]).name)

    done = {}
    if csv_path.exists():
        for r in csv.DictReader(open(csv_path, encoding="utf-8-sig")):
            done[r["file"]] = (r["category"], r["description"])

    images = sorted([p for p in src.iterdir()
                     if p.is_file() and p.suffix.lower() in (".jpg", ".jpeg", ".png", ".webp")
                     and not p.name.startswith("_")])
    todo = [p for p in images if p.name not in done]
    print(f"{len(images)} images, {len(done)} already classified, {len(todo)} to do")

    rows = []
    for p in images:
        if p.name in done:
            rows.append({"file": p.name, "category": done[p.name][0], "description": done[p.name][1]})
            continue
        # size pre-filter
        try:
            img = cv2.imread(str(p))
            h, w = (img.shape[:2] if img is not None else (0, 0))
        except Exception:
            h = w = 0
        if p.name in keep_parents:
            cat, desc = "PERSON", "auto-kept: produced a verified face crop"
        elif w == 0 or h == 0 or min(w, h) < 70 or p.stat().st_size < 4000:
            cat, desc = "ICON_JUNK", f"pre-filtered (small: {w}x{h}, {p.stat().st_size}B)"
        else:
            cat, desc = vlm_classify(p)
            if cat == "ERROR" and "PERSON" not in desc:
                cat, desc = "ERROR", desc
        rows.append({"file": p.name, "category": cat, "description": desc})
        # incremental flush every 15
        if len(rows) % 15 == 0:
            with open(csv_path, "w", encoding="utf-8-sig", newline="") as f:
                w = csv.DictWriter(f, fieldnames=["file", "category", "description"])
                w.writeheader(); w.writerows(rows)
            print(f"progress {len(rows)}/{len(images)}", flush=True)

    with open(csv_path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["file", "category", "description"])
        w.writeheader(); w.writerows(rows)

    from collections import Counter
    print(Counter(r["category"] for r in rows))

    if args.apply:
        rejected_dir = REPO.parent.parent / "work" / "har-rejected"
        rejected_dir.mkdir(parents=True, exist_ok=True)
        manifest_path = src / "_manifest.json"
        manifest = json.loads(manifest_path.read_text(encoding="utf-8")) if manifest_path.exists() else []
        by_name = {Path(m.get("file", "")).name: m for m in manifest}
        removed = 0
        for r in rows:
            if r["category"] == "ICON_JUNK":
                p = src / r["file"]
                if p.exists():
                    p.rename(rejected_dir / r["file"])
                    removed += 1
        kept = [m for m in manifest if Path(m.get("file", "")).name not in
                {r["file"] for r in rows if r["category"] == "ICON_JUNK"}]
        manifest_path.write_text(json.dumps(kept, ensure_ascii=False, indent=1), encoding="utf-8")
        ledger = rejected_dir / "_removed-ledger.csv"
        with open(ledger, "w", encoding="utf-8-sig", newline="") as f:
            w = csv.DictWriter(f, fieldnames=["file", "reason", "source_url"])
            w.writeheader()
            for r in rows:
                if r["category"] == "ICON_JUNK":
                    w.writerow({"file": r["file"], "reason": r["description"],
                                "source_url": by_name.get(r["file"], {}).get("url", "")})
        print(f"applied: removed {removed} files from repo (archived in workspace with ledger)")


if __name__ == "__main__":
    main()
