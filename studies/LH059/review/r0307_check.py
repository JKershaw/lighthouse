"""R-0307: independent evidence check of LH059 record 0.1.

Written by the reviewer without reusing tabulate.py. Reads only retained files
under studies/LH059/ (data/, tables/, LH059.md, brief.md); makes no network
request and runs nothing from data/.

Replay from the repository root:
  python3 -I studies/LH059/review/r0307_check.py > studies/LH059/review/r0307_check.out
"""
import csv
import gzip
import hashlib
import json
import re
from datetime import datetime, timezone, date
from pathlib import Path

S = Path(__file__).resolve().parents[1]
R1 = S / "data" / "read-2026-11-25T1415Z"
RR = [S / "data" / "read-2026-12-08T1412Z", S / "data" / "read-2026-12-15T1411Z"]
fails = 0


def check(label, ok, detail=""):
    global fails
    if not ok:
        fails += 1
    print(f"[{'ok' if ok else 'FAIL'}] {label}" + (f"  ({detail})" if detail else ""))


def J(p):
    return json.loads(p.read_text(encoding="utf-8"))


def logs(d):
    return [json.loads(l) for l in (d / "fetch_log.jsonl").read_text().splitlines() if l.strip()]


rec = (S / "LH059.md").read_text(encoding="utf-8")
d1 = (R1 / "D1.txt").read_text(encoding="utf-8").splitlines()
d1_all = "\n".join(d1)
page = gzip.decompress((R1 / "D1.html.gz").read_bytes()).decode("utf-8", "replace")

print("== 1. Hashes named in the record's header")
for h in re.findall(r"\b[0-9a-f]{64}\b", rec.split("\n# ")[0]):
    hits = [p for p in S.rglob("*") if p.is_file() and hashlib.sha256(p.read_bytes()).hexdigest() == h]
    check(f"header hash {h[:12]}... matches a file", bool(hits), ", ".join(str(p.relative_to(S)) for p in hits))

print("\n== 2. Fetch logs: counts, statuses, modes")
l1 = logs(R1)
check("read 1: 10 requests", len(l1) == 10, str(len(l1)))
check("read 1: 8 distinct documents", len({e["id"] for e in l1}) == 8, str(sorted({e["id"] for e in l1})))
check("read 1: all one-off mode and robots_ok", all(e["access"] == "oneoff" and e["robots_ok"] for e in l1))
st = {(e["id"], e["requested_url"].split("/")[2]): e["status"] for e in l1}
check("read 1: D2 403 at api.github.com, 404 at OSV", st[("D2", "api.github.com")] == 403 and st[("D2", "api.osv.dev")] == 404)
check("read 1: D6 403 by both routes", st[("D6", "api.github.com")] == 403 and st[("D6", "github.com")] == 403)
check("read 1: D1, D3, D4, D5, D7, D8 HTTP 200", all(e["status"] == 200 for e in l1 if e["id"] in ("D1", "D3", "D4", "D5", "D7", "D8")))
t = sorted(e["started"] for e in l1)
check("read 1 window 14:16:15 to 14:17:20 UTC", t[0] == "2026-11-25T14:16:15Z" and t[-1] == "2026-11-25T14:17:20Z", f"{t[0]} .. {t[-1]}")
for d in RR:
    l = logs(d)
    check(f"{d.name}: 3 GETs D1 to D3, strict mode, robots_ok", len(l) == 3 and [e["id"] for e in l] == ["D1", "D2", "D3"]
          and all(e["access"] is None and e["robots_ok"] for e in l))
    check(f"{d.name}: D2 403 same bytes as read 1", l[1]["status"] == 403 and l[1]["received_sha256"] == [e for e in l1 if e["id"] == "D2"][0]["received_sha256"])
    check(f"{d.name}: D3 byte-identical to read 1", l[2]["received_sha256"] == [e for e in l1 if e["id"] == "D3"][0]["received_sha256"])
    check(f"{d.name}: D1 same length, different bytes", l[0]["received_bytes"] == 1571638 and l[0]["received_sha256"] != l1[0]["received_sha256"])
    print(f"     {d.name} window {l[0]['started']} .. {l[-1]['started']}")

