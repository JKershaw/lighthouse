#!/usr/bin/env python3
"""Offline checks for LH044's collector and classifier. Makes no network request.

  1. Re-classifies every retained baseline response (data/read-2026-11-08T1920Z) in memory and
     compares with the committed classes.csv.
  2. Exercises fetch_robots (amendment 3) against canned responses: same-site and cross-site
     redirects, relative Locations, the five-redirect limit, the per-host cap, and a final hop
     answered by this container's own policy. The first hop of each case is a retained baseline
     robots.txt redirect where one exists.
  3. A few RFC 9309 matching cases.
  4 to 6. Amendment 4: the robots.txt read limit, echoed addresses, refresh-to-captcha pages.
  7. Amendment 5 (the keeper's rule, scripts/robots_rules.py): the eight baseline probes the
     evidence review named would not have been sent, under any provider setting; no other baseline
     probe would have been withheld and none allowed that protocol 0.1 refused; measure 4 reads the
     same on every baseline file with either matcher; and an offline read (fetch replaced by the
     retained responses) withholds the probe and records the provider and the deciding group.
  8. Amendment of 9 November 2026 (use=reference): the two baseline bodies withheld (0140.b, 0190.b)
     are checked against their retained records (sha256 of the bytes received against readlog.csv,
     the class derived from the whole body against classes.csv, the panel marker in the extract);
     check 1 reproduces their classes from those records. An offline read of DOAJ (A19), whose
     robots.txt asks for use=reference, withholds the probe's body, classifies it from the run's
     local copy, and reproduces the class once that copy is gone.
  9. Amendment 6 (10 November 2026): measure 4's 18th entry, `__usage_ai-training`, checked on
     synthetic robots.txt files only; the 17 tokens' list and columns are unchanged (check 1
     reproduces the baseline's robots.csv byte for byte, and writes no usage_token.csv). The offline
     reads in 7 and 8 are labelled 15 November, so --classify also writes a usage_token.csv for
     their retained robots.txt files (D15, D01, A19) into a temporary directory that nothing here
     reads or prints.
 10. Amendments 7 to 9 (16 November 2026, post hoc, after read 1 and R-0072): classifier 0.4's
     script challenge signature on read 1's retained robots.txt answers of P17 and P38 (0.3 parsed
     them, 0.4 makes them wall_at_robots, so no probe), read 1's committed classes reproduced under
     0.3 (amendment 7); the `powf:` echo key on read 1's P04 body, with the baseline's echoes
     unchanged (amendment 8); and the egress rule by registrant organisation, from the kept RDAP
     records, on the baseline against read 1 (amendment 9).
 11. Amendment 11 (6 December 2026, post hoc, after read 4): read 4's retained 418 robots.txt of
     stackoverflow.com (0106) reads as no rules under 0.4 and as rules under 0.5, which withhold
     the probe for Lighthouse-research and for every provider; a 4xx with no rule group (a 404 page,
     an empty body, a group with no rule) stays unavailable; a 403 challenge or a 429 at robots.txt
     stays a wall; version_for keeps read 4 at 0.4 and read 5 at 0.5.

Usage: python3 -I studies/LH044/scripts/test_lh044.py
"""
from pathlib import Path
import csv
import io
import json
import sys
import tempfile
import contextlib

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import collect  # noqa: E402
from classify import parse_robots, robots_allowed  # noqa: E402

BASE = collect.ROOT / 'data' / 'read-2026-11-08T1920Z'
fails = []


def check(name, cond):
    print(('ok   ' if cond else 'FAIL ') + name)
    if not cond:
        fails.append(name)


# 1. classifier on the retained baseline, in a temporary copy so nothing in the repository changes
committed = {r['id']: (r['class'], r['detail']) for r in csv.DictReader(open(BASE / 'classes.csv'))}
with tempfile.TemporaryDirectory() as tmp:
    fake_root = Path(tmp)
    (fake_root / 'data').mkdir()
    import shutil
    work = fake_root / 'data' / BASE.name   # same label, so the baseline's classifier (0.2) applies
    shutil.copytree(BASE, work, ignore=shutil.ignore_patterns('classes.csv', 'robots.csv', 'summary.json', 'usage_token.csv'))
    old = collect.ROOT
    collect.ROOT = fake_root
    with contextlib.redirect_stdout(io.StringIO()):
        collect.do_classify(BASE.name[len('read-'):])
    collect.ROOT = old
    again = {r['id']: (r['class'], r['detail']) for r in csv.DictReader(open(work / 'classes.csv'))}
    again_robots = (work / 'robots.csv').read_bytes()
    no_usage_table = not (work / 'usage_token.csv').exists()
check('baseline reclassified offline matches committed classes.csv (%d services)' % len(committed),
      again == committed)
check('baseline robots.csv (measure 4, 17 tokens) reproduced byte for byte', again_robots == (BASE / 'robots.csv').read_bytes())
check('amendment 6: --classify on the baseline writes no usage_token.csv (that needs --usage-token)', no_usage_table)


