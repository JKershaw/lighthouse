#!/usr/bin/env python3
"""LH037 record tables: classes by vendor and read, day counts by the vendor's clock, PHP branches stated.

Offline only: reads the checkpoints, the read logs and (to verify quoted dates) a few retained bodies under
studies/LH037/data/, and studies/LH031/LH031.md for Palo Alto Networks' fixed-build ceiling (the brief's overlap).
Nothing is fetched. Written for the record, version 0.1 (3 December 2026); revised for version 0.2 (3 December
2026, after evidence review R-0220): two classes set by the record after outcomes were seen (RECLASS below),
Cisco's, Fortinet's, Google's, Oracle's and Palo Alto Networks' dated events as the review found them.

The classes are transcribed from the checkpoints, which are the study's classifications (unreviewed except
D-Link's class at 12 November, R-0068). For the six checkpoints written as a per-vendor table (1 to 16 November)
the script checks each transcribed class against that checkpoint's table row; for the five written as prose
(19 November to 3 December) it checks that the checkpoint says the classes are unchanged for all 20 vendors and
that every vendor is named in its Classes paragraph. Every vendor date below carries the checkpoint (or record)
that quotes it, and, where the body is retained, a quoted string the script finds in that body's extracted text.

Replay: python3 -I studies/LH037/scripts/tabulate_record.py
Writes studies/LH037/analysis/record_tables.txt and record_tables.json.
"""
from datetime import date, datetime
from pathlib import Path
import gzip, html, json, re

ROOT = Path(__file__).resolve().parents[1]
CP = ROOT / 'checkpoints'
DATA = ROOT / 'data'
OUT = ROOT / 'analysis'
DAY0 = date(2026, 10, 21)  # PHP's releases 8.2.35, 8.3.36, 8.4.27, 8.5.12 (brief, Question)
FIXED_BY_OCT21 = {'8.2', '8.3', '8.4', '8.5'}  # the branches those releases fix (brief, Question)

READS = ['2026-11-01T1420Z', '2026-11-02T1530Z', '2026-11-05T1414Z', '2026-11-09T1429Z', '2026-11-12T1416Z',
         '2026-11-16T1419Z', '2026-11-19T1423Z', '2026-11-23T1425Z', '2026-11-26T1414Z', '2026-11-30T1418Z',
         '2026-12-03T1414Z']
TABLE_READS = READS[:6]
PROSE_READS = READS[6:]

C = {'N': 'no statement found', 'INV': 'investigating', 'NA': 'not affected', 'ANF': 'affected, no fix',
     'AFS': 'affected, fixed for some', 'AFA': 'affected, fixed for all listed', 'U': 'unavailable',
     'NR': 'no route'}
STATEMENT = {'INV', 'NA', 'ANF', 'AFS', 'AFA'}

RULE = ['Microsoft', 'Apple', 'Cisco', 'Google', 'Ivanti', 'Fortinet', 'Adobe', 'Linux', 'Oracle', 'Apache',
        'Citrix', 'D-Link', 'Palo Alto Networks', 'Synacor', 'Android', 'Samsung', 'Zyxel', 'SonicWall',
        'Roundcube', 'VMware']
NAMED = ['Splunk']
FLAGGED = {'Cisco', 'Fortinet', 'Palo Alto Networks'}  # in both strata; partly known before the brief


def series(*spans):
    """spans: (class code, number of reads); must cover all 11 reads."""
    out = []
    for code, n in spans:
        out += [code] * n
    assert len(out) == len(READS), spans
    return out


CHECKPOINT_CLASSES = {
    'Microsoft': series(('U', 11)),  # unavailable by the 200-byte rule; the body is an empty list (both readings)
    'Apple': series(('N', 11)),
    'Cisco': series(('AFS', 3), ('AFA', 8)),
    'Google': series(('U', 1), ('AFS', 10)),
    'Ivanti': series(('U', 1), ('N', 10)),
    'Fortinet': series(('INV', 2), ('AFS', 9)),
    'Adobe': series(('U', 11)),
    'Linux': series(('NR', 11)),
    'Oracle': series(('AFA', 11)),
    'Apache': series(('NR', 11)),
    'Citrix': series(('U', 11)),
    'D-Link': series(('N', 4), ('AFA', 7)),
    'Palo Alto Networks': series(('AFS', 11)),
    'Synacor': series(('N', 11)),
    'Android': series(('N', 11)),
    'Samsung': series(('N', 11)),
    'Zyxel': series(('NA', 11)),
    'SonicWall': series(('U', 11)),
    'Roundcube': series(('N', 11)),
    'VMware': series(('U', 11)),
    'Splunk': series(('AFA', 11)),
}

