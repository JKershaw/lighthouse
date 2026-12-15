#!/usr/bin/env python3
"""Mechanical drift audit of the built site against the repository (15 December 2026).

Run from the repository root after `cd site && npm run build`:

    python3 -I notes/site-architecture/drift-audit/audit.py > notes/site-architecture/drift-audit/audit.out

It reads only local files: site/_site (what readers see), schedule/due.csv,
studies/*/ and the hand-written surfaces. It changes nothing. Each check prints
the disagreements it finds as tab-separated lines: check, where, shown, expected.
A flag is a candidate for a person or agent to judge, not a verdict: a mention of
an older version can be deliberate history.
"""
import csv, html, os, re, sys
from datetime import date, datetime

ROOT = os.getcwd()
SITE = os.path.join(ROOT, "site", "_site")
MONTHS = {m: i for i, m in enumerate(
    "January February March April May June July August September October November December".split(), 1)}


def read(p):
    with open(os.path.join(ROOT, p), encoding="utf-8") as f:
        return f.read()


def text_of(page):
    raw = read(page)
    raw = re.sub(r"<(script|style)\b.*?</\1>", " ", raw, flags=re.S)
    return html.unescape(re.sub(r"<[^>]+>", " ", raw))


def human_date(s, year=None):
    m = re.search(r"(\d{1,2}) (%s)(?: (\d{4}))?" % "|".join(MONTHS), s)
    if not m:
        return None
    return date(int(m.group(3) or year or 2026), MONTHS[m.group(2)], int(m.group(1)))


def iso_date(s):
    m = re.match(r"(\d{4})-(\d{2})-(\d{2})", s or "")
    return date(*map(int, m.groups())) if m else None


rows = list(csv.DictReader(open(os.path.join(ROOT, "schedule/due.csv"), newline="")))
studies = sorted(d for d in os.listdir(os.path.join(ROOT, "studies")) if re.fullmatch(r"LH\d{3}", d))
out = []


def flag(check, where, shown, expected):
    out.append((check, where, str(shown), str(expected)))


# 1. A study page's "Latest read" against the newest observation the schedule records as done.
def newest_done_observe(sid):
    best = None
    for r in rows:
        if r["study"] == sid and r["kind"] == "observe" and r["status"] == "done":
            d = iso_date(r["updated"])
            if d and (best is None or d > best[0]):
                best = (d, r["id"])
    return best


for sid in studies:
    page = os.path.join("site/_site/studies", sid, "index.html")
    if not os.path.exists(os.path.join(ROOT, page)):
        continue
    t = text_of(page)
    m = re.search(r"Latest read, (\d{1,2} \w+ \d{4})", t)
    shown = human_date(m.group(1)) if m else None
    nd = newest_done_observe(sid)
    if nd and (shown is None or (nd[0] - shown).days > 1):
        flag("study-latest-read", f"/studies/{sid}/", shown or "none shown", f"{nd[0]} ({nd[1]})")


# 2. A record's current version and status, from its header.
def record_info(sid):
    p = os.path.join("studies", sid, f"{sid}.md")
    if not os.path.exists(os.path.join(ROOT, p)):
        return None
    head = "\n".join(read(p).splitlines()[:20])
    m = re.search(r"(?:^version:\s*\"?|\*\*Version:\*\*\s*)(\d+\.\d+)", head, re.M | re.I)
    released = bool(re.search(r"status:\s*released|Status: released|\breleased\b", head, re.I))
    return {"version": m.group(1) if m else None, "released": released, "path": p}


records = {s: record_info(s) for s in studies}
SURFACES = ["README.md", "programme.md", "site/this-week.md", "site/learned.md", "site/sections.md"] + \
    sorted("investigations/" + f for f in os.listdir(os.path.join(ROOT, "investigations")) if f.endswith(".md"))

