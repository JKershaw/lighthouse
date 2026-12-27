#!/usr/bin/env python3
"""LH073: order, de-duplicate and record the screened list (studies/LH073/brief.md, "Which pages are read").

Usage: python3 -I studies/LH073/scripts/screen.py <search_results.json> <decisions.json> <out screened.csv> <out order.json>

search_results.json holds the twelve searches' first ten results (rank, title, url), kept in the session's
scratch space only. decisions.json has "out", mapping a result's url to the reason it is left out (one of the
brief's reasons), and "same", mapping a url to another result's url when both plainly address one page (a
locale, tracking or syndication variant of the same title), so the later one is dropped as a repeat; a url
in neither is kept. Within an arm, results are ordered by rank, then search number (every
first result, then every second, ...), and repeats dropped. A page returned in both arms is opened once,
under arm A's cap, so its arm B row says so.

screened.csv keeps search, rank, host, the SHA-256 of the address and kept or the reason left out: no
titles, and no addresses of pages left out. order.json (scratch only, never committed) is the reading order
of kept addresses for each arm.
"""
import csv
import hashlib
import json
import sys
from urllib.parse import urlsplit

REASONS = {"known case", "video, social media post or behind a login", "dated before 1 January 2025",
           "how-to, product or price page, list of tools, or commentary naming no particular agent or incident"}


def norm(url):
    s = urlsplit(url.strip())
    return (s.netloc.lower().removeprefix("www."), s.path.rstrip("/"), s.query)


def main():
    res, dec, out_csv, out_order = sys.argv[1:5]
    searches = json.load(open(res))["searches"]
    dd = json.load(open(dec))
    decisions, same = dd["out"], dd.get("same", {})
    bad = set(decisions.values()) - REASONS
    if bad:
        sys.exit("unknown reasons: %s" % bad)
    rows, order, seen_a = [], {"A": [], "B": []}, {}
    for arm in "AB":
        ss = [s for s in searches if s["id"].startswith(arm)]
        ss.sort(key=lambda s: int(s["id"][1:]))
        seen = {}
        for rank in range(1, 11):
            for s in ss:
                r = next((x for x in s["results"] if x["rank"] == rank), None)
                if r is None:
                    continue
                url = r["url"]
                key = norm(same.get(url, url))
                row = {"arm": arm, "search": s["id"], "rank": rank, "host": urlsplit(url).netloc.lower(),
                       "url_sha256": hashlib.sha256(url.encode()).hexdigest(), "decision": ""}
                if key in seen:
                    row["decision"] = "repeat of %s rank %d" % seen[key]
                elif arm == "B" and key in seen_a:
                    row["decision"] = "returned in arm A too (%s rank %d): opened once, under arm A's cap" % seen_a[key]
                    seen[key] = (s["id"], rank)
                elif url in decisions:
                    row["decision"] = "left out: " + decisions[url]
                    seen[key] = (s["id"], rank)
                else:
                    row["decision"] = "kept"
                    seen[key] = (s["id"], rank)
                    order[arm].append({"search": s["id"], "rank": rank, "url": url, "url_sha256": row["url_sha256"]})
                rows.append(row)
        if arm == "A":
            seen_a = seen
    with open(out_csv, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    json.dump(order, open(out_order, "w"), indent=1)
    for arm in "AB":
        n = [r for r in rows if r["arm"] == arm]
        print(arm, "results", len(n), "kept", sum(r["decision"] == "kept" for r in n))


if __name__ == "__main__":
    main()