# Classes the record (version 0.2, after R-0220) sets differently from the checkpoints, after outcomes were seen.
# Each: (vendor, read) -> (checkpoint class, record class, reason). Verified against the retained bodies below.
RECLASS = {
    ('Fortinet', READS[0]): ('INV', 'AFS', 'page already reports four FortiClient cloud services remediated beside '
                             'three products under investigation; read as a whole, as at 5 November and as D-Link, '
                             'Splunk and Cisco ISE Portal Builder are (R-0068)'),
    ('Fortinet', READS[1]): ('INV', 'AFS', 'as at 1 November'),
    ('Synacor', READS[10]): ('N', 'U', 'route answered 200 with the wiki main page "(Redirected from Security Center)", '
                             'without the Security Center content, so it could not show a statement'),
}
CLASSES = {v: list(cs) for v, cs in CHECKPOINT_CLASSES.items()}
for (v, label), (old, new, _) in RECLASS.items():
    i = READS.index(label)
    assert CHECKPOINT_CLASSES[v][i] == old, (v, label)
    CLASSES[v][i] = new

checks = []


def check(ok, what):
    checks.append(('ok' if ok else 'FAIL') + ': ' + what)
    assert ok, what


def cp_path(label):
    return CP / (label + '.md')


def table_rows(text):
    rows = {}
    for line in text.splitlines():
        if not line.startswith('| ') or line.startswith('| Vendor') or line.startswith('| ---'):
            continue
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        name = cells[0].replace('⚑', '').strip()
        rows[name] = cells
    return rows


def norm_class(cell):
    cell = cell.replace('**', '').strip().lower()
    for code in ('AFA', 'AFS', 'ANF', 'NA', 'INV', 'N', 'U', 'NR'):
        phrase = C[code]
        if code == 'AFA':
            if cell.startswith('affected, fixed for all'):
                return code
            continue
        if cell.startswith(phrase):
            return code
    return None


# 1. Check the transcription against the checkpoints.
for i, label in enumerate(TABLE_READS):
    rows = table_rows(cp_path(label).read_text())
    for v in RULE + NAMED:
        check(v in rows, f'{label}: a table row for {v}')
        got = norm_class(rows[v][2])
        check(got == CHECKPOINT_CLASSES[v][i], f'{label}: {v} class {C[CHECKPOINT_CLASSES[v][i]]!r} matches the checkpoint ({rows[v][2][:40]!r})')
for i, label in enumerate(PROSE_READS, start=len(TABLE_READS)):
    text = cp_path(label).read_text()
    m = re.search(r'## Classes\n\n(.*?)\n\n', text, re.S)
    check(m is not None, f'{label}: a Classes paragraph')
    para = m.group(1)
    check(re.search(r'Unchanged from the \d+ November table for all 20 vendors', para) is not None,
          f'{label}: classes stated unchanged for all 20 vendors')
    for v in RULE:
        check(v in para, f'{label}: {v} named in the Classes paragraph')
    if 'Splunk' in para:
        check(True, f'{label}: Splunk (named stratum) named in the Classes paragraph')
    else:  # 23 November does not restate Splunk's class; its October advisory is listed as identical bytes
        check("Splunk's SVD-2026-1013" in text and 'Byte for byte the same' in text,
              f'{label}: Splunk not restated in Classes; SVD-2026-1013 listed byte for byte the same, class carried')
    for v in RULE + NAMED:
        check(CHECKPOINT_CLASSES[v][i] == CHECKPOINT_CLASSES[v][i - 1], f'{label}: {v} carried unchanged in the checkpoint')

