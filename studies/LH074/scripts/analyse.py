#!/usr/bin/env python3
"""LH074's measures and fixed reading (studies/LH074/brief.md), offline.

  python3 -I studies/LH074/scripts/analyse.py --read <n> [--repeat] [--json out.json]
  python3 -I studies/LH074/scripts/analyse.py --selftest     synthetic pages only

Age is counted to the page's own "Most recent update" date. A group's share is printed only once its
youngest report is 14 days past the day measured, so no unfinished group is summarised.
"""
import argparse
import collections
import gzip
import html
import json
import os
import random
import re
import sys
from datetime import date, datetime, timedelta

STUDY = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LAG = 14
GROUPS = {  # by report date, inclusive
    "old_first": (date(2025, 6, 1), date(2026, 9, 8)),    # "90 + 30", complete at read 1
    "old_all": (date(2025, 6, 1), date(2026, 11, 12)),    # "90 + 30"
    "full90": (date(2026, 11, 13), date(2027, 2, 1)),     # 81 days
    "full60": (date(2027, 2, 2), date(2027, 4, 23)),      # 81 days
}
DEADLINE = {"old_first": 90, "old_all": 90, "full90": 90, "full60": 60}
RANK = {"open": 0, "expired": 1, "closed": 2}
BASE = ["Project Zero Reference", "Reported to", "Product", "Date Reported"]
CLOSED = BASE + ["Date Fixed", "Fix time (Days)", "First Known User Device Protected"]
DUE = re.compile(r"^(?:\d+-day )?Deadline expires$")
NOT_FIXED = {"wai", "workingasintended", "wontfix"}  # letters only, lower case


def day(s):
    for f in ("%Y-%b-%d", "%Y-%m-%d"):
        try:
            return datetime.strptime(s.strip().title(), f).date()
        except ValueError:
            pass
    return None


def cells(row, tag):
    return [" ".join(html.unescape(re.sub(r"<[^>]+>", "", c)).split())
            for c in re.findall(r"(?s)<%s[^>]*>(.*?)</%s>" % (tag, tag), row)]


def updated(text):
    m = re.search(r"Most recent update:\s*([A-Z][a-z]+ \d{1,2}, \d{4})", re.sub(r"<[^>]+>", "", text))
    if not m:
        raise ValueError("no update date on the current page")
    return datetime.strptime(m.group(1), "%B %d, %Y").date()


def kind_of(head):
    if head == CLOSED:
        return "closed"
    if head == BASE:
        return "expired"
    if head[:4] == BASE and len(head) in (5, 6) and DUE.match(head[4]) and head[5:] in ([], ["Grace Period Requested?"]):
        return "open"
    raise ValueError("unknown table headings: %r" % head)


def parse(text, page="current"):
    """Rows of every table. Any heading, or set of tables, other than the known ones stops the analysis."""
    out, kinds = [], []
    for t in re.findall(r"(?s)<table.*?</table>", text):
        head = cells(t, "th")
        kind = kind_of(head)
        kinds.append(kind)
        for tr in re.findall(r"(?s)<tr[^>]*>(.*?)</tr>", t):
            c = cells(tr, "td")
            if not c:
                continue
            if len(c) != len(head):
                raise ValueError("a row has %d cells under %d headings" % (len(c), len(head)))
            r = dict(zip(head, c))
            rep, text_fixed = day(r["Date Reported"]), r.get("Date Fixed", "")
            fixed, state = day(text_fixed), kind
            if kind == "closed":
                state = ("fixed" if fixed else "not_a_fix"
                         if re.sub(r"[^a-z]", "", text_fixed.lower()) in NOT_FIXED else "unusable")
            if rep is None or not r[BASE[0]] or (fixed and fixed < rep):
                state = "unusable"
            out.append({"id": r[BASE[0]] or "blank-%s-%d" % (page, len(out)), "page": page,
                        "vendor": r["Reported to"], "product": r["Product"], "reported": rep, "fixed": fixed,
                        "state": state, "kind": kind, "closed_text": "" if fixed else text_fixed,
                        "due": day(r[head[4]]) if kind == "open" else None,
                        "protected": day(re.sub(r"\s*\([^)]*\)$", "", r.get("First Known User Device Protected", "")))})  # amendment 1
    if "closed" not in kinds or len(kinds) != len(set(kinds)):
        raise ValueError("unexpected set of tables: %r" % kinds)
    return out


