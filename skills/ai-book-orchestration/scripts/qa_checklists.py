#!/usr/bin/env python3
"""
qa_checklists.py — چک‌لیست‌های QA قابل اجرا برای کنترل کیفیت فصل.

این اسکریپت دو چک‌لیست کلیدی را پیاده‌سازی می‌کند:
  1. چک‌لیست ویرایش نهایی Editor (بخش ۵.۸، ۱۰ بند)
  2. چک‌لیست پذیرش فصل Orchestrator (بخش ۹.۳، ۱۲ بند)

هر دو چک‌لیست روی یک فایل فصل (Markdown) اجرا می‌شوند و گزارش YAML
می‌سازند که می‌تواند در qa-report.yaml ذخیره شود.

استفاده:
    python3 scripts/qa_checklists.py <chapter.md> [--sources <dir>]
    python3 scripts/qa_checklists.py --help

خروجی:
  - گزارش YAML به stdout
  - خروج از برنامه با کد ۰ اگر همه بندها pass، در غیر این صورت ۱

توجه: برخی بندها به متادیتای پروژه (مانند واژه‌نامه و کارت‌های منبع)
نیاز دارند و فقط در حالت تعاملی یا با فلگ --sources قابل بررسی کامل‌اند.
بندهایی که به طور خودکار بررسی نمی‌شوند با status="manual" علامت می‌خورند.
"""

import re
import sys
import json
from pathlib import Path

# الگوی فهرست ممنوعه (مطابق references/04-writing-rules.md بخش ۴.۴)
FORBIDDEN_PHRASES = [
    "در نهایت", "شایان ذکر است", "لازم به ذکر است", "نقش بسزایی دارد",
    "تار و پود", "همان‌گونه که می‌دانیم", "بدون شک", "به طور قطع",
    "در دنیای امروز", "با پیشرفت فناوری", "علاوه بر این",
    "از اهمیت بالایی برخوردار است", "گامی مؤثر برداشت",
    "بستر مناسبی فراهم کرد", "انقلابی ایجاد کرد", "می‌باشد",
    "شاید بتوان گفت", "به این ترتیب مشاهده می‌شود",
]

# الگوی عبارات حشوی (مطابق references/05-persian-editing-rules.md بخش ۵.۴)
PADDING_PHRASES = [
    "می‌باشند", "گردید", "گردیدند", "مبادرت ورزید",
    "اعلام نمود", "اعلام داشت", "اقدام به انجام کرد",
    "مورد استفاده قرار گرفت", "مورد بررسی قرار گرفت",
    "دارای اهمیت است", "در حال حاضر", "از طریق",
]

# الگوی نیم‌فاصله نادرست (فاصله معمولی به‌جای نیم‌فاصله)
BAD_ZWJ_PATTERNS = [
    (re.compile(r"\bمی\s+\w+"), "فعل پیشوندی می‌"),
    (re.compile(r"\w+\s+ها\b"), "پسوند جمع ها"),
    (re.compile(r"\w+\s+تر\b"), "پسوند صفت تر"),
    (re.compile(r"\w+\s+ترین\b"), "پسوند صفت ترین"),
]

# کاراکترهای عربی ممنوعه
ARABIC_YE = "\u064a"  # ی عربی
ARABIC_KE = "\u0643"  # ك عربی


def check_arabic_chars(text: str) -> tuple[int, int]:
    """بررسی وجود ی و ک عربی؛ بازگشت (تعداد ی عربی، تعداد ک عربی)."""
    y_count = text.count(ARABIC_YE)
    k_count = text.count(ARABIC_KE)
    return y_count, k_count


def check_zwj_errors(text: str) -> list[str]:
    """بررسی خطاهای نیم‌فاصله با الگوهای باقاعده."""
    errors = []
    for pattern, label in BAD_ZWJ_PATTERNS:
        matches = pattern.findall(text)
        if matches:
            errors.append(f"{label}: {len(matches)} مورد")
    return errors


def check_forbidden_phrases(text: str) -> list[str]:
    """بررسی فهرست عبارات ممنوعه."""
    found = []
    for phrase in FORBIDDEN_PHRASES:
        if phrase in text:
            count = text.count(phrase)
            found.append(f"{phrase!r} ({count} مورد)")
    return found


def check_padding(text: str) -> list[str]:
    """بررسی عبارات حشوی."""
    found = []
    for phrase in PADDING_PHRASES:
        if phrase in text:
            count = text.count(phrase)
            found.append(f"{phrase!r} ({count} مورد)")
    return found