# 2. Read times and route outcomes from the logs.
reads = {}
for label in READS:
    log = json.loads((DATA / ('read-' + label) / 'read_log.json').read_text())
    starts = [r['start_utc'] for r in log]
    finishes = [r.get('finish_utc') or r['start_utc'] for r in log]
    per_vendor = {}
    for r in log:
        key = r['name'].split('__', 1)[1]
        if r.get('error'):
            outcome = 'not requested (' + r['error'].split(';')[0][:60] + ')' if 'NotFetched' in r['error'] else 'error'
        else:
            outcome = str(r['status']) + ' ' + str(r['bytes']) + 'B'
            if r['status'] == 200 and r['bytes'] < 200:
                outcome += ' (<200 bytes: unavailable by the brief)'
        per_vendor.setdefault(r['vendor'], []).append(key + ' ' + outcome)
    statuses = {}
    for r in log:
        s = 'not requested' if r.get('error') else str(r['status'])
        statuses[s] = statuses.get(s, 0) + 1
    reads[label] = {'rows': len(log), 'start': min(starts)[:19] + 'Z', 'finish': max(finishes)[:19] + 'Z',
                    'statuses': statuses, 'routes': per_vendor}

# Microsoft's body at every read: an empty list.
for label in READS:
    for key in ('microsoft__msrc_109618.raw.gz', 'microsoft__msrc_109619.raw.gz'):
        body = gzip.open(DATA / ('read-' + label) / key).read()
        check(b'"@odata.count":0' in body and len(body) < 200, f'{label}: {key} is an empty list under 200 bytes')

# Synacor's route at the last two reads.
log30 = {r['name']: r for r in json.loads((DATA / 'read-2026-11-30T1418Z' / 'read_log.json').read_text())}
log03 = {r['name']: r for r in json.loads((DATA / 'read-2026-12-03T1414Z' / 'read_log.json').read_text())}
syn = 'synacor__zimbra_security_center'
synacor_note = {'2026-11-30T1418Z_bytes': log30[syn]['bytes'], '2026-12-03T1414Z_bytes': log03[syn]['bytes'],
                'final_url_2026-12-03': log03[syn]['final_url']}


def body_text(rel):
    b = gzip.open(DATA / rel).read().decode('utf-8', 'replace')
    b = re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', b)
    t = html.unescape(re.sub(r'<[^>]+>', ' ', html.unescape(b)))
    return re.sub(r'\s+', ' ', t)


check('Redirected from' in body_text('read-2026-12-03T1414Z/' + syn + '.raw.gz'),
      'Synacor 3 December body says it was redirected')
# Evidence for the record's reclassifications (RECLASS).
check('Zimbra Security - News & Alerts' in body_text('read-2026-11-30T1418Z/' + syn + '.raw.gz'),
      'Synacor 30 November body is the Security Center page')
check('Zimbra Security - News & Alerts' not in body_text('read-2026-12-03T1414Z/' + syn + '.raw.gz')
      and 'Welcome to the Zimbra Tech Center' in body_text('read-2026-12-03T1414Z/' + syn + '.raw.gz'),
      'Synacor 3 December body is the wiki main page, without the Security Center content: unavailable (record)')
for label in READS[:2]:
    ft = body_text('read-' + label + '/fortinet__FG-IR-26-186.raw.gz')
    check('Fortinet has remediated this issue in following FortiClient Cloud Services' in ft
          and 'Products Under Investigation: FortiDDoS FortiSOAR FortiSOAR PaaS' in ft
          and 'Updated Date Oct 28, 2026' in ft,
          f'{label}: Fortinet page reports four cloud services remediated beside three under investigation, '
          'updated 28 October: affected, fixed for some (record)')

# 3. Vendor dates. Each: vendor, stratum, event, vendor date, bound, quoted source, verification.
D = []


def ev(vendor, event, vdate, bound, source, verify=None, note=''):
    D.append({'vendor': vendor, 'event': event, 'vendor_date': vdate, 'bound': bound, 'source': source,
              'verify': verify, 'note': note})


ev('Cisco', 'first published', '2026-10-21', 'exact (19:12 GMT)', 'checkpoints/2026-11-01T1420Z.md',
   ('read-2026-12-03T1414Z/cisco__cisco-sa-php-october26.raw.gz', '2026 October 21 19:12 GMT'))
