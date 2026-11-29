"""R-0183: independent check of LH053 record version 0.1.

Written by the evidence reviewer on 29 November 2026 from studies/LH053/brief.md
(protocol 0.1), not from scripts/tabulate.py. Reads only the retained gzipped
bodies and read_log.json files under studies/LH053/data/. Standard library only,
no network request. Replay:

    python3 -I studies/LH053/review/r0183_check.py > studies/LH053/review/r0183_check_output.txt
"""
import gzip, hashlib, json, os, re, statistics, sys
from datetime import date, datetime, timedelta, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(os.path.dirname(HERE), "data")
PKG = {"L": "@wppconnect-team/wppconnect", "S": "@wppconnect/server"}
VERS = {"L": ["2.4.1", "2.4.3", "2.4.0"], "S": ["2.10.82", "2.10.83", "2.10.81"]}


def body(d, f):
    with gzip.open(os.path.join(DATA, d, f), "rb") as fh:
        return fh.read()


def log(d):
    with open(os.path.join(DATA, d, "read_log.json")) as fh:
        return {e["name"]: e for e in json.load(fh)}


reads = sorted(x for x in os.listdir(DATA) if x.startswith("read-"))
pre = sorted(x for x in os.listdir(DATA) if x.startswith("pre-brief-"))
out = []
p = out.append

# ---- 0. hashes and statuses
p("0. Bodies, statuses and hashes")
n = match = mism = nc = 0
statuses = []
for d in reads + pre:
    for name, e in log(d).items():
        n += 1
        b = body(d, e["file"])
        ok = hashlib.sha256(b).hexdigest() == e["sha256"] and len(b) == e["bytes"]
        if e.get("emails_withheld", 0):
            nc += 1
        elif ok:
            match += 1
        else:
            mism += 1
            p(f"   MISMATCH {d} {name}")
        if d.startswith("read-"):
            statuses.append((d, name, e["status"], e["start_utc"], e["finish_utc"]))
p(f"   bodies {n}: match {match}, mismatch {mism}, emails withheld (not comparable) {nc}")
p(f"   outcome requests {len(statuses)}, HTTP 200 {sum(s[2]==200 for s in statuses)}; others: "
  + "; ".join(f"{d} {nm} {st}" for d, nm, st, *_ in statuses if st != 200))
for d in reads:
    ss = [s for s in statuses if s[0] == d]
    p(f"   {d}: first start {min(s[3] for s in ss)}, last finish {max(s[4] for s in ss)}")

# ---- 1. clock rule, P, Sigma, D, V
def rng(d, k, which):
    e = log(d)[f"{k}_range_{which}"]
    if e["status"] != 200:
        return None
    return json.loads(body(d, e["file"]))


p("\n1. Clock rule and sum check (my code)")
W = {"L": {}, "S": {}}          # end date -> dict
days = {"L": {}, "S": {}}       # day -> set of values seen
raw_unknown = {}
for d in reads:
    for k in "LS":
        a, b = rng(d, k, "before"), rng(d, k, "after")
        for r in (a, b):
            if r:
                for x in r["downloads"]:
                    days[k].setdefault(x["day"], set()).add(x["downloads"])
        ve = log(d)[f"{k}_versions"]
        vers = json.loads(body(d, ve["file"]))["downloads"] if ve["status"] == 200 else None
        held = False
        if a and b and vers is not None:
            s0 = date.fromisoformat(a["start"]); e0 = date.fromisoformat(a["end"])
            exp = [str(s0 + timedelta(i)) for i in range(7)]
            held = (a["start"] == b["start"] and a["end"] == b["end"] and (e0 - s0).days == 6
                    and [x["day"] for x in a["downloads"]] == exp
                    and [x["day"] for x in b["downloads"]] == exp
                    and [x["downloads"] for x in a["downloads"]] == [x["downloads"] for x in b["downloads"]])
        P = sum(x["downloads"] for x in a["downloads"]) if a else None
        S = sum(vers.values()) if vers is not None else None
        end = a["end"] if a else None
        if held:
            D = S - P
            V = {}
            for v in VERS[k]:
                if v in vers:
                    V[v] = vers[v] if D == 0 else ((max(0, vers[v] - D), vers[v]) if D > 0 else (vers[v], vers[v] - D))
                else:
                    V[v] = "none in npm's counts" if D == 0 else "no record"
            W[k][end] = {"P": P, "S": S, "D": D, "V": V, "read": d}
            p(f"   {d} {k} window {a['start']}..{end}: HELD, P {P}, Sigma {S}, D {D}; " + ", ".join(f"{v} {V[v]}" for v in VERS[k]))
        else:
            why = "request 3 status %s" % log(d)[f"{k}_range_after"]["status"] if not b else "rule failed"
            p(f"   {d} {k} window ending {end}: UNKNOWN ({why}); every V unknown, absent key = no record")
            raw_unknown[(k, end)] = {v: vers.get(v, "absent") for v in VERS[k]} | {"Sigma": S, "P(req1)": P}
