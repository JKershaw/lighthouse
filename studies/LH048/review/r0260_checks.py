"""R-0260: further checks of LH048 interim (record 0.1) facts against raw retained bodies and read logs.
Offline; reads only studies/LH048/data/. Replay:
python3 -I studies/LH048/review/r0260_checks.py > studies/LH048/review/r0260_checks.txt
"""
import gzip
import json
import re
from collections import Counter
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
READS = sorted(p for p in DATA.iterdir() if p.is_dir() and p.name.startswith("read-"))
DISC = DATA / "discover-2026-11-10T1416Z"
CHAINS = ["CVE-2026-33096", "CVE-2026-43715", "CVE-2026-98432", "CVE-2026-113192"]


def load(p):
    return json.loads(gzip.open(p).read())


def text(p):
    t = gzip.open(p).read().decode("utf8", "replace")
    t = re.sub(r"<script.*?</script>|<style.*?</style>", " ", t, flags=re.S)
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", t))


# read-log windows and page facts
for d in [DISC] + READS:
    log = json.load(open(d / "read_log.json"))
    print(d.name, "first start", min(e["start_utc"] for e in log), "last finish", max(e["finish_utc"] for e in log), "entries", len(log))
    for e in log:
        if e["name"] in ("post", "chrome_release", "apple_note"):
            print(f"   {e['name']}: status {e['status']} bytes {e['bytes']} lm {e.get('last_modified')!r} sha {e['sha256'][:12]}")

# Chrome note: entries, credits, words
for d in [DISC] + READS:
    p = d / "chrome_release.raw.gz"
    t = text(p)
    ents = re.findall(r"(Critical|High|Medium|Low) (CVE-\d{4}-\d+): ([^.]*)\. Reported by ([^.]*?) on", t)
    fixes = re.search(r"includes (\d+) security fixes", t)
    ge = [c for _, c, _, by in ents if "Xinyang Ge" in by]
    print(d.name, "chrome entries", len(set(c for _, c, _, _ in ents)), "says fixes", fixes and fixes.group(1),
          "Xinyang Ge credited", len(ge))
    if d.name.endswith("12-07T1413Z") or d.name.startswith("discover"):
        words = {c: w for w, c, _, _ in ents}
        linked = [c for c in ge if c != "CVE-2026-113192"]
        print("   linked words", Counter(words[c] for c in linked), "113309:", words.get("CVE-2026-113309"), "113192:", words.get("CVE-2026-113192"))
        others = ["Carlini", "Dworken", "Morris", "Nasr", "Rohlf", "Tong", "Anthropic", "Claude"]
        print("   other contributor names in credits:", [(c, by) for _, c, _, by in ents if any(o in by for o in others)])

# Linked set at baseline and last read: CISA ADP and NVD
for r in (READS[0], READS[-1]):
    adp = Counter()
    prim = []
    for p in sorted(r.glob("cve_org_*.raw.gz")):
        cve = p.name[8:-7]
        if cve in CHAINS:
            continue
        c = load(p)
        for a in c["containers"].get("adp", []):
            for m in a.get("metrics", []):
                if "cvssV3_1" in m:
                    adp[m["cvssV3_1"]["baseScore"]] += 1
        n = load(r / f"nvd_{cve}.raw.gz")["vulnerabilities"][0]["cve"]
        for k, l in n.get("metrics", {}).items():
            for m in l:
                if m.get("type") == "Primary":
                    prim.append((cve, k, m["cvssData"]["baseScore"]))
    print(r.name, "linked CISA ADP cvss3.1 counts", dict(adp), "NVD Primary", prim)

# CVE record dateUpdated per read for the chains
for cve in CHAINS:
    print(cve, "dateUpdated:", [load(r / f"cve_org_{cve}.raw.gz")["cveMetadata"]["dateUpdated"] for r in READS],
          "datePublished", load(READS[0] / f"cve_org_{cve}.raw.gz")["cveMetadata"]["datePublished"])

# Linux CVE record: references diff 30 Nov -> 7 Dec, and any other diffs
a = load(READS[3] / "cve_org_CVE-2026-98432.raw.gz")
b = load(READS[4] / "cve_org_CVE-2026-98432.raw.gz")
ra = {x["url"] for x in a["containers"]["cna"].get("references", [])}
rb = {x["url"] for x in b["containers"]["cna"].get("references", [])}
print("Linux refs added:", len(rb - ra), "removed:", len(ra - rb))
a["containers"]["cna"].pop("references"); b["containers"]["cna"].pop("references")
a["cveMetadata"].pop("dateUpdated"); b["cveMetadata"].pop("dateUpdated")
a["containers"]["cna"]["providerMetadata"].pop("dateUpdated", None); b["containers"]["cna"]["providerMetadata"].pop("dateUpdated", None)
print("Linux record otherwise equal:", a == b)
a = load(READS[3] / "cve_org_CVE-2026-33096.raw.gz")
b = load(READS[4] / "cve_org_CVE-2026-33096.raw.gz")
a["cveMetadata"].pop("dateUpdated"); b["cveMetadata"].pop("dateUpdated")
print("Windows record equal apart from cveMetadata.dateUpdated:", a == b)

# Post: heading and dateModified
for r in (READS[3], READS[4]):
    raw = gzip.open(r / "post.raw.gz").read().decode("utf8", "replace")
    dm = re.findall(r'"dateModified"\s*:\s*"([^"]+)"', raw)
    dp = re.findall(r'"datePublished"\s*:\s*"([^"]+)"', raw)
    t = text(r / "post.raw.gz")
    print(r.name, "post dateModified", set(dm), "datePublished", set(dp),
          "'Authors & acknowledgements'" , ("Authors &amp; acknowledgements" in t) or ("Authors & acknowledgements" in t),
          "'Acknowledgments'", "Acknowledgments" in t)

# EPSS response fields at last read
e = load(READS[-1] / "epss_0.raw.gz")
print("EPSS top-level keys", sorted(e), "item keys", sorted({k for d in e["data"] for k in d}))
