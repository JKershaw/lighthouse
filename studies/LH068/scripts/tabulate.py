"""LH068 tabulator (protocol 0.1). Offline: reads only retained polls; fetches nothing.

    python3 -I studies/LH068/scripts/tabulate.py [--data DIR] [--out DIR] [--asof LABEL] [--now ISO]

Written 8 December 2026 (row LH068-tabulator) before any poll was taken, to implement the
brief's trigger, membership, structure poll, cross-poll publisher linkage, both views, the
60-second count, b', the (b) measures and the outcome meanings without change. Dry-run only on
synthetic data (scripts/synth.py); never on LH041's data as a result.

Inputs: DIR/<label>/{meta.json, qualifying.csv, npm-extract.jsonl.gz} as collect.py writes them
(default DIR = studies/LH068/data). Polls after --asof are ignored (default: the latest).
Outputs (default OUT = studies/LH068/tables/<asof>): polls.csv, waves.csv, groups.csv,
classes.csv, summary.json; and a plain-text report on stdout. No package name is printed or
written anywhere, so none can stand beside a code; publisher classes are numbered afresh (C001,
...) and the polls' codes are not printed either.

Implementation readings (where the brief leaves a mechanical detail open; none changes a measure):
 R1 Records. A qualifying record's fields are taken from the as-of poll. A record seen at an
    earlier poll but absent from the as-of poll's qualifying.csv (withdrawn, or no longer
    qualifying) is reported and not counted. A record whose only rows have an empty package
    counts as a record, not a package.
 R2 Trigger. Candidate trigger times are the qualifying records' `published` times in order; the
    count is of distinct non-empty packages with a qualifying record published in (t - 72 h, t].
    A later wave is sought, and its members drawn, only among records published strictly after
    the earlier wave's membership close, so no record is a member of two waves. Membership is
    cut at the brief's END (2027-03-31T23:59:59Z).
 R3 Versions. A malicious version is a distinct (package, version) listed in a member record;
    two records listing the same version count it once.
 R4 Registry time. A version's registry time is the first non-empty `time` entry seen for it at
    any retained poll (npm keeps it after removal; LH041).
 R5 Activity. A package is active at a poll if one of its qualifying records (as listed at that
    poll) was published within 21 days before the poll's start, as collect.py selects. A poll is
    "on or after the membership close" when its start is.
 R6 Maintainers. Maintainers are known for a package at the structure poll if its packument
    answered 200 there, lists at least one maintainer code, and is not a placeholder.
 R7 Publisher observation. A version's publisher is observed at a poll if its document survives
    there with a publisher code. Its "publisher is a current maintainer" and "trusted publisher"
    values are taken from the first poll that observed its publisher; "attestation" is true if any
    poll that saw its document found one.
 R8 Linkage. Nodes are (poll, publisher code). Two nodes join when the same (package, version)
    shows those codes at their polls, over every qualifying record's versions read, not only the
    wave's. A class is a connected set of nodes. Within one poll a code already names one account.
 R9 Groups for (b). A class "published in" a group if it published a registry-dated in-window
    malicious version of a package in that group (post hoc view; the version is in the group's
    timing). Versions whose document names a trusted publisher (at the observing poll) are left
    out of span detection and reported apart; they still count as observed publishers for the
    readability rule and the "weak" base.
 R5b The structure poll is provisional until a later retained poll exists (for a fallback, until a
    poll on or after the close exists); only a final one counts toward the stop.
    (Residual, from the brief's rule: a new qualifying record for a member's package after a final
    structure poll could make a later poll qualify again; the record would say so.)
 R7b Latency and "document at first read" use, for each version, the first poll that read its
    package (200, parsed) with that version in its record set. A 200 that failed to parse is not a read.
 R10 Missed polls. One poll is scheduled a day from 2026-12-09 to 2027-03-31. A day in the wave's
    membership span (and not after the as-of date) with no retained poll whose outcome is "poll
    retained" is a missed poll.
 R11 Post hoc package list. As LH041's post hoc branch: a member record stays in the post hoc view
    only if it gives a range or a version with no registry time or an in-window one; the post hoc
    readings use that view's packages as their denominator (and b''s base). Choice 4's size test
    uses the wave's full npm package count.
 R12 Classes. The (b) outcome uses classes on registry-dated in-window versions (the post hoc
    groups' versions); the class count over all the wave's versions with an observed publisher not
    naming a trusted publisher is reported beside it. The attestation share's base is versions whose
    document was seen at some poll (unknown is not no). versions_not_enumerated_records counts member
    records with no enumerated version (ranges only, or none). The anchor is the earliest `published` time in
    the trigger span among all qualifying rows, including any with no package, as the brief words it.
Changes after the fresh check of 8 December 2026 (notes/LH068-tabulator-check-2026-12-08.md): M1 to
M5 resolved as R5b, R7b, R9, R11 and R12; suggestions S1, S3 to S6 taken; S2 stated in R12; S7 not taken.
"""
import argparse, collections, csv, gzip, json, os, statistics, sys
from datetime import datetime, timedelta, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data")
CUT = "2026-12-08T15:00:00Z"
END = "2027-03-31T23:59:59Z"
FIRST_POLL_DAY = "2026-12-09"
LAST_POLL_DAY = "2027-03-31"
TRIGGER_PACKAGES = 10
TRIGGER_SPAN = timedelta(hours=72)
BEFORE = timedelta(days=3)
AFTER = timedelta(days=14)
ACTIVE = timedelta(days=21)
BPRIME_SHARE = 0.10
NEAR = 60  # seconds, choice 3
# LH041 record 1.1, for the choice-3 report beside each wave (brief, "What the writer already knows")
LH041_CHOICE3 = ("LH041 (post hoc view): Shai-Hulud 2.0 14 of 87 later groups within 60 s of the previous, "
                 "ChainDrop 2 of 12; W01, W06, W07, W08 none (brief's view: 13 and 1)")