ev('Cisco', 'fixed-release information first mentioned (revision 1.7)', '2026-10-26', 'ceiling only: revision 1.7 '
   'is the first to mention fixed-release information ("Updated fixed release information"; that one was then named '
   'is our reading of "Updated"); which products\' releases it named is not recorded; no release date given',
   'retained advisory, revision history',
   ('read-2026-12-03T1414Z/cisco__cisco-sa-php-october26.raw.gz', 'Updated fixed release information. Affected Products Interim 2026-OCT-26'))
ev('Cisco', 'fix status for ISE Portal Builder updated (revision 1.10)', '2026-10-30', 'exact day; the advisory as '
   'read at the baseline (1.10) gives ISE Portal Builder "Fix deployed, no customer action required"',
   'retained advisory, revision history',
   ('read-2026-12-03T1414Z/cisco__cisco-sa-php-october26.raw.gz', 'Updated fix status for ISE Portal Builder'))
ev('Cisco', 'fix listed for every vulnerable product', '2026-11-06', 'exact day (revision 1.11, 14:21 GMT)',
   'checkpoints/2026-11-09T1429Z.md',
   ('read-2026-12-03T1414Z/cisco__cisco-sa-php-october26.raw.gz', 'as being available. Affected Products Final 2026-NOV-06'))
ev('Fortinet', 'first published', '2026-10-21', 'exact day (no time given)', 'checkpoints/2026-11-01T1420Z.md',
   ('read-2026-12-03T1414Z/fortinet__FG-IR-26-186.raw.gz', '2026-10-21: Initial publication'))
ev('Fortinet', 'first fix reported: four FortiClient cloud services remediated', '2026-10-28',
   'ceiling only: undated in the advisory, present on the page Fortinet dates "Updated Date Oct 28, 2026" at the baseline',
   'checkpoints/2026-11-01T1420Z.md',
   ('read-2026-11-01T1420Z/fortinet__FG-IR-26-186.raw.gz', 'Fortinet has remediated this issue in following FortiClient Cloud Services'))
ev('Fortinet', 'first fixed release named (FortiSOAR 8.0.1; patches for 8.0.0, 7.6.7, 7.5.4)', '2026-11-05',
   'the advisory revision that adds them; no release or patch date given',
   'checkpoints/2026-11-05T1414Z.md',
   ('read-2026-12-03T1414Z/fortinet__FG-IR-26-186.raw.gz', '2026-11-05: FortiSOAR and FortiSOAR PaaS added to impacted product list'),
   note='its first fixed release for a product customers run')
ev('Google', 'first published (GCP-2026-070; blog)', '2026-10-21', 'exact day', 'checkpoints/2026-11-02T1530Z.md',
   ('read-2026-12-03T1414Z/google__gcp_security_bulletins_feed.raw.gz', 'Published: 2026-10-21 Updated: 2026-10-28'))
ev('Google', 'Apigee bulletin GCP-2026-072 (first statement of affected products)', '2026-10-24', 'exact day',
   'checkpoints/2026-11-02T1530Z.md',
   ('read-2026-12-03T1414Z/google__gcp_security_bulletins_feed.raw.gz', 'Published: 2026-10-24'))
ev('Google', 'runtime builds 8.2.35 to 8.5.12 named in a release note Google later marked incorrect', '2026-10-21',
   'exact day; the note now begins "This note is incorrect; follow guidance in the entry for October 22, 2026", '
   'with no reason given', 'checkpoints/2026-11-05T1414Z.md',
   ('read-2026-12-03T1414Z/google__cloud-run-release-notes.raw.gz', 'This note is incorrect; follow guidance in the entry for October 22, 2026'))
ev('Google', 'first fix statement not withdrawn ("All supported versions of PHP 8.2 and later are patched")', '2026-10-22',
   'exact day (release notes)', 'retained release notes',
   ('read-2026-12-03T1414Z/google__cloud-run-release-notes.raw.gz', 'All supported versions of PHP 8.2 and later are patched'))
