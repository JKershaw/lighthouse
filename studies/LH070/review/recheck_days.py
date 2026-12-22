"""R-0324: how many counted days fall on or after 25 August 2026, the first whole day
after PyPI stopped logging metadata requests. Offline; retained LH011 and LH014 tables only.
Replay from the repository root: python3 -I studies/LH070/review/recheck_days.py"""
import csv

CUT = "2026-08-25"
FIXES = [("urllib3", "2.7.0"), ("pyjwt", "2.13.0"), ("starlette", "1.1.0"), ("cryptography", "48.0.1")]


def rows(path):
    with open(path, newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


for study in ("LH011", "LH014"):
    table = rows(f"studies/{study}/data/analysis/release_days.csv")
    after = sum(r["date"] >= CUT for r in table)
    print(f"{study}: {after} of {len(table)} release-days after the change ({100 * after / len(table):.1f} per cent)")
    for day in ("1", "2", "7", "14", "30"):
        one = [r for r in table if r["day"] == day]
        print(f"  day {day}: {sum(r['date'] >= CUT for r in one)} of {len(one)} releases")
    if study == "LH011":
        for project, version in FIXES:
            dates = [r["date"] for r in table if (r["project"], r["version"]) == (project, version)]
            print(f"  {project} {version}: day 0 {min(dates)}, day 30 {max(dates)}")
ci = rows("studies/LH011/data/analysis/ci_releases.csv")
late = [(r["project"], r["day0"]) for r in ci if r["day0"] >= CUT]
print(f"LH011 build-server comparison: {len(late)} of {len(ci)} releases came out on or after {CUT}: {late}")
