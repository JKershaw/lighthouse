"""LH063 tabulator: implements the brief's classes, measures and missing-evidence
rules as written (studies/LH063/brief.md, protocol 0.1) over the retained reads.

Run from the repository root:  python3 -I studies/LH063/scripts/tabulate.py
Reads only studies/LH063/data/read-*/counts.json and read_log.json, and the
committed collector for its hash. Makes no network request. Writes
studies/LH063/tables/tabulate.out and studies/LH063/tables/tables.json.
Prints labels (R1 to R5, groups A and B), statuses and numbers only.
"""
import hashlib
import json
import sys
from datetime import datetime
from pathlib import Path

STUDY = Path(__file__).resolve().parents[1]
DATA = STUDY / "data"
TABLES = STUDY / "tables"
LABELS = ["R1", "R2", "R3", "R4", "R5"]
GROUPS = {"A": ["R1", "R2"], "B": ["R3", "R4", "R5"]}
# Brief, "Classes of a repository at a read"
NOT_PUBLIC = {401, 404, 410, 451}
# Brief, "What is already known of the outcome": Malspark's figures (S1),
# prior knowledge and Malspark's; fields, time of day and means not named.
MALSPARK_27NOV = {"R1": 1488, "R2": 458, "R3": 271, "R4": 136, "R5": 75}
MALSPARK_27NOV_TOTAL = 2428
MALSPARK_26NOV_TOTAL = 1502

out_lines = []


def out(s=""):
    out_lines.append(s)


def classify(rec):
    """Re-derive the class from the status by the brief's rule; compare with
    the collector's own class."""
    st = rec.get("status")
    if st == 200:
        return "public"  # defined: answered 200 to the counter call
    if st in NOT_PUBLIC:
        return "not public"
    if st is None or st == 429 or (isinstance(st, int) and 500 <= st <= 599):
        return "missing"
    return "other"


def ts(s):
    return datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ")


