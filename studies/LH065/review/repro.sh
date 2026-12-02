#!/bin/sh
# LH065 evidence review (R-0210), 2 December 2026: reproduce the record's outputs from the retained
# codes and check the blinded inputs and key. Run from the repository root; writes only to $1 (empty).
set -e
OUT=${1:?usage: repro.sh <empty scratch dir>}
cd studies/LH065 && sha256sum -c SHA256SUMS | grep -c ': OK$' | sed 's/^/frozen files OK: /' && cd ../..
python3 -I studies/LH065/scripts/analyse.py studies/LH065/coding > "$OUT/analysis.txt"
diff "$OUT/analysis.txt" studies/LH065/coding/analysis.txt && echo "analysis.txt: identical"
python3 -I studies/LH065/scripts/extra.py studies/LH065/coding > "$OUT/extra.txt"
diff "$OUT/extra.txt" studies/LH065/coding/extra.txt && echo "extra.txt: identical"
python3 -I studies/LH065/scripts/coding_ids.py "$OUT/ids"
diff "$OUT/ids/key.csv" studies/LH065/coding/key.csv && echo "key.csv: identical (same seed, same order, same unit counts, same source hashes)"
python3 -I - <<'PY'
import csv, hashlib, subprocess
FR = {'neu': 'neutral', 'con': 'concerned', 'sce': 'sceptical'}
D = 'studies/LH065/'
o = [r['cell_id'] for r in csv.DictReader(open(D + 'order/order-anthropic.csv'))]
a = list(csv.DictReader(open(D + 'responses/attempts-anthropic.csv')))
print('attempt log follows seeded order:', o == [r['cell_id'] for r in a], len(a))
print('response sha mismatches:', sum(hashlib.sha256(open(D + 'responses/anthropic/%s-a%s.txt' % (r['cell_id'], r['attempt']), 'rb').read()).hexdigest() != r['response_sha256'] for r in a))
bad = 0
for r in a:
    _, p, f, _ = r['cell_id'].split('-')
    s = subprocess.run(['python3', '-I', D + 'scripts/assemble.py', p, FR[f], '--sha'], capture_output=True, text=True).stdout.split()[0]
    bad += s != r['prompt_sha256']
print('prompt sha mismatches against assemble.py:', bad)
PY
