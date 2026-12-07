#!/usr/bin/env python3
"""R-0261: independent reproduction of LH046 record 0.4's December re-check figures
(findings 11 to 18, Answer, opening) from the raw retained CSVs, written without reading
review/recheck/december.py. Offline.
  python3 -I studies/LH046/review/recheck/r0261_reproduce.py > studies/LH046/review/recheck/r0261_reproduce.txt
(run from the repository root)
"""
import csv, json, math, statistics as st, datetime as dt, email.utils, collections, sys

D = 'studies/LH046/data/'
R = D + 'recheck-2026-12-07T1414Z/'
CONTROL = ['PullRequestEvent', 'IssuesEvent', 'IssueCommentEvent', 'WatchEvent']
TYPES = ['PushEvent', 'CreateEvent', 'DeleteEvent', 'PullRequestEvent', 'PullRequestReviewEvent',
         'PullRequestReviewCommentEvent', 'IssuesEvent', 'IssueCommentEvent', 'WatchEvent', 'ForkEvent',
         'ReleaseEvent', 'MemberEvent', 'PublicEvent', 'GollumEvent', 'CommitCommentEvent', 'DiscussionEvent']

def load(p):
    return list(csv.DictReader(open(p)))

def lab2dt(lab):
    y, m, d, h = lab.split('-')
    return dt.datetime(int(y), int(m), int(d), int(h), tzinfo=dt.timezone.utc)

def n(r, k):
    return int(r[k])

first = load(D + 'hours.csv')
rc_all = load(R + 'hours.csv')
rc = [r for r in rc_all if r['set'] == 'recheck']
rr2 = [r for r in rc_all if r['set'] != 'recheck']
mins = collections.defaultdict(dict)
for m in load(R + 'minutes.csv'):
    mins[m['label']][int(m['minute'])] = (int(m['events']), int(m['push_events']))
log = [l.rstrip('\n').split('\t') for l in open(R + 'fetch-log.tsv')]

print('== Finding 11: presence, status, bytes, coverage, Last-Modified')
print('rows in hours.csv:', len(rc_all), 'recheck:', len(rc), 'reread2:', len(rr2), 'sets:', collections.Counter(r['set'] for r in rc_all))
print('fetch-log lines:', len(log), 'statuses:', collections.Counter(l[1] for l in log), 'attempts:', collections.Counter(l[6] for l in log))
print('hours.csv statuses:', collections.Counter(r['http_status'] for r in rc_all), 'attempts:', collections.Counter(r['attempts'] for r in rc_all))
print('gzip_ok all 1:', all(r['gzip_ok'] == '1' for r in rc_all), 'json_errors all 0:', all(r['json_errors'] == '0' for r in rc_all))
print('lines==events all:', all(r['lines'] == r['events'] for r in rc_all), 'min events:', min(n(r, 'events') for r in rc_all))
print('outside_hour all 0:', all(r['outside_hour'] == '0' for r in rc_all))
print('bytes sum (hours.csv, 122):', sum(n(r, 'bytes') for r in rc_all), ' fetch-log sum:', sum(int(l[2]) for l in log))
print('hours.csv sha == fetch-log sha for all:', all(any(l[3] == r['sha256'] and l[4] == r['url'] for l in log) for r in rc_all))
print('re-check minutes_with_events all 60:', all(r['minutes_with_events'] == '60' for r in rc), '; from minutes.csv:',
      all(sum(1 for mm in range(60) if mins[r['label']].get(mm, (0, 0))[0] > 0) == 60 for r in rc))
print('first run min minutes_with_events (all sets):', min(n(r, 'minutes_with_events') for r in first))
lm = []
for r in rc_all:
    t = email.utils.parsedate_to_datetime(r['last_modified'])
    lm.append(((t - (lab2dt(r['label']) + dt.timedelta(hours=1))).total_seconds() / 60, r['label']))
print('Last-Modified minus hour end, minutes: min %.2f max %.2f' % (min(lm)[0], max(lm)[0]))
reads = sorted(r['utc_read'] for r in rc_all)
print('read window:', reads[0], 'to', reads[-1])
lag = [(dt.datetime.fromisoformat(r['utc_read'].replace('Z', '+00:00')) - lab2dt(r['label']) - dt.timedelta(hours=1)) for r in rc]
print('read lag after hour end: min', min(lag), 'max', max(lag))