def check_paragraph_lengths(text: str) -> dict:
    """بررسی طول پاراگراف‌ها و جملات برای معیارهای سنجش Humanizer."""
    paragraphs = [p.strip() for p in text.split("\n\n") if p.strip()]
    sentences = []
    for para in paragraphs:
        # تقسیم به جمله با نقطه فارسی
        for s in re.split(r"[.؟!]", para):
            s = s.strip()
            if s:
                words = len(s.split())
                sentences.append(words)

    if not sentences:
        return {"sentence_count": 0, "std_dev": 0, "mean": 0}

    mean = sum(sentences) / len(sentences)
    variance = sum((x - mean) ** 2 for x in sentences) / len(sentences)
    std_dev = variance ** 0.5

    return {
        "paragraph_count": len(paragraphs),
        "sentence_count": len(sentences),
        "mean_sentence_length": round(mean, 2),
        "std_dev_sentence_length": round(std_dev, 2),
        "meets_burstiness_threshold": std_dev > 7,
    }


def run_editor_checklist(chapter_path: Path, sources_dir: Path = None) -> dict:
    """اجرای چک‌لیست ویرایش نهایی Editor (بخش ۵.۸)."""
    text = chapter_path.read_text(encoding="utf-8")
    sample = text[:2000]  # نمونه ۲۰۰۰ کاراکتری اول برای بررسی‌های نمونه‌ای

    y_arabic, k_arabic = check_arabic_chars(text)
    forbidden_found = check_forbidden_phrases(text)
    padding_found = check_padding(text)
    zwj_errors = check_zwj_errors(sample[:1000])

    checks = {
        "1_arabic_y_k": {
            "status": "pass" if (y_arabic + k_arabic) == 0 else "fail",
            "evidence": f"ی عربی: {y_arabic}، ک عربی: {k_arabic}",
        },
        "2_zwj_sample": {
            "status": "pass" if not zwj_errors else "fail",
            "evidence": zwj_errors if zwj_errors else "صفر خطا در نمونه",
        },
        "3_punctuation_uniform": {
            "status": "manual",
            "evidence": "بازبینی دستی ویرگول و گیومه فارسی در کل متن",
        },
        "4_padding_phrases": {
            "status": "pass" if not padding_found else "fail",
            "evidence": padding_found if padding_found else "صفر مورد",
        },
        "5_forbidden_phrases": {
            "status": "pass" if not forbidden_found else "fail",
            "evidence": forbidden_found if forbidden_found else "صفر مورد",
        },
        "6_digit_consistency": {
            "status": "manual",
            "evidence": "بررسی ارقام فارسی در متن و لاتین در کد",
        },
        "7_glossary_consistency": {
            "status": "manual",
            "evidence": "نیاز به واژه‌نامه پروژه (glossary-project.md)",
        },
        "8_ya_miyaneh_policy": {
            "status": "manual",
            "evidence": "بررسی یکنواختی سیاست «ی» میانجی در کل متن",
        },
        "9_paragraph_structure": {
            "status": "manual",
            "evidence": "بررسی تک‌ایده‌ای بودن پاراگراف‌ها و طول جملات",
        },
        "10_changes_log": {
            "status": "manual",
            "evidence": "تطابق با فایل edited-vN.md قبلی",
        },
    }
    return checks


def run_acceptance_checklist(chapter_path: Path, sources_dir: Path = None) -> dict:
    """اجرای چک‌لیست پذیرش فصل Orchestrator (بخش ۹.۳)."""
    text = chapter_path.read_text(encoding="utf-8")

    stats = check_paragraph_lengths(text)
    y_arabic, k_arabic = check_arabic_chars(text)
    forbidden_found = check_forbidden_phrases(text)
    padding_found = check_padding(text)

    # شمارش ارجاعات درون‌متنی (الگوی (نام، سال))
    citations = re.findall(r"[\(\u0028][^)\u0029]{2,80}?[،,]\s*\d{4}", text)

    # شمارش نشانگرهای NEEDS-SOURCE
    needs_source = text.count("[NEEDS-SOURCE]")

    checks = {
        "1_outline_coverage": {
            "status": "manual",
            "evidence": "تطبیق با outline.md فصل",
        },
        "2_claims_cited": {
            "status": "manual" if not citations else "pass",
            "evidence": f"{len(citations)} ارجاع درون‌متنی یافت شد",
        },
        "3_citation_card_match": {
            "status": "manual",
            "evidence": f"نیاز به تطبیق با کارت‌های منبع در {sources_dir}" if sources_dir else "نیاز به مسیر sources/",
        },
        "4_random_citation_check": {
            "status": "manual",
            "evidence": "نمونه‌گیری تصادفی ۲۰٪ ارجاعات",
        },
        "5_forbidden_zero": {
            "status": "pass" if not forbidden_found and not padding_found else "fail",
            "evidence": f"ممنوعه: {len(forbidden_found)}، حشو: {len(padding_found)}",
        },
        "6_arabic_zero_zwj_zero": {
            "status": "pass" if (y_arabic + k_arabic) == 0 else "fail",
            "evidence": f"ی/ک عربی: {y_arabic + k_arabic}",
        },
        "7_glossary_consistency": {
            "status": "manual",
            "evidence": "بررسی هم‌خوانی با واژه‌نامه پروژه",
        },
        "8_chapter_length": {
            "status": "manual",
            "evidence": f"طول فصل: {len(text.split())} واژه",
        },
        "9_sentence_length_std": {
            "status": "pass" if stats["meets_burstiness_threshold"] else "fail",
            "evidence": f"انحراف معیار طول جمله: {stats['std_dev_sentence_length']} (هدف: > ۷)",
        },
        "10_data_preserved": {
            "status": "manual",
            "evidence": "مقایسه با نسخه ویراسته",
        },
        "11_qa_report_complete": {
            "status": "manual",
            "evidence": "تکمیل همین گزارش",
        },
        "12_status_approved": {
            "status": "manual",
            "evidence": "ثبت در decisions.md",
        },
        # معیار اضافی: بررسی نشانگرهای NEEDS-SOURCE باقی‌مانده
        "extra_needs_source_remaining": {
            "status": "pass" if needs_source == 0 else "fail",
            "evidence": f"{needs_source} نشانگر [NEEDS-SOURCE] باقی‌مانده",
        },
    }
    return checks


