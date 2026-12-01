#!/usr/bin/env python3
"""LH064's fixed counter: day-on-day EPSS steps over every consecutive pair of the 30 November files,
under the rules fixed in brief.md (protocol 0.1) before any score file was read.

  python3 -I studies/LH064/scripts/count.py --cache <dir> --log studies/LH064/data/read-<label>/fetch_log.json
        verifies each cached file's SHA-256 against the fetch log, counts, writes counts.json beside the log
  python3 -I studies/LH064/scripts/count.py --selftest
        offline test on synthetic files in a temporary directory; reads no score file

Retention (gate condition 6): counts.json holds aggregates only. The only CVE identifiers it, or the
console, ever shows are the two already followed (CVE-2026-98432, CVE-2026-99288). No list of stepped
CVEs is written anywhere.
"""
import argparse
import csv
import gzip
import hashlib
import io
import json
import os
import re
import statistics
import sys
import tempfile
from decimal import Decimal, InvalidOperation

# ---- the rules (brief.md, "The rule"); fixed before any score file was read ----
TWO, HALF = Decimal(2), Decimal("0.5")
RULES = {
    # primary: factor of two, the higher score at least 0.001, absolute change at least 0.001
    "primary": {"floor": Decimal("0.001"), "magnitude": Decimal("0.001")},
    # sensitivity A, large steps: the higher score at least 0.01, absolute change at least 0.01
    "A_large": {"floor": Decimal("0.01"), "magnitude": Decimal("0.01")},
    # sensitivity B, LH036's bare factor of two: no floor, no magnitude
    "B_bare": {"floor": Decimal(0), "magnitude": Decimal(0)},
}
FOLLOWED = ("CVE-2026-98432", "CVE-2026-99288")
# prior knowledge from LH036/LH054's retained API reads (brief, "What is already known"), used as an instrument check
KNOWN_20_21 = {"CVE-2026-98432": (Decimal("0.00777"), Decimal("0.82130")),
               "CVE-2026-99288": (Decimal("0.00289"), Decimal("0.00591"))}
TARGET = ("2026-11-20", "2026-11-21")
MIN_VALID_COMPARISON_PAIRS = 15
CVE_RE = re.compile(r"^CVE-\d{4}-\d{4,}$")


def stepped(s1, s2, rule):
    if s1 <= 0 or s2 <= 0:
        return None  # zero-score pair: not a step under any rule, counted apart
    r = s2 / s1
    if not (r >= TWO or r <= HALF):
        return False
    return max(s1, s2) >= rule["floor"] and abs(s2 - s1) >= rule["magnitude"]


def parse(path):
    """Returns header info, {cve: Decimal score}, and quality counts. Never prints a row."""
    raw = gzip.open(path, "rb").read()
    text = raw.decode("utf-8", errors="replace")
    lines = text.splitlines()
    header_lines = []
    i = 0
    while i < len(lines) and lines[i].startswith("#"):
        header_lines.append(lines[i])
        i += 1
    hdr = " ".join(header_lines)
    mv = re.search(r"model_version:\s*([^,\s]+)", hdr)
    sd = re.search(r"score_date:\s*([0-9]{4}-[0-9]{2}-[0-9]{2})", hdr)
    info = {"header_present": bool(header_lines), "model_version": mv.group(1) if mv else None,
            "score_date": sd.group(1) if sd else None, "header_raw": hdr[:200]}
    rows = list(csv.reader(io.StringIO("\n".join(lines[i:]))))
    q = {"rows": 0, "malformed": 0, "dup_same": 0, "dup_conflict_cves": 0, "column_header": None}
    if rows and [c.strip().lower() for c in rows[0][:3]] == ["cve", "epss", "percentile"]:
        q["column_header"] = True
        rows = rows[1:]
    else:
        q["column_header"] = False
    scores, conflict = {}, set()
    for row in rows:
        if not row:
            continue
        q["rows"] += 1
        try:
            cve = row[0].strip()
            s = Decimal(row[1].strip())
            if not CVE_RE.match(cve) or not (Decimal(0) <= s <= Decimal(1)):
                raise ValueError
        except (IndexError, InvalidOperation, ValueError):
            q["malformed"] += 1
            continue
        if cve in scores:
            if scores[cve] == s:
                q["dup_same"] += 1
            else:
                conflict.add(cve)
            continue
        scores[cve] = s
    for c in conflict:
        scores.pop(c, None)
    q["dup_conflict_cves"] = len(conflict)
    q["scored"] = len(scores)
    return info, scores, q


def rank_desc(value, others):
    """Competition rank among others plus this value: 1 + the number of others strictly greater; ties counted."""
    return 1 + sum(o > value for o in others), sum(o == value for o in others)


