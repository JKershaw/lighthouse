"""R-0235: split LH007's first 1.28.x pin moves by the image repository's install class
and by window, from data/pin_movers.csv and data/first_new.csv. Run from the repo root:
python3 -I studies/LH007/review/r0235_counts.py"""
import csv, collections
D = "studies/LH007/data/"
cls = {r["image"]: r["install_classes"] for r in csv.DictReader(open(D + "first_new.csv"))}
seen = set(); rows = []
for r in csv.DictReader(open(D + "pin_movers.csv")):
    if r["repo"] in seen:  # langflow and langflow-nightly share one repository
        continue
    seen.add(r["repo"]); rows.append(r)
def group(c):
    if c.startswith("open range") or c.endswith("/ open range") and "lockfile" in c: pass
    return c
def win(r):
    h = float(r["hours_after_advisory"]); d = float(r["days_after_release"])
    if 0 <= h <= 28: return "0-28 h after advisory"
    if d <= 28: return "within 28 days of release"
    return "other"
tab = collections.Counter()
for r in rows:
    c = cls[r["image"]]; w = win(r)
    tab[(w, c)] += 1
    print(f'{r["image"].split("/")[-1]:32s} {c:24s} day {float(r["days_after_release"]):6.2f} '
          f'adv_h {float(r["hours_after_advisory"]):7.1f} {w:26s} {r["author_kind"]} | {r["subject"][:70]}')
print("\nprojects with a first 1.28.x commit:", len(rows))
for k, v in sorted(tab.items()): print(k, v)