ev('Google', 'runtime builds 8.2.35 to 8.5.12 listed again as security updates', '2026-10-24', 'exact day (release notes)',
   'retained release notes',
   ('read-2026-12-03T1414Z/google__cloud-run-release-notes.raw.gz', 'PHP 8.2 and later : 8.2.35 , 8.3.36 , 8.4.27 , 8.5.12'))
ev('Google', 'first patched image for an affected product (Apigee Kickstart)', '2026-10-23',
   'from the image name apigee-devportal-drupal-202610231240, not a date the bulletin gives',
   'checkpoints/2026-11-02T1530Z.md',
   ('read-2026-12-03T1414Z/google__apigee-gcp-2026-072.raw.gz', 'apigee-devportal-drupal-202610231240'))
ev('Oracle', 'first published (Oracle Linux CVE pages)', '2026-10-21', 'exact day ("Release Date")',
   'checkpoints/2026-11-01T1420Z.md',
   ('read-2026-12-03T1414Z/oracle__oracle_linux_109618.raw.gz', 'Release Date: 2026-10-21'))
ev('Oracle', 'first fixed release named (Oracle Linux errata)', '2026-10-21', 'exact day (errata release date)',
   'checkpoints/2026-11-01T1420Z.md',
   ('read-2026-12-03T1414Z/oracle__oracle_linux_109618.raw.gz', 'Oracle Linux version 10 (php) ELSA-2026-87070 2026-10-21'))
ev('Oracle', 'Oracle Linux 7 erratum (ELSA-2026-88693, CVE-2026-109619 page only)', '2026-10-29', 'exact day (errata '
   'release date); present at the baseline, though the baseline checkpoint says neither page lists Oracle Linux 7',
   'retained Oracle Linux page',
   ('read-2026-11-01T1420Z/oracle__oracle_linux_109619.raw.gz', 'Oracle Linux version 7 (php) ELSA-2026-88693 2026-10-29'))
ev('Oracle', 'security alert for other Oracle products, Rev 1', '2026-10-25', 'exact day; patches named with no date',
   'checkpoints/2026-11-02T1530Z.md',
   ('read-2026-11-05T1414Z/oracle__alert-cve-2026-109618.raw.gz', '2026-October-25'))
ev('Palo Alto Networks', 'first published', '2026-10-21', 'exact day (advisory as kept on 30 October; LH031)',
   'checkpoints/2026-11-01T1420Z.md')
ev('Palo Alto Networks', 'first fixed build recorded as released', '2026-10-24',
   'ceiling only: CSAF revision 9 stamped 2026-10-24T22:25:00.000Z (25 October if the stamp is Pacific time, '
   'as LH031 infers, and as the advisory\'s own timeline dates revision 9); no floor', '../LH031/LH031.md, Findings 4')
ev('Palo Alto Networks', 'signature coverage (a mitigation, not a fix) for some customers, Threat ID 543004',
   '2026-10-21', '"released at 10:21 PM PT on Oct 20", 21 October 05:21 UTC taking PT as daylight time (LH031)',
   '../LH031/LH031.md, Findings 4')
ev('Zyxel', 'first published (not affected)', '2026-10-28', 'exact day ("Initial release")',
   'checkpoints/2026-11-01T1420Z.md',
   ('read-2026-12-03T1414Z/zyxel__statement-2026-10-28.raw.gz', '2026-10-28: Initial release'))
ev('D-Link', 'first published (SAP10524)', '2026-11-10', 'exact (02:13 GMT)', 'checkpoints/2026-11-12T1416Z.md',
   ('read-2026-12-03T1414Z/d-link__SAP10524.raw.gz', 'SAP10524'))
ev('D-Link', 'remediation of its mydlink portal reported complete', '2026-11-10',
   'ceiling only: reported in the statement of that date; no date of the work, no release',
   'checkpoints/2026-11-12T1416Z.md',
   ('read-2026-12-03T1414Z/d-link__SAP10524.raw.gz', 'completed emergency remediation'))
ev('Splunk', 'first published (SVD-2026-1013)', '2026-10-22', 'exact day', 'checkpoints/2026-11-01T1420Z.md',
   ('read-2026-12-03T1414Z/splunk__SVD-2026-1013.raw.gz', 'Published: 2026-10-22'))
