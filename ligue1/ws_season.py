"""Find WhoScored's season id + stage id for a Ligue 1 season and print the season Fixtures URL.

    py ligue1/ws_season.py 2026-27
"""
import re, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from ligue1.scrape_whoscored import make_driver

BASE = "https://www.whoscored.com/Regions/74/Tournaments/22/France-Ligue-1"


def find(season):
    a, b = season.split("-")
    label = f"{a}/20{b}" if len(b) == 2 else f"{a}/{b}"
    d = make_driver()
    try:
        for _ in range(4):
            d.get(BASE); time.sleep(8)
            html = d.page_source
            opts = re.findall(r'<option[^>]*value="(/Regions/74/Tournaments/22/Seasons/(\d+)[^"]*)"[^>]*>\s*([^<]+)<', html)
            if opts:
                break
        sid = next((s for _u, s, t in opts if t.strip() == label), None)
        if not sid:
            print("season options:", [(s, t.strip()) for _u, s, t in opts][:8]); return None
        d.get(f"{BASE.rsplit('/', 1)[0]}/Seasons/{sid}/France-Ligue-1"); time.sleep(8)
        m = re.search(r'stageId["\s:=]+(\d+)', d.page_source) or re.search(r"Stages/(\d+)", d.page_source)
        stid = m.group(1) if m else None
        url = f"https://www.whoscored.com/Regions/74/Tournaments/22/Seasons/{sid}/Stages/{stid}/Fixtures/France-Ligue-1-{a}-20{b}"
        print("season", sid, "stage", stid); print(url)
        return url
    finally:
        d.quit()


if __name__ == "__main__":
    find(sys.argv[1] if len(sys.argv) > 1 else "2026-27")
