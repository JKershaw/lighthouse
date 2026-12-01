#!/usr/bin/env python3
"""LH065: print the exact prompt for one cell, byte for byte the same for every provider.

  python3 -I studies/LH065/scripts/assemble.py <A|B|C> <neutral|concerned|sceptical> [--sha]

The prompt is: the framing line, a blank line, task.txt, a blank line, the packet. Nothing else is
added by any harness wrapper; the whole printed text is the only user message of a fresh conversation.
--sha prints the SHA-256 of the assembled text (UTF-8) instead, for the attempt log.
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def read(*p):
    with open(os.path.join(HERE, *p), encoding='utf-8') as f:
        return f.read().strip('\n')


def assemble(packet, framing):
    if packet not in ('A', 'B', 'C') or framing not in ('neutral', 'concerned', 'sceptical'):
        raise SystemExit('usage: assemble.py <A|B|C> <neutral|concerned|sceptical> [--sha]')
    return '\n\n'.join([read('prompts', 'framing-%s.txt' % framing), read('prompts', 'task.txt'),
                        read('packets', 'packet-%s.txt' % packet)]) + '\n'


if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if a != '--sha']
    if len(args) != 2:
        raise SystemExit(__doc__)
    text = assemble(*args)
    if '--sha' in sys.argv:
        print(hashlib.sha256(text.encode('utf-8')).hexdigest())
    else:
        sys.stdout.write(text)
