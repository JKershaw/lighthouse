"""R-0309 recheck: statuses agree across record, claims_basis.csv and tabulate.out; replay is stable.
Run from the repository root: python3 -I studies/LH059/review/r0309_recheck.py"""
import csv, hashlib, re, subprocess, sys, pathlib
R = pathlib.Path('studies/LH059')
FOUR = ['supported by the stated evidence', 'claimed without sufficient disclosed support', 'contradicted', 'unknown']
def head(st):
    parts = [p.strip() for p in st.split(';')]
    out = []
    for p in parts:
        hit = [f for f in FOUR if p.startswith(f)]
        out.append(hit[0] if hit else 'NOT ONE OF FOUR: ' + p)
    return out
rows = list(csv.DictReader(open(R/'tables/claims_basis.csv', encoding='utf-8')))
basis = {r['claim']: head(r['status']) for r in rows}
md = (R/'LH059.md').read_text(encoding='utf-8')
table = {}
for line in md.splitlines():
    m = re.match(r'\| (C\d[ab]?) .*\| ([^|]+) \|$', line)
    if m:
        table[m.group(1)] = head(m.group(2))
print('claim  claims_basis.csv statuses  |  Answer table statuses  | agree')
for c, b in basis.items():
    t = table.get(c, ['(not in Answer table)'])
    print(f'{c:8} {b} | {t} | {b == t if c in table else "n/a"}')
# Method rule as written: O1-only records -> cwsds; first-hand or unrepeatable check -> unknown
rule_unknown = {'C3', 'C7a', 'C8'}; rule_cwsds = {'C5'}
print('rule unknown rows:', {c: basis[c] for c in rule_unknown}, 'C6 vantage:', basis['C6'][1])
print('rule cwsds rows (C5, C6 goal, O1-only rows):', {c: basis[c] for c in ['C1','C2','C4','C5','added-1','added-2','added-4']}, 'C6 goal:', basis['C6'][0])
print('outside the rule:', {c: basis[c] for c in ['C7b', 'added-3']})
out = (R/'tables/tabulate.out').read_text(encoding='utf-8')
print('tabulate.out tally:'); print('\n'.join(l for l in out.splitlines() if l.startswith('  ') and ':' in l and ('support' in l or 'unknown:' in l)))
def h():
    return {p.name: hashlib.sha256(p.read_bytes()).hexdigest()[:16] for p in sorted((R/'tables').iterdir())}
a = h(); subprocess.run([sys.executable, '-I', str(R/'scripts/tabulate.py')], check=True, capture_output=True); b = h()
print('replay byte-identical to committed working tables:', a == b)
