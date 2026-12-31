#!/usr/bin/env python3
"""Evidence review R-0374: an own recount of LH076's figures, offline. Shares no code with scripts/.

  python3 -I studies/LH076/review/recount.py > studies/LH076/review/recount.txt
"""
import csv
import json
import pathlib
import re

D = pathlib.Path(__file__).resolve().parent.parent / "data"
fr = list(csv.DictReader(open(D / "frame.csv", encoding="utf-8")))
ce = {int(r["n"]): r for r in csv.DictReader(open(D / "census.csv", encoding="utf-8"))}
se = list(csv.DictReader(open(D / "searches.csv", encoding="utf-8")))
fe = [json.loads(x) for x in open(D / "fetchlog.jsonl", encoding="utf-8") if x.strip()]
name = {int(r["n"]): r["country"] for r in fr}
dom = {int(r["n"]): r["domain"] for r in fr}


def host(u):
    return re.sub(r":\d+$", "", re.sub(r"^https?://", "", u, flags=re.I).split("/")[0].split("?")[0]).lower()


def on(n, u):
    return re.search(r"(^|\.)" + re.escape(dom[n]) + "$", host(u)) is not None


print("frame", len(fr), "census", len(ce), "searches", len(se), "requests", len(fe))
for k in ("monthly", "part", "other counts", "unreadable", "none found", "not searched"):
    w = [n for n in ce if ce[n]["class"] == k]
    print(k, len(w), [name[n] for n in w])
print("answered 200:", sum(f["status"] == 200 for f in fe), "other:", [(f["n"], f["status"], f["note"][:40]) for f in fe if f["status"] != 200])
print("most requests for one authority:", max(sum(f["n"] == n for f in fe) for n in name))
t = sorted([r["searched_utc"] for r in se] + [f["read_utc"] for f in fe])
print("first and last logged:", t[0], t[-1], "| per authority searches:", {sum(int(r["n"]) == n for r in se) for n in name})
lim = [r for r in se if re.search(r"\bsite:", r["query"])]
print("limited searches:", len(lim), "all to the frame's domain:", all(r["query"].endswith("site:" + dom[int(r["n"])]) for r in lim))
tot = own = zero = 0
for r in lim:
    us = r["result_addresses"].split()
    k = sum(on(int(r["n"]), u) for u in us)
    tot, own, zero = tot + len(us), own + k, zero + (k == 0)
print("results", tot, "on domain", own, "share %.1f%%" % (100 * own / tot), "searches with none", zero)
for lab in (0, 1):
    part = [r for i, r in enumerate(lim) if i % 2 == lab]
    k = [sum(on(int(r["n"]), u) for u in r["result_addresses"].split()) for r in part]
    print("  local wording" if lab == 0 else "  English wording", len(part), "on domain", sum(k), "of", sum(len(r["result_addresses"].split()) for r in part), "none in", k.count(0))
never = [n for n in name if not any(on(n, u) for r in se if int(r["n"]) == n for u in r["result_addresses"].split())]
print("no result on the listed domain in any search:", len(never), [(name[n], ce[n]["class"]) for n in never])
ok = {f["n"] for f in fe if f["status"] == 200}
nf = [n for n in ce if ce[n]["class"] == "none found"]
a = [n for n in nf if n not in ok]
print("none found with no page read:", len(a), [name[n] for n in a])
print("  in both lists of nine:", [name[n] for n in a if n in never])
print("  no page read, but own-domain results came up:", [name[n] for n in a if n not in never])
for k in range(17, 21):
    seen = [ce[n]["class"] for n in ce if n <= k]
    print("stop after", k, name[k], ": found", seen.count("monthly"), "ceiling-like figure", seen.count("monthly") + seen.count("unreadable") + len(ce) - k)
print("--- own-domain results by authority (all three searches), unique, * = requested")
req = {f["url"] for f in fe}
for n in name:
    us = list(dict.fromkeys(u for r in se if int(r["n"]) == n for u in r["result_addresses"].split() if on(n, u)))
    print(n, name[n], ce[n]["class"], len(us))
    for u in us:
        print("    %s %s" % ("*" if u in req else " ", u))
print("--- the authorities' other addresses seen in the results, post hoc")
alias = {2: "dataprotectionauthority.be", 18: "dss.llv.li", 20: "cnpd.public.lu", 30: "datainspektionen.se"}


def on2(n, u):
    return on(n, u) or (n in alias and re.search(r"(^|\.)" + re.escape(alias[n]) + "$", host(u)) is not None)


k = [sum(on2(int(r["n"]), u) for u in r["result_addresses"].split()) for r in lim]
print("limited searches with these counted:", sum(k), "of", tot, "%.1f%%" % (100 * sum(k) / tot), "searches with none", k.count(0))
print("no own result in any search:", [name[n] for n in name if not any(on2(n, u) for r in se if int(r["n"]) == n for u in r["result_addresses"].split())])