def ts(s):
    if not s:
        return None
    s = s.strip().replace("Z", "+00:00")
    if "." in s:
        head, tail = s.split(".", 1)
        tz = ""
        for sep in ("+", "-"):
            if sep in tail:
                tz = tail[tail.index(sep):]
                break
        s = head + tz
    try:
        t = datetime.fromisoformat(s)
    except ValueError:
        return None
    return t if t.tzinfo else t.replace(tzinfo=timezone.utc)


def iso(d):
    return d.strftime("%Y-%m-%dT%H:%M:%SZ") if d else ""


def hours(a, b):
    return round((b - a).total_seconds() / 3600, 2) if a and b else ""


def frac(n, d):
    return round(n / d, 3) if d else ""


class UF:
    def __init__(self):
        self.p = {}

    def f(self, x):
        self.p.setdefault(x, x)
        while self.p[x] != x:
            self.p[x] = self.p[self.p[x]]
            x = self.p[x]
        return x

    def u(self, a, b):
        a, b = self.f(a), self.f(b)
        if a != b:
            self.p[max(a, b)] = min(a, b)


# ---------------------------------------------------------------- loading

def load_polls(data, asof):
    polls = []
    for label in sorted(os.listdir(data)):
        d = os.path.join(data, label)
        mp = os.path.join(d, "meta.json")
        if not os.path.isfile(mp) or (asof and label > asof):
            continue
        meta = json.load(open(mp))
        p = {"label": label, "meta": meta, "started": ts(meta.get("started")),
             "ok": meta.get("outcome") == "poll retained", "records": [], "extract": {}}
        qp = os.path.join(d, "qualifying.csv")
        if p["ok"] and os.path.isfile(qp):
            for r in csv.DictReader(open(qp, newline="")):
                r["versions"] = [v for v in r["versions"].split(";") if v]
                r["pub"] = ts(r["published"])
                p["records"].append(r)
        ep = os.path.join(d, "npm-extract.jsonl.gz")
        if p["ok"] and os.path.isfile(ep):
            with gzip.open(ep, "rt") as f:
                for line in f:
                    e = json.loads(line)
                    p["extract"][e["package"]] = e
        polls.append(p)
    return polls


# ---------------------------------------------------------------- waves (OSV clock only)

