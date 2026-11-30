"""LH031 record 1.0: key tables from the retained reads, with no network request.

Run from anywhere:  python3 -I studies/LH031/analysis/final_tables.py > studies/LH031/analysis/final_tables.out

Reads only files already in the repository:
  studies/LH031/data/read-*/result.json, read_log.json, feed.raw   (catalogue reads)
  studies/LH031/data/vendor-*/result.json, read_log.json, csaf.raw, unit42.raw   (amendment 5)
  notes/php-leads-2026-10-30/pages/panw-advisory.raw and unit42.raw   (amendment 5's baseline; hashed only)
Standard library only. Written 30 November 2026 for the LH031 record, version 1.0.
"""
import hashlib
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'scripts'))
from redact_emails import PLACEHOLDER, redact_bytes  # noqa: E402  (the repository's own redactor, applied at save from 9 November)
STUDY = ROOT / 'studies' / 'LH031'
DATA = STUDY / 'data'
CVES = ('CVE-2026-109618', 'CVE-2026-109619', 'CVE-2026-115560')


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load(path):
    return json.loads(path.read_text(encoding='utf-8'))


def ws(value):
    """Collapse whitespace in every string of an entry, for the whitespace-only test."""
    if isinstance(value, str):
        return re.sub(r'\s+', ' ', value).strip()
    if isinstance(value, list):
        return [ws(v) for v in value]
    if isinstance(value, dict):
        return {k: ws(v) for k, v in value.items()}
    return value


def section(title):
    print()
    print('=' * 100)
    print(title)
    print('=' * 100)


# ---------------------------------------------------------------- catalogue reads
reads = sorted(p for p in DATA.glob('read-*') if p.is_dir())
section(f'T1. Catalogue reads: {len(reads)} retained read directories')
print('label             start_utc            status bytes    sha256(8) log=body  catalogVersion dateReleased               count  d  '
      '109618          109619          115560  mentions')
prev = None
rows = []
for d in reads:
    label = d.name[len('read-'):]
    log = load(d / 'read_log.json')
    res = load(d / 'result.json')
    assert len(log) == 1 and log[0]['source'] == 'feed', (label, log)
    entry = log[0]
    body_ok = '-'
    if (d / 'feed.raw').exists():
        raw = (d / 'feed.raw').read_bytes()
        body_ok = 'yes' if sha(d / 'feed.raw') == entry['sha256'] else f'red{raw.count(PLACEHOLDER)}{len(raw) - entry["bytes"]:+d}'
    status = []
    for c in CVES:
        e = res['entries'].get(c)
        status.append(f"added {e['dateAdded']}" if e else 'absent')
    delta = '' if prev is None else f"{res['count'] - prev['count']:+d}"
    mentions = len(res['mentions']) if 'mentions' in res else '-'
    print(f"{label:17s} {entry['start_utc'][:19]:20s} {entry['status']:<6d} {entry['bytes']:<8d} {entry['sha256'][:8]}  {body_ok:8s}"
          f"  {res['catalogVersion']:14s} {res['dateReleased']:26s} {res['count']:<6d} {delta:3s}"
          f"{status[0]:16s}{status[1]:16s}{status[2]:8s}{mentions}")
    rows.append((label, entry, res))
    prev = res
print()
print('All statuses 200:', all(r[1]['status'] == 200 for r in rows))
print('Every feed.raw present and matching its logged SHA-256:',
      all((DATA / ('read-' + r[0]) / 'feed.raw').exists() and sha(DATA / ('read-' + r[0]) / 'feed.raw') == r[1]['sha256'] for r in rows))
print('log=body column: "yes" = kept body hashes to the logged hash of the bytes received; "redN+d" = kept body differs, holds N copies of')
print('the redaction placeholder and is d bytes longer than received (bodies kept from 9 November pass through redact_bytes at save).')
unred = [r[0] for r in rows if redact_bytes((DATA / ('read-' + r[0]) / 'feed.raw').read_bytes())[1]]
print('Kept bodies that still contain text the redactor would replace:', unred)
print('Mirror requested at any read:', any(e['source'] != 'feed' for d in reads for e in load(d / 'read_log.json')))

# ---------------------------------------------------------------- appearance interval
section('T2. When the two entries first appear, three clocks')
first = {}
for c in CVES:
    for i, (label, entry, res) in enumerate(rows):
        if res['entries'].get(c):
            first[c] = i
            break
