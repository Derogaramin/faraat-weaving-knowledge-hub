# Entities manifest — فرت‌بافی (Faraat weaving) ecosystem of Torbat Jam
Retrieved: 2026-12-31 · Scope: people & organizations of the farat-weaving ecosystem of Torbat Jam (تربت جام), Razavi Khorasan, Iran, and their digital presence. Output: `items.json` (50 records, ids FRW-2026-3001..3311) + `raw/` snapshots.

## (a) Sources table

| # | Source | URL | Status | Used in |
|---|--------|-----|--------|---------|
| 1 | خبرگزاری پانا (PanA) — ناصری interview | pana.ir/بخش-خراسان-رضوی-36/1546322 | fetched (133 KB) | 3001, 3311? no — see 3311 note; evidence for 3001 |
| 2 | خبرگزاری پانا — «چرخ صنایع دستی تربت جام» (صابرمقدم) | pana.ir/بخش-استانها-39/1440557 | fetched (134 KB) | 3011 evidence |
| 3 | روزنامه خراسان — «فرت‌بافی، میراث ماندگار بزد» (رضا اعلمی) | khorasannews.com/news/39297 | fetched (27 KB) | 3004, 3005, 3006, 3011 |
| 4 | خبرگزاری میراث آریا (CHTN) — registration story | chtn.ir/news/1405032301949 | fetched (65 KB) | 3011 |
| 5 | ایلنا (ILNA) — same registration story | ilna.ir/.../1798143 | fetched (197 KB) | 3011 |
| 6 | خبرفارسی (ISNA syndication) — «۴۰۰ سال قدمت» | khabarfarsi.com/u/206069365 | fetched (92 KB) | 3011 (raw/khabarfarsi-faribafi-400sal.html) |
| 7 | VisitIran (وزارت میراث) — مدخل فرت‌بافی | visitiran.ir/index.php/fa/handicraft/فرت-بافی-(تن-بافی) | fetched (83 KB) | 3012, 3013, 3302 |
| 8 | تعاونکده — پروفایل تعاونی نقشینه بافت | taavonkadeh.com/makoo | fetched (45 KB) | 3101, 3304 |
| 9 | جویشگر (FA) — پروفایل شرکت | jooyeshgar.com/company/det-28910 | fetched (139 KB) | 3101, 3008, 3303 |
| 10 | جویشگر (EN) — company profile | jooyeshgar.com/en/company/det-28910 | fetched (126 KB) | 3008, 3303 |
| 11 | نقشه بلد — فروشگاه فرت تربت جام | balad.ir/p/...2xEeugEpRc5951 | fetched (86 KB) | 3102, 3305 |
| 12 | ویکی‌پدیا فارسی — تربت جام | fa.wikipedia.org/wiki/تربت_جام | fetched (337 KB) | 3306 |
| 13 | Wikipedia EN — Torbat-e Jam | en.wikipedia.org/wiki/Torbat-e_Jam | fetched (278 KB) | 3307 |
| 14 | شهرداری تربت جام | torbatjam.ir | fetched (151 KB) | 3308 |
| 15 | Telegram preview — t.me/s/faraat_ir | t.me/s/faraat_ir | fetched (22 KB) | 3202 |
| 16 | Aparat search API «فرت بافی» | aparat.com/api/fa/v1/video/video/search/text/… | fetched (125 KB JSON) | 3002, 3003, 3007, 3009, 3010, 3103, 3104, 3106, 3110, 3203-3211, 3216, 3309 |
| 17 | Aparat search API «فرت تربت جام» | (same API, query فرت تربت جام) | fetched (raw/aparat-search-torbatjam-api.json) | 3206 |
| 18 | Aparat search API «بزد تربت جام» | (same API, query بزد تربت جام) | fetched (raw/aparat-search-bazd-api.json) | 3205, 3105 |
| 19 | Instagram @faraat.ir | instagram.com/faraat.ir | snippet-only (login wall 429) | 3201, 3101 |
| 20 | Instagram reels/posts Daf7VxzOBoH, CVN1LozIkHs, DFSxQZEqMHD | instagram.com/... | snippet-only | 3213, 3214, 3215 |
| 21 | basijnews.ir — کارگاه نصرآباد | basijnews.ir/fa/news/9356050 | snippet-only (host unreachable) | 3107 |
| 22 | danamand.com — آموزشگاه نیکخواه | danamand.com/academy.php?scode=94666751 | snippet-only (host unreachable) | 3108 |
| 23 | iran-banner.com — آگهی تعاونی (شماره ثبت ۱۲۰۸، کد تعاون ۱۲۹۷۱) | iran-banner.com/ads/125499/key4587 | snippet-only (host unreachable) | 3101 note |
| 24 | naghshinehtextile.com | naghshinehtextile.com | snippet-only (host unreachable) | 3109, 3310 |
| 25 | bartarinmashaghel.com — آگهی سیمرغ بافت | bartarinmashaghel.com/ads/fert-bafi-simorgh-baft-nyshabur/ | snippet-only (host unreachable) | 3104 note |

Raw snapshots (18 files) live in `raw/`; every fetched item points to its file in `raw_file`.

## (b) Blocked / unreachable list

