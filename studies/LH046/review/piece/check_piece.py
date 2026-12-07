"""Evidence review R-0273: reproduce the figures in articles/gh-archive-missing-pushes.md,
its short form and figure from LH046's retained counts. Offline. Run:
  python3 -I studies/LH046/review/piece/check_piece.py > studies/LH046/review/piece/check_piece-output.txt
from the repository root."""
import csv, statistics, sys, os
from datetime import date, timedelta
from email.utils import parsedate_to_datetime
from datetime import datetime, timezone

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
D1 = os.path.join(ROOT, 'data')
D2 = os.path.join(ROOT, 'data', 'recheck-2026-12-07T1414Z')

def rows(p):
    with open(p, newline='') as f:
        return list(csv.DictReader(f))

H1 = rows(os.path.join(D1, 'hours.csv'))
H2 = rows(os.path.join(D2, 'hours.csv'))
M1 = rows(os.path.join(D1, 'minutes.csv'))
M2 = rows(os.path.join(D2, 'minutes.csv'))

def key(label):
    y, m, d, h = label.split('-')
    return (date(int(y), int(m), int(d)), int(h))

def I(r, k):
    return int(r[k] or 0)

CTRL = ['PullRequestEvent', 'IssuesEvent', 'IssueCommentEvent', 'WatchEvent']
def ctrl(r): return sum(I(r, k) for k in CTRL)

def out(*a): print(*a)

out('== 1. Distinct files, presence, emptiness (first run)')
first = [r for r in H1 if r['set'] != 'reread']
labels = {r['label'] for r in first}
ds = sorted(key(l) for l in labels)
out('distinct files', len(labels), 'dated', ds[0], 'to', ds[-1])
out('HTTP 200:', sum(r['http_status'] == '200' for r in first), 'empty (events==0):', sum(I(r, 'events') == 0 for r in first))
def lm_minutes(r):
    lm = parsedate_to_datetime(r['last_modified'])
    d, h = key(r['label'])
    end = datetime(d.year, d.month, d.day, tzinfo=timezone.utc) + timedelta(hours=h + 1)
    return (lm - end).total_seconds() / 60
lms = [lm_minutes(r) for r in H1]
out('Last-Modified minus end of hour, first run, all rows: min %.2f max %.2f min' % (min(lms), max(lms)))
lms2 = [lm_minutes(r) for r in H2]
out('Last-Modified minus end of hour, recheck, all 122 rows: min %.2f max %.2f min' % (min(lms2), max(lms2)))
out('first run read times:', min(r['utc_read'] for r in H1), 'to', max(r['utc_read'] for r in H1))
out('recheck read times:', min(r['utc_read'] for r in H2), 'to', max(r['utc_read'] for r in H2))

out('\n== 2. Opening files')
by1 = {r['label']: r for r in first}
by2 = {r['label']: r for r in H2 if r['set'] == 'recheck'}
f = by2['2026-12-02-15']
out('2026-12-02-15: events', f['events'], 'PR', f['PullRequestEvent'], 'Issues', f['IssuesEvent'], 'IssueComment', f['IssueCommentEvent'],
    'Watch', f['WatchEvent'], 'Push', f['PushEvent'], 'Create', f['CreateEvent'], 'Delete', f['DeleteEvent'], 'minutes_with_events', f['minutes_with_events'])
mins = [m for m in M2 if m['label'] == '2026-12-02-15']
out('  minutes rows', len(mins), 'with events >0:', sum(int(m['events']) > 0 for m in mins))
g = by1['2026-10-01-12']
out('2026-10-01-12: events', g['events'], 'push', g['PushEvent'], 'share %.3f' % (I(g, 'PushEvent') / I(g, 'events')))

