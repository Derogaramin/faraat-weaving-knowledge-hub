#!/usr/bin/env python3
"""
validate_metadata.py — Validate every catalog item against metadata/schema.json
(required fields present and enum values valid). Run: python3 scripts/validate_metadata.py
"""
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
REQUIRED = ["id", "title", "type", "category", "language", "source_url", "source_name",
            "license", "date_retrieved", "date_added", "stored_path", "collected_by"]
TYPES = {"document", "dataset", "image", "audio", "video", "reference", "glossary", "map",
         "news", "artisan_profile", "company_profile", "competitor_profile", "advertisement",
         "product_listing", "social_media_post", "website_snapshot", "marketplace_listing",
         "pricing_record", "interview", "market_analysis_report", "other"}
CATEGORIES = {"heritage-research", "artisan-community", "company-brand", "competitor",
              "advertising", "product-catalog", "social-media", "website-blog", "marketplace",
              "pricing", "news-press", "video-audio", "map-geo", "market-analysis", "other"}


def main():
    cat = REPO / "metadata" / "catalog.json"
    if not cat.exists():
        print("catalog.json not found — run intake.py first")
        sys.exit(1)
    items = json.loads(cat.read_text(encoding="utf-8"))
    errors, ids = [], set()
    for it in items:
        iid = it.get("id", "?")
        if iid in ids:
            errors.append(f"{iid}: duplicate id")
        ids.add(iid)
        for field in REQUIRED:
            if it.get(field) in (None, ""):
                errors.append(f"{iid}: missing required field '{field}'")
        if it.get("type") not in TYPES:
            errors.append(f"{iid}: invalid type '{it.get('type')}'")
        if it.get("category") not in CATEGORIES:
            errors.append(f"{iid}: invalid category '{it.get('category')}'")
        if it.get("collected_by") != "Derogaramin":
            errors.append(f"{iid}: collected_by must be the maintainer's GitHub username")
        su = it.get("source_url") or ""
        if it.get("type") != "dataset" and not su.startswith(("http://", "https://")):
            errors.append(f"{iid}: source_url must be an http(s) URL")
        sp = REPO / str(it.get("stored_path") or "___")
        if it.get("stored_path") and not sp.exists():
            errors.append(f"{iid}: stored_path does not exist: {it.get('stored_path')}")
    print(f"validated {len(items)} items — {len(errors)} problems")
    for e in errors[:60]:
        print("  -", e)
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
