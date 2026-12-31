#!/usr/bin/env python3
"""
detect_faces.py — Face extraction pipeline for the Faraat Weaving Knowledge Hub.

Detects human faces in collected archive images (Google-HAR sweep + downloaded
article/product images), crops them with padding, saves each face as a separate
file, and maintains a CSV manifest linking every face to its parent image and
source URL. Identification annotations are added only from evidence (captions,
article context) — never guessed.

Usage:
    python3 scripts/detect_faces.py [--src DIR]... [--out-dir faces] [--min-size 42]

Reads parent-source mapping from _manifest.json / _credits.md style sidecars
when present. Outputs:
    <out-dir>/crops/FRW-FACE-NNNN.jpg
    <out-dir>/_faces.csv   (face_id, file, parent_image, source_url, w, h, identified_as, notes)
"""
import argparse
import csv
import json
import re
from pathlib import Path

import cv2

REPO = Path(__file__).resolve().parents[1]
FACE_COUNTER = 0


def load_source_map(folder: Path):
    """Map filename -> source URL from sidecar manifests, if present."""
    mapping = {}
    for name in ("_manifest.json", "manifest.json"):
        p = folder / name
        if p.exists():
            try:
                for row in json.loads(p.read_text(encoding="utf-8")):
                    fname = Path(row.get("file", "")).name if row.get("file") else ""
                    if fname:
                        mapping[fname] = row.get("url", "")
            except Exception:
                pass
    return mapping


def detect_folder(folder: Path, crops_dir: Path, rows: list, min_size: int, seen_hashes: set):
    global FACE_COUNTER
    cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
    profile = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_profileface.xml")
    src_map = load_source_map(folder)
    images = sorted([p for p in folder.iterdir()
                     if p.is_file() and p.suffix.lower() in (".jpg", ".jpeg", ".png", ".webp")
                     and not p.name.startswith("_")])
    for img_path in images:
        try:
            img = cv2.imread(str(img_path))
            if img is None:
                continue
        except Exception:
            continue
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        gray = cv2.equalizeHist(gray)
        h_img, w_img = gray.shape
        faces = list(cascade.detectMultiScale(gray, scaleFactor=1.08, minNeighbors=6,
                                              minSize=(min_size, min_size)))
        faces += [(x, y, w, h) for (x, y, w, h)
                  in profile.detectMultiScale(gray, scaleFactor=1.08, minNeighbors=7,
                                              minSize=(min_size, min_size))]
        # de-overlap
        kept = []
        for f in faces:
            x, y, w, h = f
            if any(abs(x - kx) < w * 0.4 and abs(y - ky) < h * 0.4 for (kx, ky, kw, kh) in kept):
                continue
            kept.append(f)
        for (x, y, w, h) in kept:
            pad = int(max(w, h) * 0.28)
            x0, y0 = max(0, x - pad), max(0, y - pad)
            x1, y1 = min(w_img, x + w + pad), min(h_img, y + h + pad)
            crop = img[y0:y1, x0:x1]
            if crop.size == 0:
                continue
            import hashlib
            ok, buf = cv2.imencode('.jpg', crop, [cv2.IMWRITE_JPEG_QUALITY, 90])
            hsh = hashlib.sha256(buf.tobytes()).hexdigest()[:16]
            if hsh in seen_hashes or hsh in globals().get("KNOWN_HASHES", set()):
                continue
            seen_hashes.add(hsh)
            FACE_COUNTER += 1
            fid = f"FRW-FACE-{FACE_COUNTER:04d}"
            out = crops_dir / f"{fid}.jpg"
            cv2.imwrite(str(out), crop, [cv2.IMWRITE_JPEG_QUALITY, 90])
            rows.append({
                "face_id": fid, "file": f"crops/{fid}.jpg",
                "parent_image": str(img_path), "source_url": src_map.get(img_path.name, ""),
                "face_w": int(w), "face_h": int(h),
                "identified_as": "", "notes": "", "crop_hash": hsh,
            })
    return len(images)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", action="append", default=[],
                    help="image source folder (repeatable); default: images/har-sweep")
    ap.add_argument("--out-dir", default="faces")
    ap.add_argument("--min-size", type=int, default=42)
    args = ap.parse_args()

    out_dir = REPO / args.out_dir
    crops_dir = out_dir / "crops"
    crops_dir.mkdir(parents=True, exist_ok=True)

    rows = []
    seen_hashes = set()
    # resume support: load existing csv (preserve ALL existing columns) + cross-run dedupe
    csv_path = out_dir / "_faces.csv"
    fieldnames = None
    known_hashes = set()
    if csv_path.exists():
        with open(csv_path, encoding="utf-8-sig") as f:
            reader = csv.DictReader(f)
            fieldnames = list(reader.fieldnames or [])
            for r in reader:
                rows.append(r)
                if r.get("crop_hash"):
                    known_hashes.add(r["crop_hash"])
        globals()["FACE_COUNTER"] = len(rows)
    base_fields = ["face_id", "file", "parent_image", "source_url", "face_w", "face_h",
                   "identified_as", "notes", "crop_hash"]
    fieldnames = fieldnames or base_fields
    for col in ("vlm_status", "vlm_description", "crop_hash"):
        if col not in fieldnames:
            fieldnames.append(col)
            if col == "crop_hash":
                for r in rows:
                    r[col] = ""
    globals()["KNOWN_HASHES"] = known_hashes

    srcs = [REPO / s for s in args.src] if args.src else [REPO / "images" / "har-sweep"]
    scanned = 0
    for folder in srcs:
        if folder.exists():
            scanned += detect_folder(folder, crops_dir, rows, args.min_size, seen_hashes)

    with open(csv_path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    print(f"scanned {scanned} images in {len(srcs)} folders -> {len(rows)} faces in {csv_path}")


if __name__ == "__main__":
    main()
