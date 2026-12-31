# Scripts

> Author: **Amin Derogar** — [@Derogaramin](https://github.com/Derogaramin)

Helper scripts used to harvest, validate, and normalize data for this repository.

## Scripts in this repository

- `intake.py` — transform collected research entries (JSON) into repository structure with full metadata
- `validate_metadata.py` — validate every item against `metadata/schema.json`
- `checksum.py` — compute SHA-256 for stored files
- `size_monitor.py` — monitor repository size (see section 10 of the project specification)

## Planned Scripts

- `harvest_news.py` — pull and archive news items from registered sources
- `harvest_aparat.py` — download metadata and (where permitted) video from Aparat
- `harvest_youtube.py` — download metadata and (where permitted) video from YouTube
- `harvest_images.py` — download and deduplicate images
- `harvest_instagram.py` — archive public Instagram profiles
- `harvest_telegram.py` — archive public Telegram channels
- `harvest_eitaa.py` — archive public Eitaa channels
- `harvest_marketplaces.py` — capture product listings and prices
- `harvest_websites.py` — take snapshots of websites and blogs
- `harvest_advertisements.py` — archive promotional materials
- `track_pricing.py` — record pricing over time
- `classify.py` — assign categories and tags

## Rules

- All scripts must respect robots.txt and site terms of service.
- Never bypass paywalls or access controls.
- Always record `source_url`, `date_retrieved`, `license`, and `category` for every download.
- Never commit credentials or cookies.
- Screenshots must capture the URL bar and date where possible.

## Tooling Roadmap

Candidate open-source tools for future harvesting automation (from the owner's tooling shortlist, `Repo.txt`):

- [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) — website crawling/crawled-content snapshots (`harvest_websites.py`)
- [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent) — agent orchestration for scheduled collection runs
- [HKUDS/RAG-Anything](https://github.com/HKUDS/RAG-Anything) — retrieval/search layer over the collected archive
- [agent-browser](https://github.com/blader/humanizer) style headless-browser automation — screenshotting pages with URL/date visible