# 2. fetch_robots against canned responses
def resp(url, status, headers=None, body=b'', error=None):
    return {'url': url, 'status': status, 'headers': headers or [], 'body': body, 'error': error,
            'error_detail': '', 'truncated': False, 'sha256': '', 'elapsed_ms': 0, 'ua': '', 'accept': '',
            'utc': '2026-11-15T00:00:00Z', 'encoding': ''}


class FakeRec:
    def __init__(self, table):
        self.table, self.n, self.host_counts, self.log, self.v03 = table, 0, {}, [], True

    def get(self, sid, kind, url, ua, accept, cap=65536):
        self.caps = getattr(self, 'caps', []) + [cap]
        self.n += 1
        h = (collect.urlsplit(url).hostname or '').lower()
        self.host_counts[h] = self.host_counts.get(h, 0) + 1
        r = dict(self.table[url])
        r['n'] = self.n
        self.log.append((kind, url))
        return r


def retained_first_hop(sid):
    meta = json.load(open(BASE / 'services.json'))
    s = next(x for x in meta['services'] if x['id'] == sid)
    r = collect._load_resp(BASE, s['robots_n'])
    log = {x['n']: x for x in csv.DictReader(open(BASE / 'readlog.csv'))}
    url = log[str(s['robots_n'])]['url']
    return url, resp(url, r['status'], r['headers'], r['body'])


ROBOTS_OK = b'User-agent: *\nDisallow: /private\n'

# same-site, absolute Location (retained: wikimedia.org -> www.wikimedia.org//robots.txt)
u0, r0 = retained_first_hop('D02')
loc = collect.header(r0, 'location')
t = {u0: r0, collect.urljoin(u0, loc): resp(collect.urljoin(u0, loc), 200, [], ROBOTS_OK)}
rec = FakeRec(t)
final, chain, cut = collect.fetch_robots(rec, 'D02', u0)
st, groups, pcls, _ = collect.robots_outcome(final)
check('D02 retained redirect followed once to a parsed robots.txt', len(chain) == 2 and st == 'parsed' and not cut)
check('rules of the final robots.txt apply to the probe host',
      collect.obey(groups, 'https://wikimedia.org/api/x', None).allowed and
      not collect.obey(groups, 'https://wikimedia.org/private/x', None).allowed)
check('hops logged with their own kind', [k for k, _ in rec.log] == ['robots', 'robots-redirect-1'])

# relative Location (retained: docs.rs -> /-/static/.../robots.txt)
u0, r0 = retained_first_hop('D14')
nxt = collect.urljoin(u0, collect.header(r0, 'location'))
rec = FakeRec({u0: r0, nxt: resp(nxt, 200, [], ROBOTS_OK)})
final, chain, cut = collect.fetch_robots(rec, 'D14', u0)
check('D14 relative Location resolved against the robots.txt URL', nxt.startswith('https://docs.rs/') and
      collect.robots_outcome(final)[0] == 'parsed')

# cross-site onto github.com, answered by this container's own policy (retained: hackage)
u0, r0 = retained_first_hop('R13')
nxt = collect.urljoin(u0, collect.header(r0, 'location'))
policy = b'{"message":"GitHub access to this repository is not enabled for this session."}'
rec = FakeRec({u0: r0, nxt: resp(nxt, 403, [('Content-Type', 'application/json')], policy)})
final, chain, cut = collect.fetch_robots(rec, 'R13', u0)
st, _, pcls, det = collect.robots_outcome(final)
check('R13 cross-site hop to a container refusal is robots_unreachable, so no probe',
      st == 'unreachable' and pcls == 'robots_unreachable')

# five-redirect limit: six requests, chain ends on a redirect -> robots_redirect, no probe
t = {}
for k in range(7):
    url = 'https://loop.example/r%d' % k if k else 'https://loop.example/robots.txt'
    t[url] = resp(url, 301, [('Location', '/r%d' % (k + 1))])
rec = FakeRec(t)
final, chain, cut = collect.fetch_robots(rec, 'X', 'https://loop.example/robots.txt')
check('at most five redirects followed (six requests)', len(chain) == 6)
check('a chain still redirecting after five hops reads as robots_redirect',
      collect.robots_outcome(final)[2] == 'robots_redirect')

# per-host cap: a host already at HOST_CAP gets no further request
rec = FakeRec({'https://full.example/robots.txt': resp('https://full.example/robots.txt', 200, [], ROBOTS_OK)})
rec.host_counts['full.example'] = collect.HOST_CAP
final, chain, cut = collect.fetch_robots(rec, 'X', 'https://full.example/robots.txt')
check('host cap stops the robots.txt request', chain == [] and cut == 'host_cap')
check('host cap stops a probe', collect.host_full(rec, 'https://full.example/x'))
check('one service uses at most HOST_CAP requests on one host (6 robots + 1 probe)',
      collect.ROBOTS_MAX_REDIRECTS + 2 == collect.HOST_CAP)

