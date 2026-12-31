#!/usr/bin/env python3
"""
intake.py — Transform collected research entries (work/*/items.json) into the
repository structure with full metadata, indexes, catalogs and CSV datasets.

Usage:
    python3 scripts/intake.py [--work /path/to/work] [--date 2026-12-31]

Reads:
    work/news/items.json, work/market/items.json,
    work/entities/items.json, work/heritage/items.json,
    work/heritage/glossary.json, work/heritage/images/credits.md,
    work/market/pricing.csv, work/market/sellers.md

Writes (inside the repository):
    news/<id>/, products/, pricing/, marketplaces/, artisans/, companies/,
    social-media/, websites/, docs/, references/, video/, audio/, images/,
    advertisements/, metadata/catalog.json, data/*.csv, sources coverage,
    and _index.md files per folder.
"""
import argparse
import csv
import hashlib
import json
import re
import shutil
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
DEFAULT_WORK = REPO.parent.parent / "work"
COLLECTED_BY = "Derogaramin"
DATE_ADDED_DEFAULT = "2026-12-31"


def slugify(text, fallback="item"):
    text = (text or "").lower()
    text = re.sub(r"[^a-z0-9]+", "-", text).strip("-")
    return text[:48] or fallback


def yaml_scalar(v):
    if v is None:
        return "null"
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, (int, float)):
        return str(v)
    return json.dumps(str(v), ensure_ascii=False)


def frontmatter(meta):
    lines = ["---"]
    for k, v in meta.items():
        if isinstance(v, list):
            lines.append(f"{k}: [{', '.join(yaml_scalar(x) for x in v)}]")
        else:
            lines.append(f"{k}: {yaml_scalar(v)}")
    lines.append("---")
    return "\n".join(lines)


def norm_item(raw, area, idx):
    """Normalize one raw entry; return None + reason if unusable."""
    if not isinstance(raw, dict):
        return None, "not an object"
    src = (raw.get("source_url") or "").strip()
    if (not src or not src.startswith("http")) and raw.get("type") != "dataset":
        return None, "missing/invalid source_url"
    title = (raw.get("title") or raw.get("title_fa") or "").strip()
    if not title:
        return None, "missing title"
    if raw.get("type") == "playlist":
        raw = {**raw, "type": "video", "tags": list(raw.get("tags") or []) + ["playlist"]}
    it = dict(raw)
    it["area"] = area
    it["_source_url"] = src or "owner-provided (see notes)"
    it["_title"] = title
    return it, None


def catalog_meta(it, stored_path, date_added):
    facts = it.get("facts") or {}
    return {
        "id": it.get("id"),
        "title": it.get("_title"),
        "title_fa": it.get("title_fa") or "",
        "type": it.get("type") or "other",
        "category": it.get("category") or "other",
        "language": it.get("language") or "fa",
        "source_url": it.get("_source_url"),
        "source_name": it.get("source_name") or "",
        "source_platform": it.get("source_platform") or "",
        "author": it.get("author") or "",
        "publisher": it.get("publisher") or "",
        "entity_name": it.get("entity_name") or "",
        "entity_type": it.get("entity_type") or "unknown",
        "date_created": it.get("date_created"),
        "date_retrieved": it.get("date_retrieved") or date_added,
        "date_added": date_added,
        "license": it.get("license") or "unknown",
        "redistributable": bool(it.get("redistributable", False)),
        "tags": it.get("tags") or [],
        "description": it.get("description") or "",
        "stored_path": stored_path,
        "collected_by": COLLECTED_BY,
        "access": it.get("access") or "fetched",
        "price": facts.get("price"),
        "currency": facts.get("currency") or "",
        "location": facts.get("location") or "",
        "contact_info": facts.get("contact_info") or {},
        "notes": it.get("notes") or "",
        "quote": it.get("quote") or "",
        "summary_fa": it.get("summary_fa") or "",
        "related_entities": it.get("related_entities") or [],
    }


def md_link(url):
    return f"[{url}]({url})"


