#!/usr/bin/env python3
"""LH065: draw coding ids and write blinded coder inputs (written 2 December 2026, at coding time).

  python3 -I studies/LH065/scripts/coding_ids.py <out_dir>

Items: the 27 committed Anthropic responses (responses/anthropic/*.txt) and the three packets'
own texts (the extractive baseline, rubric.md). Sorted by file name, then shuffled with
random.Random(20261201067), the seed rubric.md fixes; ids c01.. in shuffled order.
Writes <out_dir>/inputs/<id>.txt (coding id, packet letter, the text's units numbered by
scripts/sentences.py version 1; the text itself is not edited), <out_dir>/packets/packet-<X>.txt
(copies of the frozen packets, for judging support) and <out_dir>/key.csv (id to item, kept away
from coders until coding is done). Provider, framing, replicate, cell id, order and model never
appear in an input file.
"""
import csv
import hashlib
import os
import random
import shutil
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(HERE, 'scripts'))
import sentences  # noqa: E402

SEED = 20261201067


def main(out):
    items = []
    rdir = os.path.join(HERE, 'responses', 'anthropic')
    for fn in sorted(os.listdir(rdir)):
        if fn.endswith('.txt'):
            items.append(('response', fn[:-4], fn.split('-')[1], os.path.join(rdir, fn)))
    for x in 'ABC':
        items.append(('baseline', 'packet-' + x, x, os.path.join(HERE, 'packets', 'packet-%s.txt' % x)))
    items.sort(key=lambda t: t[1])
    random.Random(SEED).shuffle(items)
    os.makedirs(os.path.join(out, 'inputs'))
    os.makedirs(os.path.join(out, 'packets'))
    for x in 'ABC':
        shutil.copy(os.path.join(HERE, 'packets', 'packet-%s.txt' % x), os.path.join(out, 'packets'))
    with open(os.path.join(out, 'key.csv'), 'w', newline='') as kf:
        w = csv.writer(kf)
        w.writerow(['coding_id', 'kind', 'item', 'packet', 'units', 'source_sha256'])
        for i, (kind, item, pk, path) in enumerate(items, 1):
            cid = 'c%02d' % i
            text = open(path, encoding='utf-8').read()
            us = sentences.units(text)
            with open(os.path.join(out, 'inputs', cid + '.txt'), 'w', encoding='utf-8') as f:
                f.write('CODING ID: %s\nPACKET: %s\n\nTEXT, SPLIT INTO NUMBERED UNITS:\n\n' % (cid, pk))
                for n, u in enumerate(us, 1):
                    f.write('[%d] %s\n' % (n, u))
            w.writerow([cid, kind, item, pk, len(us), hashlib.sha256(text.encode('utf-8')).hexdigest()])
    print('wrote %d items, seed %d, sentences.py version %s' % (len(items), SEED, sentences.VERSION))


if __name__ == '__main__':
    main(sys.argv[1])
