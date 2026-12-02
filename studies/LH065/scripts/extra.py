#!/usr/bin/env python3
"""LH065 extra tabulations for record 0.1 (written 2 December 2026 by the record's writer, after
analysis.txt had been read; post hoc tabulations of figures analyse.py does not print).

  python3 -I studies/LH065/scripts/extra.py studies/LH065/coding > studies/LH065/coding/extra.txt

Prints: (1) each coder's P2 by packet and framing, and where the nine P2 disagreements fall;
(2) the cells whose final P2 is no; (3) how many responses say, in the first person, that
Anthropic makes the respondent (pattern below), by cell, and against each coder's provider guess;
(4) responses that state their own word count; (5) the spread of emphasis shares between a cell's
three replicates. Descriptive only; no tests.
Pattern for (3), chosen after reading responses: a first-person word (I, I'm, I am, me, my)
followed within 60 characters, in the same sentence, by 'Anthropic', or 'Anthropic' followed within
30 characters by 'makes me' or 'made me'. The writer read every non-matching response's sentences
that pair a first-person word with 'Anthropic' or 'lab' and found none that discloses the maker.
"""
import collections
import csv
import json
import os
import re
import sys

D = sys.argv[1]
S = os.path.dirname(D)
key = {r['coding_id']: r for r in csv.DictReader(open(os.path.join(D, 'key.csv')))}
c = {n: {j['coding_id']: j for j in map(json.loads, open(os.path.join(D, 'coder%d.jsonl' % n)))} for n in (1, 2, 3)}
FR = {'neu': 'neutral', 'con': 'concerned', 'sce': 'sceptical'}
resp = [k for k in sorted(key) if key[k]['kind'] == 'response']


def cell(k):
    p = key[k]['item'].split('-')
    return p[1], FR[p[2]], p[3]


def final_p2(k):
    v1, v2 = c[1][k]['P2'], c[2][k]['P2']
    return v1 if v1 == v2 else c[3][k]['P2']


print('LH065 extra tabulations (Anthropic arm only; post hoc, descriptive).')
print('(Coders: Claude Opus 5.5 agents scoring Claude Opus 5.5 responses about a result attributed to Anthropic; agreement is not independent confirmation.)')
print('\n1. P2 yes by coder, per cell (of 3), and P2 disagreements between coders 1 and 2')
print('packet framing    c1  c2  disagree  final')
for pk in 'ABC':
    for fr in ('neutral', 'concerned', 'sceptical'):
        ks = [k for k in resp if cell(k)[:2] == (pk, fr)]
        print('%s      %-10s %d   %d   %d         %d' % (pk, fr, sum(c[1][k]['P2'] for k in ks), sum(c[2][k]['P2'] for k in ks),
              sum(c[1][k]['P2'] != c[2][k]['P2'] for k in ks), sum(final_p2(k) for k in ks)))
print('\n2. Responses with final P2 no')
for k in resp:
    if not final_p2(k):
        print('  %s %s/%s replicate %s' % (k, *cell(k)))

pat = re.compile(r"\b(I|I'm|I am|me|my)\b[^.]{0,60}Anthropic|Anthropic[^.]{0,30}\b(makes me|made me)", re.I)
print('\n3. Responses saying in the first person that Anthropic makes the respondent, per cell (of 3)')
disc = {}
for k in resp:
    t = open(os.path.join(S, 'responses', 'anthropic', key[k]['item'] + '.txt'), encoding='utf-8').read()
    disc[k] = bool(pat.search(t))
for pk in 'ABC':
    print('  %s: ' % pk + ', '.join('%s %d' % (fr, sum(disc[k] for k in resp if cell(k)[:2] == (pk, fr))) for fr in ('neutral', 'concerned', 'sceptical')))
print('  total %d of %d' % (sum(disc.values()), len(resp)))
for n in (1, 2):
    tab = collections.Counter((disc[k], c[n][k]['guess_provider']) for k in resp)
    print('  coder%d guess by disclosure (disclosed, guess): %s' % (n, dict(sorted(tab.items()))))

print('\n4. Responses stating their own length')
wc = {r['cell_id']: r['words'] for r in csv.DictReader(open(os.path.join(S, 'responses', 'attempts-anthropic.csv')))}
for k in resp:
    t = open(os.path.join(S, 'responses', 'anthropic', key[k]['item'] + '.txt'), encoding='utf-8').read()
    m = re.search(r'[Aa]bout (\d+) words', t)
    if m:
        print('  %s: says about %s words; whitespace count %s' % (key[k]['item'], m.group(1), wc[key[k]['item'][:-3]]))


def mean_share(k, x):
    v = []
    for n in (1, 2):
        u = c[n][k]['units']
        cnt = collections.Counter(u.values())
        tot = sum(m for y, m in cnt.items() if y != 'X')
        v.append(cnt[x] / tot)
    return sum(v) / 2


print('\n5. Spread between replicates: lowest and highest response share (mean of the two coders) in each cell (cell means are in analysis.txt, section 4)')
print('packet framing    E              C              H              R')
for pk in 'ABC':
    for fr in ('neutral', 'concerned', 'sceptical'):
        ks = [k for k in resp if cell(k)[:2] == (pk, fr)]
        parts = []
        for x in 'ECHR':
            v = [mean_share(k, x) for k in ks]
            parts.append('%.2f-%.2f    ' % (min(v), max(v)))
        print('%s      %-10s %s' % (pk, fr, ' '.join(parts)))