| Host | Reason |
|------|--------|
| www.faraat.ir (and http) | connection failure (curl HTTP 000, several attempts); WebFetch returned "Html Convert Error". Site existence confirmed via Balad + Instagram handle. |
| instagram.com | login wall / anti-bot (HTTP 429, JS shell without meta) — all IG pages snippet-only |
| basijnews.ir, danamand.com, bartarinmashaghel.com, iran-banner.com, naghshinehtextile.com, rugsnet.ir | connection failure from sandbox egress (HTTP 000) |
| bazideraz1404.ir | HTTP 403 — explicit IP/geo-block message |
| isna.ir | served empty JS shell (6 KB, no content) to curl |
| www.irna.ir | anti-bot "Transferring to the website…" interstitial |
| khorasancht.ir (اداره میراث فرهنگی خراسان رضوی) | DNS resolution failure |
| archive.org / web.archive.org, r.jina.ai | unreachable / Cloudflare challenge — no wayback fallback available |
| Bing, DuckDuckGo, Yandex, Ecosia, Google News RSS | bot-walled or zero results from this environment |
| mehrnews.com | reachable but search returned no usable results |
| WebSearch/WebFetch tools | hit the 15-call rate limit mid-session; seed reels Dd7HP1Kxocr and CvfKjrDKjUf authors NOT identified — follow-up needed |

## (c) Entity-name inventory (item ids)

**Artisans — weavers/instructors/entrepreneurs (10):**
- فریبا ناصری (Fariba Naseri) — weaver, 15 yrs, booth at رباط جام — FRW-2026-3001
- استاد حلیمه کریمی (Halimeh Karimi) — noted farat instructor (پیشه video series) — FRW-2026-3002
- سرکار خانم کاوه (Ms. Kaveh) — farat entrepreneur (مکتب اسلامی speech) — FRW-2026-3003
- خانم صالحی (Ms. Salehi) — Bazd weaver — FRW-2026-3004 *(surname only)*
- خانم نادری (Ms. Naderi) — Bazd weaver — FRW-2026-3005 *(surname only)*
- خانم زیوری (Ms. Zivari) — 75-year-old Bazd weaver — FRW-2026-3006 *(surname only)*
- سرکار خانم سمیه نری (Somayeh Nari) — آبگینه جام collection contact — FRW-2026-3007
- امید دروگر (Omid Darougar) — cooperative contact — FRW-2026-3008
- رضا اختر (Reza Akhtar) — farat trainer on Aparat — FRW-2026-3009
- خانم اندی (Ms. Andi) — farat instructor — FRW-2026-3010 *(surname only)*

**Researchers (2):** محمد صادق فربد — FRW-2026-3012 · عالیه رضاییان — FRW-2026-3013 (authors of the 1392 anthropological study of Torbat Jam farat weaving)

**Officials (1):** فرامرز صابرمقدم (Faramarz Sabermoghadam) — head, Torbat Jam heritage office — FRW-2026-3011 *(tagged "official"; kept separate from weavers)*

**Journalists encountered (not itemized):** امیرحسین استاد (PanA, Torbat Jam correspondent), رضا اعلمی (روزنامه خراسان), محمدعلی علی‌نژاد (میراث آریا).

**Companies/organizations (10):** FRW-2026-3101 شرکت تعاونی نقشینه بافت تربت جام (cooperative) · 3102 فروشگاه فرت تربت جام (retail, Balad) · 3103 مجموعه آبگینه جام · 3104 سیمرغ بافت نیشابور *(related-khorasan-textile)* · 3105 اقامتگاه پلکان موفقیت جام (ecotourism) · 3106 شبکه rugsnet.ir *(related)* · 3107 کارگاه فرت‌بافی بانوان بسیجی نصرآباد *(snippet-only)* · 3108 آموزشگاه فرش نیکخواه *(related)* · 3109 صنایع نساجی نقشینه بافت *(snippet-only, identity unverified)* · 3110 کارگاه فرت‌بافی ایور (کوهسرخ) *(related)*

**Social media (16):** FRW-2026-3201..3216 — Instagram @faraat.ir (169 f.), Telegram @faraat_ir (فروشگاه فرت, 1 sub), Instagram @simorgh_baft99 + 3 unnamed reels/posts, Aparat channels: @taavonkadeh.com (17), @rugsnet.ir (163), @Pelekan1395 (6), @webda.trjums (125), @Maktabeslami (882), @Pishe (~1k), @honaravaranetoos (2), @fret1402 (0), @Khorasanonlinenews (~1.6k), @mcth (~4.1k)

**Websites/blogs (11):** FRW-2026-3301..3311 — faraat.ir (blocked), visitiran entry (fetched), jooyeshgar FA/EN, taavonkadeh, balad, wikipedia FA/EN, torbatjam.ir, rugsnet.ir (blocked), naghshinehtextile.com (blocked), bazideraz1404.ir (blocked)

## (d) Cross-links
- `work/market/sellers.md` — does not exist; no cross-reference possible.
- `work/news/items.json` — exists but empty (0 items); no cross-reference possible. News evidence in this file was therefore gathered independently.

## Key findings for the archive
1. **Core commercial actor**: نقشینه بافت تربت جام cooperative — first specialized farat cooperative, first national quality-mark holder; shop at میدان قدس/اقبال لاهوری ۱۲۵; channels faraat.ir (site down), IG @faraat.ir, Telegram @faraat_ir; contact امید دروگر; registration ۱۲۰۸/کد تعاون ۱۲۹۷۱ (ad snippet).
2. **Heritage status**: farat weaving registered at *provincial* level; national intangible-heritage file for Bazd awaited the Ministry commission as of خرداد ۱۴۰۵ (June 2026). ~1,600 weavers in Bazd; ~60 documented motifs. Conflicting age claims: 150 years (village reel), 400 years (heritage chief's own research), 2,000 years (same official, other speech).
3. **Weaver economics** (from the روزنامه خراسان report): yarn up 300k→390k tomans; middlemen capture margin; no export market; demands for insurance and free exhibition booths. Course pricing: 5m tomans tuition / 6m with kit (IG ad, snippet).
4. **Named artisans are scarce in public sources** — news stories quote weavers by surname only (صالحی، نادری، زیوری); most person-level digital presence sits behind Instagram's login wall.