print('\n== Finding 12: push/create/delete absent together')
nopush = lambda r: n(r, 'PushEvent') == 0
together = all((n(r, 'PushEvent') == 0) == (n(r, 'CreateEvent') == 0) == (n(r, 'DeleteEvent') == 0) for r in rc)
print('all three present-or-absent together in every re-check file:', together)
print('also in the 6 re-reads:', all((n(r, 'PushEvent') == 0) == (n(r, 'CreateEvent') == 0) == (n(r, 'DeleteEvent') == 0) for r in rr2))
k = sum(nopush(r) for r in rc)
print('without pushes: %d of %d (%.1f%%)' % (k, len(rc), 100 * k / len(rc)))
for h in (3, 9, 15, 21):
    s = [r for r in rc if lab2dt(r['label']).hour == h]
    print('  hour %02d: %d of %d' % (h, sum(nopush(r) for r in s), len(s)))
def wilson(k, n_, z=1.959964):
    p = k / n_
    c = (p + z * z / (2 * n_)) / (1 + z * z / n_)
    w = z * math.sqrt(p * (1 - p) / n_ + z * z / (4 * n_ * n_)) / (1 + z * z / n_)
    return c - w, c + w
lo, hi = wilson(k, len(rc))
print('Wilson 95%% for %d/%d: %.4f to %.4f' % (k, len(rc), lo, hi))
panel = [r for r in first if r['set'] == 'panel']
pre = [r for r in panel if lab2dt(r['label']) < dt.datetime(2026, 10, 15, tzinfo=dt.timezone.utc)]
post = [r for r in panel if lab2dt(r['label']) >= dt.datetime(2026, 10, 15, tzinfo=dt.timezone.utc)]
for nm, s in (('first run panel 1 Sep-14 Oct', pre), ('first run panel 15 Oct-7 Nov', post)):
    print('%s: %d of %d; by hour %s' % (nm, sum(nopush(r) for r in s), len(s),
          [(h, sum(nopush(r) for r in s if lab2dt(r['label']).hour == h), sum(1 for r in s if lab2dt(r['label']).hour == h)) for h in (0, 6, 12, 18)]))

print('\n== Finding 13: runs, days, seven-day blocks')
rcs = sorted(rc, key=lambda r: lab2dt(r['label']))
runs, cur = [], []
for r in rcs:
    if nopush(r):
        cur.append(r['label'])
    else:
        if cur: runs.append(cur)
        cur = []
if cur: runs.append(cur)
print('runs:', len(runs), 'lengths:', sorted((len(x) for x in runs), reverse=True))
for x in sorted(runs, key=len, reverse=True)[:3]:
    print('  run of %d: %s to %s' % (len(x), x[0], x[-1]))
days = collections.defaultdict(list)
for r in rc:
    days[lab2dt(r['label']).date()].append(nopush(r))
print('days:', len(days), 'days with no push in any sampled file:', sum(all(v) for v in days.values()))
start = dt.date(2026, 11, 8)
blocks = collections.defaultdict(lambda: [0, 0])
for r in rc:
    b = (lab2dt(r['label']).date() - start).days // 7
    blocks[b][0] += nopush(r); blocks[b][1] += 1
print('seven-day blocks (without, files):', [tuple(blocks[b]) for b in sorted(blocks)])
f8 = {r['label']: n(r, 'PushEvent') for r in first if r['label'].startswith('2026-11-08')}
f8.update({r['label']: n(r, 'PushEvent') for r in rc if r['label'].startswith('2026-11-08')})
print('8 November files, PushEvents:', sorted(f8.items(), key=lambda kv: int(kv[0].split('-')[3])))

# September baseline per panel hour, per type and total
sept = [r for r in panel if r['label'].startswith('2026-09')]
base = {}
for h in (0, 6, 12, 18):
    s = [r for r in sept if lab2dt(r['label']).hour == h]
    assert len(s) == 30, len(s)
    base[h] = {t: st.median(n(r, t) for r in s) for t in TYPES + ['events']}
    base[h]['control_sum_of_medians'] = sum(base[h][t] for t in CONTROL)
    base[h]['control_median_of_sums'] = st.median(sum(n(r, t) for t in CONTROL) for r in s)
NEAR = {3: 6, 9: 12, 15: 18, 21: 0}
print('\nSeptember baselines (median of 30 panel files):')
for h in (0, 6, 12, 18):
    b = base[h]
    print('  hour %02d: events %s PushEvent %s PRReviewComment %s control(sum of medians) %s control(median of sums) %s' % (
        h, b['events'], b['PushEvent'], b['PullRequestReviewCommentEvent'], b['control_sum_of_medians'], b['control_median_of_sums']))

