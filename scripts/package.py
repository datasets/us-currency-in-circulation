"""Write datapackage.json (metadata only; data comes from scripts/build.py)."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
F = lambda name, type_, desc, **kw: {"name": name, "type": type_, "description": desc, **kw}
PAGE = "https://www.federalreserve.gov/paymentsystems/coin_currcircvalue.htm"
pkg = {
    "name": "us-currency-in-circulation",
    "title": "US Currency in Circulation by Denomination since 2005",
    "description": "$100 bills now make up 83% of the value of US paper money in circulation, up from 72% in 2005, and since 2017 there have been more $100 bills in circulation than $1 bills. Value and number of notes in circulation for each denomination at the end of every year since 2005, from the Federal Reserve Board.",
    "status": "monitored",
    "version": "2026.12.0",
    "keywords": [
        "currency in circulation", "US banknotes by denomination", "$100 bills in circulation", "how many $100 bills", "US cash demand",
        "Federal Reserve notes", "paper money statistics", "dollar bills in circulation", "cash use United States", "banknote volume value",
        "Federal Reserve currency data", "$1 bills vs $100 bills",
    ],
    "licenses": [{"name": "other-pd", "title": "Public domain (Federal Reserve Board website terms: may be copied and distributed without permission). Credit the Board of Governors of the Federal Reserve System.",
                  "path": "https://www.federalreserve.gov/disclaimer.htm"}],
    "sources": [{"title": "Board of Governors of the Federal Reserve System, Currency in Circulation: Value and Volume", "path": PAGE},
                {"title": "Currency in Circulation: Volume", "path": "https://www.federalreserve.gov/paymentsystems/coin_currcircvolume.htm"}],
    "upkeep": {"mode": "living", "refresh": "quarterly", "workflow": ".github/workflows/update.yml", "maxLagDays": 500,
               "gate": {"resources": {"currency": {"key": ["year", "denomination"], "maxKeyLoss": 0, "minRows": 189}}}},
    "resources": [
        {"path": "data/currency-in-circulation.csv", "name": "currency", "title": "US paper money in circulation by denomination, 31 December each year",
         "mediatype": "text/csv", "encoding": "utf-8",
         "schema": {"fields": [
             F("year", "integer", "Year; figures are as of 31 December."),
             F("denomination", "string", "Note: $1, $2, $5, $10, $20, $50, $100, $500 and over (the $500, $1,000, $5,000 and $10,000 notes, no longer issued), or Total.",
               constraints={"enum": ["$1", "$2", "$5", "$10", "$20", "$50", "$100", "$500 and over", "Total"]}),
             F("value_billion_usd", "number", "Value of the notes in circulation, billions of dollars."),
             F("notes_billion", "number", "Number of notes in circulation, billions."),
             F("share_of_value_pct", "number", "This denomination's share of the total value, in percent (rounded; shares may not sum to exactly 100)."),
         ], "primaryKey": ["year", "denomination"]}},
    ],
    "views": [{
        "name": "hundreds-share",
        "title": "$100 bills now make up 83% of US paper money by value, up from 72% in 2005",
        "description": "Share of the value of US currency in circulation held in $100 notes, 31 December each year, 2005 to 2025.",
        "resourceName": "currency",
        "specType": "plot",
        "spec": {
            "height": 300, "marginLeft": 45,
            "x": {"tickFormat": "d", "label": "Year (31 December)"},
            "y": {"grid": True, "label": "Share of value in $100 bills (%)", "domain": [0, 100]},
            "marks": [
                {"type": "line", "x": "year", "y": "share_of_value_pct", "stroke": "#15803d", "strokeWidth": 2.5, "filter": {"field": "denomination", "eq": "$100"}},
                {"type": "dot", "x": "year", "y": "share_of_value_pct", "fill": "#15803d", "r": 3, "filter": {"field": "denomination", "eq": "$100"}},
            ],
        },
    }],
}
(ROOT / "datapackage.json").write_text(json.dumps(pkg, indent=2, ensure_ascii=False) + "\n")