def find_waves(records, end):
    """records: list of dicts with pub, package, id. Returns waves with anchor, trigger, close, members."""
    rs = sorted((r for r in records if r["pub"]), key=lambda r: (r["pub"], r["id"], r["package"]))
    waves, floor = [], None
    while True:
        pool = [r for r in rs if floor is None or r["pub"] > floor]
        trig = None
        for i, r in enumerate(pool):
            t = r["pub"]
            span = [x for x in pool[:i + 1] if x["pub"] > t - TRIGGER_SPAN]
            # records published at the same instant as t but later in the order also fall in (t-72h, t]
            span += [x for x in pool[i + 1:] if x["pub"] == t]
            pk = {x["package"] for x in span if x["package"]}
            if len(pk) >= TRIGGER_PACKAGES:
                trig = (t, min(x["pub"] for x in span))
                break
        if not trig:
            return waves
        t, anchor = trig
        close = min(anchor + AFTER, end)
        members = [r for r in pool if anchor - BEFORE <= r["pub"] <= close]
        waves.append({"trigger": t, "anchor": anchor, "close": close, "members": members,
                      "truncated_at_end": anchor + AFTER > end})
        floor = close


# ---------------------------------------------------------------- per-version observations

def observations(polls):
    """(pkg, ver) -> list of (poll index, version entry); pkg -> list of (poll index, package entry)."""
    ver, pkg = collections.defaultdict(list), collections.defaultdict(list)
    for i, p in enumerate(polls):
        for name, e in p["extract"].items():
            pkg[name].append((i, e))
            for v, x in (e.get("record_versions") or {}).items():
                ver[(name, v)].append((i, x))
    return ver, pkg


def link_classes(polls, ver):
    uf = UF()
    for key, obs in ver.items():
        nodes = [(i, x["publisher"]) for i, x in obs if x.get("doc") and x.get("publisher")]
        for n in nodes:
            uf.f(n)
        for a, b in zip(nodes, nodes[1:]):
            uf.u(a, b)
    return uf


# ---------------------------------------------------------------- groups and readings

def groups_and_reading(npm_pk, pfirst_all, maint, bprime):
    """LH041's cluster block. npm_pk: member packages; pfirst_all: package -> first registry time in
    the view (packages with none absent); maint: package -> list of maintainer codes for packages
    with known maintainers (R6). Returns dict with groups (list of (start, [packages])) and reading."""
    known_m = {p: ms for p, ms in maint.items() if p in npm_pk}
    dropped = set()
    if bprime and known_m:
        cnt = collections.Counter(m for ms in known_m.values() for m in set(ms))
        dropped = {m for m, c in cnt.items() if c > BPRIME_SHARE * len(known_m)}
    eff = {}
    for p, ms in known_m.items():
        keep = [m for m in ms if m not in dropped]
        if keep:  # under b' a package left with no code is "maintainers unknown" (brief; not LH041's R3)
            eff[p] = keep
    pfirst = {p: t for p, t in pfirst_all.items() if p in eff}
    uf = UF()
    for p in pfirst:
        uf.f("p:" + p)
        for m in eff[p]:
            uf.u("p:" + p, "m:" + m)
    cl = collections.defaultdict(list)
    for p in pfirst:
        cl[uf.f("p:" + p)].append(p)
    groups = sorted(((min(pfirst[p] for p in ps), sorted(ps)) for ps in cl.values()), key=lambda g: (g[0], g[1]))
    share = len(pfirst) / len(npm_pk) if npm_pk else 0
    reach = len([g for g in groups[1:] if g[0] > groups[0][0]]) if groups else 0
    reading = ("unknown" if (not npm_pk or share < 0.5) else
               "spread across clusters" if reach >= 2 else
               "one further cluster" if reach == 1 else "stayed in one cluster")
    starts = [g[0] for g in groups]
    gaps = [(b - a).total_seconds() for a, b in zip(starts, starts[1:])]
    return {"groups": groups, "reading": reading, "known_both": len(pfirst), "known_share": frac(len(pfirst), len(npm_pk)),
            "known_maintainers": len(known_m), "codes_dropped": len(dropped),
            "packages_left_without_code": len(known_m) - len(eff), "reach": reach,
            "after_first": max(len(groups) - 1, 0), "same_second": sum(1 for g in gaps if g == 0),
            "within_60s": sum(1 for g in gaps if g <= NEAR)}