# 3. RFC 9309 matching
g = parse_robots('User-agent: *\nDisallow: /*?\nAllow: /a$\n\nUser-agent: Lighthouse-research\nDisallow: /p\n')
check('own product-token group replaces *', robots_allowed(g, 'Lighthouse-research', 'https://x/q?1')
      and not robots_allowed(g, 'Lighthouse-research', 'https://x/p/1'))
check('wildcard honoured for others', not robots_allowed(g, 'Other', 'https://x/q?1'))

# 4. Amendment 4 (1): robots.txt read limit and cut-off last lines
from classify import complete_lines, classify  # noqa: E402
log = {x['n']: x for x in csv.DictReader(open(BASE / 'readlog.csv'))}
meta = json.load(open(BASE / 'services.json'))
svc = {x['id']: x for x in meta['services']}
n = svc['R12']['robots_n']
cran = collect._load_resp(BASE, n)
cran.update({'error': None, 'url': log[str(n)]['url'], 'truncated': log[str(n)]['truncated']})
check('CRAN robots.txt was cut at the baseline (64 KiB)', log[str(n)]['truncated'] == 'True')
check('baseline (0.2) still reads CRAN as parsed', collect.robots_outcome(cran, '0.2')[0] == 'parsed')
st, _, pcls, det = collect.robots_outcome(cran, '0.3')
check('from read 1 a robots.txt cut at the limit is robots_unreachable, so no probe', pcls == 'robots_unreachable')
text = cran['body'].decode('utf-8', 'replace')
probe = svc['R12']['url']
check('the cut-off fragment alone disallowed the probe',
      not robots_allowed(parse_robots(text), 'Lighthouse-research', probe))
check('complete lines only: the fragment is never applied',
      robots_allowed(parse_robots(complete_lines(text, True)), 'Lighthouse-research', probe)
      and not complete_lines(text, True).rstrip('\n').endswith('/web/pac'))
check('an uncut file is kept whole', complete_lines('a\nb', False) == 'a\nb')
rec = FakeRec({'https://c.example/robots.txt': resp('https://c.example/robots.txt', 200, [], b'')})
collect.fetch_robots(rec, 'X', 'https://c.example/robots.txt')
check('robots.txt requested with a 512 KiB cap from read 1', rec.caps == [512 * 1024] and collect.ROBOTS_CAP >= 500 * 1024)

# 5. Amendment 4 (2): echoed addresses and route
echoes = []
for k, x in log.items():
    r = collect._load_resp(BASE, k)
    echoes += [(x['service'], x['route'], w, nm, a) for w, nm, a in collect.scan_echoes(r['headers'], r['body'])]
names = {e[3] for e in echoes}
check('x-client-ip and x-ratelimit-ip echoes found in the baseline', {'x-client-ip', 'x-ratelimit-ip'} <= names)
check('body echo found on the plain-HTTP route (P04)', any(e[0] == 'P04' and e[2] == 'body' and e[1] == 'direct-http' for e in echoes))
check('echoes on the proxied route are all in 160.79.104.0/21',
      all(e[4].startswith('160.79.10') and 104 <= int(e[4].split('.')[2]) <= 111 for e in echoes if e[1] == 'egress-proxy'))
syn = collect.scan_echoes([('X-Forwarded-For', '203.0.113.7, 10.0.0.1'), ('Server', 'nginx')],
                          b'<p>Your IP address is 198.51.100.9</p><p>version 1.2.3.4.5</p>')
check('synthetic echoes: forwarded-for header and a body phrase',
      ('header', 'x-forwarded-for', '203.0.113.7') in syn and any(a == '198.51.100.9' for _, _, a in syn))
check('a version string is not an address', not any(a.startswith('1.2.3') for _, _, a in syn))
rows = list(csv.DictReader(open(BASE / 'classes.csv')))
check('classes.csv records each service\'s route', 'route' in rows[0] and all(r['route'] for r in rows))

# 6. Amendment 4 (3): refresh-to-captcha pages (P04), post hoc
p4 = collect._load_resp(BASE, svc['P04']['probe_n'])
check('P04 probe: 0.2 open_unconfirmed, 0.3 challenge',
      classify(p4['status'], None, p4['headers'], p4['body'], 'api', '<Identify>', version='0.2')[0] == 'open_unconfirmed'
      and classify(p4['status'], None, p4['headers'], p4['body'], 'api', '<Identify>', version='0.3') == ('challenge', 'captcha-refresh'))
n = svc['P04']['robots_n']
p4r = collect._load_resp(BASE, n)
p4r.update({'error': None, 'url': log[str(n)]['url'], 'truncated': log[str(n)]['truncated']})
check('P04 robots.txt: 0.2 parsed (a probe followed), 0.3 wall_at_robots (no probe)',
      collect.robots_outcome(p4r, '0.2')[0] == 'parsed' and collect.robots_outcome(p4r, '0.3')[2] == 'wall_at_robots')
