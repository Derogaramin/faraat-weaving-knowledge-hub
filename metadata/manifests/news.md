# NEWS/Press Harvest Manifest — فرت‌بافی (Faraat/Ton weaving) of Torbat Jam

Date of harvest: 2026-12-31 · Workdir: `/home/z/projects/draft-02305c74-d649-4d53-8057-18856226b07b/work/news/`
Output: `items.json` (23 entries, FRW-2026-1001 … FRW-2026-1023) · raw pages in `raw/`

## (a) Discovered sources

| name | url | type | category | status | notes |
|---|---|---|---|---|---|
| IRNA (ایرنا) | https://www.irna.ir/news/86178414/ | state news agency | news-press | harvested | ArvanCloud JS challenge; solved via headless browser. FRW-2026-1001 |
| CHTN / Mirath Arya (خبرگزاری میراث آریا) | https://www.chtn.ir/ | heritage news agency | news-press | harvested (18 items) | Site search `q=` endpoint works well; main discovery engine of this harvest |
| IRIB News (خبرگزاری صداوسیما) | https://www.iribnews.ir/fa/news/5823300/... | state broadcaster agency | news-press | harvested | curl to irib-news.ir timed out; site JS later redirects to esam.ir marketplace — captured via headless browser. FRW-2026-1008 |
| Vista.ir | https://vista.ir/2606/219/gi8vr/... | aggregator (reprint) | news-press | harvested | ILNA/CHTN reprint, lead only. FRW-2026-1003 |
| Atrak Daily (روزنامه اترک) | https://atrakdaily.ir/fa/main/detail/3645/ | provincial daily (ISNA reprint) | news-press | harvested | North-Khorasan variant; login/paywall banner but body served. FRW-2026-1004 |
| VisitIran (پرتال وزارت میراث) | https://visitiran.ir/index.php/fa/handicraft/فَرَت-بافی-(تُن-بافی) | ministry reference portal | reference | harvested | Authoritative craft description + 2 citation-chain links (→ FRW-2026-1006, 1007). FRW-2026-1005 |
| ISNA (ایسنا) | (original of Atrak reprint) | news agency | news-press | not fetched | Original ISNA URL not located this session; content preserved via CHTN original FRW-2026-1017 and Atrak reprint FRW-2026-1004 |
| Mehr / Tasnim / Khabar Online | — | news agencies | news-press | not attempted | WebSearch rate-limited (429) for the whole session; no discovery path found in time |

## (b) Blocked / inaccessible pages

| page | reason |
|---|---|
| https://www.irna.ir/* (direct curl) | ArvanCloud `__arcsjs` JS challenge; bypassed legitimately with headless browser (JS executed as a browser does) |
| https://www.irib-news.ir/fa/news/5823300/ | connection timeout (443 unreachable); www.iribnews.ir works but its page later redirects to esam.ir (ad-hijack) — HTML captured before redirect |
| Google News RSS (news.google.com/rss) | returns 0 bytes / empty from this sandbox |
| Bing search | returns unrelated cached results for Persian queries (unusable) |
| DuckDuckGo html | connection failed from this sandbox |
| WebSearch tool | HTTP 429 "Web tool limit reached" for the entire session after first two calls |
| CHTN bare URL /news/1399022868/ | 1KB frame page; canonical slug URL required |
| Atrak Daily full archive | paywall/login banner now shown (historic 2019 article body still served publicly) |

## (c) Entity-name inventory

**People (officials/speakers):**
- فرامرز صابرمقدم — رئیس اداره میراث‌فرهنگی، گردشگری و صنایع‌دستی تربت‌جام [1002, 1008, 1010, 1011, 1018, 1019]
- سیدجواد موسوی — مدیرکل میراث‌فرهنگی، گردشگری و صنایع‌دستی خراسان رضوی [1001, 1014, 1020]
- سمیه روانخواه — معاون صنایع‌دستی اداره‌کل خراسان رضوی [1001]
- امین (امین‌الله) اعظمی — مسئول/سرپرست نمایندگی میراث‌فرهنگی تایباد [1009, 1016]
- نظام‌الدین کارگذار — مسئول نمایندگی میراث‌فرهنگی تایباد (۱۴۰۲) [1015]
- عثمان سالاری — نماینده مردم تربت‌جام، تایباد، باخرز و صالح‌آباد در مجلس [1013]
- رضا ربیعی — مدیر میراث‌فرهنگی، گردشگری و صنایع‌دستی کوهسرخ [1021, 1022]
- علی عابدی — معاون صنایع‌دستی میراث‌فرهنگی خراسان شمالی [1004, 1017]
- علی حسین پناه — کارشناس مردم‌شناسی میراث‌فرهنگی خراسان شمالی [1004, 1017]
- فاطمه طاهری — مؤسس کارگاه فرت‌بافی کریز [1022]
- حجت‌الاسلام نیک‌بین — نماینده مردم کوهسرخ در مجلس [1022]
- کمال‌خانی — رئیس میراث‌فرهنگی نیشابور [1023]
- محمدصادق فربد و عالیه رضاییان — پژوهشگران فرت‌بافی تربت‌جام (منبع علمی ویزیت‌ایران) [1005]
- آرزو عرفانی جاودانی — خبرنگار ایرنا [1001]
- CHTN editors: محمدعلی علی‌نژاد، مرضیه امیری، مریم قربانی‌نیا، سیدحسین امیرکلالی، مهدی نورعلی

