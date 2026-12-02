#!/usr/bin/env python3
"""LH055 round 3 checks and tables, offline, standard library only. Nothing is fetched.

Usage (from the repository root):
  python3 -I studies/LH055/scripts/r3_tables.py > studies/LH055/scripts/r3_tables_output.txt

1. Hashes of the round 3 retained bodies (S05 as first read on 18 November; S15, S16, S17) against the
   fetch logs and the withholding pass files.
2. Every round 3 passage in claims.csv (S05, S15, S16, S17) occurs verbatim (whitespace normalised) in
   the retained text at its line range, carries no withheld marker and has a campaign; S05 passages
   also occur in the 1 December copy.
3. Every claim id in links_r3.csv exists and belongs to its source; status counts.
4. Panel comparison across the baseline and the nine dated reads: normalised extracted text per
   endpoint, lines differing from the previous read and from the first copy, and P03's dateModified.
5. Counts and absence checks the record relies on.
6. Budget against the brief.
"""
import csv, difflib, gzip, hashlib, json, os, re
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
STUDY = os.path.dirname(HERE)
D = os.path.join(STUDY, "data")
R3 = {"S05", "S15", "S16", "S17"}
READS = ["baseline-2026-11-17T2030Z", "read-2026-11-18T1417Z", "read-2026-11-19T1417Z", "read-2026-11-20T1416Z",
         "read-2026-11-21T1414Z", "read-2026-11-22T1412Z", "read-2026-11-23T1418Z", "read-2026-11-24T1416Z",
         "read-2026-11-27T1414Z", "read-2026-12-01T1414Z"]
INTAKE = {"S15": ("intake-2026-11-18T1419Z", "H01"), "S16": ("intake-2026-11-27T1415Z", "H02"),
          "S17": ("intake-2026-12-01T1416Z", "H03")}


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


def normw(s):
    """As norm, with every withholding marker (and any partial octets before it) made one token, since
    the collector's marker names and the second pass changed between the baseline and later reads, and with
    link numbers dropped."""
    s = re.sub(r"\[[^\]]*withheld[^\]]*\]", "[W]", s)
    s = re.sub(r"(\d{1,3}\.){1,3}\[W\]", "[W]", s)
    s = re.sub(r"\[W\]/\d{1,2}", "[W]", s)  # network suffixes, which later passes swallow into the marker
    s = re.sub(r"\s*\[\d+\]", "", s)  # link numbers, which shift when a page adds or drops a link
    return norm(s)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def load(path):
    return json.load(open(path)) if os.path.exists(path) else {}


def txt(rel):
    return open(os.path.join(D, rel), encoding="utf-8").read()


def check_hash(label, fid):
    log = {json.loads(l)["id"]: json.loads(l) for l in open(os.path.join(D, label, "fetch_log.jsonl"))}
    r = log[fid]
    body = gzip.open(os.path.join(D, label, r["retained_body"])).read()
    p2 = load(os.path.join(D, label, "withholding_pass2.json")).get(fid, {})
    p3 = load(os.path.join(D, label, "withholding_pass3.json")).get(fid, {})
    if p2.get("body"):
        ok_b = r["retained_sha256"] == p2["body"]["sha256_before"] and sha(body) == p2["body"]["sha256_after"]
    else:
        ok_b = sha(body) == r["retained_sha256"]
    t = open(os.path.join(D, label, r["retained_text"]), "rb").read()
    if p3.get("text"):
        ok_t = sha(t) == p3["text"]["sha256_after"]
        tnote = "text = pass 3 'after'"
    elif p2.get("text"):
        ok_t = sha(t) == p2["text"]["sha256_after"]
        tnote = "text = pass 2 'after'"
    else:
        ok_t = True
        tnote = "text has no logged hash (sha256 %s)" % sha(t)[:16]
    print(f"{label} {fid}: body {'match' if ok_b else 'DIFFERS'}; {tnote}: {'match' if ok_t else 'DIFFERS'}; "
          f"status {r['status']}, {r['received_bytes']} bytes received, started {r['started']}")
    return ok_b and ok_t


