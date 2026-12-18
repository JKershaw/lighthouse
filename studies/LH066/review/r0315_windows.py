"""R-0315 reader review: checks on analysis/m2_daily.csv only (no network, no names).
Replay: python3 -I studies/LH066/review/r0315_windows.py"""
import csv, datetime as dt, os
here = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(here, '..', 'analysis', 'm2_daily.csv'))))
L = ['P%d' % i for i in range(1, 9)]
v = {r['date']: {p: int(r[p]) if r[p] else 0 for p in L} for r in rows}
D = lambda s: dt.date.fromisoformat(s)
def win(p, a, b, skip=()):
    ds = [d for d in v if D(a) <= D(d) <= D(b) and d not in skip]
    return sum(v[d][p] for d in ds), len(ds)
print('1. Seven-day windows around both clocks, with and without 4 December (post hoc check)')
for clock, (bs, be, fs, fe) in {"Island's post, day 0 = 2 Dec": ('2026-11-25','2026-12-01','2026-12-02','2026-12-08'),
                                "report to PyPI, day 0' = 1 Dec": ('2026-11-24','2026-11-30','2026-12-01','2026-12-07')}.items():
    print(' ', clock)
    for p in L[:4]:
        b = win(p, bs, be); f = win(p, fs, fe); f4 = win(p, fs, fe, ('2026-12-04',))
        print('    %s before %.1f/day; from %.1f/day; from without 4 Dec %.1f/day; 4 Dec = %d (%.0f%% of the from-window)' % (
            p, b[0]/b[1], f[0]/f[1], f4[0]/f4[1], v['2026-12-04'][p], 100*v['2026-12-04'][p]/f[0]))
print("  P1 without 1 Dec and 4 Dec, day 0' window: %.1f/day" % (lambda t: t[0]/t[1])(win('P1','2026-12-01','2026-12-07',('2026-12-01','2026-12-04'))))
print('2. Co-occurrence among P5 to P8 (Island: removed), 22 Oct to 16 Dec')
ds = [d for d in v if D('2026-10-22') <= D(d) <= D('2026-12-16')]
any4 = [d for d in ds if any(v[d][p] for p in L[4:])]
all4 = [d for d in ds if all(v[d][p] for p in L[4:])]
print('  days with a row for any of P5-P8: %d; for all four: %d' % (len(any4), len(all4)))
print('  all-four days:', ', '.join(d[5:] for d in all4))
same56 = sum(1 for d in ds if v[d]['P5'] == v[d]['P6'] and v[d]['P5'] > 0)
print('  days P5 and P6 both >0 with equal counts: %d of %d days either >0' % (same56, sum(1 for d in ds if v[d]['P5'] or v[d]['P6'])))
print('  3 to 16 Dec, per day P5..P8:', [tuple(v[d][p] for p in L[4:]) for d in sorted(v) if D('2026-12-03') <= D(d)])
print('3. Day with a positive count for all eight, 3 to 16 Dec:', sum(1 for d in v if D('2026-12-03') <= D(d) and all(v[d][p] for p in L)), 'of 14')
