#!/usr/bin/env python3
"""
verify_faces.py — VLM verification of detected face crops.

For every crop in faces/_faces.csv, runs a vision-language check:
  REAL_FACE or NOT_FACE (cartoon/statue/false detection) + short description
  (person appearance + any visible craft context).
Results are written back into the CSV (columns vlm_status, vlm_description).
Already-verified rows are skipped (resumable).

Usage: python3 scripts/verify_faces.py [--limit N] [--workers 4]
"""
import argparse
import csv
import json
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
CSV_PATH = REPO / "faces" / "_faces.csv"
PROMPT = ("Is this crop an actual photograph of a real human face (not a cartoon, drawing, "
          "statue, mannequin, doll, or a false detection on fabric/objects)? Answer strictly "
          "REAL_FACE or NOT_FACE on the first line. On the second line give one short sentence "
          "describing the person (apparent age group, attire such as headscarf) and any visible "
          "context (e.g., weaving at a loom, holding textiles, indoors).")


def run_vlm(img_path: Path):
    import time
    out = Path("/tmp") / f"vlm-{img_path.stem}.json"
    for attempt in range(4):
        try:
            subprocess.run(
                ["z-ai", "vision", "-p", PROMPT, "-i", str(img_path), "-o", str(out)],
                capture_output=True, timeout=180, check=True)
            data = json.loads(out.read_text(encoding="utf-8"))
            content = data["choices"][0]["message"]["content"].strip()
            lines = [l.strip() for l in content.splitlines() if l.strip()]
            status = "REAL_FACE" if lines and lines[0].upper().startswith("REAL") else "NOT_FACE"
            desc = " ".join(lines[1:])[:300] if len(lines) > 1 else ""
            time.sleep(2)  # gentle pacing between API calls
            return status, desc
        except subprocess.CalledProcessError as e:
            # API rate-limit / transient failure: back off and retry
            wait = 20 * (attempt + 1)
            print(f"  rate-limited on {img_path.name}, waiting {wait}s (attempt {attempt + 1})", flush=True)
            time.sleep(wait)
        except Exception as e:
            return "ERROR", str(e)[:120]
        finally:
            out.unlink(missing_ok=True)
    return "ERROR", "API failed after retries (rate limit)"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--workers", type=int, default=4)
    args = ap.parse_args()

    with open(CSV_PATH, encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    fieldnames = list(rows[0].keys()) if rows else []
    for col in ("vlm_status", "vlm_description"):
        if col not in fieldnames:
            fieldnames.append(col)
            for r in rows:
                r[col] = ""

    todo = [r for r in rows if not r.get("vlm_status") and r.get("vlm_status") != "ERROR"]
    if args.limit:
        todo = todo[:args.limit]
    print(f"total {len(rows)} faces, verifying {len(todo)}")

    done_counter = [0]
    lock_rows = []

    def flush():
        with open(CSV_PATH, "w", encoding="utf-8-sig", newline="") as f:
            w = csv.DictWriter(f, fieldnames=fieldnames)
            w.writeheader()
            w.writerows(rows)

    def work(r):
        img = REPO / "faces" / r["file"]
        if not img.exists():
            r["vlm_status"], r["vlm_description"] = "ERROR", "file missing"
        else:
            r["vlm_status"], r["vlm_description"] = run_vlm(img)
        done_counter[0] += 1
        if done_counter[0] % 10 == 0:
            flush()
            print(f"progress: {done_counter[0]}/{len(todo)}", flush=True)

    with ThreadPoolExecutor(max_workers=args.workers) as ex:
        list(ex.map(work, todo))

    with open(CSV_PATH, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(rows)

    from collections import Counter
    print(Counter(r.get("vlm_status", "") for r in rows))


if __name__ == "__main__":
    main()