def print_report(chapter_path: Path, editor_checks: dict, acceptance_checks: dict, stats: dict):
    """چاپ گزارش به صورت YAML-like."""
    print(f"# گزارش کنترل کیفیت فصل")
    print(f"chapter: {chapter_path.stem}")
    print(f"# معیارهای آماری:")
    print(f"  paragraph_count: {stats.get('paragraph_count', 'n/a')}")
    print(f"  sentence_count: {stats.get('sentence_count', 'n/a')}")
    print(f"  mean_sentence_length: {stats.get('mean_sentence_length', 'n/a')}")
    print(f"  std_dev_sentence_length: {stats.get('std_dev_sentence_length', 'n/a')}")
    print()
    print("# چک‌لیست ویرایش نهایی Editor (بخش ۵.۸):")
    for name, info in editor_checks.items():
        emoji = "✓" if info["status"] == "pass" else ("✗" if info["status"] == "fail" else "?")
        print(f"  {emoji} {name}: {info['status']} — {info['evidence']}")
    print()
    print("# چک‌لیست پذیرش فصل Orchestrator (بخش ۹.۳):")
    for name, info in acceptance_checks.items():
        emoji = "✓" if info["status"] == "pass" else ("✗" if info["status"] == "fail" else "?")
        print(f"  {emoji} {name}: {info['status']} — {info['evidence']}")
    print()

    # محاسبه نتیجه نهایی
    fail_count = sum(
        1 for c in {**editor_checks, **acceptance_checks}.values()
        if c["status"] == "fail"
    )
    pass_count = sum(
        1 for c in {**editor_checks, **acceptance_checks}.values()
        if c["status"] == "pass"
    )
    manual_count = sum(
        1 for c in {**editor_checks, **acceptance_checks}.values()
        if c["status"] == "manual"
    )
    print(f"# خلاصه: {pass_count} pass، {fail_count} fail، {manual_count} نیاز به بررسی دستی")
    print(f"decision: {'approved' if fail_count == 0 else 'reject'}")
    print(f"  (توجه: بندهای manual باید قبل از پذیرش نهایی بررسی شوند)")


def main():
    if len(sys.argv) < 2:
        print(
            "استفاده: qa_checklists.py <chapter.md> [--sources <dir>]\n\n"
            "  <chapter.md>     فایل فصل برای بررسی\n"
            "  --sources <dir>  مسیر پوشه کارت‌های منبع فصل (اختیاری)\n",
            file=sys.stderr,
        )
        sys.exit(2)

    chapter_path = Path(sys.argv[1])
    if not chapter_path.exists():
        print(f"فایل یافت نشد: {chapter_path}", file=sys.stderr)
        sys.exit(2)

    sources_dir = None
    if "--sources" in sys.argv:
        idx = sys.argv.index("--sources")
        if idx + 1 < len(sys.argv):
            sources_dir = Path(sys.argv[idx + 1])

    text = chapter_path.read_text(encoding="utf-8")
    stats = check_paragraph_lengths(text)

    editor_checks = run_editor_checklist(chapter_path, sources_dir)
    acceptance_checks = run_acceptance_checklist(chapter_path, sources_dir)

    print_report(chapter_path, editor_checks, acceptance_checks, stats)

    # خروج با کد ۰ اگر هیچ fail نباشد
    fail_count = sum(
        1 for c in {**editor_checks, **acceptance_checks}.values()
        if c["status"] == "fail"
    )
    sys.exit(0 if fail_count == 0 else 1)


if __name__ == "__main__":
    main()
