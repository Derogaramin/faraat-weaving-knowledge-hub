# MARKET2 batch manifest — فرت (Faraat) market listings, shops, producers & socials

Retrieved 2026-12-31 (session window spanning to 2027-01-01). Workdir: `work/market2/`.
Catalog: `items.json` (45 records, ids FRW-2026-2019 … FRW-2026-2063, continuing batch 1 which ended at FRW-2026-2018).
Prices: `pricing.csv` (19 rows). Raw HTML: `raw/` (28 files, 7.0 MB). Screenshots: `screenshots/` (21 PNG, 14.6 MB). Product images: `downloads/` (13 files, 7.69 MB).

Environment notes that shaped this batch:
- Iranian-hosted sites **geo-block this sandbox's egress IP** (TCP connect hangs despite valid DNS): hogonshop.ir, shimibaft.com, kashanshaneh.com, rasmio.com, behtarino.com (403 openresty even in browser). Facts captured from public search snippets (access="snippet-only").
- **Dead DNS**: torbatejam.com (NXDOMAIN), 8n8.ir/farat.8n8.ir (NXDOMAIN), telegramcanal.ir (NXDOMAIN), zingapp.ir + torbatjam.razavichto.ir + razavichto.ir (SERVFAIL). web.archive.org is also unreachable from this sandbox, so Wayback fallback was impossible.
- Basalam: browser gets 403 but **curl works** on product URLs; storefront product grids are client-rendered (not extractable).
- Instagram: 6 of 7 URLs fetched without login via headless browser; the 7th (@naqshineh_baft__) hit HTTP 429 rate-limit → snippet-only.
- Digikala: curl gets a bot shell; headless browser renders the category fully.
- Rubika join link **renders a public preview in the browser** (no app needed) — full group bio + contacts captured.

## (a) All 44 URLs — status

