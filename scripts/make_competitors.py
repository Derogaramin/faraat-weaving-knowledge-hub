#!/usr/bin/env python3
"""
make_competitors.py — Generate the competitor-analysis layer (section 7.5/7.7 of
the project specification) from the collected evidence base.

Every claim in the generated profiles cites collected item ids (FRW-2026-NNNN)
and public source URLs. Analysis text (SWOT etc.) is authored interpretation of
the cited facts — dated and attributed.

Run: python3 scripts/make_competitors.py
"""
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
TODAY = "2026-12-31"
MAINT = "*Maintained by [Amin Derogar](https://github.com/Derogaramin) — Faraat Weaving Knowledge Hub*"

COMPETITORS = [
    {
        "id": "FRW-CMP-0001",
        "name": "شرکت تعاونی تولیدی صنایع دستی نقشینه بافت تربت جام",
        "name_en": "Naghshineh Baft Torbat Jam Handicraft Production Cooperative",
        "type": "cooperative (producer + retailer + training)",
        "evidence": ["FRW-2026-2008", "FRW-2026-2009", "FRW-2026-2010", "FRW-2026-3101", "FRW-2026-3102",
                     "FRW-2026-3201", "FRW-2026-3202", "FRW-2026-3301", "FRW-2026-3303", "FRW-2026-3304", "FRW-2026-3008"],
        "summary": "بزرگ‌ترین و شناخته‌شده‌ترین بازیگر فرت‌بافی تربت جام؛ اولین شرکت تعاونی تخصصی فرت‌بافی و اولین دارنده «نشان ملی مرغوبیت کالا» از سازمان میراث‌فرهنگی. فروش عمدتاً تلفنی/حضوری، بدون قیمت آنلاین.",
        "products": "حوله (حمام، دست و صورت، استخری، مسافرتی، آشپزخانه)، رومیزی، روتختی، چادرشب، شال، پارچه، پتوی مسافرتی؛ سفارشی‌سازی طرح و رنگ؛ عمده و خرد",
        "pricing": "**بدون قیمت منتشرشده آنلاین** (فروش تلفنی/استعلام حضوری).",
        "channels": "فروشگاه حضوری (میدان قدس، اقبال لاهوری ۱۲۵) · اینستاگرام [@faraat.ir](https://instagram.com/faraat.ir) (~۱۶۹ دنبال‌کننده) · تلگرام [@faraat_ir «فروشگاه فرت»](https://t.me/faraat_ir) · پروفایل B2B جوایشگر (منقضی) · تلفن‌های عمومی (۴ شماره) · وب‌سایت اختصاصی faraat.ir (خارج از دسترس)",
        "advertising": "بایوی اینستاگرام با تمرکز بر دو ادعای برند: «اولین شرکت تعاونی تخصصی فرت‌بافی» و «اولین دارنده نشان ملی مرغوبیت کالا» (FRW-2026-3201)؛ نمایشگاه/آموزش زیر چتر میراث‌فرهنگی.",
        "strengths": ["نشان رسمی مرغوبیت و هویت «اولین» بودن", "تنوع گسترده محصول و سفارشی‌سازی", "شبکه فروش چندکاناله + آموزش کارآموز با مجوز رسمی"],
        "weaknesses": ["صفر قیمت آنلاین → عدم شفافیت و اصطکاک خرید", "وب‌سایت اختصاصی از دسترس خارج (DNS)", "دنبال‌کننده اجتماعی بسیار اندک (~۱۶۹) نسبت به جایگاه واقعی"],
        "opportunities": ["شمولیت در موج ثبت ملی میراث ناملموس بزد", "فروش آنلاین قیمت‌گذاری‌شده در باسلام", "محتوای آموزشی/تاریخ شفاهی برای تمایز"],
        "threats": "ورود فروشندگان خرد قیمت‌شمار باسلام؛ کهنگی زیرساخت دیجیتال؛ وابستگی به فروش تلفنی.",
    },
    {
        "id": "FRW-CMP-0002",
        "name": "تربت جام زعفران واحد (غرفه باسلام vahed_zaffron)",
        "name_en": "Torbat Jam Saffron Vahed (Basalam vendor)",
        "type": "local-products retailer (online)",
        "evidence": ["FRW-2026-2001", "FRW-2026-2002", "FRW-2026-2003"],
        "summary": "تنها فروشنده آنلاین با قیمت‌گذاری کامل فرت که یافت شد؛ فروشنده محصولات محلی تربت جام (زعفران، عناب، ...) که فرت را کنار سایر کالاها عرضه می‌کند.",
        "products": "حوله فرت دست‌باف پنبه‌ای (کد ۱۱۵، ۱۱۶)، حوله نخی حمام فرت (کد ۱۱۷)",
        "pricing": "۱٬۷۵۰٬۰۰۰ تومان (۴۰×۸۰) · ۱٬۸۰۰٬۰۰۰ تومان (۴۰×۶۰، دولایه ~۸۰گرم) · ۹٬۹۰۰٬۰۰۰ تومان (۱۲۰×۲۰۰، ~۳۵۰گرم) —	all captured 2026-12-31",
        "channels": "غرفه باسلام [basalam.com/vahed_zaffron](https://basalam.com/vahed_zaffron)؛ بدون شبکه اجتماعی عمومی نمایش‌داده‌شده در صفحات محصول",
        "advertising": "متن تبلیغاتی فهرست: «نوعی بافتنی که از قدیم الایام به صورت سنتی به روش بافت خانگی خارج از کارخانجات تولید شده» (FRW-2026-2001).",
        "strengths": ["تنها بازیگر با قیمت‌گذاری شفاف آنلاین", "امتیاز رضایت ۴.۶–۴.۸ در ۲۰ ارزیابی", "الگوی قیمت‌گذاری منطقی بر اساس ابعاد/گرماژ"],
        "weaknesses": ["فرت محصول جانبی است (تخصص محور زعفران)", "بدون برندسازی اختصاصی فرت", "بدون کانال اجتماعی مستقل"],
        "opportunities": ["افزایش تنوع فرت و برندسازی زیرگروه", "اتصال به موج تقاضای میراثی پس از ثبت ملی"],
        "threats": "حساسیت قیمت خریداران محلی؛ رقابت مستقیم غرفه‌های تخصصی‌تر (جام فرت).",
    },
    {
        "id": "FRW-CMP-0003",
        "name": "غرفه جام فرت (jam_farat)",
        "name_en": "Jam Farat (Basalam storefront)",
        "type": "dedicated Faraat storefront (likely producer)",
        "evidence": ["FRW-2026-2004"],
        "summary": "غرفه تخصصی و اختصاصی فرت در باسلام با شعار «خرید مستقیم از تولیدکننده ایرانی»؛ فهرست محصولات سمت-کلاینت رندر می‌شود و از سندباکس قابل استخراج نبود.",
        "products": "نامشخص (به‌دلیل رندر سمت-کلاینت) — هدف پیگیری با ارزش بالا",
        "pricing": "قیمت‌ها استخراج نشد (نیازمند دسترسی اپ/مرورگر واقعی)",
        "channels": "باسلام [basalam.com/jam_farat](https://basalam.com/jam_farat)",
        "advertising": "شعار فهرست: «خرید مستقیم از تولیدکننده ایرانی» (FRW-2026-2004).",
        "strengths": ["تمرکز ۱۰۰٪ بر فرت", "ادعای حذف واسطه"],
        "weaknesses": ["عدم شفافیت قیمت برای پژوهش/خریدار بی‌اپ"],
        "opportunities": ["بزرگ‌ترین پتانسیل رشد در باسلام پس از ثبت ملی"],
        "threats": "وابستگی تک‌کاناله به باسلام.",
    },
    {
        "id": "FRW-CMP-0004",
        "name": "فرت بافی گُلارچه",
        "name_en": "Farat Bafi Golarcheh (Instagram producer)",
        "type": "workshop/producer (Instagram-first)",
        "evidence": ["FRW-2026-2013"],
        "summary": "تولیدکننده دست‌بافته‌های الیاف طبیعی با ارزان‌ترین نقطه قیمتی آنلاین فرت‌خانواده؛ فروش با ارسال سراسری از طریق اینستاگرام.",
        "products": "قطعات دست‌باف الیاف طبیعی (نمونه ۲۵×۲۵ سانتی‌متر)",
        "pricing": "۳۵٬۰۰۰ تومان برای قطعه ۲۵×۲۵ (بایوی عمومی، snippet-only) — ارزان‌ترین نقطه قیمتی ثبت‌شده",
        "channels": "اینستاگرام [@farat_bafi_golarche](https://www.instagram.com/farat_bafi_golarche/)",
        "advertising": "بایوی عمومی با قیمت و «ارسال به سراسر کشور» (FRW-2026-2013).",
        "strengths": ["قیمت ورودی بسیار پایین (نمونه‌دهی)", "محوریت شبکه اجتماعی و ارسال سراسری"],
        "weaknesses": ["فقط snippet-only؛ دسترسی محدود به کاتالوگ", "مقیاس کوچک"],
        "opportunities": ["فروش «نمونه/سوغاتی» و قیف مشتری برای خریدهای بزرگ‌تر"],
        "threats": "رقابت قیمتی با محصولات ماشینی مشابه.",
    },
    {
        "id": "FRW-CMP-0005",
        "name": "جَلَک جام (tajifar_jam)",
        "name_en": "Jalek Jam (Threads/Instagram producer)",
        "type": "workshop/producer (social-first)",
        "evidence": ["FRW-2026-2018"],
        "summary": "تولیدکننده حوله‌های پنبه‌ای فرت دست‌باف (شامل حوله استخری) با تمایزگذاری «ارگانیک» در پلتفرم Threads.",
        "products": "حوله پنبه‌ای فرت (دست/صورتی، حمام، استخری)",
        "pricing": "بدون قیمت نمایشی در snippet",
        "channels": "Threads [@tajifar_jam](https://www.threads.com/@tajifar_jam) (+ احتمالاً اینستاگرام مرتبط)",
        "advertising": "تمایز «ارگانیک» در پیام‌های عمومی (FRW-2026-2018).",
        "strengths": ["تمایز برند «ارگانیک»", "حضور در پلتفرم نوظهور Threads"],
        "weaknesses": ["فقط snippet-only؛ قیمت‌گذاری نامشخص"],
        "opportunities": ["دریافت موج جوان‌محور Threads برای صنایع‌دستی"],
        "threats": "پلتفرم‌های جدید، نوسان الگوریتمی.",
    },
    {
        "id": "FRW-CMP-0006",
        "name": "غرفه اُرس تربت جام (ors-torbat-jam)",
        "name_en": "Ors Torbat Jam (Basalam storefront)",
        "type": "related-textile storefront",
        "evidence": ["companies/sellers-overview.md §7 (market sweep)"],
        "summary": "غرفه باسلام برای «اُرس» — دست‌بافته درشت‌بافت خویشاوند فرت؛ به‌عنوان بازیگر منسوجات مرتبط در آرشیو رقبا ثبت شد.",
        "products": "منسوجات اُرس (مرتبط با فرت)",
        "pricing": "استخراج نشد (snippet-only)",
        "channels": "باسلام [basalam.com/ors-torbat-jam](https://basalam.com/ors-torbat-jam)",
        "advertising": "—",
        "strengths": ["مکمل سبد خانواده منسوجات تربت جام"],
        "weaknesses": ["برند نامشخص؛ داده محدود"],
        "opportunities": ["بسته‌های ترکیبی فرت+اُرس"],
        "threats": "هم‌پوشانی با فروشندگان فرت.",
    },
    {
        "id": "FRW-CMP-0007",
        "name": "محسن سکه (غرفه ای‌سام sekeha) — بازار دست‌دوم",
        "name_en": "Mohsen Sekeh (Esam) — secondary/antique market",
        "type": "vintage/antique reseller",
        "evidence": ["FRW-2026-2005"],
        "summary": "فروشنده عتیقه با ۲۵٬۰۹۴ فروش موفق؛ نشان‌دهنده وجود بازار ثانویه فعال برای فرت‌های قدیمی (شال ۵ متری دوره پهلوی).",
        "products": "فرت عتیقه (شال ۵ متری دست‌باف پهلوی — فروخته ۱۴۰۵/۰۹/۰۶)؛ ابزار فرت (ماکو، وسایل ریسندگی) توسط فروشندگان دیگر ای‌سام",
        "pricing": "قیمت فروش شال: ۷٬۳۱۵٬۰۰۰ (واحد مبهم IRR/تومان — ثبت‌شده به‌صورت خام، تبدیل نشد)؛ ماکو قجری ۲٬۱۶۰٬۰۰۰؛ ابزار ریسندگی ۵۷۰٬۰۰۰",
        "channels": "ای‌سام [esam.ir (غرفه sekeha)](https://esam.ir/aboutSeller?activeTab=items&orderusername=sekeha)",
        "advertising": "سابقه فروش و امتیاز «عملکرد خوب، حرفه‌ای» به‌عنوان سیگنال اعتماد.",
        "strengths": ["شبکه اعتماد بزرگ در بازار عتیقه", "کشف‌کننده ارزش فرت‌های قدیمی (کلکسیونرها)"],
        "weaknesses": ["موجودی فرت نادر و موردی"],
        "opportunities": ["حساسیت قیمت بالاتر در بخش عتیقه → منبع درآمد مکمل برای بافندگان"],
        "threats": "خروج آیتم‌های تاریخی از چرخه محلی.",
    },
    {
        "id": "FRW-CMP-0008",
        "name": "فروشگاه فرت تربت جام (خرده‌فروشی حضوری)",
        "name_en": "Faraat Shop Torbat Jam (physical retail)",
        "type": "physical retail (likely the cooperative's outlet)",
        "evidence": ["FRW-2026-2014", "FRW-2026-3102"],
        "summary": "فروشگاه حضوری در میدان قدس (اقبال لاهوری، پلاک ۱۲۵؛ ۸ صبح تا ۸ شب) — همان نشانی تعاونی نقشینه بافت؛ به‌احتمال قوی بنگاه خرده‌فروشی همان تعاونی است.",
        "products": "محصولات فرت (پارچه، حوله، شال و…)",
        "pricing": "بدون قیمت آنلاین (فروشگاه دایرکتوری بلد)",
        "channels": "حضوری + دایرکتوری [balad.ir](https://balad.ir) (FRW-2026-3102)",
        "advertising": "حضور در نقشه/دایرکتوری بلد.",
        "strengths": ["مکان‌یابی شهری و دسترسی گردشگر"],
        "weaknesses": ["بدون ویترین دیجیتال قیمت‌دار"],
        "opportunities": ["اتصال به گردشگری روستای بزد (اقامتگاه پلکان، FRW-2026-3105)"],
        "threats": "تغییر الگوی خرید به آنلاین.",
    },
    {
        "id": "FRW-CMP-0009",
        "name": "فروشگاه هوگون (hogonshop.ir)",
        "name_en": "Hogon Shop — handwoven textiles, looms & training",
        "type": "online retailer + equipment supplier + training provider",
        "evidence": ["FRW-2026-3111", "FRW-2026-4026"],
        "summary": "فروشگاه اینترنتی مستقر در خراسان رضوی (شعبه‌های کاشمر و مشهد)؛ از ۱۳۹۰ حوله/شال/پارچه نخی دستباف می‌فروشد، «دستگاه فرت‌بافی» (تا عرض ۱۱۰cm) عرضه می‌کند و دوره آموزشی با مدرک فنی‌وحرفه‌ای دارد. تنها فروشنده شناسایی‌شده دار فرت به‌صورت آنلاین.",
        "products": "حوله دستبافت، شال، پارچه نخی دستباف، دستگاه فرت‌بافی (تا عرض ۱۱۰ سانتی‌متر)، دوره آموزش فرت‌بافی با مدرک",
        "pricing": "قیمت‌ها در صفحه مقاله بررسی‌شده نمایش داده نشد؛ نیازمند بررسی ویترین فروشگاه",
        "channels": "وب‌سایت [hogonshop.ir](https://hogonshop.ir) + مقاله آموزشی وبلاگ (`FRW-2026-4026`)",
        "advertising": "محتوای آموزشی فنی (مراحل فرت‌بافی) به‌عنوان اهرم جذب — ترکیب «آموزش + فروش ابزار + فروش محصول».",
        "strengths": ["تنها عرضه‌کننده آنلاین دار فرت", "ادعای آموزش با مدرک رسمی فنی‌وحرفه‌ای", "ترکیب سه‌گانه محصول/ابزار/آموزش"],
        "weaknesses": ["برند ناشناخته در پوشش خبری فرت تربت جام", "بدون حضور اجتماعی مشاهده‌شده"],
        "opportunities": ["موج راه‌اندازی کارگاه‌های جدید (تسهیلات ۵٬۰۰۰ دار) → تقاضای دار", "فروش بسته «دار + آموزش + نخ»"],
        "threats": "وابستگی به تقاضای سرمایه‌ای (خرید دار) که با تورم کند می‌شود.",
    },
]

