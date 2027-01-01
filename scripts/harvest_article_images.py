#!/usr/bin/env python3
"""
harvest_article_images.py — Extract article photos (with captions) from archived
news HTML snapshots, download them, and build a captioned-photo manifest used
for evidence-based face identification.

Usage:
    python3 scripts/harvest_article_images.py --html-dir ../../work/news/raw \
        --out-dir images/article-photos [--max 60]

Outputs:
    images/article-photos/*.jpg
    images/article-photos/_manifest.json   (file, caption, alt, article_url, article_title)
"""
import argparse
import json
import re
import subprocess
from pathlib import Path
from urllib.parse import urljoin, urlparse

from bs4 import BeautifulSoup

REPO = Path(__file__).resolve().parents[1]
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/125.0 Safari/537.36"


def article_identity(soup, html_path: Path, item_map):
    """Try to find the catalog id/title for this html snapshot."""
    name = html_path.name
    if name in item_map:
        return item_map[name]
    return {"id": "", "title": (soup.title.get_text(strip=True) if soup.title else name)[:120],
            "url": ""}


def extract_images(html_path: Path):
    text = html_path.read_text(encoding="utf-8", errors="ignore")
    soup = BeautifulSoup(text, "html.parser")
    out = []
    for img in soup.find_all("img"):
        src = img.get("src") or img.get("data-src") or ""
        if not src or src.startswith("data:"):
            continue
        if any(x in src for x in ("logo", "icon", "sprite", "avatar_default", "placeholder",
                                  "banner", "ads/", ".svg", "emoji")):
            continue
        # caption: figcaption, or alt/title attributes
        caption = ""
        fig = img.find_parent("figure")
        if fig:
            fc = fig.find("figcaption")
            if fc:
                caption = fc.get_text(" ", strip=True)
        if not caption:
            caption = img.get("alt", "") or img.get("title", "") or ""
        out.append({"src": src, "caption": caption.strip()[:300]})
    return out


def absolutize(src, base_url):
    if src.startswith("//"):
        return "https:" + src
    if src.startswith("http"):
        return src
    if base_url:
        return urljoin(base_url, src)
    return ""


def download(url, dest: Path, max_bytes=50 * 1024 * 1024):
    try:
        r = subprocess.run(
            ["curl", "-s", "-A", UA, "-L", "--max-time", "15", "-o", str(dest), "-w", "%{http_code}|%{size_download}",
             url],
            capture_output=True, text=True, timeout=60, check=True)
        code, size = (r.stdout.strip().split("|") + ["0"])[:2]
        if not code.startswith("2") or dest.stat().st_size < 500 or dest.stat().st_size > max_bytes:
            dest.unlink(missing_ok=True)
            return False
        # validate magic bytes — some CDNs return HTML error pages with HTTP 200
        head = dest.read_bytes()[:16]
        is_jpeg = head.startswith(b"\xff\xd8")
        is_png = head.startswith(b"\x89PNG")
        is_webp = len(head) >= 12 and head[8:12] == b"WEBP"
        if not (is_jpeg or is_png or is_webp):
            dest.unlink(missing_ok=True)
            return False
        return True
    except Exception:
        dest.unlink(missing_ok=True)
        return False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--html-dir", required=True)
    ap.add_argument("--out-dir", default="images/article-photos")
    ap.add_argument("--max", type=int, default=80)
    args = ap.parse_args()

    html_dir = Path(args.html_dir)
    out_dir = REPO / args.out_dir
    out_dir.mkdir(parents=True, exist_ok=True)

    # map raw html filename -> catalog item (id/url) from work areas
    item_map = {}
    for area in ("news", "news2", "entities", "heritage"):
        p = REPO.parent.parent / "work" / area / "items.json"
        if not p.exists():
            continue
        try:
            for it in json.loads(p.read_text(encoding="utf-8")):
                rf = (it.get("raw_file") or "").split("/")[-1]
                if rf:
                    item_map[rf] = {"id": it.get("id", ""),
                                    "title": (it.get("title_fa") or it.get("title") or "")[:120],
                                    "url": it.get("source_url", "")}
        except Exception:
            pass

    manifest = []
    existing = out_dir / "_manifest.json"
    if existing.exists():
        manifest = json.loads(existing.read_text(encoding="utf-8"))
    have = {m.get("src") for m in manifest}

    count = 0
    for html_path in sorted(html_dir.glob("*.html")):
        if count >= args.max:
            break
        soup = BeautifulSoup(html_path.read_text(encoding="utf-8", errors="ignore"), "html.parser")
        ident = article_identity(soup, html_path, item_map)
        for rec in extract_images(html_path):
            if count >= args.max:
                break
            url = absolutize(rec["src"], ident.get("url") or "")
            if not url or url in have:
                continue
            ext = ".jpg" if ".png" not in url.split("?")[0][-5:].lower() else ".png"
            fname = f"{html_path.stem[:40]}-{count:03d}{ext}"
            dest = out_dir / fname
            if download(url, dest):
                manifest.append({"file": f"{args.out_dir}/{fname}", "src": url,
                                 "caption": rec["caption"], "article_id": ident.get("id", ""),
                                 "article_title": ident.get("title", ""), "article_url": ident.get("url", "")})
                have.add(url)
                count += 1
    existing.write_text(json.dumps(manifest, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"downloaded {count} article photos; manifest total {len(manifest)}")


if __name__ == "__main__":
    main()
