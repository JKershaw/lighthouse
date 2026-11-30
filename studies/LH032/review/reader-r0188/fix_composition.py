"""R-0188 reader review: what kinds of entries make up the Fix records, and
how the Fix timing looks among entries first listed after release vs at the
list's opening. Reads retained files only."""
import gzip, json, re, sys, collections, statistics
from datetime import datetime, timezone
p = sys.argv[1]
d = json.load(gzip.open(p))
REL = datetime(2026,10,21,13,30,tzinfo=timezone.utc)
cve = "CVE-2026-109618"
fix = [e for e in d if e["first_recorded_per_cve"][cve]["Fix"]]
print("entries ever Fix:", len(fix))
sup = collections.Counter(e["supplier"] for e in fix)
print("distinct suppliers among ever-Fix:", len(sup))
print("top suppliers:", sup.most_common(15))
# Entries whose product name or notes mark them as a PHP runtime/distribution package
pat = re.compile(r"\bphp\b", re.I)
runtime_like = [e for e in fix if re.search(r"\bphp\s*(8|7|-?fpm|package|runtime|core|interpreter|binar)", e["product"], re.I)
                or re.search(r"^php", e["product"], re.I)]
print("ever-Fix entries whose product name starts with PHP or names a PHP package/runtime:", len(runtime_like))
for e in runtime_like[:40]:
    print("   ", e["supplier"], "|", e["product"])
# notes mentioning runtime's fix
rt_note = [e for e in fix if re.search(r"runtime|bundled php|php (package|version) ", e["notes"], re.I)]
print("ever-Fix entries whose notes mention runtime/bundled PHP:", len(rt_note))
# timing by day
def hrs(e):
    f = e["first_recorded_per_cve"][cve]["Fix"]
    t = f["time"] if isinstance(f, dict) else None
    return t
print("example Fix record field:", fix[0]["first_recorded_per_cve"][cve]["Fix"])

# Post hoc, crude: split ever-Fix entries by the name rule above (product
# name starts with "PHP" or names a PHP package/runtime) and compare timing.
def h(e):
    t = datetime.fromisoformat(e["first_recorded_per_cve"][cve]["Fix"]["time"])
    return (t - REL).total_seconds()/3600
rl = set(id(e) for e in runtime_like)
for name, grp in (("PHP-runtime-like by name", [e for e in fix if id(e) in rl]),
                  ("all other ever-Fix", [e for e in fix if id(e) not in rl])):
    hs = sorted(h(e) for e in grp)
    q = statistics.quantiles(hs, n=4, method="inclusive")
    print(f"{name}: n={len(hs)} median={statistics.median(hs):.1f}h q1={q[0]:.1f} q3={q[2]:.1f} "
          f"by d7={sum(x<=168 for x in hs)} d14={sum(x<=336 for x in hs)} max={max(hs):.1f}h")
# Status at head among all 976, by the same name rule
allrl = [e for e in d if re.search(r"\bphp\s*(8|7|-?fpm|package|runtime|core|interpreter|binar)", e["product"], re.I) or re.search(r"^php", e["product"], re.I)]
print("all entries runtime-like by name:", len(allrl), collections.Counter(e["status_at_head"][0] for e in allrl))
oth = [e for e in d if e not in allrl]
print("other entries:", len(oth), collections.Counter(e["status_at_head"][0] for e in oth))