p(f"   outside the protocol, unknown windows as answered: {raw_unknown}")

dis = {k: [dd for dd, s in days[k].items() if len(s) > 1] for k in "LS"}
p(f"   day values disagreeing between answers: {dis}")
daily = {k: {dd: next(iter(s)) for dd, s in sorted(days[k].items())} for k in "LS"}

# ---- day counts
def Vof(k, v, end):
    w = W[k].get(end)
    return None if w is None else w["V"][v]


ends = ["2026-11-%02d" % i for i in (16, 17, 18, 19, 20, 21)]
p("\n2. Day counts")
dc = {}
for k, v in (("L", "2.4.1"), ("S", "2.10.82")):
    seq = {e: Vof(k, v, e) for e in ends + ["2026-11-28"]}
    dd = {}
    for i in range(1, 6):
        a, b = seq[ends[i]], seq[ends[i - 1]]
        dd[ends[i][-2:]] = (a - b) if isinstance(a, int) and isinstance(b, int) else "unknown"
    dc[v] = (seq, dd)
    p(f"   {v}: V by window end {seq}")
    p(f"   {v}: d(17..21) {dd}")
s82 = dc["2.10.82"][0]
p(f"   2.10.82 d(20)+d(21) = V(21)-V(19) = {s82['2026-11-21']} - {s82['2026-11-19']} = {s82['2026-11-21'] - s82['2026-11-19']}")
s41 = dc["2.4.1"][0]
p(f"   2.4.1 V(21) = {s41['2026-11-21']}; check 398+sum(d17..21) = {s41['2026-11-16'] + sum(dc['2.4.1'][1].values())}")

# ---- measure 1
p("\n3. Measure 1")
L, S = daily["L"], daily["S"]
pl = L["2026-11-15"] + L["2026-11-16"]
v41 = s41["2026-11-16"]
p(f"   2.4.1 V(16) {v41}; library 15+16 Nov {L['2026-11-15']}+{L['2026-11-16']} = {pl}; share {v41/pl:.4f}")
p(f"   d(16) resting on StepSecurity's 155: {v41-155}; V(16) >= 155: {v41 >= 155}")
v82 = s82["2026-11-16"]
p(f"   2.10.82 d(16) {v82}; server 16 Nov {S['2026-11-16']}; share {v82/S['2026-11-16']:.4f}")
p(f"   2.4.3 in W(16): {Vof('L','2.4.3','2026-11-16')}; 2.10.83 in W(16): {Vof('S','2.10.83','2026-11-16')}")

# ---- measure 3
p("\n4. Measure 3")
t = lambda s: datetime.fromisoformat(s.replace("Z", "+00:00"))
pub41, end41, pub40 = t("2026-11-15T23:31:48.103Z"), t("2026-11-16T04:03:46.148Z"), t("2026-11-13T21:24:32.294Z")
m41 = (end41 - pub41).total_seconds() / 60
m40 = ((pub41 - pub40) + (t("2026-11-17T00:00:00Z") - end41)).total_seconds() / 60
p(f"   minutes 2.4.1 latest {m41:.4f} (brief 271.97); 2.4.0 latest 13..16 Nov {m40:.4f} (brief 4,203.49)")
v40 = Vof("L", "2.4.0", "2026-11-16")
p40 = sum(L["2026-11-%02d" % i] for i in (13, 14, 15, 16))
I41 = (v41 / pl) / (271.97 / 2880)
I40 = (v40 / p40) / (4203.49 / 5760)
r = I41 / I40
p(f"   I(2.4.1) = ({v41}/{pl})/(271.97/2880) = {I41:.4f}")
p(f"   I(2.4.0) = ({v40}/{p40})/(4203.49/5760) = {I40:.4f}")
p(f"   ratio {r:.4f}; reading: {'as the ordinary release' if 0.5 <= r <= 2 else ('more' if r > 2 else 'less')}")
p(f"   with computed minutes instead: ratio {((v41/pl)/(m41/2880))/((v40/p40)/(m40/5760)):.4f}")
p(f"   sensitivity: V41 for ratio 2 = {2*v41/r:.1f}; ratio change per fetch of 2.4.1 {r/v41:.4f}; ratio with 2.4.0 +1 {I41/((v40+1)/p40/(4203.49/5760)):.4f}")