def main():
    ok = True
    print("== 1. round 3 retained hashes")
    ok &= check_hash("read-2026-11-18T1417Z", "P05")
    for s, (label, fid) in INTAKE.items():
        ok &= check_hash(label, fid)

    print("\n== 2. round 3 claim passages")
    claims = list(csv.DictReader(open(os.path.join(STUDY, "claims.csv"))))
    owner = {c["claim_id"]: c["source_id"] for c in claims}
    r3 = [c for c in claims if c["source_id"] in R3]
    bad = 0
    for c in r3:
        rel, _, lines = c["passage_locator"].partition(" lines ")
        a, _, b = lines.partition("-")
        a, b = int(a), int(b or a)
        t = txt(rel).split("\n")
        if norm(c["passage"]) not in norm(" ".join(t[a - 1:b])):
            print("NOT FOUND", c["claim_id"]); bad += 1
        if "withheld" in c["passage"] or not c["campaign"]:
            print("MARKER OR NO CAMPAIGN", c["claim_id"]); bad += 1
        if c["source_id"] == "S05":
            late = txt("read-2026-12-01T1414Z/text/P05.txt").split("\n")
            if norm(c["passage"]) not in norm(" ".join(late[a - 1:b])):
                print("NOT IN 1 DECEMBER COPY", c["claim_id"]); bad += 1
    nums = sorted(int(c["claim_id"][7:]) for c in r3)
    print(f"{len(r3)} round 3 claims checked (C{nums[0]} to C{nums[-1]}); {bad} problems; "
          f"claims.csv holds {len(claims)} rows in all")
    print("round 3 claims by source: " + ", ".join(f"{k} {v}" for k, v in sorted(Counter(c['source_id'] for c in r3).items())))
    bases = Counter(b.strip() for c in r3 for b in c["basis"].split(";"))
    print("round 3 basis labels: " + ", ".join(f"{k} {v}" for k, v in sorted(bases.items())))
    ok &= bad == 0

    print("\n== 3. round 3 link codings")
    links = list(csv.DictReader(open(os.path.join(STUDY, "links_r3.csv"))))
    lbad = 0
    seen = set()
    for l in links:
        key = (l["source_id"], l["link_id"])
        if key in seen:
            print("DUPLICATE", key); lbad += 1
        seen.add(key)
        for cid in [x.strip() for x in l["claim_ids"].split(";") if x.strip()]:
            if owner.get(cid) != l["source_id"]:
                print("BAD CLAIM REF", key, cid); lbad += 1
        if not l["campaign"]:
            print("NO CAMPAIGN", key); lbad += 1
    st = Counter(l["status"] for l in links)
    print(f"{len(links)} codings; {lbad} problems")
    for s in ["supported by the stated evidence", "claimed without sufficient disclosed support", "contradicted", "unknown"]:
        print(f"  {s}: {st.get(s, 0)}")
    for src in sorted({l['source_id'] for l in links}):
        c = Counter(l["status"].split()[0] for l in links if l["source_id"] == src)
        print(f"  {src}: " + ", ".join(f"{k} {v}" for k, v in sorted(c.items())))
    print("  bearing on Amazon's Campaign 1: %d" % sum(1 for l in links if not l["bears_on_amazon_campaign1"].startswith("no")))
    ok &= lbad == 0

    print("\n== 4. panel comparison across the baseline and nine dated reads (extracted text; whitespace, withholding markers and link numbers normalised)")
    for p in ["P01", "P02", "P03", "P04", "P05", "P06"]:
        prev, first, row = None, None, []
        for lab in READS:
            name = ("S" + p[1:]) if lab.startswith("baseline") else p
            path = os.path.join(D, lab, "text", name + ".txt")
            if not os.path.exists(path):
                row.append(f"{lab[5:15] if lab.startswith('read') else 'baseline'}: no text")
                continue
            lines = [normw(x) for x in open(path, encoding="utf-8").read().split("\n") if normw(x)]
            if prev is None:
                first = lines
                row.append(f"{lab[5:15] if lab.startswith('read') else 'baseline'}: first copy")
            else:
                n = sum(1 for d in difflib.ndiff(prev, lines) if d[:2] in ("- ", "+ "))
                row.append(f"{lab[5:15]}: {n}")
            prev = lines
        nfirst = sum(1 for d in difflib.ndiff(first, prev) if d[:2] in ("- ", "+ "))
        print(f"{p}: changed lines against the previous read: " + "; ".join(row))
        print(f"{p}: changed lines, first copy against 1 December: {nfirst}")
        for d in difflib.ndiff(first, prev):
            if d[:2] in ("- ", "+ "):
                print(f"    {d[:2]}{d[2:122]}")
    print("P03 dateModified by read:")
    for lab in READS:
        name = "S03" if lab.startswith("baseline") else "P03"
        m = re.search(rb'"dateModified":"([^"]*)"', gzip.open(os.path.join(D, lab, "bodies", name + ".raw.gz")).read())
        print(f"  {lab}: {m.group(1).decode() if m else 'none'}")
    a = [norm(x) for x in txt("read-2026-11-18T1417Z/text/P05.txt").split("\n")[42:170]]
    b = [norm(x) for x in txt("read-2026-12-01T1414Z/text/P05.txt").split("\n")[42:170]]
    print(f"P05 article lines 43 to 170 identical on 18 November and 1 December: {a == b}")
    ok &= a == b

    print("\n== 5. counts and absence checks")
    p05 = txt("read-2026-11-18T1417Z/text/P05.txt").split("\n")
    i = next(k for k, x in enumerate(p05) if x.startswith("Original (Chinese)"))
    j = next(k for k, x in enumerate(p05) if x.startswith("### Campaign 2"))
    print(f"Check Point's certificate campaign: {j - i - 1} rows in its operator-prompt table (lines {i + 2} to {j})")
    prose = "\n".join(p05[42:170]).lower()
    for term in ["api key", "llm key", "openai", "billing"]:
        print(f"S05 article text contains {term!r}: {term in prose}")
    hits = [k + 43 for k, x in enumerate(p05[42:170]) if "stolen" in x.lower()]
    print(f"S05 article lines containing 'stolen': {hits}; context: "
          + "; ".join(repr(re.search(r".{0,60}stolen.{0,30}", p05[h - 1]).group(0)) for h in hits))
    print(f"S05 article text: 'Campaign 2' prompts section says None: {p05[132].strip() == 'None. Beyond the initial task goals, the agents ran fully autonomously.'}; "
          f"gaming section the same: {p05[148].strip() == p05[132].strip()}")
    h01 = txt("intake-2026-11-18T1419Z/text/H01.txt").split("\n")
    print(f"S15 mentions Amazon: {'amazon' in ' '.join(h01).lower()}")
    art = [k + 1 for k, x in enumerate(h01) if "ARTEX" in x]
    print(f"S15 lines naming ARTEX: {art}; any inside its section on abusing and monetising AI access (lines 141 to 168): "
          f"{any(141 <= k <= 168 for k in art)}")
    print(f"S15 line 82 ('independently observed') names CAIRN and PentAGI, not ARTEX: "
          f"{'CAIRN' in h01[81] and 'PentAGI' in h01[81] and 'ARTEX' not in h01[81]}")
    h02 = txt("intake-2026-11-27T1415Z/text/H02.txt").lower()
    for term in ["abuse of azure ai services", "datadog", "amazon"]:
        print(f"S16 contains {term!r}: {term in h02}")
    r01 = txt("round2-2026-11-17T2124Z/text/R01.txt").lower()
    print(f"S08 contains 'five minutes': {'five minutes' in r01}")
    h03 = txt("intake-2026-12-01T1416Z/text/H03.txt").split("\n")
    body = "\n".join(h03[:117]).lower()
    for term in ["inference", "api key", "llm", "model"]:
        print(f"S17 article (lines 1 to 117) contains {term!r}: {term in body}")
    print(f"S17 indicator rows marked as Microsoft-attributed: {sum(1 for x in h03 if 'Microsoft attributes to Storm-0940' in x)}")

    print("\n== 6. budget against the brief")
    print("distinct documents read under the protocol: 18 (S01 to S17 and the weighed H04) of 24")
    print("discovery queries: 10 of 10; prospective intake: 3 of 4 admitted; dated panel reads: 9 of 9, six endpoints each")
    print("\n" + ("all checks passed" if ok else "CHECKS FAILED"))


if __name__ == "__main__":
    main()
