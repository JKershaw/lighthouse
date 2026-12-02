"""R-0207 reader review: post hoc context for the target pair (reads counts.json only).
Post hoc, made after the counts were seen; three descriptive comparisons, no test."""
import json, datetime, statistics, sys
d = json.load(open(sys.argv[1] if len(sys.argv) > 1 else 'studies/LH064/data/read-2026-12-02T141411Z/counts.json'))
pairs = d['pairs']; tgt = '2026-11-20 to 2026-11-21'
for rule in ('primary', 'A_large'):
    t = next(p for p in pairs if p['pair'] == tgt)[rule]['steps']
    others = [p for p in pairs if p['pair'] != tgt]
    # 1. share of the target's steps that are up
    tp = next(p for p in pairs if p['pair'] == tgt)[rule]
    # 2. same weekday of d2 as target (Saturday)
    wd = datetime.date.fromisoformat('2026-11-21').weekday()
    same = [(p['pair'], p[rule]['steps']) for p in others if datetime.date.fromisoformat(p['d2']).weekday() == wd]
    # 3. pairs at or above the target, all others
    ge = sum(1 for p in others if p[rule]['steps'] >= t)
    print(f"{rule}: target {t} (up {tp['up']}, down {tp['down']}); other pairs with >= target: {ge} of {len(others)}")
    print(f"  other pairs ending on the same weekday (Saturday): {same}")