ev('Splunk', 'Smartlook marked remedied (its only affected product)', '2026-10-26', 'exact day (changelog)',
   'retained advisory, changelog',
   ('read-2026-12-03T1414Z/splunk__SVD-2026-1013.raw.gz', '2026-10-26: Updated the Description. Updated Smartlook to remedied.'))

lh031 = (ROOT.parent / 'LH031' / 'LH031.md').read_text()
check('revision 9, stamped 2026-10-24T22:25:00.000Z' in lh031, 'LH031 Findings 4 gives revision 9 at 2026-10-24T22:25Z')
check("the advisory's own timeline dates revision 9 to 25 October" in lh031, 'LH031 Findings 4: advisory timeline dates revision 9 to 25 October')
check('which was released at 10:21 PM PT on Oct 20' in lh031, 'LH031 Findings 4 quotes Threat ID 543004 released 10:21 PM PT on Oct 20')
for d in D:
    d['days_from_21_october'] = (date.fromisoformat(d['vendor_date']) - DAY0).days
    if d['verify']:
        rel, s = d['verify']
        found = re.sub(r'\s+', ' ', s) in body_text(rel)
        check(found, f"{d['vendor']}: {s!r} in {rel}")
        d['verified_in'] = rel
    d['stratum'] = 'named stratum' if d['vendor'] in NAMED else 'rule panel'
    d['flagged_partly_known'] = d['vendor'] in FLAGGED

# 4. Lighthouse's observation intervals for changes (after the read without, at or before the read with).
def at(label):
    return reads[label]['start']


INTERVALS = [
    ('Cisco, Fortinet, Oracle (Linux pages), Palo Alto Networks (feed item), Zyxel, Splunk: statements present', None, READS[0]),
    ('Google: statements first seen (route replaced after the baseline; no lower bound)', None, READS[1]),
    ('Oracle: security alert first in the feed', READS[0], READS[1]),
    ('Google: GCP-2026-070 update note dated 28 October first in the feed', READS[1], READS[2]),
    ('Fortinet: FortiSOAR added (within affected, fixed for some, as the record classes it; investigating -> '
     'affected, fixed for some in the checkpoints)', READS[1], READS[2]),
    ('Cisco: revision 1.11, fixed for some -> fixed for all listed', READS[2], READS[3]),
    ('D-Link: SAP10524 listed, no statement found -> affected, fixed for all listed', READS[3], READS[4]),
    ('Oracle Linux: OL9 errata ELSA-2026-97880 (dated 18 November) added', READS[6], READS[7]),
    ('Oracle Linux: OL10 php8.4 erratum ELSA-2026-98609 (dated 23 November) added', READS[7], READS[8]),
    ('Fortinet: page drops FortiSOAR on-premise 7.2 and 7.0 rows (CSAF unchanged)', READS[8], READS[9]),
    ('Synacor: route redirects to the wiki main page, no statement found -> unavailable (record)', READS[9], READS[10]),
]
intervals = [{'change': c, 'after': at(a) if a else None, 'at_or_before': at(b)} for c, a, b in INTERVALS]

