#!/usr/bin/env python3
"""LH066: the one further read of Island's post that the brief allows at the record (brief.md, "Reads,
schedule and stopping": "S1 may be read once more by a gated script that prints only each label's status
as Island's table gives it and whether S1 states the 1 December report").

  LIGHTHOUSE_PROVIDER=anthropic python3 -I studies/LH066/scripts/island_status.py --out <dir>

One GET of S1 through collect.get (strict robots mode, no redirect followed), body in memory only. Names
are verified by names.py against the committed hashes; if they do not verify, nothing but the check is
written. Then, from the campaign table, each label's Status cell; and whether any sentence of the page
mentions PyPI together with 1 December and a report or notification. A status cell or sentence is written
only if it contains none of the eight normalised names and no "pypi.org/project" path; otherwise it is
written as "withheld (contains a name or path)". Writes <dir>/island_status.json; prints the same.
No name, body or URL of any package is written or printed.
"""
import argparse
import datetime
import hashlib
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import names as N  # noqa: E402
from collect import HASHES, ISLAND_URL, get  # noqa: E402

DEC1 = re.compile(r"(December\s+1(st)?\b|Dec\.?\s+1\b|\b1\s+December\b|\b12/1\b)", re.I)
REPORT = re.compile(r"(report|notif|disclos|contact|alert|flag)", re.I)


def clean(text, normed):
    t = re.sub(r"[-_.]+", "-", text.lower())
    if any(n in t for n in normed) or "pypi-org/project" in t or "pypi.org/project" in text.lower():
        return "withheld (contains a name or path)"
    return text


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    if not os.environ.get("LIGHTHOUSE_PROVIDER"):
        print("set LIGHTHOUSE_PROVIDER and run again")
        return 1
    os.makedirs(a.out, exist_ok=True)
    st, body, rob, t0, _ = get(ISLAND_URL)
    out = {"source": "S1", "utc": t0, "status": st, "bytes": len(body) if body else 0,
           "sha256": hashlib.sha256(body).hexdigest() if body else "", "body_kept": "no", "robots": rob,
           "script_sha256": hashlib.sha256(open(__file__, "rb").read()).hexdigest()}
    if st == 200 and body:
        labels, report = N.names_from_island(body, HASHES)
        out.update(report)
        if labels:
            normed = [N.normalise(x) for x in labels.values()]
            by_norm = {N.normalise(v): k for k, v in labels.items()}
            s = body.decode("utf-8", "replace")
            statuses = {}
            for rows in N._tables(s):
                head = [h.lower() for h in rows[0]]
                if head[:2] == ["created (utc)", "package"] and "status" in head:
                    si = head.index("status")
                    for r in rows[1:]:
                        if len(r) > si:
                            lab = by_norm.get(N.normalise(N._first_token(r[1])))
                            if lab and lab not in statuses:
                                statuses[lab] = clean(r[si], normed)
                    break
            out["island_status_by_label"] = {k: statuses.get(k, "no row") for k in sorted(statuses) or []}
            text = N._text(re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", " ", s))
            sents = [x.strip() for x in re.split(r"(?<=[.!?])\s+", text)]
            hits = [x for x in sents if "pypi" in x.lower() and DEC1.search(x) and REPORT.search(x)]
            out["states_1_december_report"] = bool(hits)
            out["sentences"] = [clean(x[:400], normed) for x in hits[:3]]
            m = re.search(r'"dateModified"\s*:\s*"([^"]{1,40})"', s)
            out["dateModified"] = m.group(1) if m else None
    body = None
    path = os.path.join(a.out, "island_status.json")
    with open(path, "w") as f:
        json.dump(out, f, indent=1)
    print(json.dumps({k: v for k, v in out.items() if k != "robots"}, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
