"""Evidence review R-0296 of LH063 record 0.2: independent check of the amendment 1 read.

Reads only retained files (no network request). Replay from the repository root:
    python3 -I studies/LH063/review/check_disabled.py > studies/LH063/review/check_disabled.out
"""
import hashlib, json, os, re, subprocess, sys

ROOT = os.getcwd()
D = os.path.join(ROOT, "studies/LH063/data/disabled-2026-12-15T141200Z")

def sha(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()

def out(*a):
    print(*a)

fails = []
def check(name, ok):
    out(("PASS " if ok else "FAIL ") + name)
    if not ok:
        fails.append(name)

# 1. File and script hashes against the record header
claimed = {
    "studies/LH063/data/disabled-2026-12-15T141200Z/disabled.json": "9e20b19f7ba25fdf43b0a0dc7386ff9dace1fd8f043818650966c0dce3ed2649",
    "studies/LH063/data/disabled-2026-12-15T141200Z/read_log.json": "0e7d3897a784fd7cd22e884c025eeab0fa08a1d50c05016b89ae309184f5683f",
    "studies/LH063/scripts/collect_disabled.py": "616cba5747d3dc6cf93df83b5177919061e4eb629f0ad57b150522740bf0a2e9",
    "studies/LH063/brief.md": "444821e993f7cf73aa72db5954e2c4d851e9e9b9ec00f5878ffeace591a20293",
}
out("== hashes (record header claims vs files on disk)")
for p, h in claimed.items():
    got = sha(os.path.join(ROOT, p))
    out("  %s %s" % (got, p))
    check("header hash matches " + p, got == h)

dj = json.load(open(os.path.join(D, "disabled.json")))
lg = json.load(open(os.path.join(D, "read_log.json")))
script_sha = sha(os.path.join(ROOT, "studies/LH063/scripts/collect_disabled.py"))
check("disabled.json script_sha256 == collect_disabled.py on disk", dj["script_sha256"] == script_sha)
check("read_log.json script_sha256 == collect_disabled.py on disk", lg["script_sha256"] == script_sha)

# brief and collector as committed before the read (b0d4181) equal the files now
def git_blob_sha(rev, path):
    try:
        b = subprocess.run(["git", "show", "%s:%s" % (rev, path)], capture_output=True, check=True).stdout
        return hashlib.sha256(b).hexdigest()
    except Exception as e:
        return "unavailable (%s)" % e.__class__.__name__
for p in ("studies/LH063/brief.md", "studies/LH063/scripts/collect_disabled.py"):
    check("b0d4181 copy of %s equals file on disk" % p, git_blob_sha("b0d4181", p) == sha(os.path.join(ROOT, p)))
try:
    ct = subprocess.run(["git", "show", "-s", "--format=%cI", "b0d4181"], capture_output=True, check=True, text=True).stdout.strip()
except Exception:
    ct = "unavailable"
out("  b0d4181 committed at %s; first GET of the read starts %s" % (ct, lg["log"][0]["start_utc"]))
check("amendment committed before the read", ct != "unavailable" and ct.replace("+00:00", "Z") < lg["log"][0]["start_utc"])

# 2. Request log: count, ceiling, robots, times, statuses, hash agreement
out("\n== request log")
log = lg["log"]
check("log has 7 entries; header gets == 7 in both files", len(log) == 7 and lg["gets"] == 7 and dj["gets"] == 7)
check("GETs do not exceed the amendment ceiling of 7", len(log) <= 7)
check("labels are S1, R1..R5, BENIGN once each", sorted(e["label"] for e in log) == sorted(["S1", "R1", "R2", "R3", "R4", "R5", "BENIGN"]))
for e in log:
    r = e["robots"]
    out("  %-6s %s..%s status %s bytes %s robots allowed=%s access=%s by=%s rule=%r" % (
        e["label"], e["start_utc"], e["finish_utc"], e["status"], e["bytes"], r["allowed"], r["access"], r["decided_by"], r["rule"]))
    check("%s robots allowed in recurring (strict) mode" % e["label"], r["allowed"] is True and r["access"] == "recurring")
    check("%s time inside 2026-12-15T14:12:25Z..14:12:26Z" % e["label"],
          "2026-12-15T14:12:25Z" <= e["start_utc"] <= e["finish_utc"] <= "2026-12-15T14:12:26Z")
    check("%s status 200" % e["label"], e["status"] == 200)
    check("%s no body kept" % e["label"], e["body_kept"].startswith("no"))
for lab in ("R1", "R2", "R3", "R4", "R5"):
    e = next(x for x in log if x["label"] == lab)
    check("%s URL asks only for disabled and shows no name" % lab,
          e["url_template"] == "https://huggingface.co/api/models/<%s>?expand%%5B%%5D=disabled" % lab)
    d = dj["disabled"][lab]
    check("%s log sha/bytes/status/time == disabled.json" % lab,
          (e["sha256"], e["bytes"], e["status"], e["finish_utc"]) == (d["body_sha256"], d["bytes"], d["status"], d["read_utc"]))
b = dj["benign"]; eb = next(x for x in log if x["label"] == "BENIGN")
check("BENIGN log sha/bytes/status/time == disabled.json",
      (eb["sha256"], eb["bytes"], eb["status"], eb["finish_utc"]) == (b["body_sha256"], b["bytes"], b["status"], b["read_utc"]))
check("fields requested: R1-R5 only disabled; gpt2 only the two counters",
      dj["fields_requested"] == {"R1-R5": ["disabled"], "openai-community/gpt2": ["downloads", "downloadsAllTime"]})

# 3. Classes by amendment 1, re-derived from status and value, not from the stored class string
out("\n== amendment 1 classes (re-derived)")
def klass(d):
    if d["status"] != 200 or not d.get("disabled_present") or not isinstance(d.get("disabled"), bool):
        return "missing"
    return "disabled true" if d["disabled"] else "disabled false"
rows = []
for lab in ("R1", "R2", "R3", "R4", "R5"):
    d = dj["disabled"][lab]
    k = klass(d)
    rows.append(k)
    out("  %s group %s status %s bytes %s disabled %s id_matches_hash %s -> %s" % (
        lab, d["account_group"], d["status"], d["bytes"], d["disabled"], d["id_matches_hash"], k))
    check("%s id matches committed hash" % lab, d["id_matches_hash"] is True)
# committed hashes in the brief
brief = open(os.path.join(ROOT, "studies/LH063/brief.md")).read()
for lab in ("R1", "R2", "R3", "R4", "R5"):
    check("%s sha256_of_id appears in the brief" % lab, dj["disabled"][lab]["sha256_of_id"] in brief)
outcome = ("All five disabled true" if rows == ["disabled true"] * 5 else
           "All five disabled false" if rows == ["disabled false"] * 5 else
           "Missing for some or all" if "missing" in rows else "Mixed results")
out("  amendment outcome rule that applies: " + outcome)

# 4. gpt2 difference against the 1 December baseline as written in sources.md (not the collector's copy)
out("\n== gpt2 all-time change")
src = open(os.path.join(ROOT, "studies/LH063/sources.md")).read()
m = re.search(r"Benign repository, through the collector.*?\(`--benign-test`, (2026-12-01 [0-9:]+) UTC\).*?30-day ([0-9,]+); all-time ([0-9,]+)", src, re.S)
base_time, base30, base_all = m.group(1), int(m.group(2).replace(",", "")), int(m.group(3).replace(",", ""))
out("  sources.md baseline: %s UTC, 30-day %d, all-time %d" % (base_time, base30, base_all))
check("collector's stored baseline equals sources.md", (b["baseline_1_december"]["downloads_all_time"], b["baseline_1_december"]["downloads_30d"]) == (base_all, base30))
diff = b["downloads_all_time"] - base_all
out("  15 December all-time %d; change %+d; 30-day %d (reported, not differenced)" % (b["downloads_all_time"], diff, b["downloads_30d"]))
check("stored change equals recomputed change", b["all_time_change_since_1_december"] == diff)
check("gpt2 id matches", b["id_matches"] is True)
gclass = "missing" if b["status"] != 200 else ("all-time moved" if b["downloads_all_time"] > base_all else "all-time not moved")
out("  amendment outcome rule that applies: gpt2 " + gclass)

out("\n== summary: %d failed check(s)" % len(fails))
for f in fails:
    out("  FAILED: " + f)
sys.exit(1 if fails else 0)
