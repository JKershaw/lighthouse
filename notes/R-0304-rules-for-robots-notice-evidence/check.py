"""R-0304: reproduce the figures in the 15 December 2026 later-evidence notice
of articles/rules-for-robots.md from the judged tables. Offline; reads only
committed CSVs. Run from the repository root:
    python3 -I notes/R-0304-rules-for-robots-notice-evidence/check.py
"""
import csv
from collections import Counter

W47 = "studies/LH047/data/reaudit-2026-W47/requests-judged.csv"
NOV8 = "studies/LH047/data/audit/requests-judged.csv"

rows = list(csv.DictReader(open(W47, newline="")))
a = [x for x in rows if x["counted"] == "audited"]
print("== Week 47 (16 to 22 November 2026) ==")
print("all rows", len(rows), Counter(x["counted"] for x in rows))
print("audited", len(a))
print("audited by kind x sent", Counter((x["kind"], x["sent"]) for x in a))
robots_reads = [x for x in a if x["kind"] == "robots"]
pages = [x for x in a if x["kind"] == "page"]
print("robots.txt reads", len(robots_reads), "page requests", len(pages))

for rule in ["R1", "R2", "K8", "R5", "R5_excl_robots", "R6", "R8", "overall_A", "overall_B"]:
    print(rule, dict(Counter(x[rule] for x in a)))

nc = lambda v: v.startswith("does not comply")
failA = [x for x in a if nc(x["overall_A"])]
print("\noverall A does not comply:", len(failA))
rule_sets = Counter(tuple(r for r in ["R1", "R4", "R5", "R6", "R7", "R8"] if nc(x[r])) for x in failA)
print("  rules broken (combination):", dict(rule_sets))
print("  R5 nc with robots reads counted:", sum(nc(x["R5"]) for x in a),
      "; of the 53, R5 only when robots reads counted:",
      sum(nc(x["R5"]) and not nc(x["R5_excl_robots"]) for x in failA))
print("  overall A if R5 excludes robots reads:",
      sum(nc(x["R1"]) or nc(x["R5_excl_robots"]) or nc(x["R6"]) for x in a))

print("\nR1 / R2 breaches, route:")
for x in a:
    if nc(x["R1"]) or nc(x["R2"]):
        print("  ", x["id"], x["practice"], "R1=" + x["R1"], "R2=" + x["R2"],
              "gated_in_code=" + x["gated_in_code"], "| note:", x["note"][:40], "| robots:", x["robots_prov"])
print("R1 verdicts by gated_in_code (pages):",
      dict(Counter((x["gated_in_code"], x["R1"]) for x in pages)))

print("\nR6 breaches (walls):")
for x in a:
    if nc(x["R6"]):
        print("  ", x["id"], x["practice"], x["utc"], x["status"], "|", x["R6_why"][:90])

print("\nUnknown overall A:", sum(x["overall_A"] == "unknown" for x in a))
unk = [x for x in a if x["overall_A"] == "unknown"]
print("  of them R8 unknown", sum(x["R8"] == "unknown" for x in unk),
      "; R1 unknown", sum(x["R1"] == "unknown" for x in unk),
      "; R5 unknown", sum(x["R5"] == "unknown" for x in unk))
def route(x):
    n = x["note"]
    if "WebFetch" in n:
        return "session fetch tool (WebFetch)"
    if "curl" in n:
        return "curl (Bash)"
    return "other: " + x["practice"]
print("  R8-unknown among the 159, by route:", dict(Counter(route(x) for x in unk if x["R8"] == "unknown")))
print("  all 150 R8 unknown, by practice:", dict(Counter(x["practice"] for x in a if x["R8"] == "unknown")))
print("  brief section 5 as written (unknown only where R1 unknown):",
      dict(Counter("nc" if nc(x["overall_A"]) else ("unk" if x["R1"] == "unknown" else "ok") for x in a)))

print("\nLH041 in week 47 (any row, any column study/log/practice):",
      sum("LH041" in (x["study"] + x["log"] + x["practice"]) for x in rows))

print("\n== 8 November 2026 ==")
r8 = list(csv.DictReader(open(NOV8, newline="")))
print("rows", len(r8))
print("R1", dict(Counter(x["R1"] for x in r8)))
b1 = [x for x in r8 if nc(x["R1"])]
print("R1 breaches by who, log:", Counter((x["who"], x["log"]) for x in b1).most_common())
coll_log = "studies/LH041/data/2026-11-08T1910Z/requests.csv"
coll = [x for x in r8 if x["log"] == coll_log]
lh041 = [x for x in r8 if x["who"] == "LH041"]
print("LH041 collector log rows", len(coll), "; who == 'LH041' rows", len(lh041),
      Counter(x["log"] for x in lh041))
print("collector's R1 breaches", sum(nc(x["R1"]) for x in coll))
rest_c = [x for x in r8 if x["log"] != coll_log]
rest_w = [x for x in r8 if x["who"] != "LH041"]
for label, rest in [("without the collector's log", rest_c), ("without who == 'LH041' (the record's 1,170)", rest_w)]:
    k = sum(nc(x["R1"]) for x in rest)
    print(f"{label}: {k} of {len(rest)} = {100*k/len(rest):.2f}%")
rest12 = [x for x in rest_c if nc(x["R1"])]
print("the 12, by source:", Counter(x["source"] for x in rest12), Counter(x["who"] for x in rest12))
rb8 = [x for x in rest_c if x["url"].rstrip("/").endswith("/robots.txt")]
print("8 Nov without the collector: robots.txt-read rows", len(rb8), "; other rows", len(rest_c) - len(rb8),
      f"; 12 of {len(rest_c)-len(rb8)} = {100*12/(len(rest_c)-len(rb8)):.2f}%")
print(f"week 47: 2 of {len(a)} = {100*2/len(a):.2f}%; pages only 2 of {len(pages)} = {100*2/len(pages):.2f}%")
print("8 Nov transcript-only rows", sum(x["source"] == "transcript" for x in r8),
      "; without the collector:", sum(x["source"] == "transcript" for x in rest_c))
logged_rest = [x for x in rest_c if x["source"] != "transcript"]
print(f"8 Nov logged-only without the collector: {sum(nc(x['R1']) for x in logged_rest)} of {len(logged_rest)}")