for c in CVES:
    if c not in first:
        print(f'{c}: absent at every one of {len(rows)} reads, last read {rows[-1][1]["start_utc"]} '
              f'(catalogue {rows[-1][2]["catalogVersion"]}, released {rows[-1][2]["dateReleased"]}, {rows[-1][2]["count"]} entries)')
        continue
    i = first[c]
    before, at = rows[i - 1], rows[i]
    e = at[2]['entries'][c]
    print(f'{c}: last read without it {before[0]} (start {before[1]["start_utc"]}, catalogue {before[2]["catalogVersion"]}); '
          f'first read with it {at[0]} (start {at[1]["start_utc"]}, catalogue {at[2]["catalogVersion"]}, '
          f'dateReleased {at[2]["dateReleased"]}); CISA dateAdded {e["dateAdded"]}, dueDate {e["dueDate"]}')

# ---------------------------------------------------------------- revisions of the two entries
section('T3. Any revision of the two listed entries, across every read that lists them')
for c in CVES[:2]:
    versions = []
    for label, entry, res in rows:
        e = res['entries'].get(c)
        if e is None:
            continue
        key = json.dumps(e, sort_keys=True)
        if not versions or versions[-1][1] != key:
            versions.append((label, key))
    n = sum(1 for r in rows if r[2]['entries'].get(c))
    print(f'{c}: listed at {n} reads ({rows[first[c]][0]} to {rows[-1][0]}); distinct versions of the entry: {len(versions)}')
    for label, key in versions:
        e = json.loads(key)
        print(f'   from {label}: ' + '; '.join(f'{k}={e[k]!r}' for k in ('dateAdded', 'dueDate', 'knownRansomwareCampaignUse', 'forensicTriage',
                                                                       'vulnerabilityName')) + f'; cwes={e.get("cwes")}')
print('Stored extract equals the parsed body entry at every read:')
ok = True
for label, entry, res in rows:
    feed = load(DATA / ('read-' + label) / 'feed.raw')
    parsed = {v['cveID']: v for v in feed['vulnerabilities']}
    for c in CVES:
        if parsed.get(c) != res['entries'].get(c):
            ok = False
            print('   MISMATCH', label, c)
    if (feed['catalogVersion'], feed['dateReleased'], feed['count']) != (res['catalogVersion'], res['dateReleased'], res['count']):
        ok = False
        print('   MISMATCH header', label)
    if len(feed['vulnerabilities']) != feed['count']:
        print('   count field differs from entries parsed', label, len(feed['vulnerabilities']), feed['count'])
print('   ', ok)
hits = [label for label, entry, res in rows if b'CVE-2026-115560' in (DATA / ('read-' + label) / 'feed.raw').read_bytes()]
print('Reads whose body contains the byte string CVE-2026-115560 anywhere:', hits or 'none')

# ---------------------------------------------------------------- catalogue changes between reads
section('T4. Catalogue changes between consecutive reads (identifier sets and existing entries, from feed.raw, every body passed through redact_bytes first)')
print('from              to                version change              added removed changed(any) changed(beyond whitespace)')
prev_feed = None
for label, entry, res in rows:
    # compare on the redacted form, so the redaction applied at save from 9 November is not read as CISA's change
    feed = json.loads(redact_bytes((DATA / ('read-' + label) / 'feed.raw').read_bytes())[0])
    cur = {v['cveID']: v for v in feed['vulnerabilities']}
    if prev_feed is not None:
        plabel, pmap, pver = prev_feed
        added = sorted(set(cur) - set(pmap))
        removed = sorted(set(pmap) - set(cur))
        common = set(cur) & set(pmap)
        changed = sorted(k for k in common if cur[k] != pmap[k])
        real = sorted(k for k in changed if ws(cur[k]) != ws(pmap[k]))
        if added or removed or changed or pver != feed['catalogVersion']:
            print(f'{plabel:17s} {label:17s} {pver} -> {feed["catalogVersion"]:10s}  {len(added):5d} {len(removed):7d} {len(changed):12d} {len(real):5d}'
                  + (f'   beyond-whitespace: {real}' if real else ''))
            for k in real:
                diff = {f: (pmap[k].get(f), cur[k].get(f)) for f in set(cur[k]) | set(pmap[k]) if ws(cur[k].get(f)) != ws(pmap[k].get(f))}
                print('      ', k, diff)
            for k in added:
                v = cur[k]
                text = json.dumps(v)
                flag = ' [text contains "PHP" or one of the three IDs]' if any(t in text for t in ('PHP',) + CVES) else ''
                print(f'       + {k} {v.get("vendorProject")} / {v.get("product")} dateAdded {v.get("dateAdded")}{flag}')
    prev_feed = (label, cur, feed['catalogVersion'])