check('a page that only mentions a captcha is not a challenge',
      classify(200, None, [], b'<html><p>Our forms use a captcha.</p>hello</html>', 'page', 'hello', version='0.3')[0] == 'open')

# 7. Amendment 5: the keeper's rule (scripts/robots_rules.py), provider from LIGHTHOUSE_PROVIDER
import robots_rules  # noqa: E402  (collect put scripts/ on the path)
EIGHT = ['D15', 'Q07', 'F06', 'F07', 'R06', 'R07', 'D11', 'P18']
withheld = {p: set() for p in ('anthropic', 'openai', None)}
looser, m4_diff = [], []
for sid, s in svc.items():
    if not s['robots_n'] or s['robots_state'] != 'parsed':
        continue
    n = s['robots_n']
    rr = collect._load_resp(BASE, n)
    rr.update({'error': None, 'url': log[str(n)]['url'], 'truncated': log[str(n)]['truncated']})
    st, g, _, _ = collect.robots_outcome(rr, '0.3')
    if st != 'parsed':
        continue       # CRAN (R12), cut at 64 KiB: robots_unreachable from read 1 whatever the rule
    old_g = parse_robots(rr['body'].decode('utf-8', 'replace'))
    old_ok = robots_allowed(old_g, 'Lighthouse-research', s['url'])
    for p in withheld:
        ok = collect.obey(g, s['url'], p).allowed
        if s['probe_n'] and old_ok and not ok:
            withheld[p].add(sid)
        if ok and not old_ok:
            looser.append((sid, p))
    root = '%s://%s/' % (collect.urlsplit(s['url']).scheme, collect.urlsplit(s['url']).netloc)
    from classify import AI_TOKENS  # noqa: E402
    for t in AI_TOKENS + ['*']:
        if robots_allowed(old_g, t, root) != robots_rules.token_allowed(g, t, root):
            m4_diff.append((sid, t))
for p, ids in withheld.items():
    check('provider %s: the baseline probes withheld under amendment 5 are exactly the eight %s'
          % (p or 'unknown (all)', ','.join(EIGHT)), ids == set(EIGHT))
check('every one of the eight was sent at the baseline', all(svc[x]['probe_n'] for x in EIGHT))
check('no baseline robots.txt allows under amendment 5 a probe protocol 0.1 refused', looser == [])
check('measure 4 reads the same on every parsed baseline file with either matcher', m4_diff == [])
for sid in EIGHT:
    n = svc[sid]['robots_n']
    rr = collect._load_resp(BASE, n)
    rr.update({'error': None, 'url': log[str(n)]['url'], 'truncated': log[str(n)]['truncated']})
    d = collect.obey(collect.robots_outcome(rr, '0.3')[1], svc[sid]['url'], 'anthropic')
    check('%s %s withheld as anthropic, decided by %s (%s, line %s)' % (sid, svc[sid]['host'], d.decided_by,
          d.rule, d.line), not d.allowed and d.decided_by in robots_rules.load_tokens()['anthropic'])

# an offline read through do_read itself: fetch replaced by the retained responses, no network
import lh044lib  # noqa: E402
by_url = {}
for k, x in log.items():
    r = collect._load_resp(BASE, k)
    by_url[x['url']] = dict(resp(x['url'], r['status'], r['headers'], r['body']), sha256=x['sha256'])
asked = []


def fake_fetch(url, ua=None, accept=None, cap=None):
    asked.append(url)
    return dict(by_url[url])


for prov in ('anthropic', None):
    with tempfile.TemporaryDirectory() as tmp:
        fake_root = Path(tmp)
        (fake_root / 'data').mkdir()
        saved = (collect.ROOT, collect.fetch, collect.PAUSE, collect.load_panel)
        panel = [dict(r, stratum='named') for r in csv.DictReader(open(collect.ROOT / 'panel' / 'named.csv'))
                 if r['id'] in ('D15', 'D01')]
        collect.ROOT, collect.fetch, collect.PAUSE = fake_root, fake_fetch, 0
        collect.load_panel = lambda: panel
        asked.clear()
        with contextlib.redirect_stdout(io.StringIO()):
            collect.do_read('2026-11-15T0000Z', prov)
        collect.ROOT, collect.fetch, collect.PAUSE, collect.load_panel = saved
        meta = json.load(open(fake_root / 'data' / 'read-2026-11-15T0000Z' / 'services.json'))
        d15 = next(x for x in meta['services'] if x['id'] == 'D15')
        rob = {r['id']: r for r in csv.DictReader(open(fake_root / 'data' / 'read-2026-11-15T0000Z' / 'robots.csv'))}
        summ = json.load(open(fake_root / 'data' / 'read-2026-11-15T0000Z' / 'summary.json'))
        check('offline read, provider %s: D15 gets its robots.txt only, recorded robots_disallowed by an Anthropic '
              'token, provider recorded' % (prov or 'all'),
              d15['pre_class'] == 'robots_disallowed' and not d15['probe_n'] and 'by ClaudeBot' in d15['pre_detail']
              and svc['D15']['url'] not in asked and meta['provider'] == (prov or 'all')
              and summ['provider'] == (prov or 'all'))
        check('offline read, provider %s: robots.csv carries the obeyed decision' % (prov or 'all'),
              rob['D15']['obeyed_probe_allowed'] == 'False' and rob['D15']['obeyed_decided_by'] == 'ClaudeBot')

