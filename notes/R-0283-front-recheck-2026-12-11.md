# R-0283: recheck of the day's line resolving R-0282, 11 December 2026

**In short.** A fresh agent read once the day's line in site/this-week.md as rewritten to resolve R-0282's must-fix. The line now says Hugging Face "still gave download counts" for the five repositories "reported as malicious, which may not mean they're public", as R-0282 asked; it no longer calls them public, and every clause matches the retained reads. Form holds (labelled, 41 words, ASCII, no codes, British English, no harm or compromise claim, headline level, no names). Nothing must be fixed; one optional point.

Rechecker: a fresh subagent (Claude Code, Claude Opus 5.5), 11 December 2026. One reading, not a chain. Read: notes/R-0282-front-2026-12-11.md; the header comment rules of site/this-week.md; `git diff HEAD -- site/this-week.md` (HEAD 826689e), which changes only the `today:` line; studies/LH063/data/read-2026-12-01T141454Z/counts.json and read-2026-12-11T141117Z/counts.json; studies/LH066/data/read-2026-12-11T141148Z/status.json; studies/LH068/data/2026-12-11T1412Z/meta.json and qualifying.csv; the In short (and, for LH063, the question and measures) of studies/LH063/brief.md, studies/LH066/brief.md and studies/LH068/brief.md. Nothing was fetched from the web. No file was edited except this note.

## What was checked

The line as it now stands:

> today: 2026-12-11 | Unreviewed: Hugging Face still gave download counts, unchanged since 1 December, for the five AI model repositories reported as malicious, which may not mean they're public; PyPI's robot check again kept us from all eight reported packages; no new npm worm wave.

- **R-0282 must-fix applied.** The text after "Unreviewed:" is R-0282's replacement verbatim except that its last clause is shortened from "the malware records showed no new npm worm wave" to "no new npm worm wave", one of the cuts R-0282 allowed for. "Public" now appears only as the caveat "which may not mean they're public", consistent with the 4 December gate's ruling as R-0282 reports it; the possessive "Hugging Face's ... repositories" is gone; "reported as malicious" leaves maliciousness as the reporter's claim (LH063's In short: a security firm "calls malicious"). Holds.
- **Hugging Face clause.** Read of 11 December: all five answered 200, all-time and 30-day counters 2236, 1257, 389, 191, 148, identical to the read of 1 December, with identical body hashes. "Still gave download counts, unchanged since 1 December" holds. "AI model repositories" fits the brief (model repositories on Hugging Face). Holds.
- **PyPI clause.** Read of 11 December: eight packages, all HTTP 200 classed `missing (wall: client challenge)`. "All eight" holds; "again" rests on reads of 6 to 10 December, verified by R-0282 and not redone here. LH066's In short reports the eight as malicious per its reporter, so "reported" is accurate. Holds.
- **npm clause.** Poll of 11 December: 146 npm malware records in the window, 0 qualifying, 0 withdrawn; qualifying.csv is header only. "No new npm worm wave" holds as a reading of the public malware records within LH068's terms. See optional 1.
- **Form.** Labelled "Unreviewed:"; 41 words after the label (the same count R-0282 gave for its own replacement, which it accepted as "near 40"); no character above U+007F, so no em or en dash; no internal code; British English (no -ize or US spelling found). No claim in Lighthouse's voice that harm is happening or a named system is compromised. Research safety at headline level: no mechanism, no repository, package or account name, no reporter's record text. Holds.

### Calculation

```python
import json,re,collections
t=[l for l in open('site/this-week.md') if l.startswith('today:')][0].strip()
body=t.split('Unreviewed:',1)[1]
print('words',len(body.split()),'nonascii',[c for c in t if ord(c)>127],'codes',re.findall(r'\b(LH|P-|R-|L-)\d+',t))
base='studies/LH063/data/'
a=json.load(open(base+'read-2026-12-01T141454Z/counts.json'))['counts'];b=json.load(open(base+'read-2026-12-11T141117Z/counts.json'))['counts']
for k in sorted(a): print(k,a[k]['status'],b[k]['status'],a[k]['downloads_all_time'],b[k]['downloads_all_time'],a[k]['downloads_30d'],b[k]['downloads_30d'],a[k]['body_sha256']==b[k]['body_sha256'])
s=json.load(open('studies/LH066/data/read-2026-12-11T141148Z/status.json'))
print(len(s['packages']),collections.Counter((p['status'],p['class']) for p in s['packages'].values()))
m=json.load(open('studies/LH068/data/2026-12-11T1412Z/meta.json'));print(m['counts'])
print(open('studies/LH068/data/2026-12-11T1412Z/qualifying.csv').read().strip().splitlines())
```

```
words 41 nonascii [] codes []
R1 200 200 2236 2236 2236 2236 True
R2 200 200 1257 1257 1257 1257 True
R3 200 200 389 389 389 389 True
R4 200 200 191 191 191 191 True
R5 200 200 148 148 148 148 True
8 Counter({(200, 'missing (wall: client challenge)'): 8})
{'mal_npm': 225992, 'mal_npm_published_in_window': 146, 'qualifying': 0, 'withdrawn_in_window': 0}
['id,package,published,modified,n_versions,versions,has_ranges,origin_sources,first_import,terms']
```

(Run with `python3 -I -` from the repository root.)

## Findings

### Must fix

None.

### Optional

1. With "the malware records showed" cut, "no new npm worm wave" reads as a flat statement about npm rather than about what the public records showed so far. It is labelled Unreviewed and the earlier lines of the week used the fuller form; if a word budget allows later, "no new npm worm wave in the malware records" (45 words) restores the source. Not needed for release of the line.

## What was not checked

- No web page was read (Hugging Face, PyPI, OSV, npm or the reporters' pages); every clause was checked against retained reads only.
- The reads of 2 to 10 December behind "unchanged since 1 December" (between reads) and "again" were not rerun; R-0282's output covers them.
- The 4 December gate and L-0250 were not reread; R-0282's account of them was relied on.
- The rest of the file, unchanged since 826689e, and the rendered page were not checked.
