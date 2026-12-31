# Index — market-analysis

> تحلیل بازار فرت‌بافی بر پایه شواهد آرشیوشده. Maintained by [Amin Derogar](https://github.com/Derogaramin).

## reports/ — گزارش‌های تحلیلی (۲۰۲۶-۱۲-۳۱)

| گزارش | موضوع |
|---|---|
| [2026-12-market-overview.md](reports/2026-12-market-overview.md) | نمای کلی بازار: اندازه، بازیگران، بادهای موافق/مخالف |
| [2026-12-competitor-matrix.md](reports/2026-12-competitor-matrix.md) | ماتریس رقبا (خلاصه؛ ماتریس کامل در `competitors/_matrix.md`) |
| [2026-12-pricing-analysis.md](reports/2026-12-pricing-analysis.md) | تحلیل قیمت‌ها، قیمت‌بر-سطح، بازقیمت‌گذاری ۱۰× |
| [2026-12-advertising-landscape.md](reports/2026-12-advertising-landscape.md) | چشم‌انداز تبلیغات: ۴ الگوی پیام، غایب‌ها |
| [2026-12-digital-presence.md](reports/2026-12-digital-presence.md) | حضور دیجیتال: ۱۶ صفحه اجتماعی، ۱۱ وب‌سایت |
| [2026-12-supply-chain.md](reports/2026-12-supply-chain.md) | زنجیره تأمین: نخ → بافت → فروش؛ گلوگاه‌ها |
| [2026-12-opportunities.md](reports/2026-12-opportunities.md) | ۱۰ فرصت رتبه‌بندی‌شده + ۳ فرصت شخصی صاحب مخزن |
| [2026-12-threats.md](reports/2026-12-threats.md) | ۶ تهدید سیستمی مستند + ریسک‌های غیرمستقیم |
| [2026-12-recommendations.md](reports/2026-12-recommendations.md) | ۱۰ پیشنهاد راهبردی + نقشه راه ۹۰ روزه |
| [2027-01-wave2-findings.md](reports/2027-01-wave2-findings.md) | یافته‌های موج دوم: قیمت دار، حریر پشته، زنجیره تأمین، رجیستری ۹۴۹نفره، چهره‌ها |
| [2027-01-wave3-findings.md](reports/2027-01-wave3-findings.md) | موج سوم: ۵ فروشنده جدید فرت باسلام، کمربند رقیب حوله خراسان، تکمیل مدل هزینه، مدیران |

## charts/

- [2026-12-price-points.svg](charts/2026-12-price-points.svg) — نقاط قیمتی ثبت‌شده (تومان)

## raw-data/

- [pricing-snapshot-2026-12-31.csv](raw-data/pricing-snapshot-2026-12-31.csv) — عکس اولیه قیمت‌ها (ورودی `pricing/_price-history.csv`)

## روش‌شناسی

- همه ادعاها به شناسه‌های `FRW-2026-NNNN` (کاتالوگ `metadata/catalog.json`) یا مانیفست‌های گردآوری (`metadata/manifests/`) استناد می‌کنند.
- تحلیل‌ها تاریخ‌دار (۲۰۲۶-۱۲-۳۱)، بی‌طرف و مبتنی بر شواهد عمومی‌اند؛ تفسیرها بر عهده نگهدارنده است.
- برای به‌روزرسانی: `scripts/intake.py` → `scripts/make_competitors.py` → بازنویسی گزارش‌ها با داده تازه.

---
*Maintained by [Amin Derogar](https://github.com/Derogaramin) — Faraat Weaving Knowledge Hub*
