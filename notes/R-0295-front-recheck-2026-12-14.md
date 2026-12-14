# R-0295: recheck of the editor's resolution of R-0294, 14 December 2026

**In short.** A fresh agent read once what the editor wrote after R-0294: the 14 December item and the day's line in site/this-week.md, and the second to fourth sentences of the In short in investigations/model-found-bugs.md, now carried to LH036's interim record 0.4 (read of 14 December). Both of R-0294's must-fix points are met with its replacement text, and its optional 1 is taken. Every changed sentence matches the record at the same certainty or below it. "By late November" is true for Ubuntu's seven affected releases (all released by 23 November 14:27Z) and for Debian's security channels (fixed at the first read, 1 November). Nothing must be fixed. There are three optional points, the first on how the In short sets the 21 November jump beside the comparison flaw's with less context than the page's own body gives.

Checker: a fresh subagent (Claude Code, Claude Opus 5.5), 14 December 2026. I checked `git diff` against HEAD 9e932d3 for site/this-week.md and investigations/model-found-bugs.md.

Read:
- AGENTS.md (Rules that matter, Evidence) and the header comment rules of site/this-week.md
- notes/R-0294-front-2026-12-14.md in full, and notes/R-0286-front-recheck-2026-12-13.md as the model of form
- studies/LH036/LH036.md: header, In short, Answer (Signals and Fixes), Measure 4 (Debian and the Ubuntu table), the reads either side of the 11 December fall, and the Corrections entries for version 0.4
- investigations/model-found-bugs.md: the In short (old and new) and "Where the evidence stands" (the 0.4 paragraph and the LH064 paragraph)
- releases.md, the 14 December line for LH036
- site/lib/front.js, the day's line parser

Not read:
- notes/writing.md
- LH036's raw bodies and tables.json; the day's line was checked against R-0294's verification, which read them (R-0294, script 2)
- the LH036 reviews R-0289, R-0292 and R-0293
- the uncommitted proposals.md line (L-0304) and the editor's visit note, which are outside this check

Nothing was fetched from the web. No file was edited except this note.

## What was checked

- **This week, the 14 December item, post hoc label** (R-0294 must-fix 1). It now reads "fell for the first time on 11 December, to 81.64 per cent from 86.66, something we noticed only after seeing the values", R-0294's replacement text word for word. The record's In short says "(we noticed that after seeing the values)", and its Answer says "Noticed after the values were seen (post hoc; one reading, made over the series' 58 day-on-day pairs ...)" and that no test can be designed from one flaw's series. The header asks for any caveat to be one short clause, and the record linked carries the count of comparisons and the "no test" statement. Holds.
- **This week, the 14 December item, fixes** (R-0294 must-fix 2). It now reads "Every affected Ubuntu release and Debian's security channels had a fix by late November." Against the record:
  - Ubuntu: Measure 4's table shows stonking released by 9 November, jammy, noble and resolute by 12 November, and bionic, focal and xenial "after 19 Nov 14:20Z, by 23 Nov 14:27Z", all seven released at every read since; trusty not affected throughout. The Answer says "every affected Ubuntu release (7 of 7)" at 14 December.
  - Debian: bookworm (security) and trixie (security), with forky and sid, "Fixed at every read, so at or before 2026-11-01T08:30Z". "By late November" is true and less exact than "by 1 November"; it is not stronger than the record. The bookworm point-release suite, vulnerable at every read, is not a security channel, so it does not contradict the sentence.
  - The Answer's "No release turned fixed under the brief's tabulated measures between 30 November and 14 December" confirms the past tense is right and the sentence is no longer read as this week's news.

  Holds.
- **This week, the day's line** (R-0294 optional 1). "the one Anthropic says its model exploited" became "the one Anthropic says its model wrote an exploit for", matching the item and the record ("its model wrote a working exploit"), and "we set beside" became "we follow beside". The other clauses are unchanged; R-0294 verified them against the retained reads (LH054's Ubuntu bodies of 10 and 14 December, KEV 2026.12.11, LH066 read 10, LH068's poll of 14 December), and I took them from that verification. The line is still labelled Unreviewed. It has 47 words after the label (optional 2). Holds.
- **This week, form.** The item is still `- 2026-12-14 | lighthouse | front | ...`, two sentences, with the link to the record. The added lines are ASCII only, so there is no em or en dash. There is no internal code in the text (LH036 appears only in the link target), and there is no American spelling. No figure is absent from the record. Holds.
- **Model-found bugs, In short, sentences two to four.**
  - "Our reviewed interim record, to the read of 14 December": the record is version 0.4, interim, to the read of 14 December, with evidence review, reader review and recheck, released on 14 December (releases.md). Holds.
  - "jumped from 0.78 to 82.13 per cent on 21 November, the same day the person-found kernel flaw we follow for comparison doubled, with nothing read saying why either moved": unchanged from the version of 30 November and true to the record; see optional 1.
  - "it reached 86.66 per cent and on 11 December fell for the first time, to 81.64 per cent (noticed after the values were seen), again with nothing read saying why": the record says 0.86655 from 2 to 10 December, 0.81643 on 11 December, "for the first time in the 59 days we hold", post hoc, and "nothing we read says why it moved". Holds; see optional 1 on "it".
  - "CISA's catalogue of 11 December still didn't list the flaw as exploited, which doesn't say whether anyone has exploited it": the record says version 2026.12.11, released 11 December 20:18:40Z, does not list the CVE. Holds.
  - "By 14 December every affected Ubuntu release and Debian's security channels carried a fix": this is the record's In short, in the past tense. Holds. It also agrees with the This week item's "by late November", since both are true and neither says a fix is new.