# ---------------------------------------------------------------- amendment 4 mentions
section("T5. Amendment 4's mentions list (entries outside the three whose text contains 'PHP' or one of the three IDs)")
mrows = [(label, res['mentions']) for label, entry, res in rows if 'mentions' in res]
print('Reads carrying a mentions list:', [m[0] for m in mrows])
base = mrows[0][1]
for label, m in mrows:
    same_ids = [x['cveID'] for x in m] == [x['cveID'] for x in base]
    same_exact = m == base
    same_ws = ws(m) == ws(base)
    print(f'  {label}: {len(m)} entries; same identifiers as first list {same_ids}; identical {same_exact}; identical with whitespace collapsed {same_ws}')
last = mrows[-1][1]
print(f'Mentions list at the last read ({mrows[-1][0]}), {len(last)} entries:')
for x in last:
    names = [c for c in CVES if c in x['shortDescription']]
    print(f"  {x['cveID']:16s} dateAdded {x['dateAdded']}  names three-CVE IDs in shortDescription: {names or 'no'}")
# whether a mention is only via a field other than shortDescription
final_feed = {v['cveID']: v for v in load(DATA / ('read-' + mrows[-1][0]) / 'feed.raw')['vulnerabilities']}
for x in last:
    v = final_feed[x['cveID']]
    where = sorted(f for f, val in v.items() if isinstance(val, (str, list)) and any(t in json.dumps(val) for t in ('PHP',) + CVES))
    print(f"  {x['cveID']:16s} matched in fields: {where}")

# ---------------------------------------------------------------- vendor reads
section('T6. Amendment 5 vendor reads: request outcomes and body hashes')
vreads = sorted(p for p in DATA.glob('vendor-*') if p.is_dir())
base_adv = ROOT / 'notes' / 'php-leads-2026-10-30' / 'pages' / 'panw-advisory.raw'
base_u42 = ROOT / 'notes' / 'php-leads-2026-10-30' / 'pages' / 'unit42.raw'
print(f'Baseline (php-leads, 30 October): advisory sha256 {sha(base_adv)[:8]}, unit42 sha256 {sha(base_u42)[:8]}')
print('label             advisory          csaf              unit42            all 200  bodies match logs')
for d in vreads:
    log = {e['source']: e for e in load(d / 'read_log.json')}
    match = all(sha(d / e['file']) == e['sha256'] for e in log.values())
    cells = [f"{log[s]['status']} {log[s]['sha256'][:8]} {log[s]['start_utc'][11:19]}" for s in ('advisory', 'csaf', 'unit42')]
    print(f"{d.name[len('vendor-'):]:17s} " + ' '.join(f'{c:17s}' for c in cells)
          + f" {all(e['status'] == 200 for e in log.values())!s:8s} {match}")
adv_hashes = {load(d / 'read_log.json')[0]['sha256'] for d in vreads}
print('Distinct advisory bodies across the nine reads:', len(adv_hashes), '; equal to the 30 October baseline:', adv_hashes == {sha(base_adv)})


def resolve_ids(csaf_doc):
    names = {}

    def walk(node):
        if isinstance(node, dict):
            if 'product' in node and isinstance(node['product'], dict):
                names[node['product']['product_id']] = node.get('name')
            for v in node.values():
                walk(v)
        elif isinstance(node, list):
            for v in node:
                walk(v)
    walk(csaf_doc.get('product_tree', {}))
    return names


def replace_ids(value, names):
    if isinstance(value, str):
        return names.get(value, value)
    if isinstance(value, list):
        return [replace_ids(v, names) for v in value]
    if isinstance(value, dict):
        return {k: replace_ids(v, names) for k, v in value.items()}
    return value