print("\n== 3. Events re-derived from the sources")
pub = re.search(r'property="article:published_time" content="([^"]+)"', page).group(1)
mod = re.search(r'property="article:modified_time" content="([^"]+)"', page).group(1)
post = datetime.fromisoformat(pub).astimezone(timezone.utc)
print(f"E2 published {pub} modified {mod}  -> UTC {post.isoformat()}")
check("E2 published = modified = 2026-11-20T10:30:13-07:00", pub == mod == "2026-11-20T10:30:13-07:00")
for d in RR:
    x = J(d / "derived" / "D1.json")["extracted"]["page_dates"]
    check(f"E2 unchanged at {d.name}", x["article:published_time"] == pub and x["article:modified_time"] == mod)
m = re.search(r"beginning (\w+ \d+, \d{4})", d1_all)
check("E1 campaign start in text: September 8, 2026", m and m.group(1) == "September 8, 2026")
m = re.search(r"On (\w+ \d+, \d{4}), Amazon Threat Intelligence identified a server", d1_all)
check("E1 discovery of instance: September 10, 2026", m and m.group(1) == "September 10, 2026")
# every date-like string in the post body (lines 91 to 122)
dl = re.compile(r"(January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{1,2}(,\s*\d{4})?|\b(19|20)\d\d\b")
dates_in_body = [(i + 1, mm.group(0)) for i in range(90, 122) for mm in dl.finditer(d1[i])]
print(f"date-like strings in the post body (line, text): {dates_in_body}")
op_lines = range(103, 109)  # Zero-day discovery and Subsequent use (lines 104 to 108)
check("E1 operation against the tool: not stated (no date on lines 104 to 108)", not any(n in [x + 1 for x in op_lines] for n, _ in dates_in_body))
check("E1 notification of maintainers: not stated (no date on lines 112 to 113)", not any(n in (112, 113) for n, _ in dates_in_body))
d3 = J(R1 / "derived" / "D3.json")["extracted"]
cve = datetime.fromisoformat(d3["datePublished"].replace("Z", "+00:00"))
check("E5 datePublished 2026-11-20T18:31:38Z, assigner mitre", d3["datePublished"].startswith("2026-11-20T18:31:38") and d3["assignerShortName"] == "mitre")
for d in RR:
    check(f"E5 unchanged at {d.name}", J(d / "derived" / "D3.json")["extracted"]["datePublished"] == d3["datePublished"])
check("D3 dateReserved one second before datePublished", d3["dateReserved_not_a_public_date"].startswith("2026-11-20T18:31:37"))
check("D3 no credit", d3["credits_count"] == 0)
d5 = J(R1 / "derived" / "D5.json")["extracted"]
check("E6 KEV dateAdded 2026-11-23, catalogue 2026.11.24, due 2026-11-26, ransomware Unknown",
      d5["dateAdded"] == "2026-11-23" and d5["catalogVersion"] == "2026.11.24" and d5["dueDate"] == "2026-11-26" and d5["knownRansomwareCampaignUse"] == "Unknown")
d4 = J(R1 / "derived" / "D4.json")["extracted"]
check("E7 NVD published 2026-11-20T19:18:51.670, no zone", d4["published"] == "2026-11-20T19:18:51.670")
check("E3 and E4 never read (no 200 for D2 or D6 in any log)",
      not any(e["status"] == 200 for d in [R1] + RR for e in logs(d) if e["id"] in ("D2", "D6")))

print("\n== 4. Derived intervals (description)")
mins = (cve - post).total_seconds() / 60
print(f"post to CVE datePublished: {mins:.2f} minutes")
check("61.4 minutes", round(mins, 1) == 61.4)
for a, b, n in [(date(2026, 9, 8), cve.date(), 73), (date(2026, 9, 8), date(2026, 11, 23), 76),
                (post.date(), date(2026, 11, 23), 3)]:
    check(f"{a} to {b}: {n} days", (b - a).days == n, str((b - a).days))
check("before 8 September: none found among dated events read (only E5)", cve > datetime(2026, 9, 8, tzinfo=timezone.utc))

print("\n== 5. Quotations in the record attributed to D1 or the derived files")
corpus = d1_all.replace("’", "'") + "\n" + "\n".join(
    (p.read_text(encoding="utf-8").replace("’", "'")) for p in (S / "data").rglob("*.json"))