def merge(rows):
    """One row per reference: the furthest state wins; duplicates are counted."""
    best, dup = {}, 0
    for r in rows:
        k = r["id"]
        dup += k in best
        if k not in best or RANK[r["kind"]] > RANK[best[k]["kind"]]:
            best[k] = r
    return best, dup


def days(r):
    return (r["fixed"] - r["reported"]).days if r["state"] == "fixed" else None


def usable(rows, keep_not_a_fix=False):
    return [r for r in rows if r["state"] != "unusable" and (keep_not_a_fix or r["state"] != "not_a_fix")]


def share(rows, limit, keep_not_a_fix=False):
    """(fixed within limit days, denominator)."""
    rows = usable(rows, keep_not_a_fix)
    return sum(days(r) is not None and days(r) <= limit for r in rows), len(rows)


def median_days(rows):
    """The day by which half were fixed; None if half never were."""
    d = sorted(days(r) if days(r) is not None else 10**6 for r in usable(rows))
    m = d[(len(d) - 1) // 2] if d else None
    return m if m is not None and m < 10**6 else None


def batches(rows, weekly=False):
    """By product and report date or, weekly (amendment 2), by calendar week of the report, Monday first."""
    b = collections.defaultdict(list)
    for r in rows:
        b[r["reported"].isocalendar()[:2] if weekly else (r["product"], r["reported"])].append(r)
    return list(b.values())


def compare(a, b, limit=60, keep=False, reps=10000, seed=74, weekly=False):
    """Mean over shared vendors of (share of b fixed by the limit) - (share of a)."""
    def by_vendor(rows):
        v = collections.defaultdict(list)
        for r in usable(rows, keep):
            v[r["vendor"]].append(r)
        return v
    va, vb = by_vendor(a), by_vendor(b)
    vendors = sorted(v for v in va if v in vb and min(len(batches(va[v], weekly)), len(batches(vb[v], weekly))) >= 3)
    if len(vendors) < 3:
        return {"vendors": vendors, "reading": "inconclusive: fewer than three shared vendors"}
    s = lambda rows: (lambda f, n: f / n)(*share(rows, limit, True))
    diff = {v: s(vb[v]) - s(va[v]) for v in vendors}
    est = sum(diff.values()) / len(diff)
    rng, boot = random.Random(seed), []
    ba, bb = {v: batches(va[v], weekly) for v in vendors}, {v: batches(vb[v], weekly) for v in vendors}
    draw = lambda bs: [r for x in rng.choices(bs, k=len(bs)) for r in x]
    for _ in range(reps):
        boot.append(sum(s(draw(bb[v])) - s(draw(ba[v])) for v in vendors) / len(vendors))
    boot.sort()
    lo, hi = boot[int(.025 * reps)], boot[int(.975 * reps) - 1]
    drop = [sum(diff[w] for w in vendors if w != v) / (len(vendors) - 1) for v in vendors]
    rose, fell = sum(d > 0 for d in diff.values()), sum(d < 0 for d in diff.values())
    if lo > 0 and rose > fell and min(drop) > 0:
        reading = "faster"
    elif hi < 0 and fell > rose and max(drop) < 0:
        reading = "slower"
    else:
        reading = "no clear change"
    return {"vendors": vendors, "by_vendor": diff, "estimate": est, "interval95": [lo, hi],
            "leave_one_out": [min(drop), max(drop)], "reading": reading}


def in_group(rows, g):
    lo, hi = GROUPS[g]
    return [r for r in rows if r["reported"] and lo <= r["reported"] <= hi]


def equal_follow_up(reads, g, limit=60):
    """Each report of group g as shown by the first read whose page date is limit + LAG days past its report
    date. reads: [(page date, {id: row})] in order. Returns (rows, references gone or never seen that late)."""
    first = {}
    for _, rows in reads:
        for r in in_group(rows.values(), g):
            first.setdefault(r["id"], r["reported"])
    out, gone = [], []
    for k, rep in first.items():
        later = [rows for asof, rows in reads if asof >= rep + timedelta(days=limit + LAG)]
        (out.append(later[0][k]) if later and k in later[0] else gone.append(k))
    return out, gone


def primary(reads):
    """The fixed rule, with its inconclusive conditions first."""
    last = reads[-1][1]
    undated = [r for r in last.values() if r["reported"] is None and r["page"] != "2025"]
    data, bad = {}, {}
    for g in ("full90", "full60"):
        rows, gone = equal_follow_up(reads, g)
        n = len(rows) + len(gone) + len(undated)
        data[g] = rows
        bad[g] = (sum(r["state"] == "unusable" for r in rows) + len(gone) + len(undated), n)
    res = compare(data["full90"], data["full60"])
    if any(n == 0 or b > n / 10 for b, n in bad.values()):
        res["reading"] = "inconclusive: more than one report in ten unusable or gone"
    ends = {g: in_group(last.values(), g) for g in data}
    google = {g: [r for r in rs if not r["vendor"].lower().startswith("google")] for g, rs in data.items()}
    nearby = {}  # amendment 1: description only; the reading above is the only primary one
    for limit in (55, 65):
        if reads[-1][0] < GROUPS["full60"][1] + timedelta(days=limit + LAG):
            nearby[str(limit)] = "group not yet of age"
            continue
        near = {g: equal_follow_up(reads, g, limit)[0] for g in data}
        nearby[str(limit)] = compare(near["full90"], near["full60"], limit=limit)
    return {"primary": res, "unusable_or_gone": bad, "description_at_other_days": nearby,
            "description_by_week": compare(data["full90"], data["full60"], weekly=True),
            "further": {"not_a_fix_kept_as_unfixed": compare(data["full90"], data["full60"], keep=True),
                        "without_google": compare(google["full90"], google["full60"]),
                        "as_the_last_read_shows": compare(ends["full90"], ends["full60"])}}


def changes(reads):
    """Rows gone or with a changed report or fix date since the read before; how long after its fix date a
    report first shows as fixed, for those seen unfixed in an earlier read."""
    out = {}
    if len(reads) > 1:
        old, new = reads[-2][1], reads[-1][1]
        out = {"new": len(new.keys() - old.keys()), "gone": sorted(old.keys() - new.keys()),
               "report_date_changed": sum(old[k]["reported"] != new[k]["reported"] for k in old.keys() & new.keys()),
               "fix_date_changed": sum(old[k]["fixed"] is not None and old[k]["fixed"] != new[k]["fixed"]
                                       for k in old.keys() & new.keys())}
    gaps = []
    for (_, a), (asof, b) in zip(reads, reads[1:]):
        gaps += [(asof - b[k]["fixed"]).days for k in a.keys() & b.keys() if b[k]["fixed"] and not a[k]["fixed"]]
    out["days_from_fix_to_first_seen"] = {"n": len(gaps), "largest": max(gaps, default=None)}
    return out


def report(reads):
    """reads: [(page date, merged rows)] in order, the last being the one reported."""
    asof, last = reads[-1]
    rows = list(last.values())
    out = {"page_updated": str(asof), "references": len(rows),
           "unusable": sum(r["state"] == "unusable" for r in rows),
           "closed_text_without_a_date": dict(collections.Counter(
               r["closed_text"] for r in rows if r["kind"] == "closed" and not r["fixed"])),
           "deadline_days_shown": dict(collections.Counter(
               str((r["due"] - r["reported"]).days) for r in rows if r["due"] and r["reported"])),
           "reports_by_month": dict(sorted(collections.Counter(
               r["reported"].strftime("%Y-%m") for r in rows if r["reported"]).items())),
           "changes": changes(reads), "groups": {}}
    for g, (_, end) in GROUPS.items():
        rs, age = in_group(rows, g), (asof - end).days
        e = {"reports": len(rs) if age > 0 else "window not closed"}
        if age >= 60 + LAG:
            e["not_a_fix"] = sum(r["state"] == "not_a_fix" for r in rs)
            e["fixed_by_60"] = share(rs, 60)
            e["fixed_by_60_not_a_fix_kept"] = share(rs, 60, True)
        if age >= DEADLINE[g] + LAG:
            e["fixed_by_own_deadline"] = share(rs, DEADLINE[g])
        if age >= 90 + LAG:
            e["fixed_by_90"] = share(rs, 90)
            e["median_days"] = median_days(rs)
            e["by_vendor_60_90"] = {v: [share([r for r in rs if r["vendor"] == v], d) for d in (60, 90)]
                                    for v in sorted({r["vendor"] for r in rs})}
            e["fix_to_first_device_days"] = sorted((r["protected"] - r["fixed"]).days for r in rs
                                                   if r["state"] == "fixed" and r["protected"])
        out["groups"][g] = e
    if (asof - GROUPS["full60"][1]).days >= 60 + LAG:
        out.update(primary(reads))
    return out


def page_html(rows):
    """A synthetic page: rows are (kind, id, vendor, product, reported, ...)."""
    heads = {"open": BASE + ["90-day Deadline expires"], "closed": CLOSED, "expired": BASE}
    return "".join("<table><thead><tr>%s</tr></thead><tbody>%s</tbody></table>" % (
        "".join("<th>%s</th>" % h for h in heads[k]),
        "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % c for c in r[1:]) for r in rows if r[0] == k))
        for k in heads)


def selftest():
    def synth(shift, vendors="ABCD", ceiling=""):
        rows, i = [], 0
        for v in vendors + ceiling:
            for g, step in (("full90", 0), ("full60", shift)):
                for k in range(8):
                    i += 1
                    rep = GROUPS[g][0] + timedelta(days=5 * k)
                    fx = rep + timedelta(days=10 if v in ceiling else (50 if k % 4 == 0 else 80) - step)
                    rows.append(("closed", "PZ-%d" % i, v, "p", rep.strftime("%Y-%b-%d").upper(), str(fx), "", ""))
        return rows

    def shown(rows, asof):
        """The page as it stood on a day: later fixes still open, later reports absent."""
        out = []
        for r in rows:
            if r[0] == "closed" and day(r[4]) and day(r[4]) > asof:
                continue
            if r[0] == "closed" and day(r[5]) and day(r[5]) > asof:
                r = ("open",) + r[1:5] + (str(day(r[4]) + timedelta(days=90)),)
            out.append(r)
        return asof, merge(parse(page_html(out)))[0]
    dates = [date(2027, 1, 19) + timedelta(days=14 * k) for k in range(14)]
    run = lambda rows: report([shown(rows, d) for d in dates])
    reading = lambda rows: run(rows)["primary"]["reading"]
    assert reading(synth(30)) == "faster"
    assert reading(synth(30, "ABC", "DEF")) == "faster"  # vendors already at 100 per cent don't count against it
    assert reading(synth(0)) == "no clear change"
    assert reading(synth(-30)) == "slower"
    assert reading(synth(30, "AB")).startswith("inconclusive: fewer")
    half = [r[:5] + ("Dec 1, 2026",) + r[6:] if k % 4 == 0 else r for k, r in enumerate(synth(30))]
    assert reading(half).startswith("inconclusive: more")
    undated = [("expired", "U%d" % k, "A", "p", "") for k in range(9)]
    assert reading(synth(30) + undated).startswith("inconclusive: more")
    # a fix entered late, with an earlier date, helps neither window at equal follow-up
    reads = [shown(synth(0), d) for d in dates]
    late = {k: dict(r) for k, r in reads[-1][1].items()}
    for r in in_group(late.values(), "full90"):
        r["fixed"] = r["reported"] + timedelta(days=5)
    res = report(reads[:-1] + [(dates[-1], late)])
    assert res["primary"]["estimate"] == 0 and res["further"]["as_the_last_read_shows"]["estimate"] < 0
    assert res["changes"]["fix_date_changed"] == 32
    gone = dict(reads[5][1])
    dropped = [k for k in list(gone)[:3]]
    for k in dropped:
        del gone[k]
    assert set(changes([reads[4], (dates[5], gone)])["gone"]) == set(dropped)
    extra = [("open", "PZ-1", "A", "p", "2026-NOV-13", "2027-FEB-11"), ("expired", "X1", "A", "p", "2025-07-01"),
             ("closed", "X2", "A", "p", "2025-07-01", "WontFix", "", ""), ("expired", "X3", "A", "p", "")]
    rows, dup = merge(parse(page_html(synth(0) + extra)))
    r = report([(dates[-1], rows)])
    assert dup == 1 and r["unusable"] == 1 and r["closed_text_without_a_date"] == {"WontFix": 1}
    assert r["groups"]["old_all"]["fixed_by_90"] == (0, 1) and r["groups"]["old_all"]["median_days"] is None
    noted = parse(page_html([("closed", "N1", "A", "p", "2025-07-01", "2025-07-02", "", "2025-07-05 (a phone)")]))
    assert noted[0]["protected"] == date(2025, 7, 5) and noted[0]["fixed"] == date(2025, 7, 2)
    near = run(synth(30))["description_at_other_days"]
    assert near["55"]["reading"] == "faster" and near["65"]["reading"] == "faster"
    assert run(synth(30))["description_by_week"]["reading"] == "faster"
    two = [dict(vendor="A", product=p, reported=date(2026, 8, d)) for p, d in (("p", 25), ("q", 27), ("p", 31))]
    assert (len(batches(two)), len(batches(two, True))) == (3, 2)
    young = [shown(synth(30), d) for d in dates if d <= date(2027, 6, 22)] + [shown(synth(30), date(2027, 7, 7))]
    assert report(young)["description_at_other_days"]["65"] == "group not yet of age"
    early = report([(date(2026, 12, 22), rows)])["groups"]
    assert "fixed_by_60" not in early["full90"] and "fixed_by_90" in early["old_first"]
    good = page_html(synth(0))
    for broken in ("", "<table><tr><th>Other</th></tr></table>", good.replace("Date Fixed", "Fixed on")):
        try:
            parse(broken)
        except ValueError:
            continue
        raise SystemExit("layout change not caught")
    assert updated("<p>Most recent update: <b>December 22, 2026</b></p>") == date(2026, 12, 22)
    print("selftest passed")


def load(label, log):
    """(page date, merged rows, duplicates) of one read, or None if any of its pages is missing."""
    pages = [x for x in log if x["read"] == label]
    if not pages or any(x.get("body_kept") != "yes" for x in pages):
        return None
    rows, asof = [], None
    for x in pages:
        with gzip.open(os.path.join(STUDY, "data", label, x["page"] + ".html.gz"), "rt") as f:
            text = f.read()
        if x["page"] == "current":
            asof = updated(text)
        rows += parse(text, x["page"])
    best, dup = merge(rows)
    return asof, best, dup


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--read", type=int)
    ap.add_argument("--repeat", action="store_true", help="read 15's one repeat")
    ap.add_argument("--json")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    if not a.read:
        ap.error("--read or --selftest is needed")
    log = [json.loads(x) for x in open(os.path.join(STUDY, "fetchlog.jsonl"))]
    labels = ["read-%02d" % n for n in range(1, a.read + 1)] + (["read-15-repeat"] if a.repeat else [])
    got = {label: load(label, log) for label in labels}
    if got[labels[-1]] is None:
        sys.exit("%s is a missing read; nothing is computed from it" % labels[-1])
    res = report([(g[0], g[1]) for g in got.values() if g])
    res = {"read": labels[-1], "missing_reads": [k for k, g in got.items() if g is None],
           "duplicate_references": got[labels[-1]][2], **res}
    text = json.dumps(res, indent=1)
    if a.json:
        with open(a.json, "w") as f:
            f.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
