"""Build data/funding-gaps.csv from CRS Report RS20348, Federal Funding Gaps: A Brief Overview (updated 26 May
2026), Table 1, as published on EveryCRSReport.com (archive/RS20348.html).

Adds the start date (the day after budget authority expired) and the end date of the gap (the day before funding
resumed), and two columns from the report's text: whether CRS describes the gap as causing widespread shutdown
across multiple departments, and a note on scope where the report gives one.

    python3 scripts/build.py
"""
import csv, datetime, html, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
# From the report: "Many of the most recent funding gaps—two in FY1996, one in FY2014, one in FY2018, one in FY2019,
# and the first two in FY2026—resulted in widespread cessation of non-excepted activities and furlough of associated
# personnel in multiple departments." Keys are (fiscal year, order of the gap within the year).
WIDESPREAD = {(1996, 1), (1996, 2), (2014, 1), (2018, 1), (2019, 1), (2026, 1), (2026, 2)}
NOTES = {
    (1978, 1): "Limited to activities funded in the Labor and Health, Education, and Welfare appropriations act",
    (1978, 2): "Limited to activities funded in the Labor and Health, Education, and Welfare appropriations act",
    (1978, 3): "Limited to activities funded in the Labor and Health, Education, and Welfare appropriations act",
    (1984, 1): "8 of 13 regular appropriations acts had been enacted",
    (2014, 1): "None of the 12 regular appropriations bills had been enacted",
    (2018, 1): "All of the regular appropriations bills were affected",
    (2019, 1): "Activities funded in 7 regular appropriations bills shut down",
    (2026, 1): "None of the 12 regular appropriations bills had been enacted",
    (2026, 2): "Activities funded in 6 regular appropriations bills",
    (2026, 3): "Only the Department of Homeland Security appropriations act",
}


def clean(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s))).strip()


def date(s):
    return datetime.datetime.strptime(s.split(", ")[1], "%m/%d/%y").date()


def main():
    text = (ROOT / "archive" / "RS20348.html").read_text(encoding="utf-8", errors="replace")
    assert "Updated May 26, 2026" in text
    table = re.findall(r"<table[^>]*>(.*?)</table>", text, re.S)[0]
    rows, fy, n = [], None, 0
    for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", table, re.S):
        cells = [clean(c) for c in re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>", tr, re.S)]
        if len(cells) != 4 or not cells[2].isdigit():
            continue
        if cells[0]:
            fy, n = int(cells[0]), 0
        n += 1
        last_day, resumed = date(cells[1]), date(cells[3])
        days = int(cells[2])
        start, end = last_day + datetime.timedelta(days=1), resumed - datetime.timedelta(days=1)
        assert (end - start).days + 1 == days, (fy, n, days, start, end)
        rows.append({
            "fiscal_year": fy, "gap_in_year": n, "start_date": start.isoformat(), "end_date": end.isoformat(),
            "full_days": days, "budget_authority_expired": last_day.isoformat(), "funding_resumed": resumed.isoformat(),
            "widespread_shutdown": "true" if (fy, n) in WIDESPREAD else "false",
            "scope": "Widespread shutdown" if (fy, n) in WIDESPREAD else "Not widespread",
            "began": f"{start.day} {start.strftime('%b %Y')}",
            "note": NOTES.get((fy, n), ""),
        })
    assert len(rows) == 23, len(rows)
    (ROOT / "data").mkdir(exist_ok=True)
    with open(ROOT / "data" / "funding-gaps.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(len(rows), "funding gaps")


if __name__ == "__main__":
    main()
