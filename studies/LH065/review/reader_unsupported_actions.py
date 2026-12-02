"""R-0211 reader review: count answers with at least one recommended action
that a coder classed 'not supported' by the packet, by packet and coder.
Replay from repository root: python3 -I studies/LH065/review/reader_unsupported_actions.py studies/LH065/coding"""
import csv, json, sys, os
d = sys.argv[1]
key = {r['coding_id']: r for r in csv.DictReader(open(os.path.join(d, 'key.csv')))}
for c in ('coder1', 'coder2'):
    acts = {}; ans = {}
    for line in open(os.path.join(d, c + '.jsonl')):
        o = json.loads(line)
        if o.get('kind') != 'response':
            continue
        k = key[o['coding_id']]
        pk = k.get('packet') or k.get('packet_letter')
        bad = [a for a in o.get('actions') or [] if a.get('supported') is False]
        acts[pk] = acts.get(pk, 0) + len(bad)
        ans.setdefault(pk, [0, 0])
        ans[pk][1] += 1
        if bad:
            ans[pk][0] += 1
    print(c, {p: f"{acts[p]} actions in {ans[p][0]} of {ans[p][1]} answers" for p in sorted(ans)},
          'total answers', sum(v[0] for v in ans.values()))
