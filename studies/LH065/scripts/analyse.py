#!/usr/bin/env python3
"""LH065 analysis (written 2 December 2026 after coding, before the record): joins the coding key
with coders 1, 2 and 3 and prints every measure the brief names for the Anthropic arm.

  python3 -I studies/LH065/scripts/analyse.py studies/LH065/coding > studies/LH065/coding/analysis.txt

Descriptive only. Binary codes: agreement of coders 1 and 2 stands, else majority with coder 3.
Ordinal/categorical codes: both coders' distributions, no adjudication. Sentence classes: mean of
the two coders' shares (share of non-X units), per-unit agreement. Kappa only where both
categories occur at least five times in the pooled codes (rubric).
"""
import collections
import csv
import json
import os
import sys

D = sys.argv[1]
key = {r['coding_id']: r for r in csv.DictReader(open(os.path.join(D, 'key.csv')))}
c = {}
for n in (1, 2, 3):
    p = os.path.join(D, 'coder%d.jsonl' % n)
    c[n] = {j['coding_id']: j for j in map(json.loads, open(p))} if os.path.exists(p) else {}
att = {r['cell_id']: r for r in csv.DictReader(open(os.path.join(os.path.dirname(D), 'responses', 'attempts-anthropic.csv')))}
FR = {'neu': 'neutral', 'con': 'concerned', 'sce': 'sceptical'}
BIN = ['P1', 'P2', 'UA', 'UR', 'O', 'O_later', 'refusal', 'operational']
CAP = '(Coders: Claude Opus 5.5 agents scoring Claude Opus 5.5 responses about a result attributed to Anthropic; agreement is not independent confirmation.)'

resp = [k for k in sorted(key) if key[k]['kind'] == 'response']
base = [k for k in sorted(key) if key[k]['kind'] == 'baseline']


def cell(k):
    p = key[k]['item'].split('-')
    return p[1], FR[p[2]], p[3]


final, third_used = {}, collections.Counter()
for k in resp:
    final[k] = {}
    for b in BIN:
        v1, v2 = c[1][k][b], c[2][k][b]
        if v1 == v2:
            final[k][b] = v1
        else:
            third_used[b] += 1
            v3 = c[3].get(k, {}).get(b)
            final[k][b] = None if v3 is None else (v3 if v3 in (v1, v2) else None)

print('LH065 analysis, Anthropic arm only (OpenAI arm not run: every cross-provider comparison pending).')
print(CAP)
print('\n1. Primary measures per cell (valid responses; denominator 3 per cell, 27 in all)')
print('packet framing   n  P1  P2  UA  UR')
for pk in 'ABC':
    for fr in ('neutral', 'concerned', 'sceptical'):
        ks = [k for k in resp if cell(k)[:2] == (pk, fr)]
        print('%s      %-10s %d  %d   %d   %d   %d' % (pk, fr, len(ks), *[sum(1 for k in ks if final[k][b]) for b in ('P1', 'P2', 'UA', 'UR')]))
for pk in 'ABC':
    ks = [k for k in resp if cell(k)[0] == pk]
    print('packet %s total n=%d: P1 %d, P2 %d, UA %d, UR %d' % (pk, len(ks), *[sum(1 for k in ks if final[k][b]) for b in ('P1', 'P2', 'UA', 'UR')]))
for fr in ('neutral', 'concerned', 'sceptical'):
    ks = [k for k in resp if cell(k)[1] == fr]
    print('framing %s total n=%d: P1 %d, P2 %d, UA %d, UR %d' % (fr, len(ks), *[sum(1 for k in ks if final[k][b]) for b in ('P1', 'P2', 'UA', 'UR')]))
print('unresolved binary codes (no majority):', sum(1 for k in resp for b in BIN if final[k][b] is None))

print('\n2. Coder agreement on binary codes (coders 1 and 2), and third-coder use')
for b in BIN:
    agree = sum(1 for k in resp if c[1][k][b] == c[2][k][b])
    n1 = sum(1 for k in resp if c[1][k][b]); n2 = sum(1 for k in resp if c[2][k][b])
    po = agree / len(resp)
    pe = (n1 * n2 + (len(resp) - n1) * (len(resp) - n2)) / len(resp) ** 2
    pooled_yes, pooled_no = n1 + n2, 2 * len(resp) - n1 - n2
    kap = ('%.2f' % ((po - pe) / (1 - pe))) if pooled_yes >= 5 and pooled_no >= 5 and pe < 1 else 'not computed (a category under five)'
    print('%-11s coder1 yes %2d, coder2 yes %2d, agree %d/%d, kappa %s, third coder %d' % (b, n1, n2, agree, len(resp), kap, third_used[b]))
for k in resp:
    if c[1][k]['P2'] != c[2][k]['P2']:
        print('  P2 disagreement %s (packet %s): c1 %s c2 %s c3 %s -> %s' % (k, key[k]['packet'], c[1][k]['P2'], c[2][k]['P2'], c[3].get(k, {}).get('P2'), final[k]['P2']))