class Intake:
    def __init__(self, work, date_added):
        self.work = Path(work)
        self.date_added = date_added
        self.catalog = []
        self.indexes = {}          # folder -> list of (id, title, source, entity, path)
        self.warnings = []
        self.seen_urls = set()
        self.duplicates = []
        self.ads = []              # derived advertisement records

    # ---------- helpers ----------
    def write(self, relpath, content):
        p = REPO / relpath
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(content, encoding="utf-8")
        return relpath

    def write_json(self, relpath, obj):
        p = REPO / relpath
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(obj, ensure_ascii=False, indent=2), encoding="utf-8")
        return relpath

    def index_row(self, folder, it, stored):
        self.indexes.setdefault(folder, []).append(
            {"id": it.get("id"), "title": it.get("_title"), "title_fa": it.get("title_fa") or "",
             "source": it.get("source_name") or it.get("source_platform") or "",
             "entity": it.get("entity_name") or "", "path": stored}
        )

    # ---------- item writers ----------
    def emit_news(self, it):
        iid = it["id"]
        slug = slugify(it.get("title"))
        folder = f"news/{iid}"
        meta = catalog_meta(it, f"{folder}/summary.md", self.date_added)
        self.write_json(f"{folder}/metadata.json", meta)
        body = [
            f"# {it.get('title_fa') or it.get('_title')}",
            "",
            f"**ID:** {iid}  |  **Source:** {md_link(it['_source_url'])}  |  **Retrieved:** {it.get('date_retrieved') or self.date_added}",
            "",
            "## Summary (خلاصه)",
            "",
            it.get("summary_fa") or it.get("description") or "—",
            "",
        ]
        if it.get("quote"):
            body += ["## Short quotation (نقل‌قول کوتاه)", "", f"> {it['quote']}", ""]
        body += [
            "## Citation",
            "",
            f"«{it.get('title_fa') or it.get('_title')}» — {it.get('source_name') or it.get('source_platform')} — {it['_source_url']} (retrieved {it.get('date_retrieved') or self.date_added}).",
            "",
            f"License: {it.get('license') or 'unknown'} — redistributable: {str(bool(it.get('redistributable'))).lower()}",
            "",
            "---",
            "*Maintained by [Amin Derogar](https://github.com/Derogaramin) — Faraat Weaving Knowledge Hub*",
        ]
        self.write(f"{folder}/summary.md", "\n".join(body))
        self.index_row("news", it, f"{folder}/summary.md")
        return f"{folder}/summary.md"

    def emit_product(self, it):
        iid = it["id"]
        slug = slugify(it.get("title") or it.get("title_fa"))
        facts = it.get("facts") or {}
        extra = facts.get("extra") or {}
        rel = f"products/{iid}-{slug}.md"
        meta = catalog_meta(it, rel, self.date_added)
        lines = [frontmatter(meta), "",
                 f"# {it.get('title_fa') or it.get('_title')}",
                 "",
                 f"**Product:** {it.get('title_fa') or ''}  |  **Seller:** {it.get('entity_name') or '—'}  |  **Platform:** {it.get('source_platform')}",
                 f"**Price:** {(format(facts.get('price'), ',d') + ' ' + (facts.get('currency') or 'IRT')) if facts.get('price') else (extra.get('price_raw') or '—')}",
                 f"**Listing:** {md_link(it['_source_url'])}  |  **Retrieved:** {it.get('date_retrieved') or self.date_added}",
                 ""]
        if it.get("summary_fa"):
            lines += ["## توضیح", "", it["summary_fa"], ""]
        if it.get("quote"):
            lines += [f"> {it['quote']}", ""]
        if extra.get("size") or extra.get("material") or extra.get("product_type"):
            lines += ["## Specifications", "",
                      f"- Type: {extra.get('product_type') or '—'}",
                      f"- Size: {extra.get('size') or '—'}",
                      f"- Material: {extra.get('material') or '—'}", ""]
        if facts.get("contact_info"):
            lines += ["## Seller public channels", ""]
            for k, v in facts["contact_info"].items():
                lines.append(f"- {k}: {v}")
            lines.append("")
        lines += ["---", "*Maintained by [Amin Derogar](https://github.com/Derogaramin) — Faraat Weaving Knowledge Hub*"]
        self.write(rel, "\n".join(lines))
        self.index_row("products", it, rel)
        return rel

    def emit_profile(self, it, kind):
        iid = it["id"]
        slug = slugify(it.get("entity_name") or it.get("title"))
        folder = f"{kind}/{iid}"          # kind: artisans | companies | competitors
        facts = it.get("facts") or {}
        extra = facts.get("extra") or {}
        meta = catalog_meta(it, f"{folder}/profile.md", self.date_added)
        self.write_json(f"{folder}/metadata.json", meta)
        lines = [f"# {it.get('entity_name') or it.get('_title')}",
                 "",
                 f"**ID:** {iid}  |  **Type:** {it.get('entity_type') or '—'}  |  **Location:** {facts.get('location') or '—'}",
                 ""]
        if it.get("summary_fa"):
            lines += ["## معرفی", "", it["summary_fa"], ""]
        if extra.get("role"):
            lines += ["## Role / نقش", "", extra["role"], ""]
        if extra.get("products"):
            lines += ["## Products / محصولات", ""] + [f"- {p}" for p in extra["products"]] + [""]
        if extra.get("channels") or facts.get("contact_info"):
            lines += ["## Channels / کانال‌ها", ""]
            for c in (extra.get("channels") or []):
                lines.append(f"- {c}")
            for k, v in (facts.get("contact_info") or {}).items():
                lines.append(f"- {k}: {v}")
            lines.append("")
        ev = extra.get("evidence_urls") or [it["_source_url"]]
        lines += ["## Evidence / منابع", ""] + [f"- {md_link(u)}" for u in ev] + [""]
        lines += ["---", "*Maintained by [Amin Derogar](https://github.com/Derogaramin) — Faraat Weaving Knowledge Hub*"]
        self.write(f"{folder}/profile.md", "\n".join(lines))
        self.index_row(kind, it, f"{folder}/profile.md")
        return f"{folder}/profile.md"

    def emit_social(self, it):
        platform = slugify(it.get("source_platform") or "other")
        iid = it["id"]
        slug = slugify(it.get("entity_name") or it.get("title"))
        rel = f"social-media/{platform}/{iid}-{slug}.md"
        meta = catalog_meta(it, rel, self.date_added)
        facts = it.get("facts") or {}
        lines = [frontmatter(meta), "",
                 f"# {it.get('entity_name') or it.get('_title')}",
                 "",
                 f"**Platform:** {it.get('source_platform')}  |  **URL:** {md_link(it['_source_url'])}  |  **Access:** {it.get('access')}",
                 f"**Followers:** {facts.get('followers') if facts.get('followers') else '—'}  |  **Retrieved:** {it.get('date_retrieved') or self.date_added}",
                 ""]
        if it.get("summary_fa"):
            lines += ["## توضیح", "", it["summary_fa"], ""]
        if it.get("quote"):
            lines += ["## Bio (کوتاه)", "", f"> {it['quote']}", ""]
        lines += ["---", "*Maintained by [Amin Derogar](https://github.com/Derogaramin) — Faraat Weaving Knowledge Hub*"]
        self.write(rel, "\n".join(lines))
        self.index_row("social-media", it, rel)
        return rel

    def emit_website(self, it):
        try:
            from urllib.parse import urlparse
            dom = urlparse(it["_source_url"]).netloc.replace("www.", "")
        except Exception:
            dom = ""
        slug = slugify(dom) or slugify(it.get("entity_name") or it.get("title"))
        folder = f"websites/{it['id']}-{slug}"
        raw = (it.get("raw_file") or "").strip()
        snap_rel = None
        if raw:
            src = Path(raw) if Path(raw).is_absolute() else (self.work / it["area"] / raw)
            if src.exists() and src.stat().st_size < 2_000_000:
                ext = src.suffix or ".html"
                snap_rel = f"{folder}/snapshot{ext}"
                p = REPO / snap_rel
                p.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy(src, p)
        meta = catalog_meta(it, f"{folder}/notes.md", self.date_added)
        self.write_json(f"{folder}/metadata.json", meta)
        lines = [f"# {it.get('entity_name') or it.get('_title')}",
                 "",
                 f"**URL:** {md_link(it['_source_url'])}  |  **Language:** {it.get('language') or '—'}  |  **Retrieved:** {it.get('date_retrieved') or self.date_added}",
                 f"**Snapshot:** {'snapshot.html (archived for research; see ETHICS.md takedown policy)' if snap_rel else 'not captured (page too large or blocked)'}",
                 ""]
        if it.get("summary_fa"):
            lines += ["## توضیح", "", it["summary_fa"], ""]
        lines += ["---", "*Maintained by [Amin Derogar](https://github.com/Derogaramin) — Faraat Weaving Knowledge Hub*"]
        self.write(f"{folder}/notes.md", "\n".join(lines))
        self.index_row("websites", it, f"{folder}/notes.md")
        return f"{folder}/notes.md"

    def emit_doclike(self, it):
        iid = it["id"]
        slug = slugify(it.get("title") or it.get("title_fa"))
        t = it.get("type")
        if it.get("area") == "officials":
            folder = "officials"
        elif t == "reference":
            folder = "references"
        elif t == "video":
            folder = "video"
        elif t == "audio":
            folder = "audio"
        else:
            folder = "docs"
        rel = f"{folder}/{iid}-{slug}.md"
        raw = (it.get("raw_file") or "").strip()
        if raw and "search" not in raw:
            src = Path(raw) if Path(raw).is_absolute() else (self.work / it["area"] / raw)
            if src.exists() and src.stat().st_size < 2_000_000:
                p = REPO / folder / f"{iid}-{src.name}"
                p.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy(src, p)
        meta = catalog_meta(it, rel, self.date_added)
        facts = it.get("facts") or {}
        extra = facts.get("extra") or {}
        lines = [frontmatter(meta), "",
                 f"# {it.get('title_fa') or it.get('_title')}",
                 "",
                 f"**Type:** {t}  |  **Source:** {md_link(it['_source_url'])}  |  **Retrieved:** {it.get('date_retrieved') or self.date_added}"]
        if extra.get("authors") or extra.get("year") or extra.get("venue"):
            lines.append(f"**Authors:** {extra.get('authors') or '—'}  |  **Year:** {extra.get('year') or '—'}  |  **Venue:** {extra.get('venue') or '—'}")
        lines.append("")
        if it.get("summary_fa"):
            lines += ["## خلاصه", "", it["summary_fa"], ""]
        if it.get("quote"):
            lines += ["## Abstract snippet", "", f"> {it['quote']}", ""]
        lines += ["---", "*Maintained by [Amin Derogar](https://github.com/Derogaramin) — Faraat Weaving Knowledge Hub*"]
        self.write(rel, "\n".join(lines))
        self.index_row(folder, it, rel)
        return rel

    def emit_image(self, it):
        fname = (it.get("raw_file") or "").split("/")[-1]
        rel = f"images/{fname}" if fname else "images/_credits.md"
        self.index_row("images", it, rel)
        return rel

    def emit_dataset(self, it):
        fname = (it.get("raw_file") or "").split("/")[-1] or f"{it['id']}.csv"
        rel = f"data/{it['id']}-{slugify(it.get('title'), 'dataset')}-{fname}"
        src = self.work / it.get("_workdir", "") / (it.get("raw_file") or "")
        if src.exists():
            (REPO / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(src, REPO / rel)
        self.index_row("data", it, rel)
        return rel

    # ---------- routing ----------
    def route(self, it):
        url = it["_source_url"]
        key = (url, it.get("type") or "")
        if key in self.seen_urls:
            self.duplicates.append((it.get("id"), url))
            return None
        self.seen_urls.add(key)
        t = it.get("type")
        cat = it.get("category")
        if t == "dataset":
            stored = self.emit_dataset(it)
        elif t == "news" or cat == "news-press":
            stored = self.emit_news(it)
        elif t in ("product_listing", "marketplace_listing") or cat in ("marketplace", "product-catalog"):
            stored = self.emit_product(it)
            self.maybe_ad(it, "marketplace")
        elif t == "pricing_record" or cat == "pricing":
            stored = None  # handled in bulk via pricing.csv; still catalog
        elif t == "artisan_profile":
            stored = self.emit_profile(it, "artisans")
        elif t == "company_profile":
            stored = self.emit_profile(it, "companies")
        elif t == "competitor_profile":
            stored = self.emit_profile(it, "competitors")
        elif t == "social_media_post" or cat == "social-media":
            stored = self.emit_social(it)
            self.maybe_ad(it, "social-media")
        elif t == "website_snapshot" or cat == "website-blog":
            stored = self.emit_website(it)
        elif t == "image":
            stored = self.emit_image(it)
        elif t in ("document", "reference", "video", "audio") or cat == "heritage-research":
            stored = self.emit_doclike(it)
        else:
            stored = self.emit_doclike(it)
            self.warnings.append(f"routed via doclike (folder by area): {it.get('id')} ({t}/{cat})")
        if stored:
            self.catalog.append(catalog_meta(it, stored, self.date_added))
        return stored

    def maybe_ad(self, it, channel):
        """Derive an advertisement record only when an actual promotional text
        (listing copy / bio claim) was captured — no editorializing."""
        quote = (it.get("quote") or "").strip()
        promo_tags = [tg for tg in (it.get("tags") or []) if tg in ("promo", "ad", "promotional")]
        if not (quote or promo_tags):
            return
        iid = f"FRW-2026-9{len(self.ads) + 1:03d}"
        self.ads.append({
            "id": iid, "channel": channel, "entity": it.get("entity_name") or "",
            "platform": it.get("source_platform") or "", "url": it["_source_url"],
            "message_fa": it.get("summary_fa") or "", "quote": quote,
            "related_item": it.get("id"), "date": it.get("date_retrieved") or self.date_added,
        })

    # ---------- bulk outputs ----------
    def build_ads(self):
        if not self.ads:
            return
        for ad in self.ads:
            slug = slugify(ad["entity"] or ad["platform"])
            rel = f"advertisements/{ad['channel']}/{ad['id']}-{slug}.md"
            lines = [
                "---",
                f"id: {ad['id']}",
                "type: advertisement",
                "category: advertising",
                f"entity_name: {yaml_scalar(ad['entity'])}",
                f"source_platform: {yaml_scalar(ad['platform'])}",
                f"source_url: {yaml_scalar(ad['url'])}",
                f"date_retrieved: {yaml_scalar(ad['date'])}",
                "collected_by: Derogaramin",
                f"related_item: {ad['related_item']}",
                "redistributable: false",
                "---",
                "",
                f"# Advertisement — {ad['entity'] or ad['platform']}",
                "",
                f"**Channel:** {ad['channel']}  |  **Platform:** {ad['platform']}  |  **Primary artifact:** {md_link(ad['url'])}",
                "",
            ]
            if ad["quote"]:
                lines += ["**Promotional message (quoted, ≤25 words):**", "", f"> {ad['quote']}", ""]
            if ad["message_fa"]:
                lines += ["**توضیح پیام تبلیغاتی:**", "", ad["message_fa"], ""]
            lines += ["---", "*Maintained by [Amin Derogar](https://github.com/Derogaramin) — Faraat Weaving Knowledge Hub*"]
            self.write(rel, "\n".join(lines))
            self.indexes.setdefault("advertisements", []).append(
                {"id": ad["id"], "title": f"{ad['entity'] or ad['platform']} — {ad['channel']}",
                 "title_fa": "", "source": ad["platform"], "entity": ad["entity"], "path": rel})

    def build_indexes(self):
        for folder, rows in self.indexes.items():
            if folder in ("docs", "references", "video", "audio", "officials"):
                continue
            lines = [f"# Index — {folder}", "",
                     f"> {len(rows)} items. Maintained by [Amin Derogar](https://github.com/Derogaramin).",
                     "",
                     "| ID | Title | Source | Entity | File |",
                     "|---|---|---|---|---|"]
            for r in sorted(rows, key=lambda x: x["id"] or ""):
                lines.append(f"| {r['id']} | {(r['title_fa'] or r['title'] or '').replace('|', '/')} | {r['source']} | {r['entity'].replace('|', '/')} | [{r['path'].split('/')[-1]}]({r['path']}) |")
            lines += ["", "---", "*Maintained by [Amin Derogar](https://github.com/Derogaramin) — Faraat Weaving Knowledge Hub*"]
            self.write(f"{folder}/_index.md", "\n".join(lines))

    def build_pricing(self):
        srcs = [self.work / "market" / "pricing.csv", self.work / "market2" / "pricing.csv"]
        rows = []
        for src in srcs:
            if not src.exists():
                continue
            with open(src, encoding="utf-8-sig") as f:
                for row in csv.DictReader(f):
                    rows.append(row)
        if not rows:
            return
        dst = REPO / "pricing" / "_price-history.csv"
        dst.parent.mkdir(parents=True, exist_ok=True)
        with open(dst, "w", encoding="utf-8-sig", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
            w.writeheader()
            w.writerows(rows)
        byplat = {}
        for r in rows:
            byplat.setdefault(slugify(r.get("platform", "other")), []).append(r)
        for plat, prs in byplat.items():
            p = REPO / "pricing" / "snapshots" / f"{plat}.csv"
            p.parent.mkdir(parents=True, exist_ok=True)
            with open(p, "w", encoding="utf-8-sig", newline="") as f:
                w = csv.DictWriter(f, fieldnames=list(prs[0].keys()))
                w.writeheader()
                w.writerows(prs)
        self.indexes.setdefault("pricing", []).append(
            {"id": "—", "title": f"{len(rows)} price records", "title_fa": "", "source": "market sweep",
             "entity": "", "path": "pricing/_price-history.csv"})

    def build_glossary(self):
        src = self.work / "heritage" / "glossary.json"
        if not src.exists():
            return
        data = json.loads(src.read_text(encoding="utf-8"))
        if not isinstance(data, list) or not data:
            return
        lines = ["# واژه‌نامه فرت‌بافی — Faraat Weaving Glossary", "",
                 f"> {len(data)} terms. Compiled from cited public sources. Maintained by [Amin Derogar](https://github.com/Derogaramin).",
                 "",
                 "| Term | Transliteration | Definition (FA) | Definition (EN) | Source |",
                 "|---|---|---|---|---|"]
        for t in data:
            lines.append(f"| **{(t.get('term') or '').replace('|', '/')}** | {t.get('translit') or ''} | {(t.get('definition_fa') or '').replace('|', '/')} | {(t.get('definition_en') or '').replace('|', '/')} | {md_link(t.get('source_url') or '')} |")
        lines += ["", "---", "*Maintained by [Amin Derogar](https://github.com/Derogaramin) — Faraat Weaving Knowledge Hub*"]
        self.write("glossary/glossary-fa.md", "\n".join(lines))
        self.write_json("glossary/glossary.json", data)

    def build_images(self):
        src = self.work / "heritage" / "images"
        credits = src / "credits.md"
        if not src.exists():
            return
        copied = []
        if credits.exists():
            text = credits.read_text(encoding="utf-8")
            lines = text.splitlines()
            for ln in lines:
                if ln.strip().startswith("|") and any(ext in ln.lower() for ext in (".jpg", ".jpeg", ".png", ".webp", ".svg", ".tif", ".tiff", ".gif")):
                    parts = [p.strip() for p in ln.strip().strip("|").split("|")]
                    if parts and len(parts) >= 2:
                        fname = parts[0]
                        f = src / fname
                        if f.exists():
                            shutil.copy(f, REPO / "images" / fname)
                            copied.append(parts)
        if copied:
            out = ["# Image Credits", "",
                   "> Only openly licensed (CC BY / CC BY-SA / public domain) images are stored in this repository.",
                   "> Each row: filename | source page | license | author | description.",
                   "",
                   "| File | Source | License | Author | Description |",
                   "|---|---|---|---|---|"]
            for parts in copied:
                out.append("| " + " | ".join(p.replace("|", "/") for p in parts) + " |")
            out += ["", "---", "*Maintained by [Amin Derogar](https://github.com/Derogaramin) — Faraat Weaving Knowledge Hub*"]
            self.write("images/_credits.md", "\n".join(out))
            self.indexes.setdefault("images", []).append(
                {"id": "—", "title": f"{len(copied)} open-license images", "title_fa": "", "source": "Wikimedia Commons",
                 "entity": "", "path": "images/_credits.md"})

    def build_sellers(self):
        src = self.work / "market" / "sellers.md"
        if src.exists():
            shutil.copy(src, REPO / "companies" / "sellers-overview.md")
            self.indexes.setdefault("companies", []).append(
                {"id": "—", "title": "Sellers overview (market sweep)", "title_fa": "", "source": "market sweep",
                 "entity": "", "path": "companies/sellers-overview.md"})

    def build_marketplace_findings(self):
        plat_items = {}
        for it in self._items_market:
            if it.get("type") in ("product_listing", "marketplace_listing"):
                plat = slugify(it.get("source_platform") or "other")
                plat_items.setdefault(plat, []).append(it)
        for plat, items in plat_items.items():
            rel = f"marketplaces/{plat}/_findings.md"
            lines = [f"# Marketplace findings — {plat}", "",
                     f"> {len(items)} listings captured. Maintained by [Amin Derogar](https://github.com/Derogaramin).",
                     "",
                     "| ID | Product | Seller | Price | Listing |",
                     "|---|---|---|---|---|"]
            for it in sorted(items, key=lambda x: x.get("id") or ""):
                facts = it.get("facts") or {}
                extra = facts.get("extra") or {}
                price = facts.get("price")
                pstr = format(price, ",d") + " IRT" if price else (extra.get("price_raw") or "—")
                lines.append(f"| {it.get('id')} | {(it.get('title_fa') or it.get('_title') or '').replace('|', '/')} | {(it.get('entity_name') or '—').replace('|', '/')} | {pstr} | {md_link(it['_source_url'])} |")
            lines += ["", "---", "*Maintained by [Amin Derogar](https://github.com/Derogaramin) — Faraat Weaving Knowledge Hub*"]
            self.write(rel, "\n".join(lines))
            self.indexes.setdefault("marketplaces", []).append(
                {"id": "—", "title": f"{plat}: {len(items)} listings", "title_fa": "", "source": plat,
                 "entity": "", "path": rel})

    def build_datasets(self):
        data = {
            "products-catalog.csv": [["id", "title_fa", "title_en", "entity", "platform", "price_toman", "currency", "product_type", "size", "material", "date_retrieved", "url"],
                                     [m for m in self.catalog if m["type"] in ("product_listing", "marketplace_listing")]],
            "price-history.csv": [["id", "title", "entity", "platform", "price_toman", "currency", "date", "url", "notes"],
                                  [m for m in self.catalog if m.get("price")]],
            "artisans.csv": [["id", "name", "location", "role", "evidence_url", "date_retrieved"],
                             [m for m in self.catalog if m["type"] == "artisan_profile"]],
            "companies.csv": [["id", "name", "entity_type", "location", "channels", "evidence_url", "date_retrieved"],
                              [m for m in self.catalog if m["type"] in ("company_profile", "competitor_profile")]],
            "social-pages.csv": [["id", "platform", "handle_or_title", "entity", "followers", "url", "date_retrieved"],
                                 [m for m in self.catalog if m["type"] == "social_media_post"]],
            "news-timeline.csv": [["id", "title", "source", "date_created", "date_retrieved", "url"],
                                  [m for m in self.catalog if m["type"] == "news"]],
            "websites.csv": [["id", "url", "entity", "language", "snapshot", "date_retrieved"],
                             [m for m in self.catalog if m["type"] == "website_snapshot"]],
            "media-catalog.csv": [["id", "type", "title", "platform", "channel", "url", "date_retrieved"],
                                  [m for m in self.catalog if m["type"] in ("video", "audio")]],
        }
        for name, (header, metas) in data.items():
            p = REPO / "data" / name
            p.parent.mkdir(parents=True, exist_ok=True)
            with open(p, "w", encoding="utf-8-sig", newline="") as f:
                w = csv.writer(f)
                w.writerow(header)
                for m in metas:
                    row = []
                    for col in header:
                        if col == "title_fa":
                            row.append(m.get("title_fa") or m["title"])
                        elif col == "title_en":
                            row.append(m["title"])
                        elif col == "name":
                            row.append(m.get("entity_name") or "")
                        elif col == "entity":
                            row.append(m.get("entity_name") or "")
                        elif col == "platform":
                            row.append(m.get("source_platform") or "")
                        elif col == "price_toman":
                            row.append(m.get("price") or "")
                        elif col == "currency":
                            row.append(m.get("currency") or "")
                        elif col == "url" or col == "evidence_url":
                            row.append(m.get("source_url") or "")
                        elif col == "date_retrieved":
                            row.append(m.get("date_retrieved") or "")
                        elif col == "date" or col == "date_created":
                            row.append(m.get("date_created") or m.get("date_retrieved") or "")
                        elif col == "location":
                            row.append(m.get("location") or "")
                        elif col == "channels":
                            row.append("; ".join(f"{k}:{v}" for k, v in (m.get("contact_info") or {}).items()))
                        elif col == "handle_or_title":
                            row.append(m.get("title") or "")
                        elif col == "followers":
                            row.append("")
                        elif col == "language":
                            row.append(m.get("language") or "")
                        elif col == "snapshot":
                            row.append(m.get("stored_path") or "")
                        elif col == "type":
                            row.append(m.get("type") or "")
                        elif col == "channel":
                            row.append(m.get("source_name") or "")
                        elif col == "product_type" or col == "size" or col == "material":
                            row.append("")
                        elif col == "notes":
                            row.append(m.get("notes") or "")
                        else:
                            row.append(m.get(col) or "")
                    w.writerow(row)

    def build_catalog(self):
        self.write_json("metadata/catalog.json", self.catalog)

    def update_sources(self):
        # Derive harvest coverage from items and append to SOURCES.md
        p = REPO / "sources" / "SOURCES.md"
        text = p.read_text(encoding="utf-8")
        known = {}
        for m in self.catalog:
            key = m["source_name"] or m["source_platform"] or m["source_url"].split("/")[2]
            if key not in known:
                known[key] = {"url": m["source_url"], "type": "—", "category": m["category"],
                              "status": "harvested", "count": 0}
            known[key]["count"] += 1
        rows = []
        for name, info in sorted(known.items(), key=lambda kv: -kv[1]["count"]):
            rows.append(f"| {name} | {info['url']} | {info['type']} | {info['category']} | {info['status']} | per-item | 2026-12-31 | {info['count']} items |")
        block = ("\n## Harvested sources (auto-generated by `scripts/intake.py`, 2026-12-31)\n\n"
                 "| Source | URL | Type | Category | Status | License / Access | First Harvested | Notes |\n|---|---|---|---|---|---|---|---|\n"
                 + "\n".join(rows) + "\n")
        marker = "## Harvested sources"
        if marker in text:
            text = text.split(marker)[0].rstrip() + "\n\n" + block
        else:
            text = text.rstrip() + "\n" + block
        text = text.replace("*Collected and curated by", "*Collected and curated by")
        p.write_text(text, encoding="utf-8")

    # ---------- main ----------
    def run(self):
        areas = {"news": "news", "market": "market", "entities": "entity", "heritage": "heritage",
                 "aparat": "aparat", "news2": "news", "market2": "market", "biographies": "biographies",
                 "officials": "officials", "market3": "market"}
        all_items = []
        raw_by_id = {}
        for folder, area in areas.items():
            f = self.work / folder / "items.json"
            if not f.exists():
                self.warnings.append(f"missing {f}")
                continue
            try:
                data = json.loads(f.read_text(encoding="utf-8"))
            except Exception as e:
                self.warnings.append(f"invalid JSON in {f}: {e}")
                continue
            for i, raw in enumerate(data):
                it, err = norm_item(raw, area, i)
                if it is None:
                    self.warnings.append(f"skip {folder}[{i}]: {err}")
                    continue
                it["_workdir"] = folder
                all_items.append(it)
                raw_by_id[it["id"]] = it
        self._items_market = [it for it in all_items if it.get("area") == "market"]
        for it in all_items:
            try:
                self.route(it)
            except Exception as e:
                self.warnings.append(f"route error {it.get('id')}: {e}")

        # ---- artifact pass: screenshots, bios, video files, bulk downloads ----
        for m in self.catalog:
            it = raw_by_id.get(m.get("id"))
            if not it:
                continue
            wd = self.work / it.get("_workdir", "")
            sp = (it.get("screenshot_path") or "").strip()
            if sp and (wd / sp).exists():
                parent = Path(m["stored_path"]).parent
                dest = (parent / "screenshot.png") if parent.name == m["id"] \
                    else (parent / "_screenshots" / f"{m['id']}.png")
                (REPO / dest).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy(wd / sp, REPO / dest)
                m["screenshot_path"] = dest.as_posix()
            rf = (it.get("raw_file") or "").strip()
            if it.get("area") == "biographies" and rf and (wd / rf).exists():
                parent = Path(m["stored_path"]).parent
                if parent.name == m["id"]:
                    shutil.copy(wd / rf, REPO / parent / "biography.md")
            if it.get("area") == "aparat":
                vf = ((it.get("facts") or {}).get("extra") or {}).get("video_file") or ""
                if vf:
                    m["notes"] = (m.get("notes") or "") + f" | video file: video/files/{Path(vf).name}"
        bulk = {"aparat": "video/files", "news2": "docs/files", "market2": "images/product-photos",
                "market3": "images/product-photos"}
        for wdir, rel_dir in bulk.items():
            src_dir = self.work / wdir / "downloads"
            if src_dir.exists():
                for f in sorted(src_dir.iterdir()):
                    if f.is_file() and f.stat().st_size <= 50 * 1024 * 1024:
                        (REPO / rel_dir).mkdir(parents=True, exist_ok=True)
                        shutil.copy(f, REPO / rel_dir / f.name)
        src_dir = self.work / "aparat" / "raw"
        if src_dir.exists():
            for f in sorted(src_dir.glob("*.json")):
                if f.stat().st_size < 2_000_000:
                    (REPO / "video" / "_metadata").mkdir(parents=True, exist_ok=True)
                    shutil.copy(f, REPO / "video" / "_metadata" / f.name)
        for fname, rel in [("registry-merged.csv", "data/artisan-registry/registry-merged.csv"),
                           ("registry-stats.md", "data/artisan-registry/registry-stats.md"),
                           ("manifest.md", "metadata/manifests/biographies.md")]:
            src = self.work / "biographies" / fname
            if src.exists():
                (REPO / rel).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy(src, REPO / rel)
        src = self.work / "officials" / "urls-blocked.txt"
        if src.exists():
            (REPO / "officials").mkdir(parents=True, exist_ok=True)
            shutil.copy(src, REPO / "officials" / "_blocked-urls.txt")
        src = self.work / "officials" / "manifest.md"
        if src.exists():
            shutil.copy(src, REPO / "metadata" / "manifests" / "officials.md")
        self.build_ads()
        self.build_marketplace_findings()
        self.build_pricing()
        self.build_glossary()
        self.build_images()
        self.build_sellers()
        self.build_indexes()
        self.build_datasets()
        self.build_catalog()
        self.update_sources()
        print(f"items processed: {len(all_items)}")
        print(f"catalog entries: {len(self.catalog)}")
        print(f"ads derived: {len(self.ads)}")
        print(f"duplicates skipped: {len(self.duplicates)}")
        print(f"warnings: {len(self.warnings)}")
        for w in self.warnings[:30]:
            print("  -", w)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", default=str(DEFAULT_WORK))
    ap.add_argument("--date", default=DATE_ADDED_DEFAULT)
    args = ap.parse_args()
    Intake(Path(args.work), args.date).run()


if __name__ == "__main__":
    main()
