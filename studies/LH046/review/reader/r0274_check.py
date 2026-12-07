"""R-0274 reader-and-inference review of the GH Archive piece: checks behind its note.
Offline, from retained counts only. Run: python3 -I studies/LH046/review/reader/r0274_check.py
Post hoc throughout: every comparison here was chosen by the reviewer after reading the record's outputs."""
import csv, statistics as st, pathlib
D = pathlib.Path(__file__).resolve().parents[2] / "data"
CTRL = ["PullRequestEvent", "IssuesEvent", "IssueCommentEvent", "WatchEvent"]
def rows(p):
    with open(p, newline="") as f:
        return list(csv.DictReader(f))
first = rows(D / "hours.csv")
rec = rows(D / "recheck-2026-12-07T1414Z" / "hours.csv")
def n(r, k): return int(r[k] or 0)
def ctrl(r): return sum(n(r, k) for k in CTRL)

print("== 1. January to August reference hours (hour 12): totals against composition")
ref = [r for r in first if r["set"] == "reference" and r["label"].endswith("-12")]
ref.sort(key=lambda r: r["label"])
tot = [n(r, "events") for r in ref]
for r in ref:
    print(f"  {r['label']}: events {n(r,'events'):>7,}  push {n(r,'PushEvent'):>7,}  non-push {n(r,'events')-n(r,'PushEvent'):>6,}  control {ctrl(r):>6,}")
print(f"  events: median {st.median(tot):,.0f}, min {min(tot):,}, max {max(tot):,}; "
      f"excluding 2026-05-15-12: min {min(t for r,t in zip(ref,tot) if r['label']!='2026-05-15-12'):,}")
c = [ctrl(r) for r in ref]
print(f"  control: first {c[0]:,}, last {c[-1]:,}, ratio {c[0]/c[-1]:.0f}x fall")

print("\n== 2. Same-day hours with and without pushes (whole days, first run): control per file")
days = {}
for r in first:
    if r["set"] in ("wholeday", "panel") and r["http_status"] == "200":
        days.setdefault(r["label"].rsplit("-", 1)[0], {})[r["label"]] = r
for d in ["2026-10-14", "2026-10-26", "2026-11-05"]:
    hs = days.get(d, {})
    a = [ctrl(r) for r in hs.values() if n(r, "PushEvent") == 0]
    b = [ctrl(r) for r in hs.values() if n(r, "PushEvent") > 0]
    if a and b:
        print(f"  {d}: no pushes n={len(a)} control median {st.median(a):,.0f}; with pushes n={len(b)} control median {st.median(b):,.0f}")

print("\n== 3. Panel 1 Sep-14 Oct: control per file, files without and with pushes, same hour of day")
for h in ("0", "6", "12", "18"):
    p = [r for r in first if r["set"] == "panel" and r["label"].endswith("-" + h) and r["label"] < "2026-10-15"]
    a = [ctrl(r) for r in p if n(r, "PushEvent") == 0]
    b = [ctrl(r) for r in p if n(r, "PushEvent") > 0]
    print(f"  hour {h:>2}: no pushes n={len(a)} median {st.median(a):,.0f} (max {max(a):,}); with pushes n={len(b)} median {st.median(b):,.0f}")
big = sorted(first, key=lambda r: -n(r, "PullRequestEvent"))[:3]
for r in big:
    print(f"  largest PullRequestEvent counts: {r['label']} PR {n(r,'PullRequestEvent'):,}, push {n(r,'PushEvent'):,}, events {n(r,'events'):,}")

print("\n== 4. December control per file against the two August noon files")
aug = [ctrl(r) for r in ref if r["label"].startswith("2026-08")]
dec = [ctrl(r) for r in rec if r["http_status"] == "200"]
print(f"  August noon control: {aug}; December re-check control median {st.median(dec):,.0f} (min {min(dec):,})")
print(f"  December median / August mean: {st.median(dec)/st.mean(aug):.1f}x; December minimum / August max: {min(dec)/max(aug):.1f}x")
sep_noon = [ctrl(r) for r in first if r["set"]=="panel" and r["label"].startswith("2026-09") and r["label"].endswith("-12")]
print(f"  September noon panel control median {st.median(sep_noon):,.0f} (September is the piece's 'thinned' baseline)")
