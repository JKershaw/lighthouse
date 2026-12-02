"""P-0011 reader-and-inference review of the synthesis (notes/R-0217-synthesis-reader.md), 2 December 2026.
Reads retained tables only. Run: python3 -I studies/LH010/review/P0011-synthesis-checks.py (from the repository root)."""
import csv, collections
from datetime import datetime

def rows(p):
    with open(p, newline='') as f:
        return list(csv.DictReader(f))

# 1. LH005: uv's share of mcp 1.27.0 downloads against its share of all mcp downloads, 3 to 22 April
print("1. LH005 installer shares (studies/LH005/data/mcp_installer_and_file_type_window.csv)")
for r in rows('studies/LH005/data/mcp_installer_and_file_type_window.csv'):
    if r['grouping'] == 'installer class' and r['group'] in ('uv', 'pip', 'poetry, pdm and other project managers'):
        allshare = 100 * int(r['downloads_3_to_22_april']) / int(r['denominator_3_to_22_april'])
        print(f"  {r['group']}: share of all mcp downloads 3-22 Apr {allshare:.2f}%; share of 1.27.0's downloads {r['share_of_all_1.27.0_downloads_pct']}%; 1.27.0 share within the installer {r['share_of_group_that_was_1.27.0_pct']}%")

# 2. Fix before advisory: LH008 (top 200, high/critical) and LH010 (top 500, any severity) qualifying lists
def tally(p, label):
    rs = rows(p)
    q = collections.Counter(r['qualifies'] for r in rs)
    print(f"2. {label} ({p}): rows {len(rs)}; qualifies {dict(q)}")
    notq = [r for r in rs if r['qualifies'] != 'yes']
    sev = collections.Counter(r['severity'] for r in notq)
    print(f"   non-qualifying by severity: {dict(sev)}")
tally('studies/LH008/data/qualifying_advisories.csv', 'LH008')
tally('studies/LH010/data/qualifying_advisories.csv', 'LH010')

# 3. LH010's non-qualifying records that are HIGH or CRITICAL and ranked within the top 200 (LH008's frame)
print("3. LH010 non-qualifying HIGH/CRITICAL records, all ranks, with rank")
for r in rows('studies/LH010/data/qualifying_advisories.csv'):
    if r['qualifies'] != 'yes' and r['severity'] in ('HIGH', 'CRITICAL'):
        print(f"   rank {r['rank']} {r['project']} {r['severity']} published {r['published'][:10]} fix uploaded {r['fixed_uploaded'][:10]} ({r['qualifies']})")