| # | URL (short) | Status | Access | Item id |
|---|---|---|---|---|
| 1 | basalam.com/harirposhtehir/product/1785695 | fetched (curl, __NEXT_DATA__) | fetched | FRW-2026-2019 |
| 2 | basalam.com/labani_kuhestan/product/404320 | fetched | fetched | FRW-2026-2020 |
| 3 | basalam.com/rismalleh/product/517050 | fetched | fetched | FRW-2026-2021 |
| 4 | basalam.com/rismalleh/product/690441 | fetched | fetched | FRW-2026-2022 |
| 5 | basalam.com/handicrafts_jalak/product/502471 | fetched | fetched | FRW-2026-2023 |
| 6 | basalam.com/galeri_narmine/product/533692 | fetched | fetched | FRW-2026-2024 |
| 7 | basalam.com/banehkala2000/product/266590 | fetched | fetched | FRW-2026-2025 |
| 8 | basalam.com/hole_milani/product/9584787 | fetched | fetched | FRW-2026-2026 |
| 9 | digikala.com/search/category-handmade-towel/ | fetched via headless browser (curl = bot shell) | fetched | FRW-2026-2027 |
| 10 | behtarino.com/r/بازارچه/تربت-جام | 403 (curl + browser, geo-block) | snippet-only | FRW-2026-2028 |
| 11 | balad.ir/p/فروشگاه-حریر-پشته… | fetched | fetched | FRW-2026-2029 |
| 12 | balad.ir/city-torbat-jam/cat-shopping-mall | fetched | fetched | FRW-2026-2030 |
| 13 | balad.ir/p/شرکت-تعاونی…نقشینه-بافت… | fetched | fetched | FRW-2026-2031 |
| 14 | senf.ir/ListCompany/255/تربت-جام | fetched (handicrafts sub-filter not extractable) | fetched | FRW-2026-2032 |
| 15 | rasmio.com/company/10980120989/ | TCP timeout (geo-block) | snippet-only | FRW-2026-2033 |
| 16 | jooyeshgar.com/company/det-28910 | **SKIPPED — exact URL already catalogued** (batch 1, sellers.md #1) | — | — |
| 17 | torbatjam.razavichto.ir/Handicrafts Torbatejam.aspx | DNS SERVFAIL | blocked | FRW-2026-2050 |
| 18 | torbatejam.com/فرت-بافی/ | domain NXDOMAIN (dead) | blocked | FRW-2026-2035 |
| 19 | torbatejam.com/عکسهای-قدیمی-تربت-جام/ | domain NXDOMAIN (dead) | blocked | FRW-2026-2036 |
| 20 | shahrnegar.com/product/gashtposti-torbatjam | fetched (2nd attempt) | fetched | FRW-2026-2034 |
| 21 | hogonshop.ir/فرت-بافی/ | TCP timeout (geo-block) | snippet-only | FRW-2026-2037 |
| 22 | hogonshop.ir/content_types/فرت-بافی/ | TCP timeout | snippet-only | FRW-2026-2038 |
| 23 | hogonshop.ir/دستگاه-فرت-بافی/ | TCP timeout | snippet-only | FRW-2026-2039 |
| 24 | farat.8n8.ir | 8n8.ir NXDOMAIN (dead platform) | blocked | FRW-2026-2040 |
| 25 | sites.google.com/site/naghshinehbaft | redirects to Google Drive login (classic Sites retired) | blocked | FRW-2026-2041 |
| 26 | noubaft.com | fetched | fetched | FRW-2026-2042 |
| 27 | soomak.com | fetched | fetched | FRW-2026-2043 |
| 28 | shane-bafandegi.com/fa/ | fetched | fetched | FRW-2026-2044 |
| 29 | nasajikhosravi.ir | fetched | fetched | FRW-2026-2045 |
| 30 | shimibaft.com/en/introduction-of-products/ | TCP timeout (geo-block) | snippet-only | FRW-2026-2046 |
| 31 | kashanshaneh.com/index.php/fa/ | TCP timeout (geo-block) | snippet-only | FRW-2026-2047 |
| 32 | ebrahimico.com | fetched | fetched | FRW-2026-2048 |
| 33 | ormack.ir/ویدیو-ها/ | fetched | fetched | FRW-2026-2049 |
| 34 | eitaa.com/ebrahimi_yazd/ | fetched | fetched | FRW-2026-2051 |
| 35 | telegramcanal.ir/telegram-channel/شرکت-تعاونی… | domain NXDOMAIN (dead) | blocked | FRW-2026-2052 |
| 36 | rubika.ir/joing/JCJJIBDB0… | fetched via headless browser (public preview) | fetched | FRW-2026-2053 |
| 37 | zingapp.ir/content/?id=13701 | DNS SERVFAIL | blocked | FRW-2026-2054 |
| 38 | youtube.com/channel/UCj4IVpGBw8GOo8B29xcQf_g | fetched (curl shell + browser details) | fetched | FRW-2026-2055 |
| 39 | instagram.com/reel/CidYkhUjUpR/ | fetched via browser (no login needed) | fetched | FRW-2026-2056 |
| 40 | instagram.com/p/CMhHmjsnblw/ | fetched via browser | fetched | FRW-2026-2057 |
| 41 | instagram.com/reel/DEmnVduMbyp/ | fetched via browser | fetched | FRW-2026-2058 |
| 42 | instagram.com/faraat.ir/p/BnT4H23hw_N/ | fetched via browser | fetched | FRW-2026-2059 |
| 43 | instagram.com/faraat.ir/p/Bu6Mj3RFwb_/ | fetched via browser | fetched | FRW-2026-2060 |
| 44 | instagram.com/naqshineh_baft__/ | HTTP 429 rate-limit | snippet-only | FRW-2026-2061 |

Bonus discoveries catalogued beyond the 44: **basalam.com/faraat** (the cooperative's own storefront slug, og-metadata verified — FRW-2026-2062) and a **pricing record for فرت loom prices at hogonshop.ir** (FRW-2026-2063).

## (b) New sellers / companies discovered (extending work/market/sellers.md)

**فرت-linked (Khorasan):**
1. **دستبافته‌های حریر پشته (Harir Poshte collection)** — Taybad, Khorasan Razavi; manager عبدالکریم شیخ‌جامی. The richest cross-platform identity chain found this batch: Basalam vendor id 268871 (@harirposhtehir) + Instagram @harirposhteh + Telegram t.me/Harirposhteh + Rubika group «صنایع دستی حریر پشته» (528 subscribers, phones 09154373110 / 09017403851, shop: مجتمع تجاری مولانا غرفه ۳, تایباد) + YouTube @harirposhteh4381 + Balad workshop listing (روستای پشته). Member of the national handwoven network; its own 2021 post explicitly says support «رونق … هنر زیبای فرت بافی زنان و دختران سختکوش روستا» — a documented فرت-family producer. Products: handwoven towels (بث/کitchen/بath) in cotton & viscose; also distributes yarns (ویسکوز، کاموا، مخمل).
2. **@torbatjam.farat** (Instagram) — «صنایع دستی تربت جام|فرت بافی،حوله», 117 followers, 5 posts; online sales of نخی handwoven towels, روبدوشامبر, sewn clothes, tote bags («اینجا تولیدی فرت است»). Found via search snippet (not in the 44 URLs) — new فرت-specific seller.
3. **بازارچه صنایع دستی آبگینه جام** — Torbat Jam handicrafts bazaar, روستای کاریز نو سفلی, tel 09377924689 (behtarino snippet).
4. **Basalam storefront «faraat»** — the Naghshineh Baft cooperative's second Basalam slug (basalam.com/faraat, verified via og:title); alongside the known basalam.com/jam_farat. Product grid needs app/API — follow-up target.

**Other handwoven-towel sellers on Basalam (parallel producers, not فرت-branded):**
5. **محصولات کوهستان سوران** (vendor 88797, Taybad) — handwoven نخی kitchen towel 300,000 تومان.
6. **بهین بافت کویر** (vendor 112093, خوسف, South Khorasan) — plant-dyed handwoven cotton towels 1.3M / 2.2M تومان.
7. **گروه نساجی سنتی جلک شهرستان نهبندان** (vendor 110320, South Khorasan) — handwoven hand/face towels 500,000 تومان (note: sellers.md #6 «جلک جام» Threads handle is distinct; this group states Nehbandan).
8. **Galeri narmine** (vendor 114942, Mashhad) — handwoven all-cotton multi-purpose cloths 250,000 تومان.
9. **منسوجات یزد آنا** (vendor 531525, Mashhad) — resells traditional-Yazd-design نخی towels 2,100,000 تومان (Yazd→Khorasan market flow; phone in listing).
10. **خواروبار فروشی رشیدی** (vendor 40043, Baneh) — HONESTY RECORD: factory nano kitchen towels (12-pack 33,000,000 تومان), NOT handwoven — documents a false-positive from handwoven-towel searches.

**Competitors / industrial context:**
11. **بافندگی ابراهیمی یزد (Ebrahimi Yazd Weaving)** — ebrahimico.com + Eitaa @ebrahimi_yazd (2.2k followers) — full Yazd traditional-towel industry (نخی towels, تن‌پوش, شمد, روتختی) with nationwide representative network; the closest market competitor of فرت towels. Phones 035-35200001-3; ebrahimiweaving@gmail.com.
12. **شرکت بافندگی ارمک (Ormack)** — Isfahan workwear/hospital/school fabric weaver (videos page fetched).
13. **ایران نوبافت (Iran Noubafat)** — Tehran/Isfahan, polyester fiber/yarn/fabric giant (since 1360).

**Name-collision warnings (for future researchers):**
14. **شرکت نقشینه بافت گرمسار** (@naqshineh_baft__) — laminated/pearl/composite bag maker in Garmsar; NOT the Torbat Jam cooperative. Also @naghshineh_baft (crochet hobbyist) and @naghshine.baft (strap weaver) are different accounts. The Torbat Jam cooperative's Instagram remains @faraat.ir.
15. **پتروشیمی شیمی بافت (Shimi Baft Petrochemical)** — MTBE/MEK producer; despite "baft" in the name, no textile connection (URL given was a false positive).
16. **rokh.artspace** — Mashhad bead-weaving workshop; unrelated (URL given was a false positive).

**Registry fact:** the cooperative شرکت تعاونی تولیدی صنایع دستی نقشینه بافت تربت جام (national ID 10980120989) was registered **1400/11/28 (2022-02-17)** per rasmio.com snippet; rasmio also shows its tax-credit rating. Balad lists its production HQ at یحیی‌آباد، اقبال لاهوری، پلاک ۱۵۳ (the پلاک ۱۲۵ entry is the separate retail shop «فروشگاه فرت تربت جام»).

## (c) Price points captured (تومان, 2026-12-31) — 19 rows in pricing.csv

| Item | Price (IRT) | Notes |
|---|---|---|
| Basalam حریر پشته bath towel 200×115 viscose | 1,950,000 | FRW-2019 |
| Basalam کوهستان سوران kitchen towel 92×52 | 300,000 | FRW-2020 |
| Basalam بهین بافت کویر bath towel 110×200 | 2,200,000 | FRW-2021 |
| Basalam بهین بافت کویر hair towel 60×90 | 1,300,000 | FRW-2022 |
| Basalam جلک hand/face towel 85×55 | 500,000 | FRW-2023 |
| Basalam Galeri narmine cloth 70×40 | 250,000 | FRW-2024 |
| Basalam بانه‌کالا nano towels 12-pack | 33,000,000 | FRW-2025 (factory-made, not handwoven) |
| Basalam منسوجات یزد آنا large نخی towel | 2,100,000 | FRW-2026 |
| Digikala handmade-towel category, in-stock examples | 186,000 / 190,000 / 290,000 / 325,000 / 750,000 | FRW-2027 (5 examples; most of 80 items out of stock) |
| Shahrnegar Torbat Jam postal-district shapefile | 79,000 | FRW-2034 (GIS data product, not textile) |
| حریر پشته gift packaging: bath / hand-face / kitchen | 10,000 / 6,500 / 3,500 | FRW-2057 (Instagram post, fee added to product price) |
| **فرت loom <90 cm width (Hogonshop)** | **7,000,000** (70,000,000 ریال) | FRW-2063 — first online price point for a purpose-built فرت loom |
| **فرت loom ≤110 cm width (Hogonshop)** | **10,500,000** (105,000,000 ریال, reduced from 120,000,000 ریال) | FRW-2063 |

Aggregate picture with batch 1: new handwoven towels now span **250,000 (cloth) / 300,000–500,000 (small towels) / 1.3M–2.2M (bath towels) / 9.9M (large bath, batch 1)**; a working فرت loom costs **7–10.5M تومان** — i.e., a loom ≈ 4–8 hand towels.

## (d) Downloads
- **13 product images, 7.69 MB** (all from Basalam __NEXT_DATA__ photo URLs; sizes 58 KB – 1.8 MB) → `downloads/basalam-*.jpeg|png`, mapped per item in `facts.extra.image_files` / `image_urls`.
- torbatejam.com historical photos: NOT downloadable (domain dead, see (e)).
- 21 full-page screenshots (14.6 MB) + 28 raw HTML/text files (7.0 MB).

## (e) Blocked / failed + reasons
| URL | Reason |
|---|---|
| torbatejam.com (فرت-بافی + عکس‌های قدیمی pages) | Domain NXDOMAIN — dead; Wayback unreachable from sandbox; no search snippet of page content exists. Old-photos page is the highest-value follow-up via archive.org from an unblocked network. |
| farat.8n8.ir | Platform 8n8.ir defunct (NXDOMAIN); subdomain and platform both gone. |
| telegramcanal.ir directory page | Domain NXDOMAIN; no cached snippet. |
| zingapp.ir/content/?id=13701 | DNS SERVFAIL from sandbox; platform is an online-freight app; content of id 13701 unidentified. |
| torbatjam.razavichto.ir Handicrafts page | razavichto.ir nameservers SERVFAIL (broken delegation, likely Iran-only reachable); office address/phone captured from directory snippets (05152524790). |
| sites.google.com/site/naghshinehbaft | Classic Google Sites retired → redirects to Google Drive sign-in (login-walled). Screenshot of the redirect saved. |
| rasmio.com/company/10980120989 | Geo-block (TCP timeout to 46.245.80.2); registration date captured via search snippet. |
| hogonshop.ir ×3 | Geo-block (TCP timeout to 45.156.184.35); article text + loom prices captured via snippets. |
| shimibaft.com | Geo-block; snippets show it is a petrochemical company (false positive). |
| kashanshaneh.com | Geo-block (217.144.107.183); full product/about/contact facts captured via snippets. |
| behtarino.com/r/بازارچه/تربت-جام | 403 openresty (curl AND browser); directory facts captured via snippets. |
| instagram.com/naqshineh_baft__ | HTTP 429 rate-limit after six successful Instagram fetches; bio/location/phone captured via snippet. |
| Basalam pages | Browser 403 (per platform), so no screenshots — but curl fetched all raw HTML. |
| jooyeshgar.com/company/det-28910 | Skipped — exact URL already catalogued in batch 1 (sellers.md #1). |

## (f) Supply-chain findings (yarn / loom / comb suppliers)

The فرت value chain visible online:
1. **Looms (دستگاه فرت‌بافی)** — commercially sold: **Hogonshop** sells purpose-built فرت looms at 70M / 105M ریال (width <90 cm / ≤110 cm) and publishes setup guides (choose loom → prepare wool/cotton yarns, needle, ماکو). **سوماک (soomak.com)** manufactures handweaving looms (tabletop T4-80cm, T24-60cm; pedal P4-100cm; custom), چله‌کشی warping machines, warp regulators/separators, tool bags, hooks and ماکو shuttles (tel 09354340426). **سیورد / @sivard_loom** (Instagram) builds/installs complete weaving workshops — documented installing the Harir Poshte workshop in Taybad (reel CidYkhUjUpR).
2. **Loom combs / reeds (شنه، شانه بافندگی)** — the defining فرت tool: **شرکت تولیدی قطعات نساجی غلامرضاپور** (shane-bafandegi.com, Jouybar, est. 1385) produces weaving combs at 20,000 m/year on German machinery (founder ex-Telineh/Khazar comb cos.; 011-42561091, 09111514275). **کاشان شانه** (est. 1371, Kashan) makes industrial reeds for carpet/rapier/projectile looms (up to 600 dents/10 cm) plus heddles and bobbins. Handloom combs for فرت likely come from small workshops like these.
3. **Yarn (نخ)** — nearest regional industrial source: **نخریسی و نساجی خسروی خراسان** (nasajikhosravi.ir, Neishabur, ~century old): rotor/spindle spinning, cotton yarns (thick/compact/combed), polyester & poly-viscose (051-43267300). National scale: **ایران نوبافت** (polyester fiber/yarn/fabric, Tehran/Isfahan). At the artisan level, the **Harir Poshte collection itself distributes yarns** (ویسکوز، کاموا، مخمل) per its Basalam listing — a producer doubling as a yarn supplier for other weavers.
4. **Equipping cost benchmark:** a working فرت loom (7–10.5M تومان) versus towel prices (0.25–2.2M تومان) explains why looms are usually workshop/cooperative assets rather than household purchases.
5. Historical price anchor found on Soomak's blog (1394/2016): machine termeh 70,000 تومان vs handwoven 7,000,000 تومان — a 100:1 machine/hand price gap in the traditional-cloth market.

## Files
- `items.json` — 45 catalog records (one valid JSON array)
- `pricing.csv` — 19 price rows (UTF-8 BOM for Excel)
- `basalam-parsed.json`, `basalam-images.json` — intermediate extraction data
- `fetch_all.sh`, `parse_basalam.py`, `build_items.py` — reproducible scripts
- `raw/` 28 files, `screenshots/` 21 PNGs, `downloads/` 13 product images
