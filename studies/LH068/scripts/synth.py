"""LH068: synthetic polls for dry-running tabulate.py. Invented data only; nothing is read or fetched.

    python3 -I studies/LH068/scripts/synth.py <out dir> [--seed N]

Writes <out dir>/<label>/{meta.json, qualifying.csv, npm-extract.jsonl.gz} in collect.py's format,
one poll a day from 2026-12-09 to 2027-02-28, with the poll of 2026-12-20 missing (export
unavailable). Package names (pkg-0001, ...), maintainers and publishers are invented, and codes
are renumbered at each poll as collect.py's per-poll salt would. Scenario:
  - background: a few unrelated qualifying records every week (never 10 packages in 72 hours);
  - wave 1, from 2026-12-14: 120 packages in 15 maintainer groups plus one maintainer code shared by
    most packages (so b' reads differently); one publisher account publishes in three groups; the
    other groups publish under their own maintainers; some versions lose their document after their
    first poll; three versions have registry times well before the window (post hoc view drops them);
    two versions name a trusted publisher; one record is withdrawn at a later poll;
  - wave 2, from 2027-02-01: 12 packages whose versions were published in October 2026 (a
    late-recorded earlier wave).
"""
import argparse, csv, gzip, json, os, random
from datetime import datetime, timedelta, timezone

ACTIVE = timedelta(days=21)


def iso(d):
    return d.strftime("%Y-%m-%dT%H:%M:%SZ")