# ---- measure 4
p("\n5. Measure 4")
v81 = Vof("S", "2.10.81", "2026-11-16")
p81 = sum(S["2026-11-%02d" % i] for i in (13, 14, 15, 16))
p(f"   2.10.81 V(16) {v81}; server 13..16 Nov {p81}; share {v81/p81:.4f}")

# ---- measure 5
p("\n6. Measure 5")
for k in "LS":
    allD = ["2026-11-%02d" % i for i in range(10, 29)]
    missing = [x for x in allD if x not in daily[k]]
    oth = {x: daily[k][x] for x in allD if x not in ("2026-11-15", "2026-11-16") and x in daily[k]}
    mn = min(oth, key=oth.get); mx = max(oth, key=oth.get)
    p(f"   {k}: 15 Nov {daily[k]['2026-11-15']}, 16 Nov {daily[k]['2026-11-16']}; others n={len(oth)} median {statistics.median(oth.values())} range {oth[mn]} ({mn}) to {oth[mx]} ({mx}); missing {missing}")
    p(f"      {[daily[k][x] for x in allD if x in daily[k]]}")
w28 = W["S"]["2026-11-28"]
other6 = w28["P"] - S["2026-11-24"]
p(f"   post hoc arithmetic: server W(28) P {w28['P']}, 2.10.82 {w28['V']['2.10.82']} ({w28['V']['2.10.82']/w28['P']:.4f}), others {w28['P']-w28['V']['2.10.82']}; 24 Nov {S['2026-11-24']}; other six days {other6}; lower bound {w28['V']['2.10.82']-other6}")

# ---- measure 6
p("\n7. Measure 6: registry documents")
for k in "LS":
    prev = None
    for d in pre[:1] + reads + pre[1:]:
        doc = json.loads(body(d, log(d)[f"{k}_packument"]["file"]))
        listed = set(doc.get("versions", {}))
        tm = doc.get("time", {})
        row = [f"latest={doc['dist-tags'].get('latest')}", f"modified={tm.get('modified')}", f"n={len(listed)}",
               f"unpublished={'unpublished' in tm}"]
        for v in VERS[k]:
            dep = doc["versions"].get(v, {}).get("deprecated")
            row.append(f"{v}:listed={v in listed},time={tm.get(v)},dep={'yes' if dep else 'no'}")
        if prev is not None:
            row.append(f"added={sorted(listed-prev)} removed={sorted(prev-listed)}")
        prev = listed
        p(f"   {d} {k} " + " ".join(row))
    doc = json.loads(body(pre[0], log(pre[0])[f"{k}_packument"]["file"]))
    p(f"   deprecation {VERS[k][0]}: {doc['versions'][VERS[k][0]]['deprecated']}")
for d in pre:
    for k in "LS":
        o = json.loads(body(d, log(d)[f"{k}_osv"]["file"]))
        for v in o.get("vulns", []):
            aff = [(a["package"]["name"], a.get("versions")) for a in v.get("affected", [])]
            p(f"   OSV {d} {k} {v['id']} aliases={v.get('aliases')} published={v.get('published')} modified={v.get('modified')} withdrawn={v.get('withdrawn')} affected={aff}")

# ---- StepSecurity quote
p("\n8. StepSecurity's 155 sentence")
q = "npm recorded 155 downloads of it, but for a window ending November 15 that covers only about 28 minutes of that period, so 155 is a floor, not a count of affected systems"
for d in pre:
    html = body(d, log(d)["stepsecurity_post"]["file"]).decode("utf-8", "replace")
    txt = re.sub(r"<[^>]+>", "", html)
    txt = re.sub(r"\s+", " ", txt.replace("&nbsp;", " ").replace("&#x27;", "'").replace("&#39;", "'"))
    i = txt.find("155")
    p(f"   {d}: exact sentence present: {q in txt}; context: ...{txt[max(0,i-200):i+200]}...")

# ---- outside the protocol: keys against listing
p("\n9. Outside the protocol: per-version keys against the registry's listing")
for d in reads:
    for k in "LS":
        vers = json.loads(body(d, log(d)[f"{k}_versions"]["file"]))["downloads"]
        listed = set(json.loads(body(d, log(d)[f"{k}_packument"]["file"]))["versions"])
        nl = sorted(listed - set(vers)); kn = sorted(set(vers) - listed)
        p(f"   {d} {k}: keys {len(vers)}, listed {len(listed)}, zero values {sum(1 for x in vers.values() if x == 0)}, "
          f"listed without key {len(nl) if len(nl) > 8 else nl}, keys not listed {kn}")
print("\n".join(out))