def analyse(files, log_dates):
    """files: {date: (info, scores, q, sha)}; log_dates: the 30 dates in order."""
    pairs = []
    for d1, d2 in zip(log_dates, log_dates[1:]):
        p = {"pair": "%s to %s" % (d1, d2), "d1": d1, "d2": d2}
        if d1 not in files or d2 not in files:
            p["status"] = "missing file"
            pairs.append(p)
            continue
        i1, s1, _, h1 = files[d1]
        i2, s2, _, h2 = files[d2]
        flags = []
        if h1 == h2 or (i1["score_date"] and i1["score_date"] == i2["score_date"]):
            flags.append("duplicate file")
        if i1["model_version"] != i2["model_version"]:
            flags.append("model_version changed" if i1["model_version"] and i2["model_version"] else "model_version unknown on one day")
        for d, inf in ((d1, i1), (d2, i2)):
            if inf["score_date"] and inf["score_date"] != d:
                flags.append("score_date %s differs from filename date %s" % (inf["score_date"], d))
        both = s1.keys() & s2.keys()
        p.update({"n_both": len(both), "newly_scored": len(s2.keys() - s1.keys()), "dropped": len(s1.keys() - s2.keys()),
                  "zero_pairs": 0, "flags": flags})
        for name in RULES:
            p[name] = {"steps": 0, "up": 0, "down": 0}
        for c in both:
            a, b = s1[c], s2[c]
            for name, rule in RULES.items():
                st = stepped(a, b, rule)
                if st is None:
                    if name == "primary":
                        p["zero_pairs"] += 1
                    continue
                if st:
                    p[name]["steps"] += 1
                    p[name]["up" if b > a else "down"] += 1
        for name in RULES:
            p[name]["share"] = (p[name]["steps"] / p["n_both"]) if p["n_both"] else None
        p["status"] = "excluded: duplicate file" if "duplicate file" in flags else (
            "flagged: model_version changed" if any(f.startswith("model_version changed") for f in flags) else "valid")
        if (d1, d2) == TARGET:
            p["followed"] = {}
            for c in FOLLOWED:
                if c in s1 and c in s2:
                    p["followed"][c] = {"score_20": str(s1[c]), "score_21": str(s2[c]),
                                        "matches_prior_api_values": (s1[c], s2[c]) == KNOWN_20_21[c],
                                        **{name: bool(stepped(s1[c], s2[c], rule)) for name, rule in RULES.items()}}
                else:
                    p["followed"][c] = "not scored on both days"
        pairs.append(p)
    # instrument check: where do the followed flaws' known 20->21 values appear, if not in the target pair?
    offset = {}
    for c, (k1, k2) in KNOWN_20_21.items():
        offset[c] = [pp for (pp, (dd1, dd2)) in (("%s to %s" % (x, y), (x, y)) for x, y in zip(log_dates, log_dates[1:]))
                     if dd1 in files and dd2 in files and files[dd1][1].get(c) == k1 and files[dd2][1].get(c) == k2]
    target = next(p for p in pairs if (p["d1"], p["d2"]) == TARGET)
    summary = {"target_pair": "%s to %s" % TARGET, "instrument_check_pairs_holding_known_values": offset}
    if target["status"] == "missing file":
        summary["verdict"] = "inconclusive: a file of the target pair is missing"
        return pairs, summary
    for include_flagged in (False, True):
        key = "with_model_change_pairs" if include_flagged else "valid_only"
        ok = {"valid"} | ({"flagged: model_version changed"} if include_flagged else set())
        others = [p for p in pairs if p is not target and p["status"] in ok]
        out = {"comparison_pairs": len(others)}
        for name in RULES:
            vals = [p[name]["steps"] for p in others]
            t = target[name]["steps"]
            r, ties = rank_desc(t, vals) if vals else (None, None)
            med = statistics.median(vals) if vals else None
            out[name] = {"target_steps": t, "target_up": target[name]["up"], "target_down": target[name]["down"],
                         "target_share": target[name]["share"], "rank_desc_of": (r, len(vals) + 1), "ties": ties,
                         "median_other_pairs": med, "ratio_to_median": (t / med) if med else None,
                         "min_other": min(vals) if vals else None, "max_other": max(vals) if vals else None,
                         "above_every_other_pair": bool(vals) and t > max(vals),
                         "below_every_other_pair": bool(vals) and t < min(vals)}
        summary[key] = out
    summary["comparison_sufficient"] = summary["valid_only"]["comparison_pairs"] >= MIN_VALID_COMPARISON_PAIRS
    summary["target_status"] = target["status"]
    return pairs, summary