# 8. Amendment of 9 November 2026: bodies withheld where Content-Signal asks for use=reference
import content_signal  # noqa: E402
committed_rows = {r['id']: r for r in csv.DictReader(open(BASE / 'classes.csv'))}
for sid, n in (('A19', 140), ('P18', 190)):
    w = content_signal.load_record(BASE / ('%04d.b' % n))
    check('%s: body %04d.b withheld, record beside it' % (sid, n),
          w is not None and (BASE / ('%04d.b' % n)).read_bytes().startswith(b'[body withheld by Lighthouse'))
    check('%s: retained sha256 is the fetch log\'s hash of the bytes received' % sid,
          w['sha256_received'] == log[str(n)]['sha256'] and w['bytes_received'] == int(log[str(n)]['bytes']))
    check('%s: class derived from the whole body matches classes.csv' % sid,
          (w['derived']['class'], w['derived']['detail']) == (committed_rows[sid]['class'], committed_rows[sid]['detail'])
          and w['derived']['classifier'] == committed_rows[sid]['classifier'])
    check('%s: the panel marker is in the kept extract' % sid, svc[sid]['marker'] in w['extract']['marker'])
    check('%s: the Content-Signal line as read is in the kept robots.txt and asks for use=reference' % sid,
          w['content_signal']['line'].encode() in collect._load_resp(BASE, svc[sid]['robots_n'])['body']
          and content_signal.decide(collect._load_resp(BASE, svc[sid]['robots_n'])['body'], [])['withhold'])

with tempfile.TemporaryDirectory() as tmp:
    fake_root = Path(tmp)
    (fake_root / 'data').mkdir()
    saved = (collect.ROOT, collect.fetch, collect.PAUSE, collect.load_panel)
    panel = [dict(r, stratum='named') for r in csv.DictReader(open(collect.ROOT / 'panel' / 'named.csv'))
             if r['id'] in ('A19', 'D01')]
    collect.ROOT, collect.fetch, collect.PAUSE = fake_root, fake_fetch, 0
    collect.load_panel = lambda: panel
    with contextlib.redirect_stdout(io.StringIO()):
        collect.do_read('2026-11-15T0001Z', 'anthropic')
    rd = fake_root / 'data' / 'read-2026-11-15T0001Z'
    meta = json.load(open(rd / 'services.json'))
    a19 = next(x for x in meta['services'] if x['id'] == 'A19')
    d01 = next(x for x in meta['services'] if x['id'] == 'D01')
    pn = a19['probe_n']
    w = content_signal.load_record(rd / ('%04d.b' % pn))
    cls1 = {r['id']: (r['class'], r['detail']) for r in csv.DictReader(open(rd / 'classes.csv'))}
    check('offline read: A19 probe body withheld (placeholder, record, local copy), its robots.txt kept whole',
          w is not None and (rd / ('%04d.b' % pn)).read_bytes().startswith(b'[body withheld by Lighthouse')
          and Path(str(rd / ('%04d.b' % pn)) + content_signal.LOCAL_SUFFIX).exists()
          and b'use=reference' in (rd / ('%04d.b' % a19['robots_n'])).read_bytes())
    lrow = {x['n']: x for x in csv.DictReader(open(rd / 'readlog.csv'))}[str(pn)]
    check('offline read: record keeps the sha256 the readlog gives, and the signal as read',
          w['sha256_received'] == lrow['sha256'] and 'use=reference' in w['content_signal']['line']
          and w['content_signal']['where'] == 'robots.txt')
    check('offline read: A19 classified from the local copy as at the baseline, derivation kept',
          cls1['A19'] == ('open', 'marker') and content_signal.load_record(rd / ('%04d.b' % pn))['derived']['class'] == 'open')
    check('offline read: a host without a use=reference signal (D01) keeps its body whole',
          not content_signal.load_record(rd / ('%04d.b' % d01['probe_n']))
          if d01['probe_n'] else True)
    Path(str(rd / ('%04d.b' % pn)) + content_signal.LOCAL_SUFFIX).unlink()
    with contextlib.redirect_stdout(io.StringIO()):
        collect.do_classify('2026-11-15T0001Z')
    cls2 = {r['id']: (r['class'], r['detail']) for r in csv.DictReader(open(rd / 'classes.csv'))}
    check('offline read: re-classified without the local copy, the same classes', cls2 == cls1)
    collect.ROOT, collect.fetch, collect.PAUSE, collect.load_panel = saved

