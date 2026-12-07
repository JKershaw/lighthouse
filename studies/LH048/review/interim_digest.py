#!/usr/bin/env python3
"""LH048 interim digest (record 0.1, 7 December 2026): the figures the interim record cites, drawn from
data/tables.json (written by scripts/tabulate.py) and each read's read_log.json. Offline; reads retained files only;
adds no measure and no threshold of its own. Output is deterministic for the same inputs.

  python3 -I studies/LH048/scripts/tabulate.py
  python3 -I studies/LH048/review/interim_digest.py > studies/LH048/review/interim_digest.txt
"""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
T = json.loads((ROOT / 'data' / 'tables.json').read_text())
LAST = T['reads_held'][-1]
out = []
p = out.append

p(f'tables.json reads_held: {T["reads_held"]}')
p(f'thresholds: {json.dumps(T["thresholds"], sort_keys=True)}')
p(f'selection checks: {T["selection_checks"]}')
p('units unknown in every measure: ' + '; '.join(f'{u["step"]} ({u["chain"]}, {u["class"]})'
                                                for u in T['units_unknown_in_every_measure']))
p('')

# --- read logs -----------------------------------------------------------------------------------------------
p('== read logs (every held read and the discovery read)')
for d in sorted((ROOT / 'data').iterdir()):
    if not d.is_dir() or not (d.name.startswith('read-') or d.name.startswith('discover-')):
        continue
    log = json.loads((d / 'read_log.json').read_text())
    st = {}
    for r in log:
        st[r.get('status')] = st.get(r.get('status'), 0) + 1
    starts = sorted(r['start_utc'] for r in log if r.get('start_utc'))
    fins = sorted(r['finish_utc'] for r in log if r.get('finish_utc'))
    p(f'{d.name}: {len(log)} GETs, statuses {dict(sorted(st.items(), key=str))}, '
      f'first start {starts[0] if starts else "?"}, last finish {fins[-1] if fins else "?"}')
    for r in log:
        if r.get('name') in ('post', 'chrome_release', 'apple_note'):
            p(f'   {r["name"]}: status {r.get("status")}, bytes {r.get("bytes")}, sha256 {str(r.get("sha256"))[:16]}, '
              f'last_modified {r.get("last_modified")!r}')
p('')


def epss_last(m2):
    return m2.get('last_date_held')


def rating_line(m1):
    b = m1['bands_at_last_read']
    v = ', '.join(f'{x["source"]} {x.get("score")} {x["band"]}' for x in b.get('vendor_or_cna', [])) or 'none'
    n = ', '.join(f'{x["source"]} {x.get("score")} {x["band"]}' for x in b.get('nvd_or_cisa', [])) or 'none'
    return f'vendor/CNA bands: {v}; NVD/CISA bands: {n}; agreement: {m1["agreement_at_last_read"]}'


# --- per flaw, at the last read ------------------------------------------------------------------------------
A = T['as_of'][LAST]
for group in ('named_identified', 'ambiguous_candidates'):
    p(f'== {group}, as of {LAST}')
    for cve, f in sorted(A['flaws'][group].items()):
        p(f'{cve} ({f["chain"]}; units {f.get("units")})')
        p(f'   events: {json.dumps(f["events"], sort_keys=True)}')
        m1 = f['measure1_severity']
        p('   M1 ' + rating_line(m1))
        p(f'   M1 rating changes: {m1["rating_changes"] or "none"}')
        for c in m1.get('other_changes', []):
            p(f'   M1 other change: {c["source"]} {c["key"]} {c["from"]} -> {c["to"]} '
              f'(after {c["after_read"]}, at or before {c["at_or_before_read"]})')
        last_read = m1['per_read'][LAST]
        if 'vendor' in last_read:
            p(f'   vendor at last read: {json.dumps(last_read["vendor"], sort_keys=True)}')
        cr = last_read.get('cve_record', {})
        if isinstance(cr, dict):
            for org, c in sorted(cr.get('adp', {}).items()):
                p(f'   ADP {org}: {json.dumps(c.get("metrics"), sort_keys=True)}')
        nv = last_read.get('nvd', {})
        if isinstance(nv, dict):
            p(f'   NVD: {nv.get("vulnStatus")}, lastModified {nv.get("lastModified")}, '
              f'metrics {[(m["key"], m.get("source_name"), m.get("type"), m.get("score")) for m in nv.get("metrics", [])]}')
        m2 = f['measure2_epss']
        p(f'   M2 first date scored {m2.get("first_date_scored")}; last date held {json.dumps(epss_last(m2), sort_keys=True)}; '
          f'highest {json.dumps(m2.get("highest"), sort_keys=True)}; percentile ever above 0.5: {m2.get("percentile_ever_above_0_5")}')
        p(f'   M2 series dates held: {len(m2.get("series", []))}, '
          f'{m2["series"][0]["date"] if m2.get("series") else "-"} to {m2["series"][-1]["date"] if m2.get("series") else "-"}')
        for s in m2.get('steps', []):
            p(f'   M2 step {s["date"]} {s["direction"]} {s["from"]} -> {s["to"]} (factor {s["factor"]}); '
              f'days from E2 {s["days_from_E2"]}, from V {s["days_from_V"]}, from K: {s["days_from_K"]}')
        if m2.get('factor_two_changes_across_missing_dates'):
            p(f'   M2 factor-two across missing dates: {m2["factor_two_changes_across_missing_dates"]}')
        p(f'   M2 later-read differences for a date already held: {len(m2.get("later_read_differences", []))}')
        for lbl, r in sorted(m2['per_read'].items()):
            p(f'   M2 at {lbl}: newest date {r.get("newest_date_returned")}, epss {r.get("epss")}, percentile {r.get("percentile")}')
        m3 = f['measure3_kev']
        p(f'   M3 K: {m3["K"]}; ' + '; '.join(f'{l}: {r["state"]} ({r["catalog"]["catalogVersion"]}, {r["catalog"]["count"]})'
                                              for l, r in sorted(m3['per_read'].items())))
        p(f'   M4 parts: {json.dumps(f["measure4_gap_parts"], sort_keys=True)}')
    p('')

