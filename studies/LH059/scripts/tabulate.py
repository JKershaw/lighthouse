"""LH059 tabulator: rebuilds the claim table and the event table of record 0.1
from the retained reads, under studies/LH059/brief.md, protocol 0.1, as written.

Run from the repository root:  python3 -I studies/LH059/scripts/tabulate.py
Reads only studies/LH059/data/read-*/ (fetch logs, derived JSON, read 1's
retained D1 text and gzipped page) and the hand-kept judgement file
studies/LH059/tables/claims_basis.csv. Makes no network request and runs
nothing from data/. Writes studies/LH059/tables/claims.csv, events.csv,
rereads.csv, tables.json and tabulate.out (this script's stdout).

What is rebuilt automatically: every date and status in the event table, the
before-8-September check, the day counts, the reread comparison, and, for each
claim, whether every quoted phrase is on the cited line of read 1's retained
text and whether that line was compared word by word at the rereads. What is
not: each claim's basis classes, origin and status, which are judgements from
the text, kept by hand in claims_basis.csv with the line of D1.txt they rest on.
"""
import csv
import gzip
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

STUDY = Path(__file__).resolve().parents[1]
DATA = STUDY / "data"
TABLES = STUDY / "tables"
R1 = DATA / "read-2026-11-25T1415Z"
REREADS = [DATA / "read-2026-12-08T1412Z", DATA / "read-2026-12-15T1411Z"]
CUTOFF = datetime(2026, 9, 8, tzinfo=timezone.utc)  # brief: "before 8 September 2026"

lines_out = []


def out(s=""):
    lines_out.append(s)


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def jload(p):
    return json.loads(p.read_text(encoding="utf-8"))


def log(read_dir):
    return [json.loads(l) for l in (read_dir / "fetch_log.jsonl").read_text().splitlines() if l.strip()]