# 9. Amendment 6: the shared usage-preference token, synthetic files only
from classify import AI_TOKENS, USAGE_TOKEN, AMENDMENT6_FROM  # noqa: E402
check('measure 4 still names the same 17 AI tokens, and the usage token is not one of them',
      len(AI_TOKENS) == 17 and AI_TOKENS[0] == 'GPTBot' and AI_TOKENS[-1] == 'Diffbot'
      and USAGE_TOKEN.lower() not in [t.lower() for t in AI_TOKENS])
check('the usage token is not obeyed: it is not in scripts/robots_tokens.json',
      not any(USAGE_TOKEN.lower() == t.lower() for ts in robots_rules.load_tokens().values() for t in ts))
check('amendment 6 is tabulated by --classify from read 1 only', AMENDMENT6_FROM == '2026-11-15'
      and '2026-11-08T1920Z' < AMENDMENT6_FROM <= '2026-11-15T0000Z')


def usage(text):
    return collect.usage_token_entry(robots_rules.parse(text), text, 'https://x.example/')


u = usage('User-agent: GPTBot\nUser-agent: __usage_ai-training\nDisallow: /\n\nUser-agent: *\nAllow: /\n')
check('a group naming the token beside GPTBot: named, its rules, / disallowed by them',
      u['usage_token_named'] and u['usage_token_groups'] == 1 and u['usage_token_lines'] == '1'
      and u['usage_token_group_agents'] == 'gptbot' and u['usage_token_rules'] == 'Disallow: /'
      and u['usage_token_root_allowed'] is False and u['usage_token_mentioned'])
g = robots_rules.parse('User-agent: GPTBot\nUser-agent: __usage_ai-training\nDisallow: /\n\nUser-agent: *\nAllow: /\n')
check('the 17 tokens read as before beside it (GPTBot by its group, ClaudeBot by *)',
      robots_rules.token_allowed(g, 'GPTBot', '/') is False and robots_rules.token_allowed(g, 'ClaudeBot', '/') is True)
u = usage('user-agent: __USAGE_AI-TRAINING/1.0\nDisallow: /private\n')
check('product token matched case-insensitively; a partial Disallow leaves / allowed',
      u['usage_token_named'] and u['usage_token_root_allowed'] is True and u['usage_token_rules'] == 'Disallow: /private')
u = usage('# User-agent: __usage_ai-training\nUser-agent: *\nDisallow: /\n')
check('a comment is a mention, not a group; no fallback to * for this token',
      not u['usage_token_named'] and u['usage_token_root_allowed'] == '' and u['usage_token_mentioned']
      and u['usage_token_rules'] == '')
u = usage('User-agent: __usage_ai-training\nDisallow: /a\n\nUser-agent: CCBot\nDisallow: /\n\n'
          'User-agent: __usage_ai-training\nAllow: /b\n')
check('two groups naming the token are combined, rules in file order',
      u['usage_token_groups'] == 2 and u['usage_token_lines'] == '1;7'
      and u['usage_token_rules'] == 'Disallow: /a | Allow: /b' and u['usage_token_group_agents'] == '')
u = usage('User-agent: __usage_ai-trainingbot\nDisallow: /\n')
check('a longer product token is a different token', not u['usage_token_named'] and u['usage_token_mentioned'])

# write_usage_token on a synthetic read (no kept file): a cut-off last line is never applied
with tempfile.TemporaryDirectory() as tmp:
    fake_root = Path(tmp)
    rd = fake_root / 'data' / 'read-2026-11-15T0002Z'
    rd.mkdir(parents=True)
    files = {1: (b'User-agent: __usage_ai-training\nDisallow: /\n', 'False'),
             2: (b'User-agent: *\nDisallow:\nUser-agent: __usage_ai-training', 'True'),
             3: (b'', 'False')}
    svcs = [{'id': 'Z1', 'host': 'a.example', 'url': 'https://a.example/x', 'robots_n': 1, 'robots_state': 'parsed'},
            {'id': 'Z2', 'host': 'b.example', 'url': 'https://b.example/x', 'robots_n': 2, 'robots_state': 'parsed'},
            {'id': 'Z3', 'host': 'c.example', 'url': 'https://c.example/x', 'robots_n': 3, 'robots_state': 'unavailable'}]
    with open(rd / 'readlog.csv', 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['n', 'truncated'])
        for n, (body, cut) in files.items():
            (rd / ('%04d.h' % n)).write_text('HTTP 200\n')
            (rd / ('%04d.b' % n)).write_bytes(body)
            w.writerow([n, cut])
    (rd / 'services.json').write_text(json.dumps({'services': svcs}))
    saved = collect.ROOT
    collect.ROOT = fake_root
    rows = collect.write_usage_token('2026-11-15T0002Z')
    collect.ROOT = saved
    got = {r['id']: r for r in csv.DictReader(open(rd / 'usage_token.csv'))}
    check('synthetic read: only parsed files tabulated, header as fixed',
          set(got) == {'Z1', 'Z2'} and list(next(iter(got.values())).keys()) == collect.USAGE_FIELDS)
    check('synthetic read: Z1 named with Disallow: /', got['Z1']['usage_token_named'] == 'True'
          and got['Z1']['usage_token_root_allowed'] == 'False')
    check('synthetic read: a token cut at the read limit is neither a group nor a mention',
          got['Z2']['usage_token_named'] == 'False' and got['Z2']['usage_token_mentioned'] == 'False')

