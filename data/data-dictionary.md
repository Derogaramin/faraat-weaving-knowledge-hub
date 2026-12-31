# Data Dictionary — Structured Datasets

> Maintained by **Amin Derogar** — [@Derogaramin](https://github.com/Derogaramin)

All CSV files are UTF-8 (with BOM for Excel compatibility). Prices are in **Iranian Toman (IRT/تومان)** unless stated otherwise. Every row traces to a public source URL captured on the stated retrieval date.

## `data/products-catalog.csv`
One row per captured product listing.

| Column | Description |
|---|---|
| `id` | Unique item id (`FRW-2026-NNNN`) |
| `title_fa` | Product title as displayed (Persian) |
| `title_en` | Short English/transliterated title |
| `entity` | Seller / shop / producer name |
| `platform` | Marketplace or website (e.g., Basalam, Torob, faraat.ir) |
| `price_toman` | Price in Toman (integer) or empty if not displayed |
| `currency` | Currency of the price field (IRT) |
| `product_type` | e.g., shawl, towel, fabric |
| `size` / `material` | If stated in the listing |
| `date_retrieved` | Date the listing was captured |
| `url` | Listing URL |

## `data/price-history.csv`
One row per captured price observation (input to `pricing/_price-history.csv` and trend analysis).

Columns: `id, title, entity, platform, price_toman, currency, date, url, notes`

## `data/artisans.csv`
One row per documented person. `role` = weaver / master / instructor / official (officials are heritage administrators quoted in coverage, kept for provenance, not counted as artisans).

Columns: `id, name, location, role, evidence_url, date_retrieved`

## `data/companies.csv`
One row per company / cooperative / workshop / brand / shop.

Columns: `id, name, entity_type, location, channels, evidence_url, date_retrieved`

## `data/social-pages.csv`
One row per public social-media page/channel.

Columns: `id, platform, handle_or_title, entity, followers, url, date_retrieved`

## `data/news-timeline.csv`
One row per archived news item.

Columns: `id, title, source, date_created, date_retrieved, url`

## `data/websites.csv`
One row per archived website/blog snapshot.

Columns: `id, url, entity, language, snapshot, date_retrieved`

## `data/media-catalog.csv`
One row per catalogued video/audio item (metadata-only records; see ETHICS.md).

Columns: `id, type, title, platform, channel, url, date_retrieved`

## `maps/geo-data.csv`
Geographic reference data with verification status per row.

Columns: `place, latitude, longitude, type, verification, source_url`

## Status values used across the repository
- Item `access`: `fetched` (page downloaded/read) · `snippet-only` (data from search-result snippet) · `blocked` (access denied)
- Source status in `sources/SOURCES.md`: `pending` · `harvested` · `partial` · `blocked` · `metadata-only`
