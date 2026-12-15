"""R-0308 reader-and-inference check: intervals, and status by basis for first-hand or O1-based rows.
Run from the repository root: python3 -I studies/LH059/review/r0308_reader_check.py"""
import csv, datetime as dt, pathlib
root = pathlib.Path(__file__).resolve().parents[1]
post = dt.datetime(2026, 11, 20, 17, 30, 13, tzinfo=dt.timezone.utc)
cve = dt.datetime(2026, 11, 20, 18, 31, 38, tzinfo=dt.timezone.utc)
print("post to CVE datePublished, minutes:", round((cve - post).total_seconds() / 60, 1))
print("8 Sep to 20 Nov, days:", (dt.date(2026, 11, 20) - dt.date(2026, 9, 8)).days)
print("8 Sep to 23 Nov, days:", (dt.date(2026, 11, 23) - dt.date(2026, 9, 8)).days)
print()
print("claim | origin | status")
with open(root / "tables" / "claims.csv", newline="") as f:
    for r in csv.DictReader(f):
        print(r["claim"], "|", r["origin"], "|", r["status"])