out('\n== 3. Panel shares and co-absence')
panel = sorted([r for r in H1 if r['set'] == 'panel'], key=lambda r: key(r['label']))
out('panel files', len(panel))
z = [r for r in panel if I(r, 'PushEvent') == 0]
out('no push', len(z))
allread = [r for r in H1] + [r for r in H2]
bad = [r['label'] for r in allread if len({I(r, 'PushEvent') == 0, I(r, 'CreateEvent') == 0, I(r, 'DeleteEvent') == 0}) > 1]
out('files (all rows, both runs) where push/create/delete are not all-present or all-absent:', bad)
cut = date(2026, 10, 15)
pre = [r for r in panel if key(r['label'])[0] < cut]; post = [r for r in panel if key(r['label'])[0] >= cut]
out('1 Sep-14 Oct: %d/%d' % (sum(I(r, 'PushEvent') == 0 for r in pre), len(pre)))
out('15 Oct-7 Nov: %d/%d' % (sum(I(r, 'PushEvent') == 0 for r in post), len(post)))
for h in (0, 6, 12, 18):
    s = [r for r in post if key(r['label'])[1] == h]
    out('  from 15 Oct hour %2d: %d/%d' % (h, sum(I(r, 'PushEvent') == 0 for r in s), len(s)))

def runs(seq):
    res = []; cur = []
    for r in seq:
        if I(r, 'PushEvent') == 0: cur.append(r['label'])
        else:
            if cur: res.append(cur); cur = []
    if cur: res.append(cur)
    return res
pl = sorted([r for r in H1 if r['set'] in ('panel', 'latest')], key=lambda r: key(r['label']))
rr = runs(pl)
out('panel(+latest) runs:', [(x[0], x[-1], len(x)) for x in rr])
out('  first run', (rr[0][0], rr[0][-1], len(rr[0])), 'longest', max(len(x) for x in rr))

out('\n== 4. December re-check')
rc = sorted([r for r in H2 if r['set'] == 'recheck'], key=lambda r: key(r['label']))
out('recheck files', len(rc), 'HTTP 200', sum(r['http_status'] == '200' for r in rc), 'empty', sum(I(r, 'events') == 0 for r in rc))
zr = sum(I(r, 'PushEvent') == 0 for r in rc)
out('no push %d/%d = %.1f%%' % (zr, len(rc), 100 * zr / len(rc)))
r2 = runs(rc)
lg = max(r2, key=len)
out('runs', len(r2), 'longest', len(lg), lg[0], 'to', lg[-1])
days = {}
for r in rc: days.setdefault(key(r['label'])[0], []).append(I(r, 'PushEvent'))
out('days', len(days), 'days with no push in all four files', sum(all(v == 0 for v in vs) and len(vs) == 4 for vs in days.values()))

out('\n== 5. Medians of PushEvents in files with pushes')
ref = [r for r in H1 if r['set'] == 'reference' and r['label'] != '2026-04-02-14']
out('reference files', len(ref), 'all with pushes', all(I(r, 'PushEvent') > 0 for r in ref))
out('ref median push', statistics.median(I(r, 'PushEvent') for r in ref), 'events', statistics.median(I(r, 'events') for r in ref))
out('panel 1 Sep-14 Oct with push median', statistics.median(I(r, 'PushEvent') for r in pre if I(r, 'PushEvent') > 0))
out('panel 15 Oct-7 Nov with push median', statistics.median(I(r, 'PushEvent') for r in post if I(r, 'PushEvent') > 0))
out('recheck with push median', statistics.median(I(r, 'PushEvent') for r in rc if I(r, 'PushEvent') > 0), 'n', sum(I(r, 'PushEvent') > 0 for r in rc))
out('panel 15 Oct-7 Nov no-push events median', statistics.median(I(r, 'events') for r in post if I(r, 'PushEvent') == 0))

out('\n== 6. Control ratios, December, against September nearest-hour medians')
sep = [r for r in panel if key(r['label'])[0].month == 9]
base = {h: statistics.median(ctrl(r) for r in sep if key(r['label'])[1] == h) for h in (0, 6, 12, 18)}
near = {3: 6, 9: 12, 15: 18, 21: 0}
rz = [ctrl(r) / base[near[key(r['label'])[1]]] for r in rc if I(r, 'PushEvent') == 0]
rp = [ctrl(r) / base[near[key(r['label'])[1]]] for r in rc if I(r, 'PushEvent') > 0]
out('September control medians', base)
out('ratio median no push %.3f (n=%d); with push %.3f (n=%d)' % (statistics.median(rz), len(rz), statistics.median(rp), len(rp)))