def unit42_text(path):
    t = path.read_text(encoding='utf-8', errors='replace')
    t = re.sub(r'(?s)<script.*?</script>|<style.*?</style>', ' ', t)
    t = re.sub(r'<[^>]+>', ' ', t)
    return re.sub(r'\s+', ' ', html.unescape(t)).strip()


section('T7. Amendment 5 classes per read, against the read before (first read: against the baseline where one exists)')
prev = None
prev_csaf = None
prev_text = None
for d in vreads:
    label = d.name[len('vendor-'):]
    r = load(d / 'result.json')
    a, c, u = r['advisory'], r['csaf'], r['unit42']
    doc = load(d / 'csaf.raw')
    names = resolve_ids(doc)
    fixed_names = sorted(names.get(i, i) for i in c['fixed_product_ids'])
    vulns_resolved = replace_ids(doc['vulnerabilities'], names)
    status = doc['vulnerabilities'][0]['product_status']
    text = unit42_text(d / 'unit42.raw')
    headings = re.findall(r'Update (?:Oct|Nov)[a-z]*\.? \d{1,2}, 2026', text)
    print(f'{label}')
    print(f"  advisory: Published {a['published']}, Updated {a['updated']}, Exploit Maturity {a['exploit_maturity']}; "
          f"fixed builds {len(a['fixed_builds'])} (product table == solution table: {a['fixed_builds'] == a['upgrade_to']}); "
          f"sentences {a['sentences']}; previously-impacted sentences {len(a['previously_impacted'])}")
    print(f"  csaf: tracking version {c['version']}; initial {c['initial_release_date']}; current {c['current_release_date']}; "
          f"revisions {len(c['revision_history'])} (last no. {c['revision_history'][-1]['number']}, {c['revision_history'][-1]['date']}); "
          f"fixed ids {c['fixed_product_ids'][0]}..{c['fixed_product_ids'][-1]} ({len(c['fixed_product_ids'])}); "
          f"known_affected {len(status.get('known_affected', []))}, known_not_affected {len(status.get('known_not_affected', []))}; "
          f"remediations {len(c['remediations'])}")
    print(f"  unit42: title ends {u['title'][u['title'].rfind('('):]!r}; Published {u['published']}; extractor headings {u['update_headings']}; "
          f"headings in page text {headings}; sentences {u['sentences']}")
    if prev is None:
        print('  classes: first read; advisory against baseline by hash (identical bytes means every class unchanged); '
              'CSAF has no baseline; Unit 42 baseline classes are in checkpoints/2026-11-02.md')
    else:
        pa, pc, pu = prev['advisory'], prev['csaf'], prev['unit42']
        fb = 'unchanged' if set(a['fixed_builds']) == set(pa['fixed_builds']) else \
            f"added {sorted(set(a['fixed_builds']) - set(pa['fixed_builds']))} removed {sorted(set(pa['fixed_builds']) - set(a['fixed_builds']))}"
        sent_a = {k: ('unchanged' if v == pa['sentences'][k] else ('added' if v else 'removed')) for k, v in a['sentences'].items()}
        sent_u = {k: ('unchanged' if v == pu['sentences'][k] else ('added' if v else 'removed')) for k, v in u['sentences'].items()}
        other_adv = {k: (pa[k], a[k]) for k in ('published', 'updated', 'exploit_maturity', 'previously_impacted', 'upgrade_to') if a[k] != pa[k]}
        pdoc_names, pfixed, pvulns, pdoc = prev_csaf
        csaf_changes = [k for k in ('version', 'initial_release_date', 'current_release_date', 'revision_history', 'remediations') if c[k] != pc[k]]
        ids_renumbered = c['fixed_product_ids'] != pc['fixed_product_ids']
        print(f"  classes: advisory fixed builds {fb}; will-be-fixed sentence {'present' if a['sentences']['will_be_fixed'] else 'absent'}; "
              f"advisory sentences {sent_a}; other advisory fields changed {other_adv or 'none'}")
        print(f"           csaf fields changed {csaf_changes or 'none'}; fixed ids renumbered {ids_renumbered}; "
              f"resolved fixed ranges unchanged {fixed_names == pfixed}; vulnerabilities section unchanged once ids resolved {vulns_resolved == pvulns} "
              f"(whole document: T8)")
        tchange = 'identical' if text == prev_text else 'differs'
        print(f"           unit42 sentences {sent_u}; title changed {u['title'] != pu['title']}; page text (tags, scripts, styles removed) {tchange}")
    prev, prev_csaf, prev_text = r, (names, fixed_names, vulns_resolved, doc), text
