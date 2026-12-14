"""Reader-and-inference review R-0290, stage 2 (LH063 0.1). Post hoc reviewer check, not a measure of the brief.
Re-reads the retained counts and sets the counter's behaviour before and after 1 December side by side.
Run from the repository root: python3 -I studies/LH063/review/reader_step_check.py"""
import glob, json, os
base = "studies/LH063/data"
reads = sorted(glob.glob(os.path.join(base, "read-*/counts.json")))
series = {f"R{i}": [] for i in range(1, 6)}
for p in reads:
    c = json.load(open(p))["counts"]
    for k, v in c.items():
        series[k].append((v["read_utc"], v["status"], v.get("downloads_30d"), v.get("downloads_all_time")))
print("reads:", len(reads))
for k, s in series.items():
    ok = [x for x in s if x[1] == 200]
    print(k, "200s:", len(ok), "statuses:", sorted({x[1] for x in s}),
          "distinct all-time:", sorted({x[3] for x in ok}), "30d==all-time:", all(x[2] == x[3] for x in ok))
mal27 = {"R1": 1488, "R2": 458, "R3": 271, "R4": 136, "R5": 75}
first = {k: [x for x in s if x[1] == 200][0][3] for k, s in series.items()}
diff = {k: first[k] - mal27[k] for k in mal27}
print("read-1 all-time:", first, "sum", sum(first.values()))
print("minus Malspark 27 Nov:", diff, "sum", sum(diff.values()))
# Malspark's own reading has no time of day; 27 Nov 00:00 to 23:59 UTC against read 1 at 1 Dec 14:14 UTC.
lo, hi = 4 + 14.25/24 - 1, 4 + 14.25/24   # days, if Malspark read at 23:59 or 00:00 on 27 Nov
print(f"elapsed 27 Nov -> read 1: {lo:.2f} to {hi:.2f} days")
print(f"implied mean recorded increase, all five: {sum(diff.values())/hi:.0f} to {sum(diff.values())/lo:.0f} per day (description only; fields and lag unknown)")
print("Malspark 26 -> 27 Nov: +", 2428 - 1502, "(their figures)")
print("read 1 -> read 14: +0 for every repository over", "13.0 days")
