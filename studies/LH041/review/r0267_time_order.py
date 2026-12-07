"""LH041, reader-and-inference review R-0267 (7 December 2026). Post hoc, reviewer's own check.

    python3 -I studies/LH041/review/r0267_time_order.py <read label>

Question: does the order in which a wave's packages were first published follow
the maintainer clusters (packages of one cluster published together, then the
next cluster, as one token per group used in turn would give), or is it
unrelated to them (as one run working through a list across groups would give)?
The curve of "new clusters reached" depends on both the cluster structure and
the publish order; this compares it with the same clusters under publish times
shuffled across packages (2,000 permutations, seed 267).

Statistic: mean hours from the wave's first publish to each cluster's first
publish (higher than the null = packages of a cluster tend to go up together,
so clusters are reached one after another; near the null = new clusters appear
as fast as a cluster-blind order would make them). Also each cluster's
within-cluster span (first to last package first-publish), median over clusters
of 2+ packages, against the null.

Post hoc view, brief's grouping, indicator+window scope (W02 and W11 also
indicator only). Reads retained files only; prints no hash, maintainer or name.
"""
import collections, os, random, statistics, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))
import groupings as g  # noqa: E402
from tabulate import UF, hours  # noqa: E402


def pkg_clusters(rs, npm):
    pk = sorted({x["pkg"] for x in rs if x["eco"] == "npm"})
    pfirst, pmaint = {}, {}
    for p in pk:
        ts_p = [x["rt"][v] for x in rs if x["pkg"] == p and x["eco"] == "npm" for v in x["vers"] if x["rt"][v]]
        ex = npm.get(p) or {}
        ms = [m for m in ex.get("maintainers_h") or [] if m]
        lst = ex.get("versions_listed") or []
        is_ph = bool(lst) and all(v.endswith("-security") for v in lst)
        if ms and not is_ph and ts_p:
            pfirst[p] = min(ts_p)
            pmaint[p] = ms
    uf = UF()
    for p, ms in pmaint.items():
        uf.f("p:" + p)
        for m in ms:
            uf.u("p:" + p, "m:" + m)
    pkgs = sorted(pfirst)
    lab = [uf.f("p:" + p) for p in pkgs]
    t0 = min(pfirst.values())
    times = [hours(t0, pfirst[p]) for p in pkgs]
    return lab, times


def stats(lab, times):
    by = collections.defaultdict(list)
    for c, t in zip(lab, times):
        by[c].append(t)
    firsts = [min(v) for v in by.values()]
    spans = [max(v) - min(v) for v in by.values() if len(v) > 1]
    return statistics.mean(firsts), (statistics.median(spans) if spans else None), len(by)


def main():
    read = sys.argv[1]
    d = os.path.join(HERE, "..", "data", read)
    npm, pypi = g.load(d)
    rows = g.assign(d, npm, pypi, True)
    rng = random.Random(267)
    print(f"LH041 R-0267 time-order check, read {read}, post hoc view, brief's grouping, 2000 permutations, seed 267")
    print("wave,scope,packages,clusters,span_h,obs_mean_cluster_first_h,null_mean(2.5%-97.5%),p_null_ge_obs,"
          "obs_median_within_span_h,null_median_within_span_h")
    for wid, scope in [("W01", "indicator+window"), ("W02", "indicator"), ("W02", "indicator+window"),
                       ("W06", "indicator+window"), ("W07", "indicator+window"), ("W08", "indicator+window"),
                       ("W11", "indicator"), ("W11", "indicator+window")]:
        rs = g.wave_records(rows, wid, scope, True)
        lab, times = pkg_clusters(rs, npm)
        if len(set(lab)) < 2:
            continue
        om, osp, nc = stats(lab, times)
        nm, ns = [], []
        for _ in range(2000):
            t = times[:]
            rng.shuffle(t)
            a, b, _ = stats(lab, t)
            nm.append(a)
            if b is not None:
                ns.append(b)
        nm.sort()
        p = sum(1 for x in nm if x >= om) / len(nm)
        print(f"{wid},{scope},{len(times)},{nc},{max(times):.1f},{om:.2f},"
              f"{statistics.mean(nm):.2f}({nm[50]:.2f}-{nm[1949]:.2f}),{p:.4f},"
              f"{osp if osp is None else round(osp, 2)},{round(statistics.median(ns), 2) if ns else ''}")


if __name__ == "__main__":
    main()
