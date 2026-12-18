"""Write datapackage.json (metadata only; data comes from scripts/build.py)."""
import csv, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
BEGAN = [r["began"] for r in csv.DictReader(open(ROOT / "data" / "funding-gaps.csv"))]  # chronological
F = lambda name, type_, desc, **kw: {"name": name, "type": type_, "description": desc, **kw}
pkg = {
    "name": "us-funding-gaps",
    "title": "US Government Funding Gaps and Shutdowns since 1976",
    "description": "The three longest US funding gaps since 1976 all came in the last eight years: 75 days in 2026 (Homeland Security only), 42 days in 2025, the longest widespread shutdown, and 34 days in 2018-19. Every lapse in federal appropriations since fiscal 1977, with start and end dates, length in full days and whether it caused a widespread shutdown, from the Congressional Research Service.",
    "status": "enriched",
    "version": "2026.12.0",
    "keywords": [
        "US government shutdowns list", "federal funding gaps since 1976", "longest government shutdown", "shutdown length days",
        "2025 government shutdown 42 days", "2026 DHS funding lapse", "appropriations lapse history", "CRS RS20348",
        "continuing resolution lapse", "federal shutdown history", "government shutdown by year", "funding gap dates",
    ],
    "licenses": [{"name": "US-PD", "title": "Public domain in the United States: a work of the Congressional Research Service (17 U.S.C. 105)",
                  "path": "https://www.law.cornell.edu/uscode/text/17/105"}],
    "sources": [
        {"title": "Congressional Research Service, Federal Funding Gaps: A Brief Overview (RS20348), updated 26 May 2026, Table 1, via EveryCRSReport.com",
         "path": "https://www.everycrsreport.com/reports/RS20348.html"},
        {"title": "CRS report page on congress.gov", "path": "https://www.congress.gov/crs-product/RS20348"},
    ],
    "upkeep": {"mode": "frozen", "snapshot": "2026-12-19"},
    "resources": [{
        "path": "data/funding-gaps.csv", "name": "funding-gaps", "title": "Federal funding gaps since fiscal 1977, one row per gap",
        "mediatype": "text/csv", "encoding": "utf-8",
        "schema": {"fields": [
            F("fiscal_year", "integer", "Federal fiscal year in which the gap fell (October to September)."),
            F("gap_in_year", "integer", "1 for the first gap in that fiscal year, 2 for the second, and so on."),
            F("start_date", "date", "First full day without budget authority (the day after it expired)."),
            F("end_date", "date", "Last full day of the gap (the day before funding resumed)."),
            F("full_days", "integer", "Length of the gap in full days, as CRS counts it."),
            F("budget_authority_expired", "date", "Last day on which budget authority was available (CRS's 'final date of budget authority')."),
            F("funding_resumed", "date", "Date the gap ended with the enactment of funding (CRS's 'date gap terminated')."),
            F("widespread_shutdown", "boolean", "True for the seven gaps CRS says 'resulted in widespread cessation of non-excepted activities and furlough of associated personnel in multiple departments' (two in FY1996, FY2014, FY2018, FY2019, the first two in FY2026)."),
            F("scope", "string", "Widespread shutdown or not widespread, as in widespread_shutdown (labels made here).", constraints={"enum": ["Widespread shutdown", "Not widespread"]}),
            F("began", "string", "Start date written out (for example 1 Oct 2025), used to label the chart."),
            F("note", "string", "Scope of the gap where the CRS report states it (which appropriations acts were affected)."),
        ], "primaryKey": ["fiscal_year", "gap_in_year"]},
    }],
    "views": [{
        "name": "gap-lengths",
        "title": "The three longest US funding gaps since 1976 all came in the last eight years",
        "description": "Length in full days of each lapse in federal appropriations since fiscal 1977, by the date it began. 75 days from February to April 2026 (Homeland Security only), 42 days from October to November 2025 and 34 days from December 2018 to January 2019. Before 1995 gaps were short and rarely shut much down.",
        "resourceName": "funding-gaps",
        "specType": "plot",
        "spec": {
            "height": 560, "marginLeft": 90,
            "x": {"grid": True, "label": "Full days without appropriations"},
            "y": {"label": None, "domain": BEGAN},
            "color": {"legend": True, "range": ["#9ca3af", "#111827"]},
            "marks": [{"type": "barX", "x": "full_days", "y": "began", "fill": "scope"}],
        },
    }],
}
(ROOT / "datapackage.json").write_text(json.dumps(pkg, indent=2, ensure_ascii=False) + "\n")