# --- measure 4 at every read ---------------------------------------------------------------------------------
p('== measure 4 (meets all three parts) at each read, each read taken as the last read')
for lbl in T['reads_held']:
    a = T['as_of'][lbl]
    row = []
    for group in ('named_identified', 'ambiguous_candidates'):
        for cve, f in sorted(a['flaws'][group].items()):
            g = f['measure4_gap_parts']
            pct = g['epss_last_date_held']
            row.append(f'{cve}: {g["meets_all_three"]} (HC {g["rated_high_or_critical"]}, '
                       f'pct {pct.get("percentile") if isinstance(pct, dict) else pct} on {pct.get("date") if isinstance(pct, dict) else "-"}, '
                       f'notKEV {g["not_in_kev_at_last_read"]})')
    ls = a['flaws']['linked_set']
    n_meet = sum(1 for f in ls.values() if f['measure4_gap_parts']['meets_all_three'] is True)
    n_hc = sum(1 for f in ls.values() if f['measure4_gap_parts']['rated_high_or_critical'] is True)
    other = sorted({str(f['measure4_gap_parts']['meets_all_three']) for f in ls.values()})
    p(f'{lbl}: ' + '; '.join(row))
    p(f'   linked set: {n_meet} of {len(ls)} meet all three; {n_hc} rated High or Critical (as tabulated); values seen {other}')
p('')

# --- linked set at the last read -----------------------------------------------------------------------------
p(f'== linked set, as of {LAST}')
ls = A['flaws']['linked_set']
pcts, steps, kev, above = [], [], [], []
bands = {}
for cve, f in sorted(ls.items()):
    m2 = f['measure2_epss']
    last = epss_last(m2)
    pcts.append((last['percentile'], last['date'], cve))
    steps += [(cve, s['date'], s['factor']) for s in m2.get('steps', [])]
    above.append(m2.get('percentile_ever_above_0_5'))
    kev.append(f['measure3_kev']['K'])
    for x in f['measure1_severity']['bands_at_last_read'].get('nvd_or_cisa', []):
        bands[x['band']] = bands.get(x['band'], 0) + 1
    vend = f['measure1_severity']['bands_at_last_read'].get('vendor_or_cna', [])
    p(f'{cve}: last date {last["date"]} epss {last["epss"]} pct {last["percentile"]}; '
      f'rated_by {f["measure4_gap_parts"]["rated_by"]}; missing {f["measure4_gap_parts"]["rating_sources_missing"]}; '
      f'K {f["measure3_kev"]["K"]}')
p(f'percentile range on last date held: {min(pcts)[0]} to {max(pcts)[0]}; ever above 0.5: {sorted(set(map(str, above)))}')
p(f'steps: {steps or "none"}; NVD/CISA bands at last read (as tabulated): {bands}; K values: {sorted(set(kev))}')
p('')

# --- EPSS: dates on which each held series changed (observation for the record's context) -------------------
p('== EPSS dates of change across the 18 held series (from the merged series as of the last read)')
allf = {**A['flaws']['named_identified'], **A['flaws']['ambiguous_candidates'], **A['flaws']['linked_set']}
by_date = {}
for cve, f in allf.items():
    ser = f['measure2_epss'].get('series', [])
    for a_, b_ in zip(ser, ser[1:]):
        if a_['epss'] != b_['epss']:
            by_date.setdefault(b_['date'], []).append(cve)
for d_ in sorted(by_date):
    p(f'{d_}: {len(by_date[d_])} of {len(allf)} changed')
p('')
p('== score on 24 November against 1 December, per series (post hoc comparison, as in the 7 December checkpoint)')
same = []
for cve, f in sorted(allf.items()):
    ser = {x['date']: x['epss'] for x in f['measure2_epss'].get('series', [])}
    a_, b_ = ser.get('2026-11-24'), ser.get('2026-12-01')
    if a_ == b_:
        same.append(cve)
    else:
        p(f'{cve}: 24 Nov {a_}, 1 Dec {b_}')
p(f'{len(same)} of {len(allf)} have the same score on both dates')

print('\n'.join(out))
