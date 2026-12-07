"""R-0269 (fresh recheck of the R-0259/R-0263 resolution, LH042 0.4).
Offline; reads only retained bodies. Run from the repository root:
python3 -I studies/LH042/review/r0269_names_and_shares.py
1. Recomputes the shares the resolution put in the Answer (55% and 44% of the
   total's +152,472 rise), independently of r0263_breakdown.py, and bounds the
   entries new to December's top ten (their rise cannot exceed their December figure).
2. Checks that no organisation named in either retained top-ten list, and no
   country, appears in the record, the brief, the review notes or the r0263/r0269
   outputs where the resolution says names are left out. It prints counts only,
   never names."""
import re, html
D = 'studies/LH042/data/'
def text(p):
    t = open(D + p, encoding='utf-8', errors='replace').read()
    t = re.sub(r'<script.*?</script>|<style.*?</style>', ' ', t, flags=re.S)
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', t)))
def lst(t, a, b):
    s = t[t.index(a) + len(a):t.index(b)]
    return {m.group(1).strip(): int(m.group(2).replace(',', '')) for m in re.finditer(r'([^\d,]+?)\s+([\d,]+)', s)}
tot = lambda t: int(re.search(r'Total exposed ([\d,]+)', t).group(1).replace(',', ''))
nov, dec = text('round4-2026-11-08/001.body'), text('index-2026-12-03T1414Z/001.body')
rise = tot(dec) - tot(nov)
print('total Nov', tot(nov), 'Dec', tot(dec), 'rise', rise)
names = {}
for kind, a, b in [('country', 'Top countries', 'Top organizations'), ('organisation', 'Top organizations', 'What this index')]:
    n, d = lst(nov, a, b), lst(dec, a, b)
    ch = sorted(((d[k] - n[k]) for k in d if k in n), reverse=True)
    new_max = max([d[k] for k in d if k not in n] or [0])
    print(f'{kind}: entries Nov {len(n)} Dec {len(d)}; two largest rises {ch[0]:+,} {ch[1]:+,} sum {ch[0]+ch[1]:+,} = {100*(ch[0]+ch[1])/rise:.1f}% of rise;'
          f' largest possible rise of an entry new to December {new_max:,} (< second largest: {new_max < ch[1]})')
    names[kind] = set(n) | set(d)
files = ['studies/LH042/LH042.md', 'studies/LH042/brief.md', 'notes/R-0259-lh042-interim-evidence.md',
         'notes/R-0263-lh042-interim-reader.md', 'studies/LH042/review/r0263_breakdown_output.txt',
         'studies/LH042/review/r0263_breakdown.py', 'studies/LH042/data/steps.txt',
         'studies/LH042/figure.svg', 'studies/LH042/data/table.md']
for f in files:
    try: s = open(f, encoding='utf-8').read()
    except FileNotFoundError: print(f, 'absent'); continue
    for kind in names:
        hits = sum(1 for k in names[kind] if re.search(r'\b' + re.escape(k) + r'\b', s))
        print(f'{f}: {kind} names found {hits}')

# 3. Parser check. r0263_breakdown.py reads names with [^\d,]+?, so a name that
#    contains a comma is cut to the text after its last comma, and two such names
#    can fall on one key. Re-parse allowing commas inside names (an entry ends at a
#    figure written with thousands separators), and compare. Keys are printed
#    masked (letters as x), never as names.
def lst2(t, a, b):
    s = t[t.index(a) + len(a):t.index(b)].strip()
    return [(m.group(1).strip(), int(m.group(2).replace(',', '')))
            for m in re.finditer(r'(.+?)\s+(\d{1,3}(?:,\d{3})+|\d{1,3})(?=\s|$)', s)]
mask = lambda k: re.sub(r'[A-Za-z]', 'x', k)
print()
for kind, a, b in [('country', 'Top countries', 'Top organizations'), ('organisation', 'Top organizations', 'What this index')]:
    n2, d2 = dict(lst2(nov, a, b)), dict(lst2(dec, a, b))
    n1, d1 = lst(nov, a, b), lst(dec, a, b)
    print(f'{kind}: comma-tolerant parse, entries Nov {len(n2)} Dec {len(d2)};'
          f' r0263-style keys Nov {len(n1)} Dec {len(d1)}; masked r0263 keys Nov {sorted(mask(k) for k in n1)}')
    print(f'  sums: comma-tolerant Nov {sum(n2.values()):,} Dec {sum(d2.values()):,}; r0263-style Nov {sum(n1.values()):,} Dec {sum(d1.values()):,}')
    both = [k for k in d2 if k in n2]
    ch = sorted(((d2[k] - n2[k], k) for k in both), reverse=True)
    new_max = max([d2[k] for k in d2 if k not in n2] or [0])
    print(f'  in both months {len(both)}; two largest rises {ch[0][0]:+,} {ch[1][0]:+,} sum {ch[0][0]+ch[1][0]:+,} = {100*(ch[0][0]+ch[1][0])/rise:.1f}% of rise;'
          f' largest possible rise of an entry new to December {new_max:,}')
    print('  all changes, sorted:', [f'{c:+,}' for c, _ in ch])