print('\n== Finding 14: files with pushes held fewer')
wp = [r for r in rc if not nopush(r)]
pe = [n(r, 'PushEvent') for r in wp]; ev = [n(r, 'events') for r in wp]
print('re-check files with pushes:', len(wp), 'median PushEvent', st.median(pe), 'range', min(pe), max(pe),
      '; events median', st.median(ev), 'range', min(ev), max(ev))
for nm, s in (('first panel 1 Sep-14 Oct with pushes', [r for r in pre if not nopush(r)]),
              ('first panel from 15 Oct with pushes', [r for r in post if not nopush(r)]),
              ('Jan-Aug references (16, hour 12 on 1st/15th)', [r for r in first if r['set'] == 'reference' and r['label'] != '2026-04-02-14'])):
    print('  %s: n=%d median PushEvent %s median events %s' % (nm, len(s), st.median(n(r, 'PushEvent') for r in s), st.median(n(r, 'events') for r in s)))
sf = [r['label'] for r in wp if n(r, 'PushEvent') < 0.25 * base[NEAR[lab2dt(r['label']).hour]]['PushEvent']]
print('type shortfall in PushEvent (>0, <25% of nearest-hour Sept median):', len(sf), 'of', len(wp))
allev = [n(r, 'events') for r in rc]
print('all events per re-check file: median', st.median(allev), 'range', min(allev), max(allev))
short = [r['label'] for r in rc if n(r, 'events') < 0.5 * base[NEAR[lab2dt(r['label']).hour]]['events']]
print('short hours:', len(short), 'of', len(rc), '; not short:', [(r['label'], r['events']) for r in rc if r['label'] not in short])

print('\n== Finding 15: control types')
def ctl(r): return sum(n(r, t) for t in CONTROL)
for nm, s in (('without pushes', [r for r in rc if nopush(r)]), ('with pushes', wp)):
    c = [ctl(r) for r in s]
    rs = [ctl(r) / base[NEAR[lab2dt(r['label']).hour]]['control_sum_of_medians'] for r in s]
    rm = [ctl(r) / base[NEAR[lab2dt(r['label']).hour]]['control_median_of_sums'] for r in s]
    print('  re-check %s: n=%d control median %s range %s-%s; ratio median (sum of medians) %.3f; (median of sums) %.3f' % (
        nm, len(s), st.median(c), min(c), max(c), st.median(rs), st.median(rm)))
    print('     all hold PR, PRReview, Issues, IssueComment, Watch, Fork, Release, Member, Public:',
          sum(all(n(r, t) > 0 for t in ['PullRequestEvent', 'PullRequestReviewEvent', 'IssuesEvent', 'IssueCommentEvent', 'WatchEvent', 'ForkEvent', 'ReleaseEvent', 'MemberEvent', 'PublicEvent']) for r in s), 'of', len(s))
for nm, s in (('first panel 1 Sep-14 Oct', pre), ('first panel from 15 Oct', post)):
    for w, ss in (('without', [r for r in s if nopush(r)]), ('with', [r for r in s if not nopush(r)])):
        rs = [ctl(r) / base[lab2dt(r['label']).hour]['control_sum_of_medians'] for r in ss]
        rm = [ctl(r) / base[lab2dt(r['label']).hour]['control_median_of_sums'] for r in ss]
        print('  %s %s pushes: n=%d ratio median (sum of medians) %.3f; (median of sums) %.3f' % (nm, w, len(ss), st.median(rs), st.median(rm)))
ref16 = [r for r in first if r['set'] == 'reference' and r['label'] != '2026-04-02-14']
ref17 = [r for r in first if r['set'] == 'reference']
rsum16 = sum(st.median(n(r, t) for r in ref16) for t in CONTROL)
rsum17 = sum(st.median(n(r, t) for r in ref17) for t in CONTROL)
print('Jan-Aug reference sum of medians: 16 hour-12 files %s; all 17 reference rows %s' % (rsum16, rsum17))
for nm, s in (('re-check without', [r for r in rc if nopush(r)]), ('re-check with', wp),
              ('first from 15 Oct without', [r for r in post if nopush(r)]), ('first from 15 Oct with', [r for r in post if not nopush(r)])):
    print('  %s: median ratio to %s = %.3f' % (nm, rsum16, st.median(ctl(r) / rsum16 for r in s)))

