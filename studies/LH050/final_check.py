"""Offline checks for LH050's closure and final record (24 December 2026).

Reads only retained files. Replay from the repository root:
    python3 -I studies/LH050/final_check.py > studies/LH050/final_check.out
Needs pdftotext (poppler) for section 4.
"""
import collections, csv, hashlib, html, os, re, subprocess
from html.parser import HTMLParser

S = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(S))


def rows(name):
    with open(os.path.join(S, name), newline='') as f:
        return list(csv.DictReader(f))


reads, claims, events = rows('reads.csv'), rows('claims.csv'), rows('events.csv')
by_id = {r['read_id']: r for r in reads}

print('1. READS, by group and access status')


def group(r):
    n = int(r['read_id'][-3:])
    if n <= 36: return 'baseline 13 Nov'
    if n <= 39: return 'Ukraine notices (Amendment 1)'
    if r['source_id'] in ('PA-S45', 'PA-S46'): return 'Ukraine notices (Amendment 1)'
    if r['observed_at'][:10] in ('2026-11-21', '2026-11-27'): return 'policy texts 21 and 27 Nov'
    return 'weekly panel'


c = collections.Counter((group(r), r['access_status']) for r in reads)
for k in sorted(c): print('  ', *k, c[k], sep=' | ')
print('   total', len(reads), '| last read', max(r['observed_at'] for r in reads))
print('   panel reads by date:', dict(sorted(collections.Counter(r['observed_at'][:10] for r in reads if group(r) == 'weekly panel').items())))
print('   claims', len(claims), 'events', len(events))

print('2. RETAINED FILES against reads.csv retained_sha256')
ok, bad, derived, none = 0, [], 0, 0
for r in reads:
    p, h = r['retained_path'], r['retained_sha256']
    full = next((q for q in (os.path.join(ROOT, p), os.path.join(S, p)) if p and os.path.isfile(q)), None)
    if not full: none += 1; continue
    if full.endswith('.derived.json'): derived += 1; continue
    got = hashlib.sha256(open(full, 'rb').read()).hexdigest()
    if got == h: ok += 1
    else: bad.append((r['read_id'], p, h[:12], got[:12]))
print('   match', ok, '| derived file only', derived, '| no retained file', none, '| differ', len(bad))
for b in bad: print('   DIFFER', *b)


class Paras(HTMLParser):
    """Text of each <p>, scripts and styles left out."""
    def __init__(self):
        super().__init__(); self.out = []; self.cur = None; self.skip = 0
    def flush(self):
        if self.cur is not None:
            t = ' '.join(''.join(self.cur).split()).split(' Share Linkedin')[0]  # TechCentral's last paragraph runs into its rotating link lists
            if len(t) >= 60: self.out.append(t)
        self.cur = None
    def handle_starttag(self, t, a):
        if t in ('script', 'style'): self.skip += 1
        if t == 'p': self.flush(); self.cur = []
    def handle_endtag(self, t):
        if t in ('script', 'style') and self.skip: self.skip -= 1
        if t == 'p': self.flush()
    def handle_data(self, d):
        if self.cur is not None and not self.skip: self.cur.append(d)


print('3. FOUNDATION REPORTS: paragraphs (<p>, 60 characters or more) at each later read against 13 November; page dates before October 2026 (later ones belong to other listed articles)')
print('   Assembly (PA-S26) is left out: no body is retained, so its comparison rests on the checkpoints')
for sid, name in (('PA-S24', 'TechCentral'), ('PA-S25', 'eWeek'), ('PA-S27', 'The Next Web')):
    base = None
    for r in reads:
        if r['source_id'] != sid or r['access_status'] != 'readable': continue
        p = r['retained_path']
        full = next(q for q in (os.path.join(ROOT, p), os.path.join(S, p)) if os.path.isfile(q))
        t = open(full, encoding='utf-8', errors='replace').read()
        x = Paras(); x.feed(t); x.flush()
        dates = [d for d in sorted(set(re.findall(r'"date(?:Published|Modified)"\s*:\s*"([^"]+)"', t)) | set(re.findall(r'article:(?:published|modified)_time"\s+content="([^"]+)"', t))) if d < '2026-10']
        if base is None: base = x.out
        gone, new = [a for a in base if a not in x.out], [a for a in x.out if a not in base]
        print('  ', name, r['read_id'], r['observed_at'][:10], '| paragraphs', len(x.out), '| gone', len(gone), '| new', len(new), '| dates', dates)
        for a in gone: print('       gone:', a[:110])
        for a in new: print('       new:', a[:110])

print('4. ADOPTED FINAL DOCUMENT (PA-S44): term counts and the mandate')
pdf = os.path.join(S, 'data/2026-11-27T1415Z/bodies/S44_crp1_rev3.pdf')
txt = ' '.join(subprocess.run(['pdftotext', '-layout', pdf, '-'], capture_output=True, text=True, check=True).stdout.split())
for term in ('negotiat', 'moratorium', 'human control', 'human judg', 'legally binding', 'binding', 'by consensus, an instrument', 'as a binding protocol', '10 days in Geneva', 'as orally amended', '2028 Meeting'):
    m = [i.start() for i in re.finditer(term, txt, re.I)]
    print('  ', repr(term), len(m), '|', '; '.join('...' + txt[max(0, i - 50):i + 60] + '...' for i in m[:3]))

print('5. UKRAINE SERIES, December notice (LH050-C104)')
s = [7511, 7960, 9072, 11028, 14059, 16663, 19935, 25136, 28491, 31395, 31769]
print('   sum', sum(s), '| Nov/Jan', round(s[-1] / s[0], 2), '| revisions: June', 16664 - 16663, 'July', 19969 - 19935, 'October', 31398 - 31395)
st = next(x['statement'] for x in claims if x['claim_id'] == 'LH050-C104')
print('   every figure in C104:', all(f'{v:,}' in st for v in s))

print('6. MATRIX (case_matrix.csv)')
m = rows('case_matrix.csv')
col = 'status' if 'status' in m[0] else next(k for k in m[0] if 'status' in k)
print('   cells', len(m), dict(collections.Counter(x[col] for x in m)))