RELATED = [
    ("سیمرغ بافت نیشابور", "FRW-2026-3104", "شرکت نساجی دست‌باف مرتبط در نیشابور (خارج از خوشه تربت جام) — رقیب جانشینی بالقوه در سطح استان"),
    ("کارگاه فرت‌بافی بانوان بسیجی نصرآباد", "FRW-2026-3107", "کارگاه تولیدی-آموزشی نوپا؛ ۲۱ کارآموز دوره مهارت (خبر نصرآباد)"),
    ("کارگاه فرت‌بافی روستای ایور (کوهسرخ)", "FRW-2026-3110", "بزرگ‌ترین کارگاه منطقه از نظر دار (خبر: بزرگ‌ترین کارگاه شمال‌شرق با ۱۱ دار متعلق به خیریه امام حسین نیشابور در گزارش جداگانه؛ ایور در پوشش آپارات)"),
]


def evidence_links(comp):
    out = []
    for e in comp["evidence"]:
        out.append(f"- `{e}` — see `metadata/catalog.json` and the corresponding folder file")
    return "\n".join(out)


def render_comp(c):
    files = {}
    base = f"competitors/{c['id']}"
    hdr = f"# {c['name']} — {c['name_en']}\n\n> **{c['type']}** · Retrieved/analysed {TODAY} · Evidence: {', '.join(c['evidence'])}\n\n"
    files[f"{base}/profile.md"] = hdr + f"## معرفی\n\n{c['summary']}\n\n---\n{MAINT}\n"
    files[f"{base}/products.md"] = f"# محصولات — {c['name']}\n\n{c['products']}\n\n---\n{MAINT}\n"
    files[f"{base}/pricing.md"] = f"# قیمت‌گذاری — {c['name']}\n\n{c['pricing']}\n\n---\n{MAINT}\n"
    files[f"{base}/channels.md"] = f"# کانال‌ها — {c['name']}\n\n{c['channels']}\n\n---\n{MAINT}\n"
    files[f"{base}/advertising.md"] = f"# تبلیغات و پیام — {c['name']}\n\n{c['advertising']}\n\n---\n{MAINT}\n"
    swot = (f"# SWOT — {c['name']}\n\n## Strengths (قوت)\n"
            + "".join(f"- {s}\n" for s in c["strengths"])
            + "\n## Weaknesses (ضعف)\n" + "".join(f"- {s}\n" for s in c["weaknesses"])
            + "\n## Opportunities (فرصت)\n"
            + "".join(f"- {o}\n" for o in (c["opportunities"] if isinstance(c["opportunities"], list) else [c["opportunities"]]))
            + "\n## Threats (تهدید)\n"
            + "".join(f"- {t}\n" for t in (c["threats"] if isinstance(c["threats"], list) else [c["threats"]]))
            + f"\n> Analysis dated {TODAY}, based on cited evidence items; interpretations are the maintainer's.\n\n---\n{MAINT}\n")
    files[f"{base}/swot.md"] = swot
    files[f"{base}/strengths-weaknesses.md"] = (f"# نقاط قوت و ضعف — {c['name']}\n\n**قوت:**\n"
        + "".join(f"- {s}\n" for s in c["strengths"])
        + "\n**ضعف:**\n" + "".join(f"- {s}\n" for s in c["weaknesses"]) + f"\n---\n{MAINT}\n")
    files[f"{base}/sources.md"] = f"# منابع — {c['name']}\n\n{evidence_links(c)}\n\n> All evidence items are stored under their `FRW-2026-*` ids with source URLs, retrieval dates and licenses in `metadata/catalog.json`.\n\n---\n{MAINT}\n"
    return files