print('\n== Finding 16: PullRequestReviewCommentEvent')
T = 'PullRequestReviewCommentEvent'
print('nearest-hour Sept medians >=100 for all re-check hours:', {h: base[NEAR[h]][T] for h in NEAR})
gap = [r for r in rc if n(r, T) == 0]
sfl = [r for r in rc if 0 < n(r, T) < 0.25 * base[NEAR[lab2dt(r['label']).hour]][T]]
print('absent: %d of %d (%d without pushes); shortfall: %d; median per file %s' % (
    len(gap), len(rc), sum(nopush(r) for r in gap), len(sfl), st.median(n(r, T) for r in rc)))
for nm, s in (('first Sept panel', sept), ('first panel from 15 Oct', post)):
    print('  %s: absent %d of %d, median %s' % (nm, sum(n(r, T) == 0 for r in s), len(s), st.median(n(r, T) for r in s)))
# other types with a type gap in the re-check (to see whether finding 16 picked one among several)
print('re-check type gaps by type (baseline >=100):', {t: sum(1 for r in rc if base[NEAR[lab2dt(r['label']).hour]][t] >= 100 and n(r, t) == 0) for t in TYPES})

print('\n== Finding 17: within-hour shape')
part = [r for r in wp if n(r, 'longest_zero_push_run_min') >= 5]
print('partial push hours:', len(part), 'of', len(wp), '; whole-hour push files:', [r['label'] for r in wp if r not in part])
fit, other = [], []
for r in sorted(part, key=lambda r: lab2dt(r['label'])):
    m = mins[r['label']]
    pm = [mm for mm in range(60) if m.get(mm, (0, 0))[1] > 0]
    # recompute longest zero-push run from minutes.csv
    z = best = 0
    for mm in range(60):
        z = z + 1 if m.get(mm, (0, 0))[1] == 0 else 0
        best = max(best, z)
    assert best == n(r, 'longest_zero_push_run_min'), (r['label'], best)
    contiguous_from0 = pm[0] == 0 and pm == list(range(0, pm[-1] + 1))
    if contiguous_from0:
        fit.append((r['label'], pm[-1]))
    else:
        other.append((r['label'], pm[0], pm[-1], len(pm)))
print('fit (minute 0 to a last minute, contiguous, none after):', len(fit), '; last minutes range', min(x[1] for x in fit), max(x[1] for x in fit))
print('do not fit:', len(other))
for o in other:
    lab = o[0]; m = mins[lab]
    pm = [mm for mm in range(60) if m.get(mm, (0, 0))[1] > 0]
    gaps = [(a, b) for a, b in zip(pm, pm[1:]) if b - a > 1]
    print('  %s first %d last %d minutes-with-push %d internal gaps %s' % (lab, o[1], o[2], o[3], gaps))
print('from minute 0 (any shape):', sum(1 for r in part if mins[r['label']].get(0, (0, 0))[1] > 0), 'of', len(part))

print('\n== Finding 18: stability and payload')
firstby = collections.defaultdict(list)
for r in first:
    firstby[r['label']].append(r)
for r in rr2:
    prev = firstby[r['label']]
    same = all(p['sha256'] == r['sha256'] and p['bytes'] == r['bytes'] and p['events'] == r['events'] and p['last_modified'] == r['last_modified'] for p in prev)
    print('  %s: first-run rows %d (%s), read %s vs %s; identical size, sha256, events, Last-Modified: %s' % (
        r['label'], len(prev), ','.join(p['set'] for p in prev), ','.join(p['utc_read'] for p in prev), r['utc_read'], same))
keys = collections.Counter()
for r in wp:
    pk = json.loads(r['push_payload_keys'])
    keys[tuple(sorted(pk.items()))] += 0
    for kk, v in pk.items():
        keys[kk] += v
print('payload key counts over re-check push files:', {k_: v for k_, v in keys.items() if isinstance(k_, str)}, 'total PushEvents', sum(pe))
print('push_with_commits sum:', sum(n(r, 'push_with_commits') for r in rc))
crt = collections.Counter()
for r in rc:
    for kk, v in json.loads(r['create_ref_types']).items():
        crt[kk] += v
print('CreateEvent ref types:', dict(crt), 'CreateEvent total:', sum(n(r, 'CreateEvent') for r in rc))
print('other_types non-empty:', [r['label'] for r in rc_all if r['other_types'] not in ('{}', '')])
