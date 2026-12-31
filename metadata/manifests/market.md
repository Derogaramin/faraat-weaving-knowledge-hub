# Market sweep manifest — فرت (Faraat) handwoven textiles, Torbat Jam — 2026-12-31

## (a) Sources / platforms
| Platform | Status | What was captured |
|---|---|---|
| Basalam | **partial (fetched)** — search page is CSR app shell; headless browser got HTTP 403 at IP level, but `curl` product/vendor URLs return 200 with full product JSON in `__NEXT_DATA__` | 3 priced فرت towel listings (vendor vahed_zaffron, تربت جام) + archived storefront shell of `jam_farat`; vendor pages fetched via curl |
| Torob | **blocked** (HTTP 490 «آیا شما یک ربات هستید؟» for curl and headless browser; captcha unsolvable) | seed listing recorded from search-snippet title only, price unread |
| Esam | **accessible** (Next.js SSR; search needs browser for JS render: `esam.ir/search?kw=…&so=…`) | seed sold listing with JSON-LD price; searches for «فرت», «فرت بافی», «پارچه فرت», «شال فرت», «حوله فرت» run; 2 فرت-tool antiques priced; seller sekeha inspected (no active فرت) |
| Jooyeshgar | **accessible** | B2B offer det-463622 (no price, expired) + company profile det-28910 with public Instagram/Telegram/phones |
| Taavonkadeh | **accessible** | cooperative profile makoo — full product range + 4 public phone numbers + address |
| faraat.ir (cooperative's own site) | **dead** — DNS lame delegation: both authoritative NS refuse queries (149.202.28.110, 185.78.22.2) | nothing retrievable |
| Digikala | **accessible** (JS-rendered search) | «فرت» → 609 products, ZERO handwoven فرت; 3 adjacent products recorded (ferrite, fertilizer, guitar-fret oil) |
| Sheypoor | **accessible via browser** (`sheypoor.com/s/iran?q=…`) | 1 genuine فرت listing: «دستگاه فرت بافی» (loom, قیمت توافقی, خلیل‌آباد/ارغا، خراسان رضوی) |
| Divar | **accessible via browser** | «فرت»/«فرت بافی»/«حوله فرت» Mashhad → no exact matches (only similar towels); Torbat-Jam city page variant 404 → **no فرت listings found** |
| Emalls | **unreachable** (connection fails, HTTP 000) | — |
| Instagram/Threads | via web-search snippets only | 2 producers (فرت بافی گلارچه with a 35,000-تومان bio price; جلک جام) |
| WebSearch tool | used 3/3 successful queries before hitting a 429 rate cap | Basalam vendors (jam_farat, ors-torbat-jam), priced Basalam towel snippet, Balad shop, Instagram/Threads producers |
| Bing/DDG/Google/Yandex direct | no usable results (Bing empty/no-results, DDG error, Google Iran-redirect page, Yandex captcha) | — |

## (b) Blocked / failed
- **Torob** — bot-check captcha (HTTP 490) on every request incl. headless browser; seed product price NOT captured.
- **Basalam web search** (`basalam.com/search?q=فرت`) — client-side rendered; browser=403. Workaround: direct product/vendor URLs via curl DO work. `search.basalam.com/api/...` guesses → 404.
- **faraat.ir** — domain effectively offline (NS refuse queries).
- **Emalls** — network-unreachable from this sandbox.
- **WebSearch tool** — 429 rate limit after 3 queries (further planned queries «قیمت حوله فرت دستباف تربت جام», «فرت بافی خرید پارچه شال قیمت» not run).
- **Yandex/Bing/DDG/Google** — captcha / empty / redirect walls; no fallback results.
- **Esam** caveat: fuzzy search means «فرت» queries mostly return فرترن books, فرتوکار ovens, فرتینا air-rifles — only 2-3 genuinely فرت-related items.

## (c) Key findings
- **The only fully-priced online فرت seller found is a Torbat Jam local-goods vendor on Basalam («تربت جام زعفران واحد»)**: hand/face Faraat towels ۱٬۷۵۰٬۰۰۰–۱٬۸۰۰٬۰۰۰ تومان (40×60–40×80 cm) and a large 120×200 cm bath Faraat towel at ۹٬۹۰۰٬۰۰۰ تومان (Dec 2026 prices from embedded listing JSON). Listings describe the weave as «سنتی… بافت خانگی خارج از کارخانجات» with «رنگ بندی متنوع» and two-ply cotton.
- **Price scales ~5× from small (40×60/40×80) to large (120×200) towels** (1.8M → 9.9M تومان), consistent with handweaving labor time, not just material weight.
- **The canonical producer — شرکت تعاونی نقشینه بافت تربت جام — publishes NO prices anywhere online**: Jooyeshgar «بدون قیمت» (expired 1401), Taavonkadeh «بدون قیمت», phones-only sales. Its own e-commerce site faraat.ir is dead, so the cooperative is effectively invisible to online price comparison.
- **The cooperative is multi-channel but low-tech**: verified B2B profile (Jooyeshgar, since 1399), cooperative directory (Taavonkadeh), public Instagram (instagram.com/faraat.ir) and Telegram (t.me/Naghshine_Baft), physical shop at میدان قدس/اقبال لاهوری پلاک ۱۲۵ (also listed on Balad as «فروشگاه فرت تربت جام»).
- **A vintage/secondary market for antique فرت exists on Esam**: a 5 m Pahlavi-era فرت shawl fabric sold 1405/09/06 (structured-data price 7,315,000 with IRR label vs تومان UI — recorded as ambiguous), and antique فرت equipment trades at 570,000–2,160,000 تومان (shuttle, spinning tools).
- **Faraat looms themselves are traded**: «دستگاه فرت بافی» for sale in خلیل‌آباد (روستای ارغا), خراسان رضوی at «قیمت توافقی» (Sheypoor, 2026-12-30) — the craft survives outside Torbat Jam itself.
- **Big general marketplaces have NO new handwoven فرت**: Digikala «فرت» = 609 homonym/adjacent items (ferrite cores, «روتی فرت» fertilizer, guitar-fret oil, name-magnets); Divar Mashhad = zero exact matches; Esam's fuzzy search = mostly irrelevant.
- **Two dedicated Instagram/Threads producers found**: «فرت بافی گُلارچه» (natural-fiber pieces, ۲۵×۲۵ at ۳۵,۰۰۰ تومان — an order of magnitude below Basalam towel prices, likely small mats) and «جلک جام» (organic handwoven فرت towels). Instagram is the de-facto storefront where formal marketplaces fail.
- **Searchability is the craft's biggest market barrier**: the word فرت collides with فرترن (Fortran), فرتوکار (oven), فرتینا, fret and Fert; on Esam «فرت» returns 4,040 fuzzy results; the only categorization seen is Esam's «ابزار ریسندگی قدیمی».
- **Basalam is the operative handmade channel**: dedicated فرت storefront «غرفه جام فرت» exists (products not extractable server-side), plus the priced vahed_zaffron listings and a related-textile vendor «اُرس تربت جام» — فرت's coarser sister weave.
- **Cultural tailwind**: IRIB news (iribnews.ir/fa/news/5823300) reports فرت‌بافی of روستای بزد (Torbat Jam) is on track for national intangible-heritage registration — likely to raise demand/Prices ahead.
- **Trust signals used by sellers**: national quality certificate (نشان ملی مرغوبیت کالا) from میراث فرهنگی, Basalam ratings 4.6–4.8 with review counts, seller track records (sekeha: 25,094 sales).
- **Method note**: Basalam product prices live in `__NEXT_DATA__` JSON (curl-accessible even when the site 403s browsers); Esam search requires JS rendering; Torob is hard-blocked from datacenter IPs.

## Files
- `items.json` — 18 entries (FRW-2026-2001…2018)
- `pricing.csv` — 13 price rows (10 priced, 3 null-with-raw)
- `sellers.md` — 8 sellers/shops/producers
- `raw/` — 19 archived HTML files (Basalam product/vendor pages, Esam, Jooyeshgar x2, Taavonkadeh, Digikala shell, Sheypoor/DDG/Bing search shells)
