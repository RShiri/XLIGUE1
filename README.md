# XLIGUE1 — Ligue 1 data source for RSoccer

Scrapes and builds Ligue 1 (2026/27) for **RSoccer** (https://rshiri.github.io/RSoccer/, repo RShiri/RSoccer),
the one site for every competition. This repo has no site of its own: RSoccer imports `ligue1_dashboard/`.

Same shape as XLALIGA / XEPL / XUCL:

| Folder / file | What it is |
|---|---|
| `ligue1/` | the pipeline: FotMob fixtures (`build_schedule.py`), WhoScored scrape (`scrape_range.py`), xG, journal |
| `ligue1/schedules/` | `SCHEDULE_<season>.json`, fixtures + results (tracked) |
| `ligue1/matches/<season>/` | raw scrapes, ~2 MB each (git-ignored, local only) |
| `ligue1_dashboard/` | builders + their output (data, matches_detail, player_lab, team_pages, ...) |
| `ligue1_update.py` | fixtures → scrape new ids → every builder |
| `ligue1/weekly_update.py` | `ligue1_update.py`, then commit + push this repo |
| `league.json` | the competition's config (names, colours, FotMob id 55, WhoScored URL) |
| `xg_core/` ... | the shared calibrated xG / xA / xGOT models |

Nothing here is scheduled on its own: RSoccer's single task (`\RSoccer\RSoccer_Update`,
`tools/sync_all.py --auto`) runs `ligue1/weekly_update.py` when a Ligue 1 match is due, then imports and publishes.

```
py ligue1_update.py --no-scrape     # rebuild from what is on disk
py ligue1/weekly_update.py          # full update + push
```
