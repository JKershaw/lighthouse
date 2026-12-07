"""LH041, record 1.0: disclosure beside Amendment 2, analysis 3, grouping (b).
Post hoc (written 7 December 2026, after read 1's and read 2's results were seen).

    python3 -I studies/LH041/review/groupings_b_unknown.py <read label>

The amendment's note (11 November 2026) asks the record to disclose, beside (b),
the alternative to groupings.py's rule R3: under (b) a package all of whose
maintainer hashes are dropped stays eligible and forms its own cluster (R3).
Here such a package is instead counted as "maintainers unknown", so it leaves
the clusters and the known share, and the brief's reading rule is applied
again ("unknown" when fewer than half the wave's npm packages have both a
registry time and known maintainers). Everything else is groupings.py's (b):
the same record assignment, view, scope, eligibility, the same R2 drop rule and
denominator (packages with known maintainers before any drop). This is one
further alternative (call it b'), chosen after the outcomes were seen; it is
not a fixed analysis and it is never a replacement for the brief's reading.

Reads only retained files under data/<read>/; imports scripts/groupings.py and
scripts/tabulate.py's helpers; prints a table; writes nothing. Prints no hash,
no maintainer and no package name.
"""
import collections, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))
import groupings as g  # noqa: E402
from tabulate import UF  # noqa: E402


def b_variants(rs, npm):
    """(b) as groupings.py computes it, and b' (all-dropped packages counted as maintainers unknown)."""
    pk = sorted({(x["eco"], x["pkg"]) for x in rs})
    npm_pk = [p for e, p in pk if e == "npm"]
    pfirst, pmaint, known_m = {}, {}, []
    for p in npm_pk:
        ts_p = [x["rt"][v] for x in rs if x["pkg"] == p and x["eco"] == "npm" for v in x["vers"] if x["rt"][v]]
        ex = npm.get(p) or {}
        ms = [m for m in ex.get("maintainers_h") or [] if m]
        lst = ex.get("versions_listed") or []
        is_ph = bool(lst) and all(v.endswith("-security") for v in lst)
        if ms and not is_ph:
            known_m.append((p, ms))
        if ms and not is_ph and ts_p:
            pfirst[p] = min(ts_p)
            pmaint[p] = ms
    dropped = set()
    if known_m:
        cnt = collections.Counter(m for _, ms in known_m for m in set(ms))
        dropped = {m for m, c in cnt.items() if c > 0.10 * len(known_m)}
    out = {}
    for variant in ("b", "b_prime"):
        uf = UF()
        elig = {}
        for p, ms in pmaint.items():
            keep = [m for m in ms if m not in dropped]
            if variant == "b_prime" and not keep:
                continue  # counted as maintainers unknown
            elig[p] = pfirst[p]
            uf.f("p:" + p)
            for mm in keep:
                uf.u("p:" + p, "m:" + mm)
        cl = collections.defaultdict(list)
        for p in elig:
            cl[uf.f("p:" + p)].append(p)
        cfirst = sorted((min(elig[p] for p in ps), len(ps)) for ps in cl.values())
        share = len(elig) / len(npm_pk) if npm_pk else 0
        if cfirst:
            seed_t = cfirst[0][0]
            reach = len([c for c in cfirst[1:] if c[0] > seed_t])
        else:
            reach = ""
        reading = ("unknown" if (not npm_pk or share < 0.5) else
                   "spread across clusters" if (reach and reach >= 2) else
                   "one further cluster" if reach == 1 else "stayed in one cluster")
        out[variant] = dict(known_both=len(elig), share=round(share, 3) if npm_pk else "",
                            clusters=len(cfirst), reach=reach, reading=reading)
    return len(npm_pk), out


def main():
    read = sys.argv[1]
    d = os.path.join(HERE, "..", "data", read)
    npm, pypi = g.load(d)
    print(f"LH041 record 1.0, post hoc disclosure beside Amendment 2 grouping (b), read {read}")
    print("b  = groupings.py (b): all-dropped packages kept as their own clusters (R3)")
    print("b' = the same, with all-dropped packages counted as maintainers unknown")
    cols = ["view", "wave", "scope", "npm_packages",
            "b_known_both", "b_share", "b_clusters", "b_reach", "b_reading",
            "bp_known_both", "bp_share", "bp_clusters", "bp_reach", "bp_reading", "reading_changes"]
    print(",".join(cols))
    changed = []
    rows_with_clusters = 0
    n_rows = 0
    for view in ("brief", "posthoc"):
        rows = g.assign(d, npm, pypi, view == "posthoc")
        for wid in g.W:
            for scope in ("indicator", "indicator+window"):
                if scope == "indicator+window" and not any(x["wave"] == wid for x in rows):
                    continue
                rs = g.wave_records(rows, wid, scope, view == "posthoc")
                n, v = b_variants(rs, npm)
                b, bp = v["b"], v["b_prime"]
                ch = int(b["reading"] != bp["reading"])
                n_rows += 1
                if b["clusters"]:
                    rows_with_clusters += 1
                if ch:
                    changed.append((view, wid, scope, b["reading"], bp["reading"]))
                print(",".join(str(x) for x in [view, wid, scope, n,
                                                b["known_both"], b["share"], b["clusters"], b["reach"], b["reading"],
                                                bp["known_both"], bp["share"], bp["clusters"], bp["reach"], bp["reading"], ch]))
    print(f"rows: {n_rows}; rows with at least one cluster under (b): {rows_with_clusters}")
    print(f"rows whose reading differs between b and b': {len(changed)}")
    for c in changed:
        print("  ", " ".join(c[:3]), ":", c[3], "->", c[4])


if __name__ == "__main__":
    main()