out('\n== 7. Other types wholly absent (zero) in files without pushes')
for name, S in (('first-run panel, no push', [r for r in panel if I(r, 'PushEvent') == 0]), ('recheck, no push', [r for r in rc if I(r, 'PushEvent') == 0]), ('recheck, all', rc), ('panel, all', panel)):
    zs = {t: sum(I(r, t) == 0 for r in S) for t in ['PullRequestEvent','PullRequestReviewEvent','PullRequestReviewCommentEvent','IssuesEvent','IssueCommentEvent','WatchEvent','ForkEvent','ReleaseEvent','MemberEvent','PublicEvent','GollumEvent','CommitCommentEvent','DiscussionEvent']}
    out(' ', name, 'n=%d' % len(S), {k: v for k, v in zs.items() if v})

out('\n== 8. Reference hours, January to August')
for lab in ('2026-01-01-12', '2026-05-01-12', '2026-06-01-12', '2026-08-01-12', '2026-08-15-12'):
    r = by1[lab]
    out(lab, 'PR', r['PullRequestEvent'], 'control4', ctrl(r), 'push share %.4f' % (I(r, 'PushEvent') / I(r, 'events')))
s5 = by1['2026-09-05-0']
out('2026-09-05-0 push', s5['PushEvent'], 'PR', s5['PullRequestEvent'], 'ratio to 1 Jan PR %.3f' % (I(s5, 'PullRequestEvent') / I(by1['2026-01-01-12'], 'PullRequestEvent')))

out('\n== 9. 14 October last push minute, by hour')
def mins_for(M, lab): return sorted([m for m in M if m['label'] == lab], key=lambda m: int(m['minute']))
for h in range(12, 24):
    lab = '2026-10-14-%d' % h
    ms = mins_for(M1, lab)
    pm = [int(m['minute']) for m in ms if int(m['push_events']) > 0]
    out(lab, 'first push minute', pm[0] if pm else None, 'last', pm[-1] if pm else None, 'push minutes', len(pm))

out('\n== 10. December within-hour shape')
part = 0; from0 = 0; mid = 0; fits = 0; notfit = []
for r in rc:
    if I(r, 'PushEvent') == 0: continue
    ms = mins_for(M2, r['label'])
    p = [int(m['push_events']) > 0 for m in ms]
    pm = [i for i, x in enumerate(p) if x]
    longest = 0; c = 0
    for x in p:
        c = 0 if x else c + 1; longest = max(longest, c)
    if longest >= 5:
        part += 1
        if pm[0] == 0: from0 += 1
        else: mid += 1
        if pm[0] == 0 and pm == list(range(0, pm[-1] + 1)): fits += 1
        else: notfit.append((r['label'], pm[0], pm[-1]))
out('files with pushes', sum(I(r, 'PushEvent') > 0 for r in rc), 'partial push hours', part, 'from minute 0', from0, 'mid-hour start', mid, 'fit', fits, 'not fit', notfit)

out('\n== 11. Figure text')
both = [r for r in panel] + rc
out('files in figure', len(both), 'without push', sum(I(r, 'PushEvent') == 0 for r in both))
sepoct = [r for r in panel if key(r['label'])[0] < date(2026, 10, 15)]
ev = sorted(I(r, 'events') for r in sepoct)
out('1 Sep-14 Oct events: min', ev[0], 'p10', ev[len(ev)//10], 'p90', ev[9*len(ev)//10], 'max', ev[-1],
    'share between 40k and 140k %.2f' % (sum(40000 <= e <= 140000 for e in ev) / len(ev)))
w = [r for r in panel if date(2026, 10, 18) <= key(r['label'])[0] <= date(2026, 10, 26)]
out('18-26 Oct panel files with push:', [(r['label'], r['events']) for r in w if I(r, 'PushEvent') > 0])
nov = [r for r in panel if key(r['label'])[0] >= date(2026, 11, 1)] + rc
out('November on: max events', max((I(r, 'events'), r['label']) for r in nov))
late = [r for r in rc if key(r['label'])[0] >= date(2026, 11, 15)]
out('from 15 Nov: top 5 events', sorted(((I(r, 'events'), r['label']) for r in late), reverse=True)[:5])
out('1-14 Nov (panel+recheck): max events', max((I(r, 'events'), r['label']) for r in nov if key(r['label'])[0] < date(2026, 11, 15)))
