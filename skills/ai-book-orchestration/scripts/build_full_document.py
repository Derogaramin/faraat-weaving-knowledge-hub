#!/usr/bin/env python3
"""
build_full_document.py — بازتولید نسخه تجمیعی FULL-DOCUMENT.md از فایل‌های منبع.

این اسکریپت فایل‌های SKILL.md و references/*.md و references/prompts/*.md را
به ترتیب مصوب تجمیع می‌کند، فرانت‌متر YAML فایل‌های منبع را حذف می‌کند و
یک فهرست مطالب یکپارچه در ابتدای سند می‌سازد.

استفاده:
    python3 scripts/build_full_document.py [skill-folder] [output-file]

پیش‌فرض‌ها:
    skill-folder = مسیر خود اسکریپت/../ (یعنی ریشه skill)
    output-file  = FULL-DOCUMENT.md در ریشه skill

اگر اجرای اسکریپت با خطا مواجه شود، معمولاً علت نبودن یکی از فایل‌های
منبع یا نقض الگوی نام‌گذاری است؛ پیام خطا فایل گمشده را اعلام می‌کند.
"""

import sys
import re
from pathlib import Path

# ترتیب تجمیع فایل‌ها — این ترتیب، ترتیب مطالعه را تعیین می‌کند
ORDER = [
    "SKILL.md",
    "references/01-architecture.md",
    "references/02-agent-roles.md",
    "references/03-knowledge-discovery.md",
    "references/04-writing-rules.md",
    "references/05-persian-editing-rules.md",
    "references/06-citation-rules.md",
    "references/07-humanization-protocol.md",
    "references/08-workflow.md",
    "references/09-quality-kpi.md",
    "references/10-glossary.md",
    "references/prompts/README.md",
    "references/prompts/orchestrator.md",
    "references/prompts/researcher.md",
    "references/prompts/architect.md",
    "references/prompts/drafter.md",
    "references/prompts/editor.md",
    "references/prompts/humanizer.md",
    "references/CHANGELOG.md",
]

# الگوی فرانت‌متر YAML برای حذف هنگام تجمیع
FRONTMATTER_RE = re.compile(r"^---\n.*?\n---\n", re.DOTALL)


def strip_frontmatter(text: str) -> str:
    """حذف بلوک فرانت‌متر YAML از ابتدای متن."""
    return FRONTMATTER_RE.sub("", text, count=1)


def extract_title(text: str, fallback: str) -> str:
    """استخراج اولین عنوان H1 به‌عنوان عنوان سند."""
    match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    return match.group(1).strip() if match else fallback


def build_toc(titles: list[tuple[str, str]]) -> str:
    """ساخت فهرست مطالب یکپارچه از فهرست (نام فایل، عنوان)ها."""
    lines = ["## فهرست مطالب سند تجمیعی", ""]
    for i, (_, title) in enumerate(titles, 1):
        lines.append(f"{i}. {title}")
    lines.extend(["", "---", ""])
    return "\n".join(lines)


def build_full_document(skill_path: Path, output_file: Path) -> None:
    """تجمیع فایل‌های منبع به یک سند واحد."""
    titles = []
    sections = []

    for rel_path in ORDER:
        full_path = skill_path / rel_path
        if not full_path.exists():
            raise FileNotFoundError(
                f"فایل منبع یافت نشد: {full_path}\n"
                f"مسیر نسبی: {rel_path}\n"
                f"بررسی کنید که الگوی نام‌گذاری رعایت شده باشد."
            )
        text = full_path.read_text(encoding="utf-8")
        title = extract_title(text, fallback=rel_path)
        titles.append((rel_path, title))
        sections.append((rel_path, title, text))

    # ساخت هدر
    header = [
        "---",
        "title: سند تجمیعی چارچوب هماهنگی ایجنت‌های هوش مصنوعی برای تألیف کتاب",
        "id: FULL-DOCUMENT",
        "version: 1.0.0",
        "status: generated",
        "language: fa",
        "generated_at: " + str(Path().resolve().name),
        "---",
        "",
        "# سند تجمیعی چارچوب هماهنگی ایجنت‌های هوش مصنوعی برای تألیف کتاب",
        "",
        "> این سند به‌صورت خودکار از فایل‌های منبع ساخته شده است و هرگز "
        "مستقیماً ویرایش نمی‌شود.",
        "> پس از هر تغییر در فایل‌های منبع، با دستور "
        "`python3 scripts/build_full_document.py` بازتولید کنید.",
        "",
    ]

    # ساخت فهرست مطالب
    toc = build_toc([(rel, title) for rel, title in titles])

    # تجمیع بخش‌ها
    body = []
    for rel_path, title, text in sections:
        clean_text = strip_frontmatter(text)
        body.append(f"<!-- منبع: {rel_path} -->\n")
        body.append(clean_text.rstrip())
        body.append("\n\n---\n")

    output_file.write_text(
        "\n".join(header) + toc + "\n".join(body),
        encoding="utf-8"
    )
    print(f"✓ نسخه تجمیعی ساخته شد: {output_file}")
    print(f"  تعداد بخش‌ها: {len(sections)}")


def main():
    if len(sys.argv) > 1:
        skill_path = Path(sys.argv[1]).resolve()
    else:
        # پیش‌فرض: ریشه skill نسبت به مسیر اسکریپت
        skill_path = Path(__file__).resolve().parent.parent

    if len(sys.argv) > 2:
        output_file = Path(sys.argv[2]).resolve()
    else:
        output_file = skill_path / "FULL-DOCUMENT.md"

    if not skill_path.exists():
        print(f"خطا: مسیر skill یافت نشد: {skill_path}", file=sys.stderr)
        sys.exit(1)

    try:
        build_full_document(skill_path, output_file)
    except FileNotFoundError as e:
        print(f"خطا: {e}", file=sys.stderr)
        sys.exit(2)


if __name__ == "__main__":
    main()
