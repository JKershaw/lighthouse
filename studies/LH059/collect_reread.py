#!/usr/bin/env python3
"""LH059 reread collector (rows LH059-read-2026-12-08, LH059-read-2026-12-15), implementing the
brief's "Rereads" paragraph (protocol 0.1): D1, D2 and D3 again, one GET each, in the default
strict robots mode (recurring collection, access=None), no new document. It reuses
collect_read1.py's request, logging and field extraction with ACCESS switched to strict, and
changes nothing in the brief.

Usage: LIGHTHOUSE_PROVIDER=anthropic python3 -I studies/LH059/collect_reread.py <label> <localdir>

D2 is tried by the brief's first route only (api.github.com global advisories by CVE id), since a
reread is one GET per document. D1's body is not kept at a reread: read 1's retained text is the
earliest version, and the comparison (page dates, the received hash, and which text lines differ
from read 1's D1.txt after the same pattern withholding) is written as a derived file. Lines that
differ are counted and located, not quoted, because read 1 withheld two mechanism passages by
hand; whether a differing line is a real change or a withheld passage is judged from the local
copy and recorded in the derived file's notes. Nothing fetched is executed; no link is followed.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import collect_read1 as c1  # noqa: E402

c1.ACCESS = None  # strict (recurring) mode at the rereads
URLS = [
    "D1=https://aws.amazon.com/blogs/security/chinese-nexus-actors-cairn-ai-agents-found-a-zero-day-on-their-own/",
    "D2=https://api.github.com/advisories?cve_id=CVE-2026-133968",
    "D3=https://cveawg.mitre.org/api/cve/CVE-2026-133968",
]
READ1 = os.path.join(HERE, "data", "read-2026-11-25T1415Z")


def page_dates(html):
    out = {}
    for k in ("article:published_time", "article:modified_time"):
        m = re.search(r'<meta[^>]+property="%s"[^>]+content="([^"]+)"' % re.escape(k), html)
        out[k] = m.group(1) if m else None
    return out


def compare_D1(label, localdir):
    out = c1.outdir(label)
    recs = [json.loads(l) for l in open(os.path.join(out, "fetch_log.jsonl"))]
    rec = [r for r in recs if r["id"] == "D1"][-1]
    p = os.path.join(localdir, "D1.html")
    if rec.get("outcome") != "received" or not os.path.exists(p):
        ex = {"outcome": "unavailable at this read", "detail": rec.get("outcome"), "status": rec.get("status")}
    else:
        body = open(p, "rb").read()
        html = body.decode("utf-8", "replace")
        new, _ = c1.withhold(c1.to_text(body).encode("utf-8"))
        new_lines = [l.strip() for l in new.decode("utf-8").splitlines() if l.strip()]
        old_lines = [l.strip() for l in open(os.path.join(READ1, "D1.txt"), encoding="utf-8").read().splitlines() if l.strip()]
        os_, ns = set(old_lines), set(new_lines)
        only_new = [i for i, l in enumerate(new_lines) if l not in os_]
        only_old = [i for i, l in enumerate(old_lines) if l not in ns]
        ex = {"outcome": "received", "page_dates": page_dates(html),
              "last_modified_header": (rec.get("headers") or {}).get("Last-Modified"),
              "read1_page_dates": {"article:published_time": "2026-11-20T10:30:13-07:00",
                                   "article:modified_time": "2026-11-20T10:30:13-07:00"},
              "read1_received_sha256": "4bb11ce7cc735e13f719843ad5b5dbb0f189a8b235f96c2c3ac368700009399a",
              "nonblank_lines": {"read1_retained_text": len(old_lines), "this_read": len(new_lines)},
              "lines_only_in_this_read": {"count": len(only_new), "indexes": only_new[:50],
                                          "lengths": [len(new_lines[i]) for i in only_new[:50]]},
              "lines_only_in_read1_text": {"count": len(only_old), "indexes": only_old[:50],
                                           "lengths": [len(old_lines[i]) for i in only_old[:50]]},
              "body_kept": "no: a reread keeps no body; read 1's retained text is the earliest version"}
    c1.write_derived(os.path.join(out, "derived", "D1.json"), rec.get("final_url") or rec["requested_url"],
                     "reread comparison only (brief, Rereads); no body kept", ex,
                     read_utc=rec["started"], finish_utc=rec.get("finished"), http_status=rec.get("status"),
                     content_type=rec.get("content_type"), bytes=rec.get("received_bytes"),
                     sha256=rec.get("received_sha256"), used_for="LH059 D1 reread, brief protocol 0.1")
    print(json.dumps(ex, indent=1))


if __name__ == "__main__":
    label, localdir = sys.argv[1], sys.argv[2]
    c1.fetch(label, localdir, URLS)
    compare_D1(label, localdir)