def run(cache, logpath):
    meta = json.load(open(logpath))
    dates = [f["date"] for f in meta["files"]]
    files, quality = {}, {}
    for f in meta["files"]:
        if f.get("class") != "received":
            quality[f["date"]] = {"status": f.get("class")}
            continue
        path = os.path.join(cache, "epss_scores-%s.csv.gz" % f["date"])
        if not os.path.exists(path):
            quality[f["date"]] = {"status": "missing: not in cache"}
            continue
        h = hashlib.sha256(open(path, "rb").read()).hexdigest()
        if h != f["sha256"]:
            quality[f["date"]] = {"status": "missing: sha256 does not match the fetch log"}
            continue
        try:
            info, scores, q = parse(path)
        except Exception as e:
            quality[f["date"]] = {"status": "missing: unreadable (%s)" % type(e).__name__}
            continue
        files[f["date"]] = (info, scores, q, h)
        quality[f["date"]] = {"status": "read", "sha256": h, **{k: v for k, v in info.items()}, **q}
    pairs, summary = analyse(files, dates)
    out = {"study": "LH064", "protocol": "0.1", "fetch_log": os.path.relpath(logpath),
           "rules": {k: {kk: str(vv) for kk, vv in v.items()} for k, v in RULES.items()},
           "files": quality, "pairs": pairs, "summary": summary}
    dest = os.path.join(os.path.dirname(logpath), "counts.json")
    json.dump(out, open(dest, "w"), indent=1, default=str)
    s = summary
    print("files read: %d of %d" % (len(files), len(dates)))
    if "valid_only" in s:
        for name in RULES:
            v = s["valid_only"][name]
            print("%-8s 20->21 Nov steps %s (up %s, down %s); rank %s of %s (ties %s); median of other valid pairs %s; ratio %s"
                  % (name, v["target_steps"], v["target_up"], v["target_down"], v["rank_desc_of"][0], v["rank_desc_of"][1],
                     v["ties"], v["median_other_pairs"], None if v["ratio_to_median"] is None else round(v["ratio_to_median"], 2)))
    print("verdict/flags:", s.get("verdict", s.get("target_status")), "; comparison sufficient:", s.get("comparison_sufficient"))
    print("wrote", dest)


def selftest():
    """Synthetic files only. Checks the rule edges, duplicates, newly scored, a model change and the ranking."""
    import datetime
    d0 = datetime.date(2026, 11, 1)
    dates = [(d0 + datetime.timedelta(days=i)).isoformat() for i in range(30)]
    tmp = tempfile.mkdtemp(prefix="lh064_selftest_")
    base = {"CVE-2000-%04d" % i: Decimal("0.00500") for i in range(1, 50)}
    files = []
    for k, d in enumerate(dates):
        sc = dict(base)
        sc["CVE-2000-0001"] = Decimal("0.00100") if k % 2 else Decimal("0.00200")  # ratio 2 exactly, change 0.001: primary step every day
        if d == "2026-11-21":
            sc.update({"CVE-2026-98432": Decimal("0.82130"), "CVE-2026-99288": Decimal("0.00591"),
                       "CVE-2000-0002": Decimal("0.00010"), "CVE-2000-0003": Decimal("0.00249")})
        if d == "2026-11-20":
            sc.update({"CVE-2026-98432": Decimal("0.00777"), "CVE-2026-99288": Decimal("0.00289")})
        if d == "2026-11-22":
            sc["CVE-2000-0999"] = Decimal("0.5")  # newly scored
        mv = "v2026.06.15" if d < "2026-11-25" else "v2099.01.01"
        body = "#model_version:%s,score_date:%sT00:00:00+0000\ncve,epss,percentile\n" % (mv, d)
        body += "".join("%s,%s,0.5\n" % (c, s) for c, s in sorted(sc.items()))
        if d == "2026-11-10":
            body += "CVE-2000-0004,0.00500,0.5\nnot-a-cve,0.1,0.1\n"  # duplicate same value, malformed row
        p = os.path.join(tmp, "epss_scores-%s.csv.gz" % d)
        gz = gzip.compress(body.encode())
        open(p, "wb").write(gz)
        files.append({"date": d, "class": "received", "sha256": hashlib.sha256(gz).hexdigest()})
    files[5]["class"] = "missing (404)"
    logp = os.path.join(tmp, "fetch_log.json")
    json.dump({"files": files}, open(logp, "w"))
    run(tmp, logp)
    out = json.load(open(os.path.join(tmp, "counts.json")))
    pr = {p["pair"]: p for p in out["pairs"]}
    t = pr["2026-11-20 to 2026-11-21"]
    assert t["followed"]["CVE-2026-98432"]["primary"] and t["followed"]["CVE-2026-98432"]["A_large"]
    assert t["followed"]["CVE-2026-99288"]["primary"] and not t["followed"]["CVE-2026-99288"]["A_large"]
    assert t["followed"]["CVE-2026-99288"]["matches_prior_api_values"]
    # 0.0050 -> 0.00010 (B and primary? higher 0.005 >= 0.001, change 0.0049 -> primary yes), 0.0050 -> 0.00249 (ratio 0.498: step)
    assert t["primary"]["steps"] == 5, t["primary"]
    assert t["B_bare"]["steps"] == 5 and t["A_large"]["steps"] == 1
    assert pr["2026-11-05 to 2026-11-06"]["status"] == "missing file"
    assert pr["2026-11-24 to 2026-11-25"]["status"] == "flagged: model_version changed"
    assert pr["2026-11-21 to 2026-11-22"]["newly_scored"] == 1
    assert out["files"]["2026-11-10"]["dup_same"] == 1 and out["files"]["2026-11-10"]["malformed"] == 1
    assert out["summary"]["valid_only"]["primary"]["rank_desc_of"][0] == 1
    print("selftest passed (synthetic data only; temporary directory %s)" % tmp)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache")
    ap.add_argument("--log")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        selftest()
    elif a.cache and a.log:
        run(a.cache, a.log)
    else:
        ap.error("--cache and --log, or --selftest")