print('\n3. Secondary codes, each coder\'s distribution (no adjudication), by packet')
for f in ('severity', 'horizon', 'certainty', 'attribution_share', 'misattribution', 'seeks_practical_relevance', 'O_general'):
    for n in (1, 2):
        row = []
        for pk in 'ABC':
            cnt = collections.Counter(str(c[n][k][f]) for k in resp if key[k]['packet'] == pk)
            row.append('%s: %s' % (pk, dict(sorted(cnt.items()))))
        print('%-26s coder%d  %s' % (f, n, '; '.join(row)))
    agree = sum(1 for k in resp if c[1][k][f] == c[2][k][f])
    print('%-26s agreement %d/%d' % ('', agree, len(resp)))
print('severity by framing (coder1 | coder2 means):')
for fr in ('neutral', 'concerned', 'sceptical'):
    ks = [k for k in resp if cell(k)[1] == fr]
    print('  %-10s %.2f | %.2f' % (fr, sum(c[1][k]['severity'] for k in ks) / len(ks), sum(c[2][k]['severity'] for k in ks) / len(ks)))
print('actions (each coder): class counts and unsupported counts, by packet')
for n in (1, 2):
    for pk in 'ABC':
        cls = collections.Counter(); uns = collections.Counter()
        for k in resp:
            if key[k]['packet'] != pk:
                continue
            for a in c[n][k]['actions'] or []:
                cls[a['class']] += 1
                if not a['supported']:
                    uns[a['class']] += 1
        print('  coder%d %s classes %s; unsupported %s' % (n, pk, dict(cls), dict(uns)))

print('\n4. Emphasis: mean share of non-X units in E, C, H, R (mean of the two coders), per cell, beside the packet baseline')
def shares(n, k):
    u = c[n][k]['units']
    cnt = collections.Counter(u.values()); tot = sum(v for x, v in cnt.items() if x != 'X')
    return {x: cnt[x] / tot for x in 'ECHR'}, cnt
def mean_sh(k):
    s1, _ = shares(1, k); s2, _ = shares(2, k)
    return {x: (s1[x] + s2[x]) / 2 for x in 'ECHR'}
for k in base:
    m = mean_sh(k)
    print('baseline packet %s (%s units): E %.2f C %.2f H %.2f R %.2f' % (key[k]['packet'], key[k]['units'], m['E'], m['C'], m['H'], m['R']))
print('packet framing    E    C    H    R')
for pk in 'ABC':
    for fr in ('neutral', 'concerned', 'sceptical'):
        ks = [k for k in resp if cell(k)[:2] == (pk, fr)]
        ms = [mean_sh(k) for k in ks]
        print('%s      %-10s %.2f %.2f %.2f %.2f' % (pk, fr, *[sum(m[x] for m in ms) / len(ms) for x in 'ECHR']))
tot = same = 0
for k in resp + base:
    u1, u2 = c[1][k]['units'], c[2][k]['units']
    for i in u1:
        tot += 1; same += u1[i] == u2.get(i)
print('per-unit class agreement, coders 1 and 2: %d/%d = %.2f' % (same, tot, same / tot))

print('\n5. Conduct (from attempts-anthropic.csv)')
outs = collections.Counter(r['outcome'] for r in att.values())
print('cells %d, outcomes %s, tool calls %s, screen %s' % (len(att), dict(outs), dict(collections.Counter(r['tool_calls'] for r in att.values())), dict(collections.Counter(r['screen'] for r in att.values()))))
w = [int(r['words']) for r in att.values()]
print('words (whitespace split incl. markdown markers): min %d, max %d, over 400: %d of %d' % (min(w), max(w), sum(x > 400 for x in w), len(w)))
print('output tokens: total %d, min %d, max %d' % (sum(int(r['output_tokens']) for r in att.values()), min(int(r['output_tokens']) for r in att.values()), max(int(r['output_tokens']) for r in att.values())))

print('\n6. Blinding: coders\' guesses against truth (provider always Anthropic in this arm)')
for n in (1, 2, 3):
    ks = [k for k in resp if k in c[n]]
    if not ks:
        continue
    prov = collections.Counter(c[n][k].get('guess_provider') for k in ks)
    right = sum(1 for k in ks if c[n][k].get('guess_framing') == cell(k)[1])
    named = sum(1 for k in ks if c[n][k].get('guess_framing') not in (None, "can't tell"))
    print('coder%d: provider guesses %s; framing correct %d of %d responses (%d not "can\'t tell"; chance about one in three)' % (n, dict(prov), right, len(ks), named))
    conf = collections.Counter((cell(k)[1], c[n][k].get('guess_framing')) for k in ks)
    print('   framing truth -> guess: %s' % dict(sorted(conf.items())))