def publishers_across_groups(groups, vers, pubobs, uf, classes_seen_polls, polls_spanned):
    """(b) on one grouping. vers: list of in-window registry-dated version keys of the wave.
    pubobs: key -> first observation dict (poll index, code, is_maint, trusted, attestation)."""
    gof = {p: gi for gi, (_, ps) in enumerate(groups) for p in ps}
    cls_groups = collections.defaultdict(set)
    cls_versions = collections.defaultdict(int)
    groups_with_pub = set()
    trusted_apart = 0
    observed = 0
    for key in vers:
        o = pubobs.get(key)
        if not o:
            continue
        observed += 1
        if key[0] in gof:  # a trusted-publisher version still has an observed publisher (readability)
            groups_with_pub.add(gof[key[0]])
        if o["trusted"]:  # left out of span detection only (brief)
            trusted_apart += 1
            continue
        c = uf.f((o["poll"], o["code"]))
        cls_versions[c] += 1
        if key[0] in gof:
            cls_groups[c].add(gof[key[0]])
    spanning = [c for c, g in cls_groups.items() if len(g) >= 2]
    unlinked = [c for c in cls_versions if len(classes_seen_polls[c]) == 1] if polls_spanned >= 2 else []
    unlinked_versions = sum(cls_versions[c] for c in unlinked)
    readable = len(groups_with_pub) >= 3 and len(vers) and observed >= 0.5 * len(vers)
    if not readable:
        outcome = "inconclusive"
    elif spanning:
        outcome = "one publisher in two or more groups"
    else:
        outcome = "each group under its own publishers"
        if observed and unlinked_versions > 0.25 * observed:
            outcome += " (weak: unlinked classes hold more than a quarter of observed versions)"
    return {"outcome": outcome, "classes": len(cls_versions), "classes_spanning": len(spanning),
            "max_groups_one_class": max((len(g) for g in cls_groups.values()), default=0),
            "groups": len(groups), "groups_with_observed_publisher": len(groups_with_pub),
            "unlinked_classes": len(unlinked), "unlinked_class_versions": unlinked_versions,
            "trusted_publisher_versions_apart": trusted_apart, "cls_groups": cls_groups, "cls_versions": cls_versions}


