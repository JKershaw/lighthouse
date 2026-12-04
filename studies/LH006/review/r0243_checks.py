"""R-0243 reader review checks on LH006's retained data (offline; no network).
Run: python3 -I studies/LH006/review/r0243_checks.py from the repository root."""
import csv
from datetime import datetime
from pathlib import Path

D = Path(__file__).resolve().parent.parent / "data"
ts = lambda s: datetime.fromisoformat(s.replace("Z", "+00:00"))

tl = list(csv.DictReader(open(D / "image_timeline.csv")))
res = [r for r in tl if r["mcp_installed"] or r["reading"].startswith("no mcp")]
print("images read to a result:", len(res), "| with mcp:", sum(1 for r in res if r["mcp_installed"]))

mcp = list(csv.DictReader(open(D / "image_mcp.csv")))
b = [int(r["bytes_read"]) / 1e6 for r in mcp if r["mcp_installed"]]
print("MB read for images with mcp found: min %.1f max %.1f" % (min(b), max(b)))

pin = ts("2026-04-24T07:41:51Z")
rel = ts("2026-04-02T14:48:07Z")
for r in tl:
    if "agentcrew" in r["image"] and r["mcp_installed"] == "1.27.0":
        c = ts(r["created_utc"])
        auto = "automated (labelled)" if r["label_revision"] else "unlabelled, +07:00 build time"
        print("agentcrew %-22s built %s  %s  days before git pin %.1f  days after release %.1f  lock at build %s"
              % (r["tags"][:22], r["created_utc"], auto, (pin - c).total_seconds() / 86400,
                 (c - rel).total_seconds() / 86400, r["git_lock_at_build"]))
unread = [r for r in tl if "agentcrew" in r["image"]]
print("agentcrew images read:", len(unread), "(first CI build after release, 0.12.4 of 12 April, not read per LH006 Limits)")