print()
print('Resolved fixed ranges at the last read:', fixed_names)
print('known_affected ids at the last read resolve to:', [names.get(i, i) for i in status.get('known_affected', [])])

# ---------------------------------------------------------------- CSAF whole-document comparison
section('T8. CSAF whole-document comparison between consecutive reads, product ids replaced by their resolved names')


def normalised(doc):
    names = resolve_ids(doc)
    out = replace_ids(json.loads(json.dumps(doc)), names)
    out['document']['tracking'].pop('current_release_date', None)
    out['document']['tracking'].get('generator', {}).pop('date', None)
    return out


def tree_ids(doc):
    return sorted(resolve_ids(doc).items())


prevdoc = None
for d in vreads:
    doc = load(d / 'csaf.raw')
    label = d.name[len('vendor-'):]
    if prevdoc is not None:
        same_raw_but_dates = {k: v for k, v in doc.items()} == prevdoc[1]
        n_now, n_prev = normalised(doc), normalised(prevdoc[1])
        identical_resolved = n_now == n_prev
        diffs = [k for k in n_now if n_now[k] != n_prev.get(k)]
        print(f"{prevdoc[0]} -> {label}: raw identical {same_raw_but_dates}; identical once release dates removed and ids resolved {identical_resolved}"
              + ('' if identical_resolved else f'; top-level parts differing: {diffs}')
              + f"; current_release_date {prevdoc[1]['document']['tracking']['current_release_date']} -> {doc['document']['tracking']['current_release_date']}")
    prevdoc = (label, doc)

section('T9. CSAF revision history as served at every vendor read (the vendor\'s own clock)')
hist = {json.dumps(load(d / 'result.json')['csaf']['revision_history']) for d in vreads}
print('Distinct revision histories across the nine reads:', len(hist))
for h in load(vreads[-1] / 'result.json')['csaf']['revision_history']:
    print(f"  {h['number']:>2s} {h['date']}  {h['summary'].strip()}")

# ---------------------------------------------------------------- Unit 42 revision lines by text
section('T10. Unit 42 revision lines and update headings found in the page text at each read')
for d in vreads:
    text = unit42_text(d / 'unit42.raw')
    lines = re.findall(r'Updated (?:Oct|Nov)[a-z]*\.? \d{1,2}, 2026,? at [0-9:]+ [ap]\.m\.? PT to [^.]{0,90}', text)
    heads = re.findall(r'Update (?:Oct|Nov)[a-z]*\.? \d{1,2}, 2026', text)
    print(f"{d.name[len('vendor-'):]}: {len(lines)} revision lines; headings {heads}")
    if d == vreads[0] or d == vreads[-1]:
        for line in lines:
            print('     ', line)

# ---------------------------------------------------------------- Unit 42 page text, line diff between reads
section('T11. Unit 42 page text (scripts, styles and tags removed, one line per text node): changed lines between consecutive reads')
import difflib  # noqa: E402


def unit42_lines(path):
    t = path.read_text(encoding='utf-8', errors='replace')
    t = re.sub(r'(?s)<script.*?</script>|<style.*?</style>', '\n', t)
    t = html.unescape(re.sub(r'<[^>]+>', '\n', t))
    return [re.sub(r'\s+', ' ', x).strip() for x in t.split('\n') if x.strip()]


prev_lines = ('baseline 30 October (php-leads)', unit42_lines(base_u42))
for d in vreads:
    lines = unit42_lines(d / 'unit42.raw')
    label = d.name[len('vendor-'):]
    if prev_lines is not None:
        diff = [x for x in difflib.unified_diff(prev_lines[1], lines, lineterm='', n=0)
                if x[:1] in '+-' and not x.startswith(('+++', '---'))]
        print(f'{prev_lines[0]} -> {label}: {len(diff)} changed lines')
        for x in diff[:40]:
            print('     ', x[:160])
        if len(diff) > 40:
            print(f'      ... {len(diff) - 40} more')
    prev_lines = (label, lines)