- **In short against "Where the evidence stands".** The body's 0.4 paragraph gives the same figures (0.78 to 82.13 on 21 November; 86.66 from 2 to 10 December; first fall on 11 December to 81.64, "noticed after the values were seen"; CISA's catalogue of 11 December; Ubuntu all affected releases and Debian's security channels by 14 December). The In short is at the same certainty or lower on each point: it claims no cause, keeps the post hoc label and keeps the CISA caveat. It gives the 21 November pairing with less of the body's context (optional 1), but it states nothing the body contradicts.
- **Harm and compromise.** The exploit is Anthropic's claim and is attributed to it on every surface. The absence from CISA's catalogue carries its caveat, and the score is called a forecast and not a report of attacks. Nothing in Lighthouse's voice says harm is happening now or a named system is compromised. Holds.
- **`node site/content-check.mjs`** reported "site/this-week.md, site/learned.md and the records' notices and headers: nothing to report" and exited 0.

### Calculations

Run as `python3 -I -` from a heredoc, on the working tree and `git diff`:

```python
import re, subprocess
t=open('/home/user/lighthouse/site/this-week.md').read()
today=[l for l in t.splitlines() if l.startswith('today:')][0]
item=[l for l in t.splitlines() if l.startswith('- 2026-12-14')][0]
print('today words',len(today.split('Unreviewed:',1)[1].split()))
print('item words',len(item.split('|',3)[3].split('](')[0].split()))
diff=subprocess.run(['git','diff'],capture_output=True,text=True,cwd='/home/user/lighthouse').stdout
added=[l for l in diff.splitlines() if l.startswith('+') and not l.startswith('+++')]
for a in added:
    print('nonascii',[c for c in a if ord(c)>127],'codes',re.findall(r'\b(?:LH|P-|R-|L-)\d+',re.sub(r'\]\([^)]*\)','',a)),'US',re.findall(r'\b\w+(?:ize|izes|ized|izing|yze|yzed|ior|avor|center)\b',a))
```

Output:

```
today words 47
item words 85
nonascii [] codes [] US []
nonascii [] codes ['L-0304', 'L-0303', 'L-0303', 'L-0288', 'L-0302', 'L-0303'] US []
nonascii [] codes [] US []
nonascii [] codes [] US []
```

The four added lines, in diff order, are: the model-found-bugs In short, the proposals.md line (out of scope; codes are normal there), the day's line, and the 14 December item.

`node site/content-check.mjs`:

```
site/this-week.md, site/learned.md and the records' notices and headers: nothing to report
```

## Findings

### Must fix

None.

### Optional

1. **Model-found bugs, In short, second sentence.**
   - The sentence sets the 21 November jump beside the comparison flaw's doubling "the same day". It does not add what the record's In short and the page's own body now carry: the two kernel flaws were among 84 that doubled or halved that day under LH064's pre-set count, and nothing shows the two moves are linked. R-0292 found the record's version of this pairing, without that count, material. The In short is not stronger than the record, since it claims no link and says nothing read explains either move, and it is the text R-0191 accepted at 0.3. But it now says it follows 0.4.
   - The "it" in "it reached 86.66 per cent" follows the comparison flaw as the nearest singular subject, so it could be read as that flaw's score.

   Both would be met by replacing

   "jumped from 0.78 to 82.13 per cent on 21 November, the same day the person-found kernel flaw we follow for comparison doubled, with nothing read saying why either moved; it reached 86.66 per cent and on 11 December fell for the first time, to 81.64 per cent (noticed after the values were seen), again with nothing read saying why."

   with

   "jumped from 0.78 to 82.13 per cent on 21 November, the same day the person-found kernel flaw we follow for comparison doubled; both were among 84 of EPSS's flaws whose score doubled or halved that day, and nothing read says why either moved or shows the two moves are linked. The score reached 86.66 per cent and on 11 December fell for the first time, to 81.64 per cent (noticed after the values were seen), again with nothing read saying why."

   The figures are the page body's own and the record's (LH064, version 0.3). If this is taken, the sentence after it should begin as it does now, "CISA's catalogue of 11 December ...".
2. **This week, the day's line.** The line is 47 words after the label. R-0294 suggested "beside" in place of "we set beside" to stay near 44, and "we follow beside" keeps it at 47. No rule sets a length, and R-0282 to R-0286 accepted about 40, so this is not a fault. If a later line needs room, "the person-found Linux flaw beside the one Anthropic says its model wrote an exploit for" saves two words.
3. **This week, the 14 December item.** "had a fix by late November" is true for both trackers, but Debian's security channels were fixed by 1 November. If more precision is wanted at no extra length: "Every affected Ubuntu release had a fix by 23 November, and Debian's security channels by 1 November." The current wording is not wrong.

## What was not checked

- No web page was read. The record's figures were taken as R-0289, R-0292 and R-0293 cleared them, and the day's line as R-0294 verified it against the retained reads. No raw body or tables.json was reopened here.
- notes/writing.md was not opened.
- The rest of the In short and the page body outside the 0.4 and LH064 paragraphs were read only for agreement, not checked against their sources.
- The uncommitted proposals.md line and the editor's visit note were not reviewed. The rendered pages were not built or viewed.
