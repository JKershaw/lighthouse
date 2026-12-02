#!/usr/bin/env python3
"""LH064 record 0.1: every figure the record quotes, computed from counts.json alone (written after the
counts were seen; it adds no rule and changes no count). Reads no score file and names no CVE beyond the
two followed flaws already in counts.json.

  python3 -I studies/LH064/scripts/summarise.py > studies/LH064/summary.txt
"""
import json
import os
import statistics

HERE = os.path.dirname(os.path.abspath(__file__))
STUDY = os.path.dirname(HERE)
READ = os.path.join(STUDY, "data", "read-2026-12-02T141411Z")
c = json.load(open(os.path.join(READ, "counts.json")))
log = json.load(open(os.path.join(READ, "fetch_log.json")))
RULES = ("primary", "A_large", "B_bare")
TARGET = "2026-11-20 to 2026-11-21"

print("== Files ==")
st = [f.get("status") for f in c["files"].values()]
print("files in counts.json:", len(st), "; read:", st.count("read"))
print("fetch log: gets", log["gets"], "of max", log["max_gets"], "; classes:",
      sorted({f["class"] for f in log["files"]}), "; attempts per file:",
      sorted({len(f["attempts"]) for f in log["files"]}))
times = [a["utc"] for f in log["files"] for a in f["attempts"]]
print("first and last GET (UTC):", min(times), max(times))
print("bytes received, total:", sum(f["bytes"] for f in log["files"]),
      "; min", min(f["bytes"] for f in log["files"]), "; max", max(f["bytes"] for f in log["files"]))
print("robots (strict) allowed for all:", all(f["robots_strict"]["allowed"] for f in log["files"]),
      "; reasons:", sorted({f["robots_strict"]["reason"] for f in log["files"]}))
mv = sorted({f.get("model_version") for f in c["files"].values()})
print("model_version values:", mv)
sd_ok = all(f.get("score_date") == d for d, f in c["files"].items())
print("score_date equals filename date for every file:", sd_ok)
print("header times (from header_raw):", sorted({f["header_raw"].split("T")[-1] for f in c["files"].values()})[:1],
      "to", sorted({f["header_raw"].split("T")[-1] for f in c["files"].values()})[-1])
lm = sorted({f["attempts"][-1]["last_modified"].split(" ")[4] for f in log["files"]})
print("Last-Modified times of day (GMT):", lm[0], "to", lm[-1])
for k in ("malformed", "dup_same", "dup_conflict_cves"):
    print("total %s:" % k, sum(f[k] for f in c["files"].values()))
print("column header present in every file:", all(f["column_header"] for f in c["files"].values()))
sc = [c["files"][d]["scored"] for d in sorted(c["files"])]
print("CVEs scored: 1 Nov", sc[0], "; 30 Nov", sc[-1], "; min", min(sc), "; max", max(sc))
shas = [f["sha256"] for f in c["files"].values()]
print("distinct sha256:", len(set(shas)))

print()
print("== Per pair (file dates) ==")
print("pair | status | flags | n_both | new | dropped | zero | primary (up/down) | A (up/down) | B (up/down)")
for p in c["pairs"]:
    print("%s | %s | %s | %d | %d | %d | %d | %d (%d/%d) | %d (%d/%d) | %d (%d/%d)" % (
        p["pair"], p["status"], ";".join(p["flags"]) or "-", p["n_both"], p["newly_scored"], p["dropped"],
        p["zero_pairs"], *[x for r in RULES for x in (p[r]["steps"], p[r]["up"], p[r]["down"])]))
print("total zero-score pairs:", sum(p["zero_pairs"] for p in c["pairs"]),
      "; total dropped:", sum(p["dropped"] for p in c["pairs"]),
      "; total newly scored:", sum(p["newly_scored"] for p in c["pairs"]))
print("statuses:", sorted({p["status"] for p in c["pairs"]}), "; any flags:", any(p["flags"] for p in c["pairs"]))

print()
print("== Target pair and comparison (recomputed here and checked against counts.json summary) ==")
others = [p for p in c["pairs"] if p["pair"] != TARGET and p["status"] == "valid"]
t = next(p for p in c["pairs"] if p["pair"] == TARGET)
print("target status:", t["status"], "; n_both", t["n_both"], "; comparison pairs:", len(others))
for r in RULES:
    vals = [p[r]["steps"] for p in others]
    ts = t[r]["steps"]
    rank = 1 + sum(v > ts for v in vals)
    ties = sum(v == ts for v in vals)
    med = statistics.median(vals)
    s = c["summary"]["valid_only"][r]
    assert (rank, len(vals) + 1) == tuple(s["rank_desc_of"]) and ties == s["ties"] and med == s["median_other_pairs"]
    assert s["target_steps"] == ts
    above = sorted(((p[r]["steps"], p["pair"]) for p in others if p[r]["steps"] > ts), reverse=True)
    tied = [p["pair"] for p in others if p[r]["steps"] == ts]
    zeros = sum(v == 0 for v in vals)
    q1, _, q3 = statistics.quantiles(vals, n=4, method="inclusive")
    print("-- %s: target %d (up %d, down %d); share of n %.4f%% ; rank %d of %d; ties %d %s" % (
        r, ts, t[r]["up"], t[r]["down"], 100 * ts / t["n_both"], rank, len(vals) + 1, ties, tied))
    print("   other pairs: median %s, ratio target/median %.2f, min %d, max %d, quartiles (inclusive) %s and %s, pairs with 0 steps %d"
          % (med, ts / med if med else float("nan"), min(vals), max(vals), q1, q3, zeros))
    print("   pairs above the target:", above)
    med_share = statistics.median(p[r]["steps"] / p["n_both"] for p in others)
    print("   median share of n over other pairs: %.4f%%" % (100 * med_share))
    tw = [p[r]["steps"] for p in others if p["pair"] not in [a[1] for a in above]]
    print("   other pairs excluding those above the target: n %d, max %d, median %s" % (len(tw), max(tw), statistics.median(tw)))
print("summary verdict fields: comparison_sufficient", c["summary"]["comparison_sufficient"],
      "; with_model_change_pairs identical to valid_only:", c["summary"]["with_model_change_pairs"] == c["summary"]["valid_only"])
print("primary minus B, target:", t["B_bare"]["steps"] - t["primary"]["steps"],
      "; summed over all 29 pairs:", sum(p["B_bare"]["steps"] - p["primary"]["steps"] for p in c["pairs"]))
print("primary steps summed over all 29 pairs:", sum(p["primary"]["steps"] for p in c["pairs"]),
      "; A:", sum(p["A_large"]["steps"] for p in c["pairs"]), "; B:", sum(p["B_bare"]["steps"] for p in c["pairs"]))

print()
print("== Instrument check ==")
for cve, v in t["followed"].items():
    print(cve, v)
print("pairs holding the known API values:", c["summary"]["instrument_check_pairs_holding_known_values"])
for r in RULES:
    k = sum(1 for v in t["followed"].values() if isinstance(v, dict) and v[r])
    print("%s: followed flaws among the target's steps %d; target steps excluding them %d" % (r, k, t[r]["steps"] - k))