qs = re.findall(r'"([^"]{6,})"', rec.split("\n# ", 1)[1])
skip = {"direct observation the publisher describes", "basis stated; not tested", "direct telemetry the publisher describes",
        "on their own", "the first Lighthouse has seen",
        # the record's own labels and headings, not quotations of a source
        "Claims by origin", "None found", "Sources and event definitions", "claimed without sufficient disclosed support",
        "supported by the stated evidence", "unchanged", "unknown",
        # wording quoted in the record's Corrections entry
        "at every read", "at every attempt", "All ten documents"}
for q in sorted(set(qs)):
    if q in skip:
        continue
    qq = q.replace("’", "'").replace("...", "…")
    parts = [p.strip() for p in q.replace("’", "'").split("...")]
    found = all(p in corpus for p in parts)
    check(f'quote found: "{q[:70]}"', found)
check('"on their own" is in the post title', "found a zero-day on their own" in d1[84])

print("\n== 6. Reviewer's own basis classes and statuses, compared with claims_basis.csv")
# Reviewer's independent judgement from D1 lines and derived files (made before opening claims_basis.csv's reasons).
mine = {
    "C1": ("agent-reported action or outcome; operator instruction or intent; publisher interpretation", "O1", "claimed without sufficient disclosed support"),
    "C2": ("agent-reported action or outcome; publisher interpretation", "O1", "claimed without sufficient disclosed support"),
    "C3": ("publisher interpretation", "O2", "supported by the stated evidence"),
    "C4": ("agent-reported action or outcome; publisher interpretation", "O1", "claimed without sufficient disclosed support"),
    "C5": ("publisher interpretation; operator instruction or intent", "O1;O2", "supported by the stated evidence"),
    "C6": ("operator instruction or intent; direct telemetry the publisher describes", "O1;O2", "supported by the stated evidence"),
    "C7a": ("publisher interpretation", "O2", "unknown"),
    "C7b": ("publisher interpretation; later independent corroboration", "O3", "supported by the stated evidence"),
    "C8": ("publisher interpretation", "O2", "unknown"),
}
def norm(s):
    while re.search(r"\([^()]*\)", s):  # drop parenthetical glosses, innermost first
        s = re.sub(r"\s*\([^()]*\)", "", s)
    return sorted(x.strip() for x in s.split(";"))
rows = {r["claim"]: r for r in csv.DictReader((S / "tables" / "claims_basis.csv").open(encoding="utf-8"))}
for c, (b, o, s) in mine.items():
    r = rows[c]
    check(f"{c} classes agree", norm(r["bases"]) == norm(b), r["bases"])
    check(f"{c} origins agree", sorted(re.findall(r"O\d", r["origin"])) == sorted(re.findall(r"O\d", o)), r["origin"])
    check(f"{c} status agrees", r["status"].split(" (")[0] == s, r["status"])
print("Note: C3 and C5 agree only under the record's rule for labelled assessments, a rule written after the reads"
      " were seen (post hoc); under a stricter reading that the stated bases are themselves unshown operator records,"
      " C5 could be 'claimed without sufficient disclosed support' and C3 'unknown'.")

print("\n== 7. Safety scan of the record, tables and review files")
pat = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b|ssrf|qdrant|log4|replication|sandbox|endpoint|parameter name|\.\./|payload", re.I)
targets = [S / "LH059.md"] + sorted((S / "tables").glob("*")) + [p for p in sorted((S / "review").glob("*")) if p.name != Path(__file__).name and p.suffix != ".out"]
for p in targets:
    txt = re.sub(r"\]\([^)]*\)", "]", p.read_text(encoding="utf-8"))  # repository links are not paths of the flaw
    hits = sorted({h.group(0).lower() for h in pat.finditer(txt)})
    # dotted numbers that are versions or catalogue ids are not addresses
    hits = [h for h in hits if not re.fullmatch(r"\d{4}\.\d{2}\.\d{2}", h)]
    check(f"no indicator or mechanism term in {p.relative_to(S)}", not hits, ", ".join(hits))

print(f"\n{fails} failed checks")