ver_pat = re.compile(r"(?:record|version|interim|edition)(?: version)?\s+(\d+\.\d+)", re.I)
DAY = re.compile(r"\b\d{1,2} [A-Z][a-z]+ \d{4}\b")
for surf in SURFACES:
    dated = False
    for n, line in enumerate(read(surf).splitlines(), 1):
        # Dated checkpoints and dated notes are history (added 15 December 2026, after
        # the first run's five false flags in programme.md); they are not revised.
        if re.match(r"#{1,6} ", line):
            dated = bool(DAY.search(line))
        if dated or (re.match(r"(\*\*[^*]*|Dated note, )", line) and DAY.search(line[:80])):
            continue
        # Split the line into sentences, so a version is tied to the study named nearest to it.
        for sent in re.split(r"(?<=[.;])\s+(?=[A-Z\[(])", line):
            ids = set(re.findall(r"\b(LH\d{3})\b", sent))
            if len(ids) != 1:
                continue
            sid = ids.pop()
            info = records.get(sid)
            if not info or not info["version"]:
                continue
            cur = tuple(map(int, info["version"].split(".")))
            for v in ver_pat.findall(sent):
                vv = tuple(map(int, v.split(".")))
                if vv < cur and not re.search(r"\b(earlier|previous|was|replac|superseded|at commit|then)\b", sent, re.I):
                    flag("older-version-named", f"{surf}:{n}", f"{sid} {v}", f"current {info['version']}")
            # 3. Review and release wording is left to the page-by-page reading: record headers state
            # release in free text ("not released", "status: unreleased", "Status: released ..."),
            # so no mechanical test can read it reliably. That is itself a finding.


# 4. The investigation page's latest read against its member study pages' latest reads.
for inv in sorted(os.listdir(os.path.join(SITE, "investigations"))):
    page = os.path.join("site/_site/investigations", inv, "index.html")
    if not os.path.exists(os.path.join(ROOT, page)):
        continue
    t = text_of(page)
    for sid in sorted(set(re.findall(r"/studies/(LH\d{3})/", read(page)))):
        sp = os.path.join("site/_site/studies", sid, "index.html")
        if not os.path.exists(os.path.join(ROOT, sp)):
            continue
        m = re.search(r"Latest read, (\d{1,2} \w+ \d{4})", text_of(sp))
        study_shown = human_date(m.group(1)) if m else None
        nd = newest_done_observe(sid)
        if study_shown and nd and nd[0] > study_shown and (nd[0] - study_shown).days > 1:
            flag("inv-vs-study-latest", f"/investigations/{inv}/ vs /studies/{sid}/",
                 f"study page {study_shown}", f"schedule {nd[0]}")


# 5. The learned block's headlines against the pieces they retell ("path | headline | sentences").
# Fresh words are the block's rule, so a difference is listed for judgement, not counted as drift.
def piece_title(p):
    full = os.path.join(ROOT, p)
    if not os.path.exists(full):
        return None
    t = open(full, encoding="utf-8").read()
    m = re.search(r"^title:\s*\"?(.+?)\"?\s*$", t, re.M) or re.search(r"^# (.+)$", t, re.M)
    return m.group(1).strip() if m else None


# The learned block's headlines are fresh wording by design (site/learned.md); the first
# run's six flags were all at the pieces' certainty, so the check was dropped on 15 December 2026.

# 6. Study pages: the badge each study page shows against its record's header
# (reviewed when the reviewed version is the current one; rewritten 15 December 2026,
# when the template stopped badging every study page provisional).
def field(text, name):
    m = re.search(rf"^{name}:\s*(.*)$", text[:6000], re.M)
    return m.group(1).strip() if m else ""

for s_id in studies:
    if not os.path.exists(os.path.join(ROOT, f"studies/{s_id}/{s_id}.md")):
        continue
    t = read(f"studies/{s_id}/{s_id}.md")
    v = (re.match(r"\d+\.\d+", field(t, "version")) or [None])[0]
    rv = (re.match(r"\d+\.\d+", field(t, "reviewed")) or [None])[0]
    want = "reviewed" if v and rv == v else "provisional"
    page = read(f"site/_site/studies/{s_id}/index.html")
    m = re.search(r'class="status status-(\w+)"', page.split("<main", 1)[-1])
    shown = m.group(1) if m else "none"
    if shown != want:
        flag("study-badge", f"/studies/{s_id}/", shown, f"{want} (record {v}, reviewed {rv})")

print("check\twhere\tshown\texpected")
for r in out:
    print("\t".join(r))
counts = {}
for r in out:
    counts[r[0]] = counts.get(r[0], 0) + 1
print("\n# totals: " + ", ".join(f"{k} {v}" for k, v in sorted(counts.items())), file=sys.stderr)
