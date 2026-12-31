# PUSH-GUIDE — راهنمای انتشار مخزن در GitHub

> نگهدارنده: **Amin Derogar** — [@Derogaramin](https://github.com/Derogaramin)

این مخزن به‌صورت کامل به‌صورت **محلی** ساخته و پر شده است. برای انتشار آن در `github.com/Derogaramin/faraat-weaving-knowledge-hub` مراحل زیر را به ترتیب انجام دهید.

> ⚠️ **در طول این نشست، توکن بارگذاری‌شده از سوی GitHub رد شد (`401 Bad credentials` — احتمالاً منقضی یا بازتولیدشده).** اگر توکن جدیدی بسازید و در گفتگو بفرستید، خودِ دستیار همه مراحل زیر را برایتان اجرا می‌کند.

---

## گام ۰ — ساخت توکن معتبر (در صورت نیاز)

1. در گیت‌هاب: **Settings → Developer settings → Personal access tokens → Tokens (classic)** یا **Fine-grained tokens**
2. مجوزهای لازم: `repo` (کامل) — برای ساخت مخزن و پوش. در fine-grained: دسترسی **Administration: write** + **Contents: write** + **Metadata: read**.
3. توکن را فقط در پیام به دستیار بفرستید (در هیچ فایلی ذخیره/کامیت نمی‌شود؛ پس از پایان کار می‌توانید آن را باطل کنید).

## گام ۱ — ساخت مخزن خالی (بدون README اولیه)

با توکن معتبر:

```bash
curl -X POST -H "Authorization: Bearer <TOKEN>" \
  -H "Accept: application/vnd.github+json" \
  https://api.github.com/user/repos \
  -d '{
    "name": "faraat-weaving-knowledge-hub",
    "description": "A curated, offline-accessible knowledge hub, research archive, and market-intelligence resource for Faraat weaving and traditional textiles of Torbat Jam, Iran — including artisans, producers, companies, brands, competitors, advertisements, news, media, and research materials. Maintained by Amin Derogar (@Derogaramin).",
    "private": false,
    "has_issues": true,
    "has_discussions": true,
    "auto_init": false
  }'
```

## گام ۲ — پوش

```bash
cd repo/faraat-weaving-knowledge-hub
git remote add origin https://<TOKEN>@github.com/Derogaramin/faraat-weaving-knowledge-hub.git
git push -u origin main
# سپس برای امنیت، توکن را از remote حذف کنید:
git remote set-url origin https://github.com/Derogaramin/faraat-weaving-knowledge-hub.git
```

> همه کامیت‌ها از پیش با هویت `Amin Derogar <198945388+Derogaramin@users.noreply.github.com>` ثبت شده‌اند — پس از پوش، در گیت‌هاب به حساب شما منتسب می‌شوند.

## گام ۳ — Topics (۲۵ موضوع طبق سند)

```bash
curl -X PUT -H "Authorization: Bearer <TOKEN>" \
  -H "Accept: application/vnd.github.mercy-preview+json" \
  https://api.github.com/repos/Derogaramin/faraat-weaving-knowledge-hub/topics \
  -d '{"names": ["faraat-weaving","traditional-textile","torbat-jam","textile-heritage","intangible-cultural-heritage","knowledge-base","data-collection","iranian-handicraft","weaving","cultural-heritage","open-data","research-repository","artisans-archive","oral-history","media-archive","market-intelligence","competitor-analysis","brand-archive","advertisement-archive","social-media-archive","research-data","academic-research","ethnography","textile-history"]}'
```

## گام ۴ — تنظیمات پیشنهادی از رابط وب

- **About** (در صفحه مخزن): توضیح بالا + وب‌سایت: —
- **Discussions** و **Issues**: فعال (در گام ۱ با API فعال شده‌اند؛ در Settings → General بررسی کنید)
- **Branch protection** (اختیاری): `main` — Require pull request قبل از merge برای مشارکت‌کنندگان

## گام ۵ — Git LFS (فقط اگر بعداً رسانه سنگین اضافه شد)

۱. نصب: `git lfs install`
۲. در `.gitattributes` خطوط LFS را از حالت کامنت خارج کنید (راهنمای کامل بالای همان فایل هست)
۳. `git add .gitattributes && git add --renormalize . && git commit -m "Enable Git LFS for media"`

> وضعیت فعلی: همه فایل‌ها سبک‌اند و پوش معمولی کافی است (کمتر از ۱٪ سقف ۱GB).

## عیب‌یابی

| مشکل | راه‌حل |
|---|---|
| `401 Bad credentials` هنگام گام ۱/۳ | توکن منقضی/نادرست است — توکن جدید بسازید |
| `403 rate limit` | چند دقیقه صبر کنید (محدودیت IP بدون احراز هویت)؛ با توکن معتبر اتفاق نمی‌افتد |
| `409 name already exists` هنگام گام ۱ | مخزن قبلاً ساخته شده — مستقیم به گام ۲ بروید (تاریخچه محلی جایگزین نمی‌شود؛ ابتدا از محتوای موجود مطمئن شوید) |
| پوش بزرگ/کند | حالت عادی نیست — با `python3 scripts/size_monitor.py` حجم را بررسی کنید |
