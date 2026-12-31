# Collection Log — Provenance of the Initial Harvest

> Maintained by **Amin Derogar** — [@Derogaramin](https://github.com/Derogaramin)

## Collection run 1 — 2026-12-31

- **Method:** Four parallel research sweeps (news & press; marketplaces & pricing; artisans/companies/digital presence; heritage/academic/multimedia) followed by consolidated intake via `scripts/intake.py`.
- **Scope:** Publicly accessible web pages only — news agencies, marketplace listings, public social-media profiles, official tourism/heritage pages, academic indexes, Wikipedia/Wikimedia Commons, video platforms.
- **Ethics compliance:** No login, no paywall bypass, no robots.txt violation. Third-party content stored as metadata + citation + own-words summary (`redistributable: false`); only openly licensed files (e.g., Wikimedia Commons CC/PD) are stored in full. Quotes are short (≤25 words) and attributed. See `ETHICS.md` (incl. takedown policy).
- **Item IDs:** `FRW-2026-1xxx` news · `FRW-2026-2xxx` market/products · `FRW-2026-3xxx` entities/digital presence · `FRW-2026-4xxx` heritage/academic/media · `FRW-2026-9xxx` derived advertisement records.
- **Collector identity:** all items carry `collected_by: Derogaramin`; all commits are authored by the maintainer.
- **Known limitations:** Instagram pages are login-walled for automated access — recorded from public search-result snippets (`access: snippet-only`). Bot-protected platforms (Divar, Emalls, sometimes Torob) may appear as `blocked` with reason. Faraat-specific open-license imagery is scarce — see `images/_credits.md`.

Detailed per-run statistics: see `metadata/catalog.json` and the `_index.md` file of each folder.
