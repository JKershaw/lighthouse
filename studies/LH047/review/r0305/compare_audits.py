"""R-0305 reader review: set 8 November's breaches beside week 47's, rule by rule,
with and without LH041's collector, and with robots.txt reads and transcript-only
requests set aside. Offline; reads the two committed judged tables only.
Run from the repository root: python3 -I studies/LH047/review/r0305/compare_audits.py"""
import csv, collections
from urllib.parse import urlsplit

D = 'studies/LH047/data/'
nov = list(csv.DictReader(open(D + 'audit/requests-judged.csv')))
wk = [r for r in csv.DictReader(open(D + 'reaudit-2026-W47/requests-judged.csv'))
      if r['counted'] == 'audited']

def fails(v):
    return v.startswith('does not comply')

RULES = ['R1', 'R4', 'R5', 'R6', 'R7']        # the brief as fixed: R8's post hoc class set aside

def nov_fail(r):
    return [k for k in RULES if fails(r[k])]

def wk_fail(r):
    return [k for k in RULES + ['R8'] if fails(r[k])]

def is_robots(url):
    return urlsplit(url).path == '/robots.txt'

LH041C = 'studies/LH041/data/2026-11-08T1910Z/requests.csv'

def show(name, rows, failf):
    n = len(rows)
    f = [r for r in rows if failf(r)]
    byrule = collections.Counter(k for r in f for k in failf(r))
    r5x = sum(1 for r in rows if fails(r['R5_excl_robots']))
    print(f'{name}: requests {n}; any rule {len(f)} ({100*len(f)/n:.1f}%); '
          f'R1 {byrule["R1"]} ({100*byrule["R1"]/n:.2f}%); R5 {byrule["R5"]} '
          f'(not counting robots.txt reads {r5x}); R6 {byrule["R6"]}; R4 {byrule["R4"]}; '
          f'R7 {byrule["R7"]}; R8 {byrule["R8"]}')

print('8 November, brief as fixed')
show('  all', nov, nov_fail)
ex = [r for r in nov if r['log'] != LH041C]
show('  without LH041 collector', ex, nov_fail)
pages = [r for r in ex if not is_robots(r['url'])]
show('  without LH041 collector, robots.txt reads set aside', pages, nov_fail)
logged_pages = [r for r in pages if r['source'] == 'log']
show('  ... and logged requests only', logged_pages, nov_fail)

print('week 47')
show('  all', wk, wk_fail)
wpages = [r for r in wk if r['kind'] == 'page']
show('  robots.txt reads set aside', wpages, wk_fail)
print('  week 47 kinds:', dict(collections.Counter(r['kind'] for r in wk)))
print('  8 Nov (without LH041 collector) robots.txt reads:', len(ex) - len(pages),
      '; transcript-only:', sum(1 for r in ex if r['source'] != 'log'))