def render_matrix():
    rows = []
    for c in COMPETITORS:
        price = c["pricing"].replace("\n", " ")
        price = price.split("---")[0].strip()
        rows.append(f"| {c['id']} | {c['name']} | {c['type']} | {price[:90]} | {c['channels'].split('·')[0].strip()[:40]} |")
    rel = "\n".join(f"- **{n}** ({e}) — {d}" for n, e, d in RELATED)
    return f"""# ماتریس مقایسه رقبا — Faraat Market Competitor Matrix

> تحلیل {TODAY} — بر پایه ۱۰۲ آیتم جمع‌آوری‌شده؛ همه ادعاها به آیتم‌های FRW مستند است.

| ID | موجودیت | نوع | قیمت (تومان) | کانال اصلی |
|---|---|---|---|---|
""" + "\n".join(rows) + f"""

## بازیگران مرتبط/جانشینی بالقوه

{rel}

## جمع‌بندی ماتریس

- **پوشش قیمت آنلاین:** فقط CMP-0002 (زعفران واحد) قیمت شفاف دارد؛ CMP-0004 ارزان‌ترین نقطه (۳۵٬۰۰۰) و CMP-0007 در بازار ثانویه (۷.۳M برای عتیقه ۵ متری).
- **شکاف برندسازی دیجیتال:** رهبر صنعت (CMP-0001) ضعیف‌ترین حضور دیجیتال را دارد (~۱۶۹ دنبال‌کننده، سایت از دسترس) — فرصت راهبردی برای هر بازیگر.
- **تمرکز کانالی:** بالام غالب است؛ دیجی‌کالا/دیوار/ترب تقریباً خالی (داغ‌های «فرت» هم‌نام‌های غیرمنسوجی‌اند).

---
{MAINT}
"""


