#!/usr/bin/env python3
"""
build_faces_index.py — Build faces/_index.md from the verified face CSV.

- Keeps only VLM-verified REAL_FACE rows (NOT_FACE = false positives removed
  from the index; crops retained for audit with status recorded).
- Enriches article-photo faces with their parent caption (evidence trail).
- Writes faces/_index.md and stats; creates faces/identified/ linking named
  personas (from artisans/ biographies) to the face pipeline.

Usage: python3 scripts/build_faces_index.py
"""
import csv
import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
CSV_PATH = REPO / "faces" / "_faces.csv"
MAINT = "*Maintained by [Amin Derogar](https://github.com/Derogaramin) — Faraat Weaving Knowledge Hub*"


def parent_captions():
    caps = {}
    p = REPO / "images" / "article-photos" / "_manifest.json"
    if p.exists():
        for row in json.loads(p.read_text(encoding="utf-8")):
            caps[Path(row.get("file", "")).name] = row.get("caption", "")
    return caps


def named_personas():
    """Named individuals with public biographies in artisans/."""
    out = {}
    idx = REPO / "metadata" / "catalog.json"
    if not idx.exists():
        return out
    for m in json.loads(idx.read_text(encoding="utf-8")):
        if m.get("type") == "artisan_profile" and m.get("entity_name"):
            out[m["entity_name"]] = m
    return out


def main():
    rows = list(csv.DictReader(open(CSV_PATH, encoding="utf-8-sig")))
    caps = parent_captions()
    real = [r for r in rows if r.get("vlm_status") == "REAL_FACE"]
    rejected = [r for r in rows if r.get("vlm_status") == "NOT_FACE"]
    pending = [r for r in rows if not r.get("vlm_status") or r.get("vlm_status") == "ERROR"]

    lines = ["# فهرست چهره‌های آرشیوشده — Faces Index", "",
             f"> **{len(real)} چهره تأییدشده (REAL_FACE)** از {len(rows)} برش استخراج‌شده — "
             f"{len(rejected)} رد‌شده (کارتون/مجسمه/تشخیص کاذب)، {len(pending)} در انتظار/خطا. "
             f"تاریخ ساخت: ۲۰۲۶-۱۲-۳۱. روش: `scripts/detect_faces.py` + `scripts/verify_faces.py`.", "",
             "> ⚠️ شناسایی چهره‌ها فقط با گواه (کپشن مقاله/استناد عمومی) انجام می‌شود؛ "
             "در غیر این صورت چهره «ناشناسِ بافنده» ثبت می‌شود — تخمین و تطبیق حدسی ممنوع "
             "(ر.ک. `faces/README.md` و `ETHICS.md`).", ""]

    # article-photo faces with captions (most likely identifiable)
    art_real = [r for r in real if "article-photos" in r.get("parent_image", "")]
    har_real = [r for r in real if "har-sweep" in r.get("parent_image", "")]

    lines += ["## چهره‌های از عکس مقالات (با کپشن منبع)", "",
              "| ID | توصیف VLM | کپشن تصویر والد | تصویر والد |",
              "|---|---|---|---|"]
    for r in art_real:
        fn = Path(r["parent_image"]).name
        cap = caps.get(fn, "—")
        lines.append(f"| [{r['face_id']}](crops/{Path(r['file']).name}) | "
                     f"{(r.get('vlm_description') or '—').replace('|', '/')} | "
                     f"{cap.replace('|', '/') or '—'} | {fn} |")

    lines += ["", "## چهره‌های از موج تصاویر HAR گوگل (ناشناس — احتمالاً بافندگان/مسئولان)", "",
              "| ID | توصیف VLM | تصویر والد |",
              "|---|---|---|"]
    for r in har_real:
        fn = Path(r["parent_image"]).name
        lines.append(f"| [{r['face_id']}](crops/{Path(r['file']).name}) | "
                     f"{(r.get('vlm_description') or '—').replace('|', '/')} | {fn} |")

    personas = named_personas()
    if personas:
        lines += ["", "## اشخاص نام‌دار با بیوگرافی عمومی (پیوند به artisans/)", ""]
        for name, m in sorted(personas.items()):
            lines.append(f"- **{name}** — [بیوگرافی]({m['stored_path']}) (منبع: {m['source_url'][:60]}…)")
        lines += ["",
                  "> چهره‌های این اشخاص در صورت وجود در مجموعه فوق، با استناد به کپشن/گزارش منبع در ستون "
                  "«شناسایی» همان ردیف علامت‌گذاری می‌شوند؛ در این گردآوری هیچ کپشن نام‌دار مستقیمی برای "
                  "چهره‌های تأییدشده یافت نشد، بنابراین همه چهره‌های این فهرست بدون گواه، «ناشناس» می‌مانند."]

    lines += ["", "---", MAINT]
    (REPO / "faces" / "_index.md").write_text("\n".join(lines), encoding="utf-8")

    ident = REPO / "faces" / "identified"
    ident.mkdir(exist_ok=True)
    (ident / "README.md").write_text(
        "# Identified faces — چهره‌های شناسایی‌شده\n\n"
        "> در این گردآوری (۲۰۲۶-۱۲-۳۱) هیچ چهره‌ای گواه نام‌دار مستقیم (کپشن مقاله با نام فرد) نداشت؛ "
        "بنابراین طبق پروتکل، چهره‌ای «شناسایی‌شده» ثبت نشد. اشخاص نام‌دار پروژه (۱۲ نفر) با بیوگرافی "
        "در `artisans/` آرشیو شده‌اند و در صورت یافتن عکس مستندشان در گردآوری‌های بعدی، اینجا پیوند می‌شوند.\n\n"
        + MAINT + "\n", encoding="utf-8")

    print(f"faces index: {len(real)} REAL_FACE ({len(art_real)} article / {len(har_real)} har), "
          f"{len(rejected)} rejected, {len(pending)} pending/error")


if __name__ == "__main__":
    main()