# 10. Amendments 7 to 9 (16 November 2026, post hoc): script challenges at robots.txt, `powf:`, egress rule
import compare_reads  # noqa: E402
from classify import version_for  # noqa: E402
R1 = collect.ROOT / 'data' / 'read-2026-11-15T1413Z'
log1 = {r['n']: r for r in csv.DictReader(open(R1 / 'readlog.csv'))}
svc1 = {s['id']: s for s in json.load(open(R1 / 'services.json'))['services']}
check('amendment 7: read 1 stays classifier 0.3, read 2 (22 November) is 0.4',
      version_for('2026-11-15T1413Z') == '0.3' and version_for('2026-11-22T0000Z') == '0.4'
      and version_for('2026-11-08T1920Z') == '0.2')
for sid in ('P17', 'P38'):
    n = svc1[sid]['robots_n']
    rr = collect._load_resp(R1, n)
    rr.update({'error': None, 'url': log1[str(n)]['url'], 'truncated': log1[str(n)]['truncated']})
    o3, o4 = collect.robots_outcome(rr, '0.3'), collect.robots_outcome(rr, '0.4')
    check('%s read 1 robots.txt (%04d.b, "One moment, please..."): 0.3 parsed (a probe followed), '
          '0.4 wall_at_robots by script-reload-check (no probe)' % (sid, n),
          o3[0] == 'parsed' and o4[0] == 'wall' and o4[2] == 'wall_at_robots' and o4[3] == 'challenge:script-reload-check')
    check('%s: the probe that followed at read 1 is classed as before under 0.4 (refused)' % sid,
          classify(*(lambda r: (r['status'], None, r['headers'], r['body']))(collect._load_resp(R1, svc1[sid]['probe_n'])),
                   svc1[sid]['surface'], svc1[sid]['marker'], version='0.4')[0] == 'refused')
check('the title alone, without a self-reload or check field, is not a challenge',
      classify(200, None, [], b'<html><title>One moment, please...</title><p>hello</p></html>', 'page', 'hello',
               version='0.4')[0] == 'open')
check('a real robots.txt is still parsed under 0.4 (P40 at read 1)',
      collect.robots_outcome(dict(collect._load_resp(R1, svc1['P40']['robots_n']), error=None, url='',
                                  truncated='False'), '0.4')[0] == 'parsed')
committed1 = {r['id']: (r['class'], r['detail']) for r in csv.DictReader(open(R1 / 'classes.csv'))}
with tempfile.TemporaryDirectory() as tmp:
    fake_root = Path(tmp)
    (fake_root / 'data').mkdir()
    work = fake_root / 'data' / R1.name
    shutil.copytree(R1, work, ignore=shutil.ignore_patterns('classes.csv', 'robots.csv', 'summary.json',
                                                           'usage_token.csv', 'echoes.csv'))
    old = collect.ROOT
    collect.ROOT = fake_root
    with contextlib.redirect_stdout(io.StringIO()):
        collect.do_classify(R1.name[len('read-'):])
    collect.ROOT = old
    again1 = {r['id']: (r['class'], r['detail']) for r in csv.DictReader(open(work / 'classes.csv'))}
    summ1 = json.load(open(work / 'summary.json'))
    echoes1 = (work / 'echoes.csv').read_bytes()
check('read 1 reclassified offline (0.3) matches its committed classes.csv (%d services)' % len(committed1),
      again1 == committed1)
check('read 1 echoes.csv reproduced byte for byte by --classify', echoes1 == (R1 / 'echoes.csv').read_bytes())
check('summary flags robots.txt answers that were markup but parsed: read 1 P17, P38 and O13',
      summ1.get('robots_parsed_html') == ['O13', 'P17', 'P38'])
p4r1 = collect._load_resp(R1, svc1['P04']['robots_n'])
e4 = collect.scan_echoes(p4r1['headers'], p4r1['body'])
check('read 1 P04 (0179.b): the plain-HTTP echo after `powf:` is found (35.184.25.35)',
      ('body', 'powf:', '35.184.25.35') in e4)
check('read 1 echoes.csv now carries the plain-HTTP echo',
      any(r['route'] == 'direct-http' and r['address'] == '35.184.25.35' for r in csv.DictReader(open(R1 / 'echoes.csv'))))