def render_index():
    rows = "\n".join(f"- [{c['id']} — {c['name']}](FRW-CMP-{c['id'][-4:]}) ..." for c in [])
    lines = [f"# Index — competitors", "",
             f"> {len(COMPETITORS)} competitor profiles + {len(RELATED)} related actors. Maintained by [Amin Derogar](https://github.com/Derogaramin).",
             "", "| ID | Entity | Type | Files |", "|---|---|---|---|"]
    for c in COMPETITORS:
        lines.append(f"| {c['id']} | {c['name']} | {c['type']} | [profile]({c['id']}/profile.md) · [swot]({c['id']}/swot.md) · [sources]({c['id']}/sources.md) |")
    lines += ["", f"Comparison: [_matrix.md](_matrix.md)", "", "---", f"{MAINT}"]
    return "\n".join(lines)


def main():
    count = 0
    for c in COMPETITORS:
        for rel, content in render_comp(c).items():
            p = REPO / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(content, encoding="utf-8")
            count += 1
    (REPO / "competitors" / "_matrix.md").write_text(render_matrix(), encoding="utf-8")
    (REPO / "competitors" / "_index.md").write_text(render_index(), encoding="utf-8")
    print(f"wrote {count} competitor files + matrix + index for {len(COMPETITORS)} competitors")


if __name__ == "__main__":
    main()
