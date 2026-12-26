# XLIGUE1: Ligue 1 data for RSoccer

The pipeline that collects and builds Ligue 1 2026/27 for [RSoccer](https://rshiri.github.io/RSoccer/ligue1/), the one
site for all my competitions. This repository has no site of its own: RSoccer imports what `ligue1_dashboard/` builds.

**In it:** 126 of 306 matches played, all 126 with events (24 December 2026).

| Folder or file | What it is |
|---|---|
| `ligue1/` | the pipeline: fixtures (`build_schedule.py`), match events (`backfill.py`, `import_saved_pages.py`), assists and shot rules, a journal of the runs |
| `ligue1/schedules/` | `SCHEDULE_<season>.json`: every fixture with its result |
| `ligue1/matches/<season>/` | raw match files, about 2 MB each (git-ignored, kept on the computer that collects them) |
| `ligue1_dashboard/` | the builders and what they write: season data, match pages, player and team pages |
| `ligue1_update.py` | fixtures, then new matches, then every builder |
| `league.json` | names, colours and ids: FotMob 53, WhoScored tournament 22 |
| `xg_core/`, `xg_core_v3/`, `xgot_core/` | the shared models: expected goals, assists and goals on target |

## Where the data comes from

* **FotMob** (league 53): fixtures, results, kick-off times, player photos.
* **WhoScored** ([Ligue 1](https://www.whoscored.com/Regions/74/Tournaments/22/France-Ligue-1)): every event of a match, with its place on the pitch.
* Matchdays 1 to 14 were imported from WhoScored match pages saved by hand (`import_saved_pages.py`): it reads the page, finds
  the fixture by both clubs and the date, and refuses a page whose date is wrong.

## Tests

```
pip install numpy pandas pytest
python -m pytest -q tests
```

37 tests of the assist and shot rules, the builders and the reader of saved pages. They need no raw match files and run on GitHub on every push to
`main` and every pull request.

## Run it

```
py ligue1_update.py --no-scrape     # rebuild from what is on disk
py ligue1/weekly_update.py          # everything, then commit and push
```

Nothing is scheduled in this repository. RSoccer's updater (`tools/sync_all.py`) runs `ligue1/weekly_update.py` when a match is
over and not collected yet, then imports and publishes.
