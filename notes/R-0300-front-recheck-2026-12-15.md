# R-0300: recheck of the editor's resolution of R-0299, 15 December 2026

**In short.** A fresh agent read once what the editor wrote in site/this-week.md after R-0299. Both of R-0299's must-fix points are met with its replacement text, word for word. The LH063 item now says Hugging Face listed all five as disabled "when we asked on 15 December ... without saying since when", and "could show" replaces "will test". The new PyPI item reports the keeper's stop of the page reads. Optional points 1, 2 and 5 are taken. Every changed sentence matches its source at the same certainty or below it, three items are marked front, and every link resolves. Nothing must be fixed. There are three optional points, the first on the linked LH066 brief, which still tells a reader the reads run to 18 December.

Checker: a fresh subagent (Claude Code, Claude Opus 5.5), 15 December 2026. I checked `git diff site/this-week.md` against HEAD 36e06c8 (R-0299's commit; the file there is as at 8cc1d8c). Only site/this-week.md was modified in the working tree.

Read:
- AGENTS.md (Rules that matter, Evidence) and the header comment rules of site/this-week.md
- notes/R-0299-front-2026-12-15.md in full, and notes/R-0295-front-recheck-2026-12-14.md as the model of form
- studies/LH063/LH063.md: header, In short, Answer (the amendment read bullet), Interpretation, Amendment 1 findings, Limits ("Disabled at one read, not dated") and Next
- studies/LH066/brief.md: title, In short, the "missing" class and the stop rule; the file list of studies/LH066/data/ (11 read directories, 4 December, then 6 to 15 December); schedule/due.csv rows LH066-read-11 to LH066-read-14
- investigations/software-updates.md, the LH066 line
- proposals.md "From the keeper", 15 December
- studies/LH059/checkpoints/2026-12-15-closure.md in full

Not read:
- the LH066 status.json files themselves; their classes were taken from R-0299's script 2, which read every one, and agree with the investigation page's line
- studies/LH068/data/2026-12-15T1411Z/; the npm clause is unchanged and R-0299 checked it against that poll
- proposals.md P-0024 and investigations/physical-authority.md; the ledger and pilot items changed only in "Lighthouse's keeper" and the moved front mark, and R-0299 checked their text against those sources
- notes/writing.md; LH063's reviews and raw reads

Nothing was fetched from the web. No file was edited except this note.

## What was checked

- **LH063 item** (R-0299 must-fix 1). The text after `front |` is R-0299's replacement exactly (script below).
  - "when we asked on 15 December, Hugging Face listed all five as disabled, without saying since when": the Answer says the call, asked only for `disabled`, answered true for all five at 14:12:26 UTC on 15 December, and "it gives no date of disabling"; Limits says "When any was disabled ... is unknown". The item no longer reads as dating the disabling. Holds.
  - "In a check we chose after seeing the flat counts": the record's post hoc label. Holds.
  - "one more read after 7 January could show whether the counters are simply frozen": the keeper agreed P-0078, "one post hoc counter read for LH063 after 7 January 2027", and the record says a later read "could test" this. Holds.
- **PyPI item** (R-0299 must-fix 2). It is R-0299's replacement exactly, dated 15 December, unmarked, after the LH065 item.
  - The keeper's line: "Dropped: LH066's project-page reads on pypi.org, which met PyPI's client challenge at every read from 6 December (its ClickPy count and record go ahead)". Rows LH066-read-12 to 14 are cancelled by the keeper review. Holds.
  - "at every read since 6 December": reads of 6 to 15 December, all eight classed missing (wall: client challenge) at each (R-0299 script 2). The 4 December read, with one served, falls outside "since 6 December". Holds.
  - "so when each stopped being served stays unknown": the investigation page says the same words. Holds.
  - "our count of their downloads from PyPI's logs goes ahead": the brief counts fetches in ClickPy's copy of PyPI's logs, defined as download requests. See optional 2.
  - "the security firm Island": the investigation page's wording; the brief also calls Island a company that sells a browser product. No package is named. Holds.
  - Rule 3 is met: it is a keeper decision that changes what Lighthouse does.
- **Front marks** (R-0299 optional 1). Marked: LH063, the ledger (both 15 December) and LH036 (14 December). Three, none leaving the week before 21 December. The pilot item is now unmarked. Holds.
- **Day's line** (R-0299 optional 2). It now reads that PyPI's check "kept us out of all eight package pages at our last read of them", which agrees with the new item's stop. Amazon's report "was unchanged in its text and dates at our last reread, as was the flaw's public record": the closure says Amazon's post "kept its text and dated fields" outside two passages not compared word for word, and the CVE record was byte-identical at all three reads. The clause is at the closure's certainty or below. The npm clause is unchanged. Still labelled Unreviewed. Holds; see optional 3 on length.
- **"Lighthouse's keeper"** (R-0299 optional 5) in the pilot, ledger and LH065 items. It tells a newcomer whose keeper it is. Holds.
- **Form.** All items newest first, all dated within 9 to 15 December, ASCII only (no em or en dash), no internal code in the text, no American spelling. The header comment and the 14 December item are unchanged. Every link resolves. Nothing in Lighthouse's voice says harm is happening now or that a named system is compromised; "malicious" is Malspark's and Island's word, attributed. Holds.
- **`node site/content-check.mjs`** reported "site/this-week.md, site/learned.md and the records' notices and headers: nothing to report" and exited 0.

### Calculations

Run as `python3 -I -` from a heredoc on the working tree (R-0299's two replacement texts abbreviated here as `r299` and `r299b`, pasted in full in the run):

```python
import re,os,subprocess
R='/home/user/lighthouse'
t=open(R+'/site/this-week.md').read()
t2=re.sub(r'<!--.*?-->','',t,flags=re.S)
today=[l for l in t2.splitlines() if l.startswith('today:')][0]
items=[l for l in t2.splitlines() if l.startswith('- ')]
print('today words',len(today.split('Unreviewed:',1)[1].split()))
print('front',sum(1 for i in items if i.split('|')[2].strip()=='front'))
d=[i[2:12] for i in items];print('dates',d,d==sorted(d,reverse=True))
print('LH063 verbatim', any(i.endswith(r299) for i in items), 'PyPI verbatim', any(i.endswith(r299b) for i in items))
for l in [today]+items:
    s=l.split('|')[-1]; txt=re.sub(r'\]\([^)]*\)',']',s)
    print(l[:13],'w',len(txt.split()),'nonascii',[c for c in l if ord(c)>127],'codes',re.findall(r'\b(?:LH|P-|R-|L-)\d+',txt),'US',re.findall(r'\b\w+(?:ize|izes|ized|yze|ior|avor|center)\b',txt))
    for k in re.findall(r'\]\(([^)]*)\)',s): print('  link',k,os.path.exists(os.path.join(R,k)))
old=subprocess.run(['git','show','HEAD:site/this-week.md'],capture_output=True,text=True,cwd=R).stdout
print('header identical',re.findall(r'<!--.*?-->',old,flags=re.S)==re.findall(r'<!--.*?-->',t,flags=re.S))
print('14 Dec identical',[l for l in old.splitlines() if l.startswith('- 2026-12-14')]==[l for l in t.splitlines() if l.startswith('- 2026-12-14')])
```

Output:

```
today words 56
front 3
dates ['2026-12-15', '2026-12-15', '2026-12-15', '2026-12-15', '2026-12-15', '2026-12-14'] True
LH063 verbatim True PyPI verbatim True
today: 2026-1 w 57 nonascii [] codes [] US []
- 2026-12-15  w 96 nonascii [] codes [] US []
  link studies/LH063/LH063.md True
- 2026-12-15  w 47 nonascii [] codes [] US []
  link investigations/physical-authority.md True
- 2026-12-15  w 46 nonascii [] codes [] US []
  link investigations/ai-cost-and-spread.md True
- 2026-12-15  w 43 nonascii [] codes [] US []
  link studies/LH065/LH065.md True
- 2026-12-15  w 51 nonascii [] codes [] US []
  link studies/LH066/brief.md True
- 2026-12-14  w 85 nonascii [] codes [] US []
  link studies/LH036/LH036.md True
header identical True
14 Dec identical True
```

Item word counts include the link text; the day's line is 56 words after the label (57 with the date field's tail).

`node site/content-check.mjs`:

```
site/this-week.md, site/learned.md and the records' notices and headers: nothing to report
```

## Findings

### Must fix

None.

### Optional

1. **The linked LH066 brief still says the reads continue.** Its In short says "We'll check once a day, to 18 December, whether each package's page on PyPI is still served". A reader who follows the new item's link from "We've stopped reading PyPI's pages" finds the opposite. As with R-0299's optional 3 for LH065, this is not the editor's to fix: a dated notice on the brief belongs to the next Research run (or the record, LH066-record, can say it).
2. **"Our count of their downloads".** The brief counts fetches, "a download request from anything, scanners and mirrors included". "Downloads" is the plain word and the item makes no install claim, so it is not wrong; "our count of how often PyPI's logs recorded them being fetched" would be closer at the cost of five words.
3. **Lengths.** The day's line is 56 words after the label, against about 45 before, and the LH063 item about 94 words in two sentences, against R-0299's note that 87 was long. No rule sets a length, and both are what R-0299 offered. If a later line needs room, "Amazon's report of an unknown flaw used by an attacker's AI agents, and the flaw's public record, were unchanged in text and dates at our last reread" saves a few words.

## What was not checked

- No web page was read: not Hugging Face, PyPI, Island, Amazon, the CVE record or OSV. Every clause was checked against the released record, the brief, the closure note, proposals.md, schedule/due.csv and the investigation page only.
- The LH066 status files were not reopened here; R-0299's tabulation of all eleven was relied on.
- The pilot, ledger and LH065 items were compared only for the changed words and mark.
- The rendered page was not built or viewed.
