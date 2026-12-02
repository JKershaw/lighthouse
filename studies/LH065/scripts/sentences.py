#!/usr/bin/env python3
"""LH065 sentence rule, version 1 (written 2 December 2026, at coding time, from rubric.md's rule).

  python3 -I studies/LH065/scripts/sentences.py <file>        print numbered units
  (import) units(text) -> list of unit strings

Rule (rubric.md, Emphasis): each non-blank line (so each list item or heading line) starts a unit;
within a line, a sentence ends at '.', '?' or '!' followed by whitespace and then a capital letter,
a digit, a quotation mark or the end of text. The abbreviations 'e.g.', 'i.e.', 'U.S.', 'Dr.', 'vs.'
and decimal points do not end sentences. Units are numbered from 1 in order.
Implementation choices, made before any unit count was seen: a closing quotation mark or bracket
straight after the end mark stays with the sentence it closes; markdown emphasis markers ('*', '_')
between the end mark and the next capital are treated as part of the whitespace run; lines holding
only markdown rules ('---') or nothing are skipped; a list number at the start of a line (such as
'1.' or '**1.', optionally after '#' marks) is a list marker, not a sentence end.
"""
import re
import sys

VERSION = '1'
ABBR = ['e.g.', 'i.e.', 'U.S.', 'Dr.', 'vs.']
QUOTES = '"“”\'‘’'
END = re.compile(r'([.?!])([' + re.escape(QUOTES) + r')\]]*)(\s+[*_]*)(?=[A-Z0-9' + re.escape(QUOTES) + r'])')


LEAD = re.compile(r'^([#\s]*[*_]*\s*\d+)\.(?=\s)')


def split_line(line):
    protected = LEAD.sub(lambda m: m.group(1) + '\x00', line)
    for i, a in enumerate(ABBR):
        protected = protected.replace(a, a.replace('.', '\x00'))
    out, start = [], 0
    for m in END.finditer(protected):
        cut = m.end(2)
        out.append(protected[start:cut])
        start = m.end(3)
    out.append(protected[start:])
    return [s.replace('\x00', '.').strip() for s in out if s.strip()]


def units(text):
    res = []
    for line in text.splitlines():
        s = line.strip()
        if not s or re.fullmatch(r'[-*_=\s]{3,}', s):
            continue
        res.extend(split_line(s))
    return res


if __name__ == '__main__':
    with open(sys.argv[1], encoding='utf-8') as f:
        for i, u in enumerate(units(f.read()), 1):
            print('[%d] %s' % (i, u))
