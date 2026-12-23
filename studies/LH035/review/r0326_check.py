"""R-0326 evidence review: the I31 row against its page as held on 6 November 2026.
Run from the repository root: python3 -I studies/LH035/review/r0326_check.py
Offline: reads the retained README of cvelistV5 and recount.py's table as text."""
import re
from pathlib import Path
D = Path(__file__).resolve().parent.parent
t = (D / "data/reads-2026-11-06/47-I31-raw-githubusercontent-com-cveproject-cve.md").read_text(errors="replace")
print("passages naming KEV catalogue data in the CVE List's README:")
for line in t.splitlines():
    if "The CISA ADP is providing" in line or "(KEV)" in line:
        print("  ", line)
deps = set(re.findall(r'^    "(I\d\d)": \(', (D / "review/recount.py").read_text(), re.M))
print("rows counted by recount.py:", len(deps), "; I31 among them:", "I31" in deps)
print("with I31 -> I30 (CISA's catalogue):", len(deps | {"I31"}), "of 48")
# LH003's row for Open Source Insights, read from docs.deps.dev on 26 September 2026 (read again by R-0326, 23 December).
s = (D.parent / "LH003/sources.md").read_text()
row = next(l for l in s.splitlines() if l.startswith("| Open Source Insights"))
print("LH003's Open Source Insights row, population:", row.split("|")[3].strip())
print("I29 among the counted:", "I29" in deps)
print("with I31 -> I30 and I29 -> I32 (OSV):", len(deps | {"I31", "I29"}), "of 48")