def main():
    dirs = sorted(p for p in DATA.glob("read-*") if p.is_dir())
    reads = []
    for i, d in enumerate(dirs, 1):
        c = json.loads((d / "counts.json").read_text())
        lg = json.loads((d / "read_log.json").read_text())
        reads.append({"n": i, "label": c["read_label"], "counts": c, "log": lg})

    collector_sha = hashlib.sha256((STUDY / "scripts" / "collect.py").read_bytes()).hexdigest()
    sum_check = sum(MALSPARK_27NOV.values())

    out("LH063 tabulator output (brief protocol 0.1; no network request)")
    out(f"reads found: {len(reads)}")
    out(f"collector SHA-256 now: {collector_sha}")
    out(f"Malspark 27 Nov per-repository figures sum to {sum_check} (brief gives {MALSPARK_27NOV_TOTAL})")
    out()

    # ---- Checks before the measures ----
    out("== Checks (observation) ==")
    checks = []
    for r in reads:
        c, lg = r["counts"], r["log"]
        logmap = {e["label"]: e for e in lg["log"]}
        s1 = logmap.get("S1", {})
        bad = []
        if c["script_sha256"] != collector_sha:
            bad.append("collector hash differs")
        if c["mode"] != "outcome":
            bad.append("mode " + c["mode"])
        if c["gets"] > 7:
            bad.append("gets over ceiling")
        robots_ok = all(e["robots"]["allowed"] and e["robots"]["access"] == "recurring" for e in lg["log"])
        for lab in LABELS:
            rec = c["counts"][lab]
            le = logmap.get(lab)
            if le is None or le["sha256"] != rec["body_sha256"] or le["status"] != rec["status"] or le["bytes"] != rec["bytes"]:
                bad.append(f"{lab} log/counts mismatch")
            if classify(rec) != rec["class"]:
                bad.append(f"{lab} class {rec['class']} vs rule {classify(rec)}")
            if rec["status"] == 200 and rec.get("id_matches_hash") is not True:
                bad.append(f"{lab} id_matches_hash not true")
        checks.append({"read": r["n"], "label": r["label"], "gets": c["gets"],
                       "S1_status": s1.get("status"), "S1_bytes": s1.get("bytes"),
                       "S1_sha256": s1.get("sha256"), "robots_all_allowed_strict": robots_ok,
                       "problems": bad})
        out(f"read {r['n']:2d} {r['label']} gets {c['gets']} robots all allowed (recurring): {robots_ok} "
            f"S1 {s1.get('status')} {s1.get('bytes')} bytes sha256 {s1.get('sha256', '')[:16]}  problems: {bad or 'none'}")
    # S1 page changes between reads (body never kept; what changed is unknown)
    out()
    out("Malspark page (S1) hash changes between consecutive reads (body not kept; what changed unknown):")
    s1_changes = []
    for a, b in zip(checks, checks[1:]):
        if a["S1_sha256"] != b["S1_sha256"]:
            s1_changes.append({"from_read": a["read"], "to_read": b["read"],
                               "bytes_from": a["S1_bytes"], "bytes_to": b["S1_bytes"]})
            out(f"  between read {a['read']} and read {b['read']}: bytes {a['S1_bytes']} -> {b['S1_bytes']}")
    # Gaps between reads
    out()
    out("Hours between consecutive reads (first request time of each read):")
    starts = [min(ts(e["start_utc"]) for e in r["log"]["log"]) for r in reads]
    gaps = []
    for i in range(1, len(reads)):
        h = (starts[i] - starts[i - 1]).total_seconds() / 3600
        gaps.append(round(h, 3))
    out("  " + ", ".join(f"{g:.2f}" for g in gaps) + f"  (min {min(gaps):.2f}, max {max(gaps):.2f})")
    out(f"  first read starts {starts[0].isoformat()}Z, last read starts {starts[-1].isoformat()}Z")
    out()

    # ---- Measure 1 ----
    out("== Measure 1: per repository, per read: class, downloads_30d, downloads_all_time ==")
    out("class 'public' is the brief's label and means only: answered 200 to the counter call")
    m1 = {lab: [] for lab in LABELS}
    out("read  " + "  ".join(f"{lab:>24}" for lab in LABELS))
    for r in reads:
        cells = []
        for lab in LABELS:
            rec = r["counts"]["counts"][lab]
            cl = classify(rec)
            m1[lab].append({"read": r["n"], "label": r["label"], "read_utc": rec["read_utc"],
                            "status": rec["status"], "class": cl,
                            "downloads_30d": rec["downloads_30d"],
                            "downloads_all_time": rec["downloads_all_time"],
                            "body_sha256": rec["body_sha256"]})
            if rec["status"] == 200:
                cells.append(f"200 {rec['downloads_30d']}/{rec['downloads_all_time']}")
            else:
                cells.append(f"{rec['status']} {cl}")
        out(f"{r['n']:4d}  " + "  ".join(f"{x:>24}" for x in cells))
    out("cells: status 30-day/all-time")
    out()
    out("Other observations on measure 1:")
    for lab in LABELS:
        pub = [x for x in m1[lab] if x["class"] == "public"]
        eq = all(x["downloads_30d"] == x["downloads_all_time"] for x in pub)
        bodies = {x["body_sha256"] for x in pub}
        at = {x["downloads_all_time"] for x in pub}
        d30 = {x["downloads_30d"] for x in pub}
        out(f"  {lab}: 200 at {len(pub)} of {len(m1[lab])} reads; distinct all-time values {sorted(at)}; "
            f"distinct 30-day values {sorted(d30)}; 30-day equals all-time at every 200: {eq}; "
            f"distinct 200 body hashes: {len(bodies)}")
    out()

    # ---- Measure 2 ----
    out("== Measure 2: removal interval per repository ==")
    m2 = {}
    last_read_utc = max(x["read_utc"] for lab in LABELS for x in m1[lab])
    for lab in LABELS:
        series = m1[lab]
        notpub = [x for x in series if x["class"] == "not public"]
        missing = [x["read"] for x in series if x["class"] == "missing"]
        other = [x["read"] for x in series if x["class"] == "other"]
        pub = [x for x in series if x["class"] == "public"]
        if not notpub:
            m2[lab] = {"removal": "no removal observed in the window",
                       "first_not_public_read": None,
                       "last_200_read": pub[-1]["read"] if pub else None,
                       "last_200_utc": pub[-1]["read_utc"] if pub else None,
                       "missing_reads": missing, "other_reads": other}
            out(f"  {lab}: no read classed it not public; no removal observed in the window, which ends at its "
                f"last read {pub[-1]['read_utc']} (read {pub[-1]['read']}); missing reads {missing or 'none'}; "
                f"other reads {other or 'none'}")
        else:
            first_np = notpub[0]
            before = [x for x in pub if x["read"] < first_np["read"]]
            lower = before[-1]["read_utc"] if before else "day 0, 27 November 2026 (time of day unknown)"
            m2[lab] = {"removal": f"after {lower}, at or before {first_np['read_utc']}",
                       "first_not_public_read": first_np["read"], "missing_reads": missing,
                       "other_reads": other}
            out(f"  {lab}: removal after {lower}, at or before {first_np['read_utc']}")
    out(f"  latest request time at any read: {last_read_utc}")
    out()

    # ---- Measure 3 ----
    out("== Measure 3: change in all-time counter between consecutive reads at which the repository answered 200 ==")
    m3 = {lab: [] for lab in LABELS}
    for lab in LABELS:
        pub = [x for x in m1[lab] if x["class"] == "public" and isinstance(x["downloads_all_time"], int)]
        for a, b in zip(pub, pub[1:]):
            skipped = [x["read"] for x in m1[lab] if a["read"] < x["read"] < b["read"]]
            hours = (ts(b["read_utc"]) - ts(a["read_utc"])).total_seconds() / 3600
            m3[lab].append({"from_read": a["read"], "to_read": b["read"],
                            "delta_all_time": b["downloads_all_time"] - a["downloads_all_time"],
                            "hours": round(hours, 2), "spans_reads_not_200": skipped})
        deltas = [d["delta_all_time"] for d in m3[lab]]
        spans = [f"{d['from_read']}->{d['to_read']} ({d['hours']:.2f} h, spans read {d['spans_reads_not_200']})"
                 for d in m3[lab] if d["spans_reads_not_200"]]
        out(f"  {lab}: {len(deltas)} changes; values {sorted(set(deltas))}; sum {sum(deltas)}; "
            f"intervals spanning a read without 200: {spans or 'none'}")
    out()
    out("Sums over consecutive read pairs (formed only where every summed repository answered 200 at both reads):")
    sums = []
    sets = {"A": GROUPS["A"], "B": GROUPS["B"], "all five": LABELS}
    for i in range(len(reads) - 1):
        a, b = reads[i], reads[i + 1]
        row = {"from_read": a["n"], "to_read": b["n"]}
        cells = []
        for name, labs in sets.items():
            ok = all(m1[l][i]["status"] == 200 and m1[l][i + 1]["status"] == 200 for l in labs)
            if ok:
                v = sum(m1[l][i + 1]["downloads_all_time"] - m1[l][i]["downloads_all_time"] for l in labs)
                row[name] = v
                cells.append(f"{name} {v}")
            else:
                row[name] = None
                cells.append(f"{name} not formed")
        sums.append(row)
        out(f"  read {a['n']:2d}->{b['n']:2d}: " + "; ".join(cells))
    # Span over the missing read: reads 7 and 9 (every repository answered 200 at both)
    span = []
    miss_reads = sorted({x["read"] for lab in LABELS for x in m1[lab] if x["class"] != "public"})
    for mr in miss_reads:
        i, j = mr - 2, mr  # indexes of the reads before and after
        if i < 0 or j >= len(reads):
            continue
        row = {"from_read": i + 1, "to_read": j + 1}
        cells = []
        for name, labs in sets.items():
            ok = all(m1[l][i]["status"] == 200 and m1[l][j]["status"] == 200 for l in labs)
            v = sum(m1[l][j]["downloads_all_time"] - m1[l][i]["downloads_all_time"] for l in labs) if ok else None
            row[name] = v
            cells.append(f"{name} {v if ok else 'not formed'}")
        span.append(row)
        out(f"  span over read {mr} (read {i + 1}->{j + 1}): " + "; ".join(cells))
    whole = {}
    for name, labs in sets.items():
        ok = all(m1[l][0]["status"] == 200 and m1[l][-1]["status"] == 200 for l in labs)
        whole[name] = sum(m1[l][-1]["downloads_all_time"] - m1[l][0]["downloads_all_time"] for l in labs) if ok else None
    out(f"  read 1->{len(reads)} (first to last; all answered 200 at both): " +
        "; ".join(f"{k} {v}" for k, v in whole.items()))
    out("  30-day field: not differenced across reads (brief); its values are in measure 1")
    out()

    # ---- Measure 4 ----
    out("== Measure 4: first read beside Malspark's figures (description only; two readings by different "
        "readers at different times of fields Malspark does not name; no growth rate) ==")
    first = reads[0]
    m4 = {}
    for lab in LABELS:
        rec = first["counts"]["counts"][lab]
        m4[lab] = {"malspark_27nov": MALSPARK_27NOV[lab], "first_read_all_time": rec["downloads_all_time"],
                   "first_read_30d": rec["downloads_30d"],
                   "difference_all_time_minus_malspark": rec["downloads_all_time"] - MALSPARK_27NOV[lab]}
        out(f"  {lab}: Malspark 27 Nov {MALSPARK_27NOV[lab]:>5}; read 1 ({rec['read_utc']}) all-time "
            f"{rec['downloads_all_time']:>5}, 30-day {rec['downloads_30d']:>5}; difference (all-time minus Malspark) "
            f"{rec['downloads_all_time'] - MALSPARK_27NOV[lab]:>5}")
    for name, labs in sets.items():
        ms = sum(MALSPARK_27NOV[l] for l in labs)
        fa = sum(first["counts"]["counts"][l]["downloads_all_time"] for l in labs)
        f30 = sum(first["counts"]["counts"][l]["downloads_30d"] for l in labs)
        m4[name] = {"malspark_27nov": ms, "first_read_all_time": fa, "first_read_30d": f30, "difference": fa - ms}
        out(f"  {name}: Malspark 27 Nov {ms}; read 1 all-time {fa}, 30-day {f30}; difference {fa - ms}")
    fa5 = m4["all five"]["first_read_all_time"]
    m4["all five"]["malspark_26nov"] = MALSPARK_26NOV_TOTAL
    m4["all five"]["difference_vs_26nov"] = fa5 - MALSPARK_26NOV_TOTAL
    out(f"  all five beside Malspark's 26 Nov 1,502: read 1 all-time {fa5}; difference {fa5 - MALSPARK_26NOV_TOTAL}")
    out("  every first-read all-time figure above Malspark's 27 Nov figure for the same repository: "
        f"{all(m4[l]['difference_all_time_minus_malspark'] > 0 for l in LABELS)}")
    out()

    # ---- Measure 5 ----
    out("== Measure 5: last counts at each repository's last 200 answer ==")
    m5 = {}
    for lab in LABELS:
        pub = [x for x in m1[lab] if x["class"] == "public"]
        last = pub[-1]
        m5[lab] = {"read": last["read"], "read_utc": last["read_utc"],
                   "downloads_all_time": last["downloads_all_time"], "downloads_30d": last["downloads_30d"]}
        out(f"  {lab}: read {last['read']} ({last['read_utc']}) all-time {last['downloads_all_time']}, "
            f"30-day {last['downloads_30d']}")
    for name, labs in sets.items():
        v = sum(m5[l]["downloads_all_time"] for l in labs)
        m5[name] = v
        out(f"  {name}: all-time sum at read {len(reads)} {v}")

    TABLES.mkdir(exist_ok=True)
    (TABLES / "tabulate.out").write_text("\n".join(out_lines) + "\n")
    tables = {"reads": len(reads), "collector_sha256": collector_sha, "checks": checks,
              "s1_changes": s1_changes, "hours_between_reads": gaps,
              "measure1": m1, "measure2": m2, "measure3": {"per_repository": m3, "consecutive_sums": sums,
                                                          "span_sums": span, "first_to_last": whole},
              "measure4": m4, "measure5": m5}
    (TABLES / "tables.json").write_text(json.dumps(tables, indent=1) + "\n")
    print("\n".join(out_lines))
    return 0


if __name__ == "__main__":
    sys.exit(main())