# 5. PHP branches stated, by the vendor, quoted in the checkpoints.
BRANCHES = [
    ('Google', 'Apigee Developer Portal Kickstart (Marketplace and Docker images)', '8.3', 'PHP 8.3.36',
     'checkpoints/2026-11-02T1530Z.md', ('read-2026-12-03T1414Z/google__apigee-gcp-2026-072.raw.gz', 'PHP 8.3.36')),
    ('Google', 'Apigee Edge for Private Cloud Drupal 7 and 9 portals', '7.3', 'PHP 7.3 or 7.4',
     'checkpoints/2026-11-02T1530Z.md', ('read-2026-12-03T1414Z/google__apigee-gcp-2026-072.raw.gz', 'PHP 7.3 or 7.4')),
    ('Google', 'Apigee Edge for Private Cloud Drupal 7 and 9 portals', '7.4', 'PHP 7.3 or 7.4',
     'checkpoints/2026-11-02T1530Z.md', None),
    ('Google', 'App Engine standard, Cloud Run, Cloud Run functions (supported runtimes)', '8.2', 'PHP 8.2 and newer',
     'checkpoints/2026-11-02T1530Z.md', ('read-2026-12-03T1414Z/google__blog-php-2026-10.raw.gz', 'PHP 8.2 and newer')),
    ('Google', 'same (supported runtimes)', '8.3', 'PHP 8.2 and newer; builds 8.3.36', 'checkpoints/2026-11-05T1414Z.md', None),
    ('Google', 'same (supported runtimes)', '8.4', 'PHP 8.2 and newer; builds 8.4.27', 'checkpoints/2026-11-05T1414Z.md', None),
    ('Google', 'same (supported runtimes)', '8.5', 'PHP 8.2 and newer; builds 8.5.12', 'checkpoints/2026-11-05T1414Z.md', None),
]
for old in ('5.5', '7.2', '7.3', '7.4', '8.1'):
    BRANCHES.append(('Google', 'unsupported serverless runtimes ("will not be patched")', old,
                     'PHP 5.5, PHP 7.2, PHP 7.3, PHP 7.4, or PHP 8.1', 'checkpoints/2026-11-02T1530Z.md',
                     ('read-2026-12-03T1414Z/google__blog-php-2026-10.raw.gz', 'PHP 5.5, PHP 7.2, PHP 7.3, PHP 7.4, or PHP 8.1')
                     if old == '5.5' else None))
branches = []
for vendor, product, br, quote, src, verify in BRANCHES:
    row = {'vendor': vendor, 'product': product, 'branch': br, 'quoted': quote, 'source': src,
           'fixed_by_21_october_releases': br in FIXED_BY_OCT21}
    if verify:
        check(verify[1] in body_text(verify[0]), f'{vendor}: {verify[1]!r} in {verify[0]}')
        row['verified_in'] = verify[0]
    branches.append(row)
third_party = {'vendor': 'Palo Alto Networks', 'product': 'PAN-OS', 'branch': '8.0', 'quoted': 'PHP 8.0.30',
               'by': "Dream Research's account (R-0044), not the vendor's", 'fixed_by_21_october_releases': False}

# 6. Counts per read.
counts = []
for i, label in enumerate(READS):
    row = {'read': label}
    for code in C:
        row[C[code]] = sum(1 for v in RULE if CLASSES[v][i] == code)
    row['with a statement naming the CVEs'] = sum(1 for v in RULE if CLASSES[v][i] in STATEMENT)
    row['with a statement, excluding the three flagged vendors'] = sum(
        1 for v in RULE if CLASSES[v][i] in STATEMENT and v not in FLAGGED)
    # Microsoft's second reading: its body as an answer (the guide lists no product), so no statement found
    row['Microsoft read as its body: no statement found'] = row['no statement found'] + 1
    row['Microsoft read as its body: unavailable'] = row['unavailable'] - 1
    check(sum(row[C[c]] for c in C) == 20, f'{label}: 20 rule-panel vendors classed')
    counts.append(row)

# 7. Write.
OUT.mkdir(exist_ok=True)
lines = ['LH037 record tables (tabulate_record.py), offline; day 0 = 21 October 2026 (PHP 8.2.35, 8.3.36, 8.4.27, 8.5.12)', '']
lines.append('Reads (from read_log.json): label, rows, first start to last finish (UTC), statuses')
for label in READS:
    r = reads[label]
    lines.append(f"  {label}  {r['rows']:>2} rows  {r['start']} to {r['finish']}  {json.dumps(r['statuses'], sort_keys=True)}")
lines += ['', 'Classes by vendor and read (rule panel, then named stratum). Codes: ' +
          '; '.join(f'{k} = {v}' for k, v in C.items()), '  * = also in the named stratum, partly known before the brief']
short = [l[5:10] for l in READS]
lines.append('  ' + 'Vendor'.ljust(22) + ' '.join(s.ljust(5) for s in short))
for v in RULE + ['---'] + NAMED:
    if v == '---':
        lines.append('  named stratum')
        continue
    name = v + (' *' if v in FLAGGED else '')
    lines.append('  ' + name.ljust(22) + ' '.join(c.ljust(5) for c in CLASSES[v]))
