# CLAUDE.md — XLIGUE1

Ligue 1 data source for RSoccer (see README.md). RSoccer (`Desktop\RSoccer`) is the only site: front-end changes go
there (`RSoccer/site/`), never here. Its `tools/sync_all.py` runs `ligue1/weekly_update.py` and imports
`ligue1_dashboard/` into `RSoccer/ligue1/`.

- Split out of `RSoccer/pipeline/` on 2026-12-08, same layout as XLALIGA / XEPL / XUCL.
- `league.json` here is a copy of `RSoccer/leagues/ligue1/league.json` (league.py reads it); change both.
- WhoScored ids are found by range scan (`ligue1/scrape_range.py`, state `ligue1/ws_range_<season>.json`), not by
  paging the fixtures calendar (403). `scrape_range.py` kills only its own chromedrivers, never `taskkill /IM`.
- Raw `ligue1/matches/` is git-ignored. No `.env` in git. No force-push.
- Template for the next leagues (Bundesliga, Ligue 1): RSoccer `tools/new_league.py` copies this repo.
