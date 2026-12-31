#!/usr/bin/env python3
"""
validate_message_protocol.py — اعتبارسنجی پروتکل پیام JSON بخش ۱.۴.

این اسکریپت یک یا چند پیام JSON (یا یک فایل لاگ شامل چند خط JSONL)
را بررسی می‌کند و مطابقت با قرارداد پروتکل ارتباط بین ایجنت‌ها را
گزارش می‌دهد. پیام ناقص به فرستنده برمی‌گردد — این اسکریپت همان
بررسی را قبل از ارسال انجام می‌دهد.

استفاده:
    python3 scripts/validate_message_protocol.py <file.json>
    python3 scripts/validate_message_protocol.py <file.jsonl>
    echo '{"task_id":"ch01-..."}' | python3 scripts/validate_message_protocol.py -

قواعد اعتبارسنجی (مطابق references/01-architecture.md بخش ۱.۴):
  - فیلدهای الزامی: task_id، from، to، action، inputs، expected_output، constraints
  - task_id باید با الگوی chNN-stage-XXX مطابقت کند
  - from و to باید یکی از کدهای معتبر ایجنت باشند (ORCH، RES، ARCH، DRAFT، EDIT، HUM)
  - inputs باید لیستی از مسیرهای موجود باشد
  - expected_output باید یک مسیر باشد
  - constraints باید آبجکتی با حداقل یکی از این کلیدها باشد:
    target_words، tone_profile، citation_style، forbidden
"""

import json
import re
import sys
from pathlib import Path

VALID_AGENTS = {"ORCH", "RES", "ARCH", "DRAFT", "EDIT", "HUM"}
REQUIRED_FIELDS = [
    "task_id", "from", "to", "action",
    "inputs", "expected_output", "constraints",
]
TASK_ID_PATTERN = re.compile(r"^ch\d{2}-(design|research|draft|edit|humanize|qa)-\d{3}$")
VALID_CONSTRAINTS_KEYS = {
    "target_words", "tone_profile", "citation_style", "forbidden"
}


def validate_one(message: dict, source: str = "") -> list[str]:
    """اعتبارسنجی یک پیام و بازگرداندن فهرست خطاها."""
    errors = []
    if not isinstance(message, dict):
        return [f"{source}: پیام باید یک آبجکت JSON باشد"]

    # بررسی فیلدهای الزامی
    for field in REQUIRED_FIELDS:
        if field not in message:
            errors.append(f"{source}: فیلد الزامی غایب: {field}")

    # اعتبارسنجی task_id
    task_id = message.get("task_id", "")
    if task_id and not TASK_ID_PATTERN.match(task_id):
        errors.append(
            f"{source}: task_id با الگوی chNN-stage-XXX مطابقت ندارد: {task_id!r}"
        )

    # اعتبارسنجی from / to
    for field in ("from", "to"):
        value = message.get(field, "")
        if value and value not in VALID_AGENTS:
            errors.append(
                f"{source}: {field}={value!r} معتبر نیست. کدهای مجاز: "
                f"{sorted(VALID_AGENTS)}"
            )

    # اعتبارسنجی inputs
    inputs = message.get("inputs")
    if inputs is not None:
        if not isinstance(inputs, list):
            errors.append(f"{source}: inputs باید لیست باشد")
        elif not inputs:
            errors.append(f"{source}: inputs نمی‌تواند خالی باشد")

    # اعتبارسنجی expected_output
    expected_output = message.get("expected_output")
    if expected_output is not None and not isinstance(expected_output, str):
        errors.append(f"{source}: expected_output باید یک رشته (مسیر) باشد")

    # اعتبارسنجی constraints
    constraints = message.get("constraints")
    if constraints is not None:
        if not isinstance(constraints, dict):
            errors.append(f"{source}: constraints باید یک آبجکت باشد")
        elif not any(k in constraints for k in VALID_CONSTRAINTS_KEYS):
            errors.append(
                f"{source}: constraints باید حداقل یکی از این کلیدها را داشته باشد: "
                f"{sorted(VALID_CONSTRAINTS_KEYS)}"
            )

    # هشدار برای فیلدهای ناشناخته (نه خطا)
    known_fields = set(REQUIRED_FIELDS) | {"notes"}
    unknown = set(message.keys()) - known_fields
    if unknown:
        print(
            f"  هشدار: فیلدهای ناشناخته در {source}: {sorted(unknown)}",
            file=sys.stderr,
        )

    return errors


def validate_file(file_path: Path) -> int:
    """اعتبارسنجی یک فایل (JSON یا JSONL)."""
    text = file_path.read_text(encoding="utf-8").strip()
    if not text:
        print(f"فایل خالی است: {file_path}")
        return 0

    total_errors = 0
    is_jsonl = file_path.suffix == ".jsonl" or "\n" in text and not text.startswith("{")

    if is_jsonl or text.split("\n")[0].strip().startswith("{"):
        # حالت JSONL: هر خط یک پیام
        for i, line in enumerate(text.split("\n"), 1):
            line = line.strip()
            if not line:
                continue
            try:
                message = json.loads(line)
                errors = validate_one(message, source=f"{file_path.name}:{i}")
                total_errors += len(errors)
                for e in errors:
                    print(f"  ✗ {e}")
                if not errors:
                    print(f"  ✓ خط {i}: معتبر")
            except json.JSONDecodeError as e:
                print(f"  ✗ خط {i}: JSON نامعتبر: {e}")
                total_errors += 1
    else:
        # حالت تک‌فایل JSON
        try:
            message = json.loads(text)
            errors = validate_one(message, source=file_path.name)
            total_errors += len(errors)
            for e in errors:
                print(f"  ✗ {e}")
            if not errors:
                print(f"  ✓ پیام معتبر: {message.get('task_id', '?')}")
        except json.JSONDecodeError as e:
            print(f"  ✗ JSON نامعتبر: {e}")
            total_errors += 1

    return total_errors


def validate_stdin() -> int:
    """اعتبارسنجی ورودی از stdin."""
    text = sys.stdin.read().strip()
    if not text:
        print("ورودی خالی است")
        return 0
    try:
        message = json.loads(text)
        errors = validate_one(message, source="stdin")
        for e in errors:
            print(f"  ✗ {e}")
        if not errors:
            print(f"  ✓ پیام معتبر: {message.get('task_id', '?')}")
        return len(errors)
    except json.JSONDecodeError as e:
        print(f"  ✗ JSON نامعتبر: {e}")
        return 1


def main():
    if len(sys.argv) < 2:
        print(
            "استفاده: validate_message_protocol.py <file.json|file.jsonl|->\n"
            "  -  برای خواندن از stdin",
            file=sys.stderr,
        )
        sys.exit(2)

    arg = sys.argv[1]
    if arg == "-":
        errors = validate_stdin()
    else:
        file_path = Path(arg)
        if not file_path.exists():
            print(f"فایل یافت نشد: {file_path}", file=sys.stderr)
            sys.exit(2)
        errors = validate_file(file_path)

    if errors > 0:
        print(f"\n✗ {errors} خطا یافت شد.")
        sys.exit(1)
    else:
        print("\n✓ همه پیام‌ها معتبر هستند.")
        sys.exit(0)


if __name__ == "__main__":
    main()