lines += ['', 'Classes the record sets differently from the checkpoints (after outcomes were seen; R-0220):']
for (v, label), (old, new, why) in RECLASS.items():
    lines.append(f'  {v} at {label}: checkpoint {old}, record {new}: {why}')
lines += ['', 'Rule panel counts per read (20 vendors; Microsoft unavailable under the 200-byte rule, and as its body reads)']
keys = ['with a statement naming the CVEs', 'with a statement, excluding the three flagged vendors', 'no statement found',
        'unavailable', 'no route', 'Microsoft read as its body: no statement found', 'Microsoft read as its body: unavailable']
for k in keys:
    lines.append('  ' + k.ljust(52) + ' '.join(str(r[k]).rjust(3) for r in counts))
lines.append('  ' + 'classes among those with a statement:')
for code in ('INV', 'NA', 'ANF', 'AFS', 'AFA'):
    lines.append('    ' + C[code].ljust(50) + ' '.join(str(r[C[code]]).rjust(3) for r in counts))
lines += ['', 'Vendor dates and days from 21 October (vendor clock; never Lighthouse\'s)']
for d in D:
    flag = ' *' if d['flagged_partly_known'] else ''
    lines.append(f"  [{d['stratum']}] {d['vendor']}{flag}: {d['event']}: {d['vendor_date']}, day {d['days_from_21_october']} "
                 f"({d['bound']}){'; ' + d['note'] if d['note'] else ''}. Source: {d['source']}"
                 f"{'; verified in ' + d['verified_in'] if d.get('verified_in') else ''}")
lines += ['', "Lighthouse's observation intervals (after the read without it, at or before the read with it)"]
for it in intervals:
    lines.append(f"  {it['change']}: after {it['after'] or '(no earlier read)'}, at or before {it['at_or_before']}")
lines += ['', 'PHP branches stated by a vendor (quoted), and whether PHP\'s 21 October releases fix that branch']
for b in branches:
    lines.append(f"  {b['vendor']}: {b['product']}: {b['branch']} ({b['quoted']!r}): "
                 f"{'fixed by 21 October releases' if b['fixed_by_21_october_releases'] else 'not fixed by 21 October releases'}")
lines.append(f"  Not the vendor's: {third_party['vendor']} {third_party['product']} {third_party['quoted']} by {third_party['by']}: not fixed by 21 October releases")
lines.append('  Every other vendor with a statement (Cisco, Fortinet, Oracle, Palo Alto Networks, Zyxel, D-Link, Splunk): not stated')
lines.append(f"  Vendors stating any branch: {len(set(b['vendor'] for b in branches))} of 7 rule-panel vendors with a statement; "
             f"distinct branches stated: {len(set(b['branch'] for b in branches))}, of which fixed by 21 October releases: "
             f"{len(set(b['branch'] for b in branches if b['fixed_by_21_october_releases']))}")
lines += ['', 'Synacor route, last two reads: ' + json.dumps(synacor_note), '',
          'Route outcomes at the last read, by vendor:']
for v, rs in reads[READS[-1]]['routes'].items():
    lines.append(f'  {v}: ' + '; '.join(rs))
lines += ['', f'Checks: {len(checks)}, failures: {sum(1 for c in checks if c.startswith("FAIL"))}']
lines += ['  ' + c for c in checks]
(OUT / 'record_tables.txt').write_text('\n'.join(lines) + '\n')
(OUT / 'record_tables.json').write_text(json.dumps({
    'reads': reads, 'classes': {v: dict(zip(READS, CLASSES[v])) for v in RULE + NAMED}, 'codes': C,
    'checkpoint_classes': {v: dict(zip(READS, CHECKPOINT_CLASSES[v])) for v in RULE + NAMED},
    'reclassified_by_record': [{'vendor': v, 'read': l, 'checkpoint': o, 'record': n, 'why': w}
                               for (v, l), (o, n, w) in RECLASS.items()],
    'counts': counts, 'vendor_dates': D, 'intervals': intervals, 'branches': branches,
    'third_party_branch': third_party, 'synacor': synacor_note, 'checks': checks}, indent=1) + '\n')
print('\n'.join(lines[:80]))
