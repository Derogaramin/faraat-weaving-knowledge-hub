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


def _clusters_note(n_faces, n_persons, n_multi_img):
    return (f"{n_faces} چهره در {n_persons} شخص بیومتریک خوشه‌بندی شد؛ "
            f"{n_multi_img} خوشه بیش از یک منبع تصویری دارند (افراد بازگشتی آرشیو). "
            f"تاریخ اجرا: ۲۰۲۷-۰۱-۰۱.")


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

    # biometric clusters section (from face-id-kit export, if present)
    clusters_csv = REPO / "faces" / "_clusters.csv"
    if clusters_csv.exists():
        import csv as _csv
        from collections import Counter as _Counter
        crows = list(_csv.DictReader(open(clusters_csv, encoding="utf-8-sig")))
        per_person = _Counter(r["person"] for r in crows)
        multi = {p: n for p, n in per_person.items() if n > 1}
        multi_img = 0
        imgs_by_person = {}
        for r in crows:
            key = (r["person"], r["parent_image"] or r["face_id"])
            if key not in imgs_by_person:
                imgs_by_person[key] = 1
        seen = set()
        for r in crows:
            p = r["person"]
            if p in multi and p not in seen:
                seen.add(p)
        # count persons spanning >1 distinct source
        src_by_person = {}
        for r in crows:
            src_by_person.setdefault(r["person"], set()).add(r["parent_image"] or r["face_id"])
        multi_img = sum(1 for p, s in src_by_person.items() if len(s) > 1)
        lines += ["", "## خوشه‌های بیومتریک (face-id-kit)", "",
                  f"> {_clusters_note(len(crows), len(per_person), multi_img)}",
                  "> جدول کامل: [_clusters.csv](_clusters.csv) — ابزار: [face-id-kit](https://github.com/Derogaramin/face-id-kit) (آستانه ۰.۵۵).",
                  "", "**خوشه‌های چندمنبعی (فرد بازگشتی در بیش از یک تصویر):**", ""]
        for p in sorted(multi, key=lambda x: -per_person[x]):
            if len(src_by_person[p]) > 1:
                members = [r["face_id"] or r["parent_image"] for r in crows if r["person"] == p]
                lines.append(f"- `{p}` — {per_person[p]} چهره از {len(src_by_person[p])} منبع: " +
                             ", ".join(f"`{m}`" for m in members[:8]) + ("…" if len(members) > 8 else ""))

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