def build(seed):
    rnd = random.Random(seed)
    T = lambda s: datetime.fromisoformat(s).replace(tzinfo=timezone.utc)
    recs, pk = [], {}  # pk: name -> {"maint": [...], "versions": {v: {...}}}
    n = [0]

    def newpkg(maint):
        n[0] += 1
        name = "pkg-%04d" % n[0]
        pk[name] = {"maint": maint, "versions": {}}
        return name

    def rec(rid, name, pub, versions, terms, withdrawn_from=None):
        recs.append({"id": rid, "package": name, "published": pub, "versions": versions, "terms": terms,
                     "withdrawn_from": withdrawn_from, "ranges": not versions})

    # background: 2 packages a week
    t = T("2026-12-09T10:00:00")
    k = 0
    while t < T("2027-02-28T00:00:00"):
        for j in range(2):
            name = newpkg(["bg%d" % k])
            pk[name]["versions"]["1.0.%d" % j] = {"time": t - timedelta(hours=5), "pub": "bgp%d" % k, "lose_after": None,
                                                 "trusted": False, "att": False}
            rec("MAL-SYN-B%03d" % k, name, t + timedelta(hours=j), ["1.0.%d" % j], "generic:\\bworm(s|able|like)?\\b")
            k += 1
        t += timedelta(days=7)

    # wave 1
    base = T("2026-12-14T08:00:00")
    groups = [["g%da" % g, "g%db" % g] for g in range(15)]
    big = "shared-org"
    i = 0
    for g in range(15):
        for j in range(8):
            maint = list(groups[g]) + ([big] if rnd.random() < 0.8 else [])
            name = newpkg(maint)
            start = base + timedelta(hours=3 * g, seconds=30 * j) if g != 3 else base + timedelta(hours=12, seconds=20 + j)
            v = "2.%d.%d" % (g, j)
            publisher = "thief" if g in (0, 2, 4) else "ghost" if g == 14 else groups[g][0]
            rt = start
            if i in (5, 17, 29):
                rt = start - timedelta(days=20)  # outside the post hoc window
            pk[name]["versions"][v] = {"time": rt, "pub": publisher, "lose_after": 1 if (j % 3 == 0 or g == 14) else None,
                                       "trusted": i in (8, 9), "att": i in (8, 9)}
            rec("MAL-SYN-W%03d" % i, name, start + timedelta(hours=4 + j), [v],
                "lineage:shai-?hulud" if j % 2 == 0 else "generic:self[- ]?(propagat|replicat|spread)",
                withdrawn_from=T("2026-12-24T00:00:00") if i == 39 else None)
            i += 1
    name = newpkg(["g0a"])
    rec("MAL-SYN-R000", name, base + timedelta(hours=30), [], "generic:\\bworm(s|able|like)?\\b")
    # wave 2, late-recorded
    base2 = T("2027-02-01T09:00:00")
    for j in range(12):
        name = newpkg(["old%d" % (j % 3)])
        v = "0.9.%d" % j
        pk[name]["versions"][v] = {"time": T("2026-10-03T12:00:00") + timedelta(minutes=j), "pub": "old%d" % (j % 3),
                                   "lose_after": 0, "trusted": False, "att": False}
        rec("MAL-SYN-L%03d" % j, name, base2 + timedelta(hours=j), [v], "lineage:miasma")
    return recs, pk


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--seed", type=int, default=68)
    a = ap.parse_args()
    recs, pk = build(a.seed)
    rnd = random.Random(a.seed + 1)
    day = datetime(2026, 12, 9, 14, 10, tzinfo=timezone.utc)
    reads = {}  # (pkg, ver) -> number of polls that read it so far
    while day <= datetime(2027, 2, 28, 14, 10, tzinfo=timezone.utc):
        label = day.strftime("%Y-%m-%dT%H%MZ")
        d = os.path.join(a.out, label)
        os.makedirs(d, exist_ok=True)
        meta = {"read": label, "started": iso(day), "protocol": "0.1", "provider": "synthetic"}
        if label.startswith("2026-12-20"):
            meta.update(outcome="export unavailable (503): poll missing; no packument read", export={"status": 503})
            json.dump(meta, open(os.path.join(d, "meta.json"), "w"), indent=1)
            day += timedelta(days=1)
            continue
        q = [r for r in recs if r["published"] <= day and not (r["withdrawn_from"] and day >= r["withdrawn_from"])]
        with open(os.path.join(d, "qualifying.csv"), "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["id", "package", "published", "modified", "n_versions", "versions", "has_ranges", "origin_sources", "first_import", "terms"])
            for r in sorted(q, key=lambda r: (r["published"], r["id"])):
                w.writerow([r["id"], r["package"], iso(r["published"]), iso(r["published"]), len(r["versions"]),
                            ";".join(r["versions"]), int(r["ranges"]), "synthetic", iso(r["published"]), r["terms"]])
        active = sorted({r["package"] for r in q if r["published"] >= day - ACTIVE})
        names_m = sorted({m for p in active for m in pk[p]["maint"]})
        names_p = sorted({x["pub"] for p in active for x in pk[p]["versions"].values()})
        rnd.shuffle(names_m)
        rnd.shuffle(names_p)
        mc = {m: "m%04d" % (i + 1) for i, m in enumerate(names_m)}
        pc = {m: "p%04d" % (i + 1) for i, m in enumerate(names_p)}
        with gzip.open(os.path.join(d, "npm-extract.jsonl.gz"), "wt") as f:
            for p in active:
                e = {"package": p, "status": 200, "read_utc": iso(day + timedelta(minutes=3)), "bytes": 1000, "sha256": "0" * 64,
                     "maintainers": sorted(mc[m] for m in pk[p]["maint"]), "placeholder": False, "n_versions_listed": 3,
                     "created": "2020-01-01T00:00:00Z", "record_versions": {}}
                for v, x in pk[p]["versions"].items():
                    seen = reads.get((p, v), 0)
                    doc = x["lose_after"] is None or seen < x["lose_after"]
                    e["record_versions"][v] = {"time": iso(x["time"]), "listed": doc, "doc": doc,
                                               "publisher": pc[x["pub"]] if doc else None,
                                               "publisher_is_maintainer": (x["pub"] in pk[p]["maint"]) if doc else None,
                                               "trusted_publisher": x["trusted"] if doc else None,
                                               "attestation": x["att"] if doc else None}
                    reads[(p, v)] = seen + 1
                f.write(json.dumps(e, sort_keys=True) + "\n")
        meta.update(outcome="poll retained", counts={"mal_npm": 9999, "qualifying": len({r["id"] for r in q})},
                    active_packages=len(active), export={"status": 200, "generation": "synthetic"},
                    packuments={"stopped_at_wall": None})
        json.dump(meta, open(os.path.join(d, "meta.json"), "w"), indent=1)
        day += timedelta(days=1)
    print("synthetic polls written to", a.out)


if __name__ == "__main__":
    main()
