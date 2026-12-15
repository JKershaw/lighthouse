"""Recheck R-0298 (LH063 0.2). Reproduces, independently of reader_v02_window.py, the facts and dates the
0.2 Interpretation and proposals.md P-0078 rest on. Offline; reads only retained files.
Scenario arithmetic only: assumes a rolling 30-day (720-hour) window, which the documentation does not state
(brief, "Two fields"), and, for the 27 December point only, that Malspark's unnamed figure counts the same
requests as Hugging Face's field, which Malspark does not say. The refresh lag is unknown and not added.
Run from the repository root: python3 -I studies/LH063/review/recheck_v02_window.py"""
import glob, json
from datetime import datetime, timedelta, timezone
reads = sorted(glob.glob("studies/LH063/data/read-*/counts.json"))
print("reads:", len(reads))
eq_all, n200, sums = True, 0, []
for p in reads:
    c = json.load(open(p))["counts"]
    ok = {r: v for r, v in c.items() if v["status"] == 200}
    n200 += len(ok)
    for r, v in ok.items():
        if v["downloads_30d"] != v["downloads_all_time"]:
            eq_all = False; print("  unequal:", p, r)
    if len(ok) == 5:
        sums.append((p.split("/")[-2], sum(v["downloads_30d"] for v in ok.values()), sum(v["downloads_all_time"] for v in ok.values())))
    else:
        print("  ", p.split("/")[-2], "answered 200:", sorted(ok), "others:", {r: v["status"] for r, v in c.items() if v["status"] != 200})
print("200 answers:", n200, "; 30-day equals all-time at every 200 answer:", eq_all)
print("five-sum (30-day, all-time) at reads where all five answered 200:", sorted(set((a, b) for _, a, b in sums)), "over", len(sums), "reads")
first = json.load(open(reads[0]))["counts"]
t1 = min(datetime.strptime(v["read_utc"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc) for v in first.values())
print("read 1 earliest answer:", t1.isoformat())
mal26, mal27, five = 1502, 2428, 4221
print("4221 - 1502 =", five - mal26, "; 4221 - 2428 =", five - mal27)
# Latest moment a request inside Malspark's 26 November figure can have been counted: end of 26 November UTC (time of day unknown).
end26 = datetime(2026, 11, 27, tzinfo=timezone.utc)
print("26 Nov figure leaves a 720-hour window by:", (end26 + timedelta(days=30)).isoformat(), "(plus unknown lag)")
print("every request counted by read 1 leaves the window by:", (t1 + timedelta(days=30)).isoformat(), "(plus unknown lag)")
print("P-0078's 'on or after about 7 January 2027' is", (datetime(2027, 1, 7, tzinfo=timezone.utc) - (t1 + timedelta(days=30))).days, "days after that, a margin for the lag")