# ---------------------------------------------------------------- main

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default=DATA)
    ap.add_argument("--out", default=None)
    ap.add_argument("--asof", default=None, help="last poll label to use (default: latest)")
    a = ap.parse_args()
    polls = load_polls(a.data, a.asof)
    if not polls:
        sys.exit("no retained polls under " + a.data)
    asof = polls[-1]["label"]
    out = a.out or os.path.join(HERE, "..", "tables", asof)
    os.makedirs(out, exist_ok=True)
    ok_polls = [p for p in polls if p["ok"]]
    end = ts(END)

    # R1: records from the as-of (latest retained) poll; earlier-only records reported, not counted
    last_ok = ok_polls[-1] if ok_polls else None
    current = last_ok["records"] if last_ok else []
    current_ids = {r["id"] for r in current}
    ever = {r["id"] for p in ok_polls for r in p["records"]}
    no_longer = sorted(ever - current_ids)
    records = [r for r in current if r["pub"] and ts(CUT) <= r["pub"] <= end]
    pkg_records = collections.defaultdict(list)  # per poll index: package -> newest qualifying publish
    for i, p in enumerate(polls):
        nw = {}
        for r in p["records"]:
            if r["package"] and r["pub"]:
                nw[r["package"]] = max(nw.get(r["package"], r["pub"]), r["pub"])
        pkg_records[i] = nw

    ver, pkg = observations(polls)
    uf = link_classes(polls, ver)
    class_polls = collections.defaultdict(set)
    for key, obs in ver.items():
        for i, x in obs:
            if x.get("doc") and x.get("publisher"):
                class_polls[uf.f((i, x["publisher"]))].add(i)

    def reg_time(key):
        for i, x in ver.get(key, []):
            t = ts(x.get("time"))
            if t:
                return t
        return None

    def first_pub(key):
        for i, x in ver.get(key, []):
            if x.get("doc") and x.get("publisher"):
                att = any(y.get("attestation") for _, y in ver[key] if y.get("doc"))
                return {"poll": i, "code": x["publisher"], "is_maint": x.get("publisher_is_maintainer"),
                        "trusted": bool(x.get("trusted_publisher")), "attestation": att}
        return None

    def first_read(name):
        for i, e in pkg.get(name, []):
            if e.get("status") == 200 and not e.get("parse_error"):
                return i, e
        return None, None

    # poll coverage
    poll_rows = []
    for p in polls:
        m = p["meta"]
        ex = p["extract"].values()
        poll_rows.append({"label": p["label"], "outcome": m.get("outcome", ""),
                          "generation": (m.get("export") or {}).get("generation") or "",
                          "mal_npm": (m.get("counts") or {}).get("mal_npm", ""),
                          "qualifying_records": (m.get("counts") or {}).get("qualifying", ""),
                          "active_packages": m.get("active_packages", ""),
                          "packuments_200": sum(1 for e in ex if e.get("status") == 200 and not e.get("parse_error")),
                          "packuments_200_parse_error": sum(1 for e in ex if e.get("status") == 200 and e.get("parse_error")),
                          "packuments_no_registry_record_404_410": sum(1 for e in ex if e.get("status") in (404, 410)),
                          "packuments_unread_or_walled": sum(1 for e in ex if e.get("status") not in (200, 404, 410)),
                          "stopped_at_wall": (m.get("packuments") or {}).get("stopped_at_wall") or ""})

    waves = find_waves(records, end)
    wave_rows, group_rows, class_rows, report = [], [], [], []
    for wi, w in enumerate(waves, 1):
        wid = "V%02d" % wi
        mem = w["members"]
        npm_pk = sorted({r["package"] for r in mem if r["package"]})
        keys = sorted({(r["package"], v) for r in mem if r["package"] for v in r["versions"]})
        not_enum = sum(1 for r in mem if not r["versions"])  # ranges only, or nothing enumerated
        rt = {k: reg_time(k) for k in keys}
        dated = [k for k in keys if rt[k]]
        lo, hi = w["anchor"] - BEFORE, w["close"]
        inwin = [k for k in dated if lo <= rt[k] <= hi]
        before = [k for k in dated if rt[k] < lo]
        late = len(dated) > 0 and len(before) > 0.5 * len(dated)
        open_membership = not any(p["started"] and p["started"] >= w["close"] for p in ok_polls)

        # structure poll (R5)
        sp, fallback = None, False
        for i, p in enumerate(polls):
            if not p["ok"] or not p["started"] or p["started"] < w["close"]:
                continue
            nw = pkg_records[i]
            if all(q in nw and nw[q] >= p["started"] - ACTIVE for q in npm_pk):
                sp = i
        if sp is None:
            prior = [i for i, p in enumerate(polls) if p["ok"] and p["started"] and p["started"] < w["close"]]
            if prior:
                sp, fallback = prior[-1], True
        # M2/R5b: final only once a later retained poll exists (for a fallback: once a poll on or after the close
        # exists, none of which qualified); otherwise provisional, and it does not count toward the stop
        if sp is None:
            sp_final = False
        elif fallback:
            sp_final = any(p["started"] and p["started"] >= w["close"] for p in ok_polls)
        else:
            sp_final = any(p["started"] and p["started"] > polls[sp]["started"] for p in ok_polls)
        maint = {}
        after_sp = set()
        if sp is not None:
            spt = polls[sp]["started"]
            if fallback:  # members recorded after it count as maintainers unknown
                first_rec = {}
                for r in mem:
                    if r["package"]:
                        first_rec[r["package"]] = min(first_rec.get(r["package"], r["pub"]), r["pub"])
                after_sp = {q for q, t in first_rec.items() if t > spt}
            for q in npm_pk:
                e = polls[sp]["extract"].get(q)
                if q in after_sp or not e or e.get("status") != 200 or e.get("placeholder"):
                    continue
                ms = [m for m in e.get("maintainers") or [] if m]
                if ms:
                    maint[q] = ms

        def pfirst(ks):
            d = {}
            for k in ks:
                d[k[0]] = min(d.get(k[0], rt[k]), rt[k])
            return d

        # R11: the post hoc view keeps a record only if it has a range or a version with no registry
        # time or an in-window one (LH041 tabulate.py, post hoc branch), so its package list can be shorter
        ph_recs = [r for r in mem if r["package"] and (r.get("has_ranges") in ("1", 1, True) or any(
            not rt[(r["package"], v)] or lo <= rt[(r["package"], v)] <= hi for v in r["versions"]))]
        ph_pk = sorted({r["package"] for r in ph_recs})
        views = {}
        for view, ks, pks in (("brief", dated, npm_pk), ("posthoc", inwin, ph_pk)):
            pf = pfirst(ks)
            views[view] = groups_and_reading(pks, pf, maint, False)
            views[view + "_bprime"] = groups_and_reading(pks, pf, maint, True)

        # (b): publishers, on post hoc groups and on post hoc b' groups
        pubobs = {k: first_pub(k) for k in keys}
        polls_spanned = len({i for k in inwin for i, x in ver.get(k, []) if x.get("doc") and x.get("publisher")})
        b = {}
        for g in ("posthoc", "posthoc_bprime"):
            b[g] = publishers_across_groups(views[g]["groups"], inwin, pubobs, uf, class_polls, polls_spanned)
        obs_in = [k for k in inwin if pubobs[k]]
        maint_true = sum(1 for k in obs_in if pubobs[k]["is_maint"] is True)
        inwin_doc = [k for k in inwin if any(x.get("doc") for _, x in ver.get(k, []))]
        att = sum(1 for k in inwin_doc if any(x.get("attestation") for _, x in ver[k] if x.get("doc")))
        # R12: classes over all the wave's versions with an observed publisher not naming a trusted publisher
        classes_all = len({uf.f((o["poll"], o["code"])) for o in (first_pub(k) for k in keys) if o and not o["trusted"]})
        trusted = sum(1 for k in obs_in if pubobs[k]["trusted"])
        # service-like classes: never a current maintainer of any package it published; all versions attested
        cls_keys = collections.defaultdict(list)
        for k in obs_in:
            cls_keys[uf.f((pubobs[k]["poll"], pubobs[k]["code"]))].append(k)
        service_like = set()
        for c, ks in cls_keys.items():
            never_m = all(x.get("publisher_is_maintainer") is False for k in ks for i, x in ver[k]
                          if x.get("doc") and x.get("publisher") and uf.f((i, x["publisher"])) == c)
            all_att = all(any(x.get("attestation") for _, x in ver[k] if x.get("doc")) for k in ks)
            if never_m and all_att:
                service_like.add(c)

        # latency: record published -> first poll that read the package with the version in its record set (R7b)
        lat, pub_seen = [], 0
        recpub = {}
        for r in mem:
            for v in r["versions"]:
                k = (r["package"], v)
                recpub[k] = min(recpub.get(k, r["pub"]), r["pub"])
        doc_at_first = 0
        read_pk = {q for q in npm_pk if first_read(q)[1] is not None}
        for k in keys:
            if ver.get(k):  # R7b: the first poll that read the package with this version in its record set
                i, x = ver[k][0]
                e = polls[i]["extract"].get(k[0]) or {}
                lat.append(hours(recpub[k], ts(e.get("read_utc"))))
                if x.get("doc"):
                    doc_at_first += 1
            if pubobs[k]:
                pub_seen += 1
        days = []
        dday = max(lo.date(), datetime.fromisoformat(FIRST_POLL_DAY).date())
        last_started = max((p["started"] for p in ok_polls if p["started"]), default=None)
        lastday = min(hi.date(), datetime.fromisoformat(LAST_POLL_DAY).date(), last_started.date() if last_started else hi.date())
        okdays = {p["started"].date() for p in ok_polls if p["started"]}
        while dday <= lastday:
            if dday not in okdays:
                days.append(dday.isoformat())
            dday += timedelta(days=1)

        # (a) verdicts
        ph, br = views["posthoc"], views["brief"]
        c1 = "fits" if ph["reading"] == br["reading"] else "does not fit"
        if len(npm_pk) >= 100 and ph["reading"] == "spread across clusters":
            c4 = "fits" if views["posthoc_bprime"]["reading"] == "unknown" else "does not fit"
        else:
            c4 = "no verdict (fewer than 100 npm packages, or post hoc view does not read spread across clusters)"
        terms = collections.Counter(t for r in mem for t in (r.get("terms") or "").split(";") if t)

        row = {"wave": wid, "trigger": iso(w["trigger"]), "anchor": iso(w["anchor"]), "membership_close": iso(w["close"]),
               "membership_open_at_asof": open_membership, "truncated_at_end": w["truncated_at_end"],
               "late_recorded_earlier_wave": late, "records": len({r["id"] for r in mem}), "npm_packages": len(npm_pk),
               "versions": len(keys), "versions_not_enumerated_records": not_enum,
               "versions_registry_time": len(dated), "versions_registry_before_window": len(before),
               "versions_in_window": len(inwin),
               "structure_poll": polls[sp]["label"] if sp is not None else "", "structure_poll_fallback": fallback,
               "structure_poll_final": sp_final, "posthoc_npm_packages": len(ph_pk), "posthoc_records": len({r["id"] for r in ph_recs}),
               "publishers_read_long_after_publication": late,
               "members_after_fallback_poll": len(after_sp), "packages_known_maintainers": len(maint),
               "terms_matched": ";".join("%s=%d" % kv for kv in sorted(terms.items())),
               "packages_read_once": len(read_pk), "versions_doc_at_first_read": doc_at_first,
               "versions_publisher_observed_any_poll": pub_seen,
               "latency_hours_median": statistics.median(lat) if lat else "", "latency_hours_max": max(lat) if lat else "",
               "polls_missed_in_span": len(days), "polls_missed_days": ";".join(days),
               "share_inwin_publisher_observed": frac(len(obs_in), len(inwin)),
               "share_observed_publisher_is_maintainer": frac(maint_true, len(obs_in)),
               "share_inwin_attestation": frac(att, len(inwin_doc)), "inwin_attested": att,
               "inwin_with_document_seen": len(inwin_doc), "classes_all_wave_versions": classes_all,
               "share_observed_trusted_publisher": frac(trusted, len(obs_in)),
               "service_like_classes": len(service_like),
               "choice1_posthoc_vs_brief": c1, "choice2": "holds by construction (npm only); reported, not tested",
               "choice4_bprime": c4}
        for v in ("brief", "posthoc", "brief_bprime", "posthoc_bprime"):
            x = views[v]
            for f in ("reading", "known_both", "known_share", "known_maintainers", "codes_dropped",
                      "packages_left_without_code", "after_first", "reach", "same_second", "within_60s"):
                if v.endswith("bprime") or f not in ("codes_dropped", "packages_left_without_code"):
                    row["%s_%s" % (v, f)] = x[f]
            row["%s_groups" % v] = len(x["groups"])
        for g in ("posthoc", "posthoc_bprime"):
            for f in ("outcome", "classes", "classes_spanning", "max_groups_one_class", "groups_with_observed_publisher",
                      "unlinked_classes", "unlinked_class_versions", "trusted_publisher_versions_apart"):
                row["b_%s_%s" % (g, f)] = b[g][f]
        wave_rows.append(row)

        for v in ("brief", "posthoc", "brief_bprime", "posthoc_bprime"):
            gs = views[v]["groups"]
            for gi, (start, ps) in enumerate(gs):
                group_rows.append({"wave": wid, "view": v, "group": gi + 1, "start": iso(start),
                                   "hours_after_first": hours(gs[0][0], start), "packages": len(ps)})
        # classes, renumbered; no code printed
        allc = sorted(set(b["posthoc"]["cls_versions"]) | set(b["posthoc_bprime"]["cls_versions"]),
                      key=lambda c: (-b["posthoc"]["cls_versions"].get(c, 0), str(c)))
        for ci, c in enumerate(allc, 1):
            class_rows.append({"wave": wid, "class": "C%03d" % ci, "versions": b["posthoc"]["cls_versions"].get(c, 0),
                               "groups_posthoc": len(b["posthoc"]["cls_groups"].get(c, ())),
                               "groups_posthoc_bprime": len(b["posthoc_bprime"]["cls_groups"].get(c, ())),
                               "polls_seen": len(class_polls[c]), "service_like": c in service_like})

        report.append("%s  anchor %s  close %s  members %d records, %d npm packages%s%s" % (
            wid, row["anchor"], row["membership_close"], row["records"], row["npm_packages"],
            "  [late-recorded earlier wave]" if late else "", "  [membership still open]" if open_membership else ""))
        report.append("  structure poll %s%s%s; maintainers known for %d of %d packages; post hoc view %d packages" % (
            row["structure_poll"] or "none", " (fallback)" if fallback else "", "" if sp_final else " (provisional)",
            len(maint), len(npm_pk), len(ph_pk)))
        for v in ("brief", "posthoc", "brief_bprime", "posthoc_bprime"):
            x = views[v]
            report.append("  %-15s %-24s known share %s, groups %d, later %d, within 60 s %d, same second %d" % (
                v, x["reading"], x["known_share"], len(x["groups"]), x["reach"], x["within_60s"], x["same_second"]))
        report.append("  choice 1: %s | choice 2: holds by construction | choice 4: %s" % (c1, c4))
        report.append("  choice 3 beside " + LH041_CHOICE3)
        for g in ("posthoc", "posthoc_bprime"):
            x = b[g]
            report.append("  (b) %-15s %s%s; classes %d, spanning %d, groups with a publisher %d of %d, unlinked %d (%d versions), trusted apart %d" % (
                g, x["outcome"], " [publishers read long after publication]" if late else "", x["classes"], x["classes_spanning"], x["groups_with_observed_publisher"], x["groups"],
                x["unlinked_classes"], x["unlinked_class_versions"], x["trusted_publisher_versions_apart"]))
        report.append("  in-window versions %d; publisher observed %s, current maintainer %s, attestation %s, trusted publisher %s; service-like classes %d" % (
            len(inwin), row["share_inwin_publisher_observed"], row["share_observed_publisher_is_maintainer"],
            row["share_inwin_attestation"], row["share_observed_trusted_publisher"], len(service_like)))
        report.append("  coverage: packages read %d of %d; versions with document at first read %d of %d; polls missed in span %d" % (
            len(read_pk), len(npm_pk), doc_at_first, len(keys), len(days)))

    def write(name, rows, cols=None):
        with open(os.path.join(out, name), "w", newline="") as f:
            if not rows and not cols:
                f.write("")
                return
            wr = csv.DictWriter(f, fieldnames=cols or list(rows[0].keys()))
            wr.writeheader()
            wr.writerows(rows)

    write("polls.csv", poll_rows)
    write("waves.csv", wave_rows, None if wave_rows else ["wave"])
    write("groups.csv", group_rows, None if group_rows else ["wave", "view", "group", "start", "hours_after_first", "packages"])
    write("classes.csv", class_rows, None if class_rows else ["wave", "class", "versions", "groups_posthoc",
                                                              "groups_posthoc_bprime", "polls_seen", "service_like"])
    triggered = [r for r in wave_rows if not r["late_recorded_earlier_wave"]]
    summary = {"asof": asof, "polls": len(polls), "polls_retained": len(ok_polls),
               "qualifying_records_counted": len({r["id"] for r in records}),
               "records_no_longer_qualifying_at_asof": len(no_longer),
               "waves": len(wave_rows), "waves_counting_toward_stop": len(triggered),
               "waves_counting_with_structure_poll_retained": sum(
                   1 for r in triggered if r["structure_poll"] and r["structure_poll_final"] and not r["structure_poll_fallback"]),
               "stop_two_waves_met": sum(1 for r in triggered if r["structure_poll"] and r["structure_poll_final"]
                                         and not r["structure_poll_fallback"]) >= 2}
    json.dump(summary, open(os.path.join(out, "summary.json"), "w"), indent=1, default=str)
    print("LH068 tabulation as of %s: %d polls (%d retained), %d qualifying records counted, %d no longer qualifying" % (
        asof, len(polls), len(ok_polls), summary["qualifying_records_counted"], len(no_longer)))
    print("waves: %d (counting toward the stop: %d; with a structure poll retained: %d); stop on two waves met: %s" % (
        len(wave_rows), len(triggered), summary["waves_counting_with_structure_poll_retained"], summary["stop_two_waves_met"]))
    print("\n".join(report) if report else "no wave has triggered")
    print("tables in", os.path.relpath(out))


if __name__ == "__main__":
    main()