**Places:**
- روستای بزد (۱۴ کیلومتری تربت‌جام، روستای هدف گردشگری از ۱۳۸۶، جمعیت >۴۲۵۰) [1001,1002,1008,1010,1012,1013,1014]
- شهرستان تربت‌جام؛ شهرهای احمدآباد صولت [1018]، نصرآباد [1019]؛ روستاهای محمودآباد [1011,1020] و محمودآباد سفلی [1011]
- شهرستان تایباد؛ روستای پشته (منطقه ملی فرت‌بافی) [1009,1013,1015,1016]
- باخرز، صالح‌آباد [1013]
- کوهسرخ؛ روستاهای ایور [1021] و کریز [1022]
- نیشابور (فردبافی) [1005, 1023]
- خراسان شمالی: رویین اسفراین (دهکده نساجی سنتی از ۱۳۹۰) [1004, 1017]
- خواف و شرق خراسان: بایگ، فدیهه، حصار، رود معجن، زاوه، رشتخوار، جلگه رخ، تربت حیدریه، صنوبر، ازغند، پلنگ‌آبه [1006, 1010]

**Workshops / organisations / events:**
- کارگاه فرت‌بافی حریر (پشته تایباد) [1015]
- کارگاه صندوق محمد رسول‌الله (تربت‌جام) [1011]
- کارگاه رنگرزی محمودآباد سفلی [1011]
- کارگاه فرت‌بافی کریز — برند «ثمین بافت» [1022]
- کارگاه خیریه امام حسین (ع) نیشابور [1023]
- سه شرکت تعاونی فرت‌بافی بزد [1012]
- دوره‌های آموزشی فرت‌بافی: احمدآباد صولت (۱۵ نفر، ۲۷ مهر ۱۴۰۵)، نصرآباد (۲۱ نفر، ۱۲ آبان ۱۴۰۵)، پشته تایباد (پیشرانان، ۱۴۰۲) [1015, 1018, 1019]
- هفته/روز جهانی صنایع‌دستی ۱۴۰۵ (شعار: صنایع‌دستی، اصالت، هویت و اقتصاد خلاق) [1001, 1014]
- طرح «توسعه زنجیره ارزش صنایع‌دستی» (وزارت میراث + زرفام خراسان) [1015]
- معین اقتصادی نساجی ترشیز [1022]؛ جهاد دانشگاهی [1016]؛ صندوق کارآفرینی امید [1009]

## (d) Top 10 storylines

1. **National registration pending (خرداد ۱۴۰۵):** فرت‌بافی of Bazd is headed for the national intangible-heritage list — dossier prepared last year, awaiting the national registration commission (صابرمقدم: CHTN 1002, IRIB 1008, Vista 1003).
2. **Two national farat zones already exist:** «پشته تایباد» and «بزد تربت‌جام» hold the «منطقه ملی فرت‌بافی» title (MP عثمان سالاری, 1013; موسوی, 1014) — distinct from the still-pending intangible inscription.
3. **Scale of the craft:** ~1,600–1,700 weavers live in Bazd alone (1002/1008 vs 1010), ~2,000 home producers in Bazd + neighbours (1001, 1014); 1,850 home workshops, 25 pushtiban, 3 cooperatives in Bazd (1012); >3,000 looms across Torbat Jam–Taybad (1013); 650 workshops + >1,500 weavers in Taybad (1016); 4,000–5,000 weavers province-wide (1001).
4. **The Bazd village story:** a mountain tourism-target village (since 1386), 14 km from Torbat Jam, where farat towels are traditional wedding gifts (ته‌صندوقی، قندشکنی) and 60+ pre-Qajar-era motifs have been documented house-by-house and revived (1010, 1012).
5. **Economic squeeze in Taybad (آذر ۱۴۰۵):** soaring yarn prices, weak purchasing power and idle looms among 650+ weavers, many of them female heads of household; officials pledge low-interest loans (1009).
6. **Export reach:** farat cloth from Taybad and Eyvar already reaches Europe, Russia and the Persian Gulf via intermediaries (1016, 1021); a Neyshabur charity workshop (11 looms, 50 jobs) preps Russia exports and claims the "home of the northeast's cloth weavers" title (1023).
7. **Training wave in Torbat Jam county (مهر–آبان ۱۴۰۵):** courses in Ahmadabad-e Soulat (15) and Nasrabad (21) with heritage skill cards, production licenses and bank loans for looms — a deliberate new-generation pipeline (1018, 1019, and 1015 for the 1402 pishran trainer model).
8. **Value-chain and cluster policy:** province assessing a farat business cluster — home workshops of Bazd, the Sanduq Mohammad Rasulullah workshop, Mahmudabad-e Sofla dyeing unit (1011); registration open for loom-upgrading support (1013); 5,000 new looms pledged from the vice-president's rural-development visit (1016).
9. **Craft beyond Torbat Jam:** same craft under names فرت/فرد/تُن across Khorasan — Neyshabur (فردبافی), Khvaf/Beyg/Zaveh/Rashtkhar (1006), Kuhsorkh (Eyvar, Kriz: 1021, 1022) and North Khorasan (Ru'in, first "traditional weaving village", nationally registered: 1004, 1017).
10. **Ministry reference frame:** VisitIran's official page (1005) anchors the terminology — فرت = silk cloth, four-heddle loom, Torbat Jam as the main centre, women as the main weavers — citing the Farbad & Rezaeyan (1392) anthropological study.

## Method/limits note

All 23 entries are `access: "fetched"` with raw HTML saved in `raw/`. Summaries are written in my own words; quotes are ≤25 words and attributed. Persian dates were converted to Gregorian with a Jalali converter (spot-checked); the Persian date is preserved in `notes`. WebSearch was rate-limited (429) for almost the whole session, so discovery relied on CHTN's internal site search plus the seed and citation chains; Mehr/Tasnim/ISNA originals remain unfetched and can be pursued in a follow-up session.
