"""R-0237 recheck: pinned-versus-range split of first 1.28.x moves (LH007).

Reads data/first_new.csv (each image repository's install classes and its
project's first 1.28.x commit), data/image_timeline.csv (per-image install
class, build time, installed mcp) and data/pin_movers.csv (authors).
Run: python3 -I studies/LH007/review/r0237_recount.py studies/LH007
"""
import csv, sys
from datetime import datetime, timezone
from collections import defaultdict

d = sys.argv[1] if len(sys.argv) > 1 else "studies/LH007"
REL = datetime(2026, 6, 16, 21, 37, 16, tzinfo=timezone.utc)
ADV = datetime(2026, 7, 16, 20, 14, 34, tzinfo=timezone.utc)
ts = lambda s: datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
repo = lambda img: img.replace("docker.io/langflowai/langflow-nightly", "docker.io/langflowai/langflow")

images = defaultdict(list)
for r in csv.DictReader(open(f"{d}/data/image_timeline.csv")):
    images[repo(r["image"])].append((r["created"], r["install_class"], r["mcp_installed"], r["holds_new"]))
authors = {repo(r["image"]): r["author_kind"] for r in csv.DictReader(open(f"{d}/data/pin_movers.csv"))}

seen = set(); rows = []
for r in csv.DictReader(open(f"{d}/data/first_new.csv")):
    k = repo(r["image"])
    if k in seen or not r["project_first_128"] or r["project_first_128"].startswith("none"):
        continue
    seen.add(k)
    when = ts(r["project_first_128"].split()[1])
    imgs = sorted(images[k])
    before = sorted({c for t, c, *_ in imgs if ts(t) < when})
    after = sorted({c for t, c, *_ in imgs if ts(t) >= when})
    held_before = [t for t, c, m, h in imgs if ts(t) < when and h == "yes"]
    hrs = (when - ADV).total_seconds() / 3600
    days = (when - REL).total_seconds() / 86400
    win = ("0-28 h after advisory" if 0 <= hrs <= 28 else
           "within 28 days of release" if 0 <= days <= 28 else "later")
    rows.append((k.split("/")[-1] if "mcp-mesh" not in k else "mcp-mesh", r["install_classes"],
                 before, after, held_before[:1], days, hrs, win, authors.get(k, "")))

print(f"{'project':24} {'record class':24} {'images before move':28} {'images after':22} {'day':>6} {'adv_h':>7}  window")
for p, rc, b, a, hb, days, hrs, win, au in rows:
    print(f"{p:24} {rc:24} {','.join(b) or '-':28} {','.join(a) or '-':22} {days:6.2f} {hrs:7.1f}  {win} | {au}"
          + (f" | image held 1.28.x before move from {hb[0]}" if hb else ""))

def pinned_record(rc):  # the record's rule: class names lockfile or exact pin and is not 'X / open range' at the move
    return rc in ("lockfile", "exact pin")
def pinned_before(b, rc):  # rule B: images built before the move used a lockfile or pin; no image before -> record class
    return all(c in ("lockfile", "exact pin") for c in b) if b else rc in ("lockfile", "exact pin")

for name, f in [("A: record's classes, mcp-mesh pinned (as the piece)", lambda r: pinned_record(r[1]) or r[0] == "mcp-mesh"),
                ("B: class of images built before the move", lambda r: pinned_before(r[2], r[1]))]:
    sel = [r for r in rows if f(r)]
    c = defaultdict(list)
    for r in sel: c[r[7]].append(r[0])
    print(f"\n{name}: pinned projects with a first move = {len(sel)}")
    for w in ("0-28 h after advisory", "within 28 days of release", "later"):
        print(f"  {w}: {len(c[w])} {c[w]}")
    print("  dependabot among 0-28 h:", [r[0] for r in sel if r[7].startswith("0-28") and "dependabot" in r[8]])

print("\nrange-built 0-28 h movers, days their images held 1.28.x before the lockfile moved:")
for r in csv.DictReader(open(f"{d}/data/first_new.csv")):
    if any(x in r["image"] for x in ("mcp-pinot", "mcp-proxy", "mcp-mesh")):
        print(" ", r["image"].split("/")[-1], r["image_minus_project_days"])
