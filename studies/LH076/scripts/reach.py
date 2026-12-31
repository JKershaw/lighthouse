#!/usr/bin/env python3
"""LH076: how far the census's searches reached the authorities' own sites, and what the late spending stop changes.
Offline, post hoc (written 31 December 2026, after the census was read); it changes no code and no class.

  python3 -I studies/LH076/scripts/reach.py

A result is "on the domain" if its host is the frame's domain or a subdomain of it. An authority's other domains
(cnpd.public.lu, dataprotectionauthority.be) therefore don't count, so this can understate the reach.
"""
import collections
import csv
import json
import os
from urllib.parse import urlsplit

DATA = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")


def rows(name):
    with open(os.path.join(DATA, name), newline="") as f:
        return list(csv.DictReader(f))


frame = {r["n"]: r for r in rows("frame.csv")}
cen = {r["n"]: r["class"] for r in rows("census.csv")}
limited, own, opened = [], collections.Counter(), collections.Counter()
for r in rows("searches.csv"):
    dom = frame[r["n"]]["domain"]
    hosts = [(urlsplit(u).hostname or "").lower() for u in r["result_addresses"].split()]
    on = sum(h == dom or h.endswith("." + dom) for h in hosts)
    own[r["n"]] += on
    if "site:" in r["query"]:
        limited.append((len(hosts), on))
with open(os.path.join(DATA, "fetchlog.jsonl")) as f:
    for line in f:
        d = json.loads(line)
        if d.get("status") == 200:
            opened[str(d["n"])] += 1

print("searches limited to one domain:", len(limited))
print("  results on that domain: %d of %d" % (sum(o for _, o in limited), sum(t for t, _ in limited)))
print("  every result on the domain:", sum(t == o for t, o in limited), " none on it:", sum(o == 0 for _, o in limited))
none = [n for n in frame if not own[n]]
print("authorities with no result on the frame's domain in any search:", len(none))
for n in none:
    print("  ", n, frame[n]["country"], "|", cen[n], "| pages read:", opened[n])
nf = [n for n in frame if cen[n] == "none found"]
print("coded none found:", len(nf), " of which no page was read:", sum(not opened[n] for n in nf),
      [frame[n]["country"] for n in nf if not opened[n]])
for last in range(17, 21):
    c = [cen[n] for n in frame if int(n) <= last]
    lo = c.count("monthly")
    print("stop after authority %d: found %d; if every unread or unsearched one published, %d"
          % (last, lo, lo + c.count("unreadable") + 31 - last))
