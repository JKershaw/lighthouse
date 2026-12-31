#!/usr/bin/env python3
"""LH076 reader review (R-0375), post hoc, offline: how much of the brief's page allowance was used for each
authority, and what own-domain results were left unopened. Changes no class.

  python3 -I studies/LH076/review/reader_depth.py

Own-domain is the frame's domain or a subdomain, plus cnpd.public.lu and llv.li. Addresses are compared without
scheme, www or case, so an unopened result may duplicate an opened one under another address.
"""
import collections, csv, json, os
from urllib.parse import urlsplit
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")
rows = lambda n: list(csv.DictReader(open(os.path.join(D, n), newline="")))
EXTRA = {"20": ["cnpd.public.lu"], "18": ["llv.li"], "14": ["island.is"], "2": ["dataprotectionauthority.be", "gegevensbeschermingsautoriteit.be"]}
def key(u):
    p = urlsplit(u); h = (p.hostname or "").lower()
    return (h[4:] if h.startswith("www.") else h) + p.path.rstrip("/").lower() + ("?" + p.query if p.query else "")
frame, cen = rows("frame.csv"), {r["n"]: r["class"] for r in rows("census.csv")}
req = collections.defaultdict(list)
for l in open(os.path.join(D, "fetchlog.jsonl")):
    d = json.loads(l); req[str(d["n"])].append(d)
res = collections.defaultdict(dict)
site = tot = 0
for r in rows("searches.csv"):
    tot += 1; site += "site:" in r["query"]
    for u in r["result_addresses"].split(): res[r["n"]][key(u)] = u
print("searches:", tot, " carrying a site: operator in the query text:", site)
summary = collections.Counter(); left_total = collections.Counter(); short = []
out = []
for f in frame:
    n = f["n"]; doms = [f["domain"]] + EXTRA.get(n, [])
    own = {k: u for k, u in res[n].items() if any(k.split("/")[0].split("?")[0] == d or k.split("/")[0].endswith("." + d) for d in doms)}
    seen = {key(d["url"]) for d in req[n]} | {key(d.get("final_url") or d["url"]) for d in req[n]}
    left = [u for k, u in own.items() if k not in seen]
    refused = any(d.get("status") != 200 for d in req[n])
    summary[(cen[n], len(req[n]))] += 1
    if cen[n] in ("other counts", "none found") and len(req[n]) < 4 and left: short.append(f["country"])
    out.append((f["country"], cen[n], len(req[n]), refused, left))
print("requests per authority, by class:")
for k, v in sorted(summary.items()): print("  %-13s %d requests: %d" % (k + (v,)))
print("coded other counts or none found, fewer than 4 requests, own-domain results left unopened:", len(short), short)
for c, k, q, r, left in out:
    print("\n%s | %s | requests %d | some failed %s | own results unopened %d" % (c, k, q, r, len(left)))
    if k in ("other counts", "none found"):
        for u in left: print("   ", u[:170])