def iso(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00"))


# ---------------------------------------------------------------- inputs
out("LH059 tabulator, record 0.1")
out("== Inputs (SHA-256)")
inputs = sorted(p for p in DATA.rglob("*") if p.is_file())
inputs += [STUDY / "brief.md", TABLES / "claims_basis.csv"]
for p in inputs:
    out(f"{sha(p)}  {p.relative_to(STUDY)}")

# ---------------------------------------------------------------- D1 text
d1_raw = (R1 / "D1.txt").read_text(encoding="utf-8").splitlines()
nonblank_to_raw = [i + 1 for i, l in enumerate(d1_raw) if l.strip()]
html = gzip.decompress((R1 / "D1.html.gz").read_bytes()).decode("utf-8", "replace")


def meta(prop):
    m = re.search(r'<meta property="%s" content="([^"]+)"' % re.escape(prop), html)
    return m.group(1) if m else "not stated"


def section(start, end):
    """Raw lines between two headings of the post (1-based, exclusive)."""
    s = next(i for i, l in enumerate(d1_raw) if l.strip() == start)
    e = next(i for i, l in enumerate(d1_raw) if l.strip() == end)
    return d1_raw[s + 1:e]


MONTHS = r"(?:January|February|March|April|May|June|July|August|September|October|November|December|JAN|FEB|MAR|APR|MAY|JUN|JUL|AUG|SEP|OCT|NOV|DEC)"
DATE_RE = re.compile(MONTHS + r"\s+(?:of\s+)?\d{1,4}(?:,\s*\d{4})?|\d{1,2}\s+" + MONTHS + r"\s+\d{4}")

# ---------------------------------------------------------------- rereads
out()
out("== Reread comparison (brief, Rereads)")
r1log = {e["id"]: e for e in log(R1) if e["id"] == "D1"}
reread_rows = []
uncompared_raw = set()
rows_d3 = []
for rd in [R1] + REREADS:
    lg = log(rd)
    for e in lg:
        if e["id"] in ("D1", "D2", "D3"):
            row = {"read": rd.name, "doc": e["id"], "url": e["requested_url"], "started_utc": e["started"],
                   "status": e["status"], "bytes": e["received_bytes"], "sha256_received": e["received_sha256"],
                   "access": e["access"]}
            if e["id"] == "D1":
                if rd == R1:
                    row["published"] = meta("article:published_time")
                    row["modified"] = meta("article:modified_time")
                    row["comparison"] = "earliest retained version"
                else:
                    dj = jload(rd / "derived" / "D1.json")["extracted"]
                    row["published"] = dj["page_dates"]["article:published_time"]
                    row["modified"] = dj["page_dates"]["article:modified_time"]
                    idx = dj["lines_only_in_this_read"]["indexes"]
                    raw = [nonblank_to_raw[i] for i in idx]
                    uncompared_raw.update(raw)
                    withheld = all("[detail withheld by Lighthouse]" in d1_raw[r - 1] for r in raw)
                    same_dates = (row["published"] == meta("article:published_time")
                                  and row["modified"] == meta("article:modified_time"))
                    row["comparison"] = (
                        f"nonblank lines {dj['nonblank_lines']['this_read']} vs {dj['nonblank_lines']['read1_retained_text']}; "
                        f"differing lines at D1.txt lines {raw} "
                        f"({'all carry a hand-withheld passage' if withheld else 'NOT all withheld lines'}); "
                        f"page dates {'unchanged' if same_dates else 'CHANGED'}; "
                        f"bytes {'differ' if e['received_sha256'] != r1log['D1']['received_sha256'] else 'identical'} from read 1")
            elif e["id"] == "D3":
                dj = jload(rd / "derived" / "D3.json")["extracted"]
                row["published"] = dj["datePublished"]
                row["modified"] = dj["dateUpdated"]
                rows_d3.append(e["received_sha256"])
                row["comparison"] = ("earliest version" if rd == R1 else
                                     "byte-identical to read 1" if e["received_sha256"] == rows_d3[0] else "bytes differ from read 1")
            else:
                row["published"] = row["modified"] = "unavailable"
                row["comparison"] = f"HTTP {e['status']}; unavailable, E3 unread"
            reread_rows.append(row)
for r in reread_rows:
    out(f"{r['read']}  {r['doc']}  {r['started_utc']}  HTTP {r['status']}  {r['bytes']} bytes  "
        f"sha256 {r['sha256_received'][:12]}...  published {r['published']}  modified {r['modified']}  | {r['comparison']}")

# ---------------------------------------------------------------- claims
out()
out("== Claim table (bases, origin and status are hand judgements from claims_basis.csv)")
claims = list(csv.DictReader((TABLES / "claims_basis.csv").open(encoding="utf-8")))
claim_rows = []
for c in claims:
    cited = [int(x) for x in c["d1_line"].split(";")]
    text = " ".join(d1_raw[i - 1] for i in cited)
    quotes = [q.strip() for q in c["quotes"].split("|")]
    missing = [q for q in quotes if q not in text]
    in_uncompared = sorted(set(cited) & uncompared_raw)
    if in_uncompared:
        reread = (f"unchanged outside D1.txt lines {in_uncompared}, which carry hand-withheld passages "
                  f"and were not compared word by word at either reread")
    else:
        reread = "unchanged at both rereads (cited lines identical)"
    row = dict(c)
    row["quotes_verified"] = "all on cited lines" if not missing else "MISSING: " + " | ".join(missing)
    row["reread_8_and_15_december"] = reread
    claim_rows.append(row)
    out(f"{c['claim']:8} status: {c['status']}")
    out(f"         bases: {c['bases']}")
    out(f"         origin: {c['origin']}; independent corroboration: {c['independent_corroboration']}")
    out(f"         quotes ({len(quotes)}): {row['quotes_verified']}; lines {cited}")
    out(f"         rereads: {reread}")

origins = {}
for c in claims:
    for o in re.findall(r"O\d", c["origin"]):
        origins.setdefault(o, []).append(c["claim"])
out()
out("Claims by origin (brief, Dependence: one origin per exposed instance or record set):")
for o in sorted(origins):
    out(f"  {o}: {', '.join(origins[o])}")
fixed = [c for c in claims if re.match(r"C\d", c["claim"])]
indep = [c["claim"] for c in fixed if c["independent_corroboration"].startswith("yes")]
out(f"Fixed-list claims (C1 to C8, C7 in two parts): {len(fixed)}; with any independent corroboration: {len(indep)} {indep}")
by_status = {}
for c in fixed:
    by_status.setdefault(c["status"].split(" (")[0], []).append(c["claim"])
for s, cs in by_status.items():
    out(f"  {s}: {', '.join(cs)}")

# ---------------------------------------------------------------- events
out()
out("== Event table (brief, Events, defined before reading)")
ev = []


def add(event, item, value, source, read_utc, note=""):
    ev.append({"event": event, "item": item, "value": value, "source": source, "read_utc": read_utc, "note": note})


d1_read = r1log["D1"]["started"]
full = "\n".join(d1_raw)
m = re.search(r"beginning (September \d+, 2026)", full)
add("E1", "campaign start", "2026-09-08" if m and m.group(1) == "September 8, 2026" else "not stated", "D1", d1_read,
    "an approximately 48-hour period beginning September 8, 2026 (line %d)" % (next(i + 1 for i, l in enumerate(d1_raw) if "beginning September 8, 2026" in l)))
m = re.search(r"On (September \d+, 2026), Amazon Threat Intelligence identified", full)
add("E1", "Amazon's discovery of the exposed instance", "2026-09-10" if m and m.group(1) == "September 10, 2026" else "not stated", "D1", d1_read,
    "line %d" % next(i + 1 for i, l in enumerate(d1_raw) if "identified a server" in l))
zd = section("## Zero-day discovery", "## Subsequent use") + section("## Subsequent use", "## Attribution")
add("E1", "date of the operation against the medical-imaging application", "not stated" if not any(DATE_RE.search(l) for l in zd) else "DATE FOUND, check", "D1", d1_read,
    "no date in the sections Zero-day discovery and Subsequent use; the indicator list's records are dated September 8 to 10, 2026, which is not a date for this operation and is not used")
act = section("## Actions taken by AWS", "## Adoption is growing")
add("E1", "Amazon's notification of the maintainers", "not stated" if not any(DATE_RE.search(l) for l in act) else "DATE FOUND, check", "D1", d1_read,
    "no date in the section Actions taken by AWS")
for rd in [R1] + REREADS:
    r = next(x for x in reread_rows if x["read"] == rd.name and x["doc"] == "D1")
    add("E2", "Amazon's post published / modified", f"{r['published']} / {r['modified']}", "D1", r["started_utc"],
        "article:published_time and article:modified_time")
for rd in [R1] + REREADS:
    for e in log(rd):
        if e["id"] == "D2":
            add("E3", "advisory published and modified", "unavailable", "D2", e["started"], f"HTTP {e['status']} at {e['requested_url'].split('/')[2]}")
for e in log(R1):
    if e["id"] == "D6":
        add("E4", "fix release published (0.8.6, the first unaffected version the CVE record and NVD give)", "unavailable", "D6", e["started"],
            f"HTTP {e['status']} at {e['requested_url'].split('/')[2]}; the relayed 22 November date stays relayed")
d3_dates = []
for rd in [R1] + REREADS:
    d = jload(rd / "derived" / "D3.json")
    d3_dates.append(d["extracted"]["datePublished"])
    add("E5", "CVE datePublished", d["extracted"]["datePublished"], "D3", d["read_utc"],
        f"assigner {d['extracted']['assignerShortName']}; dateUpdated {d['extracted']['dateUpdated']}; dateReserved is not a public date and is not an event")
d5 = jload(R1 / "derived" / "D5.json")
add("E6", "KEV dateAdded", d5["extracted"]["dateAdded"], "D5", d5["read_utc"],
    f"catalogue {d5['extracted']['catalogVersion']}; notes cite the project's advisory, a pull request and NVD and state no basis of CISA's own; known ransomware use {d5['extracted']['knownRansomwareCampaignUse']}")
d4 = jload(R1 / "derived" / "D4.json")
add("E7", "NVD published", d4["extracted"]["published"] + " (no zone in the record)", "D4", d4["read_utc"],
    f"lastModified {d4['extracted']['lastModified']}; vulnStatus {d4['extracted']['vulnStatus']}; NVD's date, not the CVE's publication")
for e in ev:
    out(f"{e['event']:3} {e['item']}: {e['value']}  [{e['source']}, read {e['read_utc']}]  {e['note']}")

# before 8 September: E3, E4, E5 or a release note read under D6
out()
out("== Before 8 September 2026 (E3, E4, E5, or a release note read under D6)")
dated = [(e["event"], e["value"]) for e in ev if e["event"] in ("E3", "E4", "E5") and e["value"] not in ("unavailable", "not stated")]
earlier = [(k, v) for k, v in dated if iso(v) < CUTOFF]
unread = sorted({e["event"] for e in ev if e["event"] in ("E3", "E4") and e["value"] == "unavailable"})
before = "found" if earlier else "none found"
out(f"Dated events read: {sorted(set(dated))}")
out(f"Any dated before 2026-09-08: {before}; not read: {unread} (and no release note read under D6)")
out(f"Result: {before} among what was read; incomplete, since {', '.join(unread)} were never read")

# day counts, description only, each naming both events
out()
out("== Day counts (description only; each names both events)")
start = datetime(2026, 9, 8, tzinfo=timezone.utc)
found = datetime(2026, 9, 10, tzinfo=timezone.utc)
post = iso(meta("article:published_time"))
cve = iso(d3_dates[0])
kev = datetime.fromisoformat(d5["extracted"]["dateAdded"]).replace(tzinfo=timezone.utc)
counts = {
    "E1 campaign start (8 Sep) to E5 CVE datePublished, calendar days": (cve.date() - start.date()).days,
    "E1 campaign start (8 Sep) to E6 KEV dateAdded, calendar days": (kev.date() - start.date()).days,
    "E1 discovery of instance (10 Sep) to E2 post published, calendar days": (post.astimezone(timezone.utc).date() - found.date()).days,
    "E2 post published to E5 CVE datePublished, minutes": round((cve - post).total_seconds() / 60, 1),
    "E2 post published (UTC day) to E6 KEV dateAdded, calendar days": (kev.date() - post.astimezone(timezone.utc).date()).days,
}
for k, v in counts.items():
    out(f"{k}: {v}")
out(f"E2 post published in UTC: {post.astimezone(timezone.utc).isoformat()}")
out("E7 NVD published carries no zone, so no interval to it is computed.")

# ---------------------------------------------------------------- write
TABLES.mkdir(exist_ok=True)
cf = ["claim", "part", "d1_line", "quotes", "quotes_verified", "bases", "origin", "independent_corroboration",
      "status", "reason", "reread_8_and_15_december"]
with (TABLES / "claims.csv").open("w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=cf)
    w.writeheader()
    w.writerows(claim_rows)
with (TABLES / "events.csv").open("w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["event", "item", "value", "source", "read_utc", "note"])
    w.writeheader()
    w.writerows(ev)
with (TABLES / "rereads.csv").open("w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["read", "doc", "url", "started_utc", "access", "status", "bytes",
                                      "sha256_received", "published", "modified", "comparison"])
    w.writeheader()
    w.writerows(reread_rows)
(TABLES / "tables.json").write_text(json.dumps({
    "claims": claim_rows, "origins": origins, "events": ev, "rereads": reread_rows,
    "before_8_september": {"result": before, "dated_events_read": sorted(set(dated)), "not_read": unread},
    "day_counts": counts}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
out()
out("Wrote tables/claims.csv, events.csv, rereads.csv, tables.json, tabulate.out")
text = "\n".join(lines_out) + "\n"
(TABLES / "tabulate.out").write_text(text, encoding="utf-8")
print(text, end="")