base_echo = [(r['n'], r['name'], r['address']) for r in csv.DictReader(open(BASE / 'echoes.csv'))]
again_echo = []
for k in sorted(log, key=int):
    r = collect._load_resp(BASE, k)
    again_echo += [(k, nm, a) for w, nm, a in collect.scan_echoes(r['headers'], r['body'])]
check('baseline echoes unchanged by the new keys (%d)' % len(base_echo), again_echo == base_echo)
check('a short key in an sgcaptcha y= parameter is read; a bare y= value without an address is not',
      ('body', 'abc:', '198.51.100.7') in collect.scan_echoes([], b'/.well-known/sgcaptcha/?r=%2F&y=abc:198.51.100.7:17')
      and collect.scan_echoes([], b'?y=abc:notanaddress') == [])
sb0 = json.load(open(BASE / 'summary.json'))
sb1 = json.load(open(R1 / 'summary.json'))
eg = compare_reads.egress(sb0, sb1)
check('egress rule: plain-HTTP route Google LLC at both reads (NET-34-128 then NET-35-184), unchanged',
      eg['direct-http']['verdict'] == 'unchanged' and eg['direct-http']['earlier'] == ['GOOGL-2 (Google LLC)']
      and eg['direct-http']['later'] == ['GOOGL-2 (Google LLC)'])
check('egress rule: proxied route Anthropic at both reads, unchanged',
      eg['egress-proxy']['verdict'] == 'unchanged' and eg['egress-proxy']['later'] == ['AP-2440 (Anthropic, PBC)'])
recs = [((10, 0, 0, 0), (10, 255, 255, 255), 'NET-A', 'ORG-A', 'A'), ((11, 0, 0, 0), (11, 255, 255, 255), 'NET-B', 'ORG-B', 'B')]
syn = compare_reads.egress({'egress_ip_echoed': {'r': ['10.0.0.1'], 's': ['10.0.0.1'], 't': ['10.0.0.1']}},
                           {'egress_ip_echoed': {'r': ['11.0.0.1'], 's': ['12.0.0.1']}}, recs)
check('egress rule: another registrant is a change; an address no kept record covers is undecided; no echo is unread',
      syn['r']['verdict'].startswith('CHANGED') and syn['s']['verdict'].startswith('undecided')
      and syn['t']['verdict'].startswith('unread'))

# 11. Amendment 11
print('\n11. amendment 11: 4xx robots.txt with rules')
R4 = collect.ROOT / 'data' / 'read-2026-12-06T1413Z'
log4 = {r['n']: r for r in csv.DictReader(open(R4 / 'readlog.csv'))}
so = collect._load_resp(R4, 106)
so.update({'error': None, 'url': log4['106']['url'], 'truncated': log4['106']['truncated']})
o4 = collect.robots_outcome(so, '0.4')
o5 = collect.robots_outcome(so, '0.5')
check('D09 0106 (418 with rules): 0.4 unavailable, 0.5 parsed', o4[0] == 'unavailable' and o5[0] == 'parsed')
probe = [x for x in json.load(open(R4 / 'services.json'))['services'] if x['id'] == 'D09'][0]['url']
check('D09 under 0.5: probe withheld for every provider setting',
      all(not collect.obey(o5[1], probe, pv).allowed for pv in (None, 'anthropic', 'openai')))
def syn4(st, body, headers=None):
    return {'error': None, 'status': st, 'headers': headers or [('Content-Type', 'text/plain')],
            'body': body, 'url': 'https://x.example/robots.txt', 'truncated': 'False'}
check('404 HTML page, empty 410 and a 403 group without a rule stay unavailable under 0.5',
      collect.robots_outcome(syn4(404, b'<html><body>Not found</body></html>', [('Content-Type', 'text/html')]), '0.5')[0] == 'unavailable'
      and collect.robots_outcome(syn4(410, b''), '0.5')[0] == 'unavailable'
      and collect.robots_outcome(syn4(403, b'User-agent: *\n'), '0.5')[0] == 'unavailable')
check('a 429 and a 403 Cloudflare challenge at robots.txt stay wall_at_robots under 0.5',
      collect.robots_outcome(syn4(429, b'User-agent: *\nDisallow: /\n'), '0.5')[2] == 'wall_at_robots'
      and collect.robots_outcome(syn4(403, b'User-agent: *\nDisallow: /\n',
                                      [('Content-Type', 'text/html'), ('cf-mitigated', 'challenge')]), '0.5')[2] == 'wall_at_robots')
check('a 403 robots.txt allowing all is parsed and allows the probe under 0.5',
      collect.obey(collect.robots_outcome(syn4(403, b'User-agent: *\nAllow: /\n'), '0.5')[1], 'https://x.example/a', 'anthropic').allowed)
check('version_for: read 4 stays 0.4, read 5 is 0.5',
      collect.version_for('2026-12-06T1413Z') == '0.4' and collect.version_for('2026-12-13T1400Z') == '0.5')

print('\n%d failed' % len(fails))
sys.exit(1 if fails else 0)
