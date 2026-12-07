# R-0272: recheck of the editor's public summary text, 7 December 2026

**In short.** A fresh agent read once what the editor run wrote to resolve R-0271: the `today:` line and the four 7 December items in site/this-week.md, and the status-label edits in studies/LH046/LH046.md, studies/LH042/LH042.md, studies/LH041/LH041.md and investigations/ai-cost-and-spread.md. All five must-fixes are resolved. The editor's departures from R-0271's wording ("in runs of up to 18 files in a row", "Hugging Face's counters held", "after initial prompting", the worm item's first sentence) are true to the records, and the status-label edits now agree with each record's review field. There is no must-fix. Three optional points follow: one stale status line left in LH046's Next, and two small wordings in the block.

Checker: a fresh subagent (Claude Code, Claude Opus 5.5), 7 December 2026, reading R-0271 and the uncommitted working tree (`git diff` against HEAD: site/this-week.md, the three study records and the investigation page). Nothing was fetched from the web, and no file was edited except this note.

## What was checked

- **Must-fix 1 (GH Archive item).** The item now follows R-0271's replacement: "which several of our studies count from" (the record's "several of our studies lean on it"), "GitHub's public events", and "from most of the hourly files we sampled", so it no longer generalises to the whole archive. 79 of 116 is 68 per cent, so "most" holds for the sample. The one departure, "in runs of up to 18 files in a row" for "in runs up to 18 files long", is finding 13's run of 18 consecutive sampled files (1 December 03:00 to 5 December 09:00). Resolved; see optional finding 2.
- **Must-fix 2 (worm item).** The second sentence is R-0271's replacement character for character. Against studies/LH041/LH041.md 1.1: nine waves have registry times (Answer 1, "How many are dated"); W08, Miasma, only under the post hoc reading; W10 only from one window-joined record that "does not identify the wave"; every registry time held is npm's, since PyPI's clock is "wholly unknown" (Answer 3) and W09, the PyPI wave, has none. Resolved.
- **Must-fix 3 (Anthropic chains item).** "a forecast rather than a report of attacks" is inserted where R-0271 asked, matching the record's "a prediction score is a model's forecast, not a report that anyone has exploited anything". Resolved.
- **Must-fix 4 (exposure item).** The item is R-0271's replacement character for character. It no longer calls the hosts "AI agent gateways"; "counts what Shodan saw on one port and not necessarily OpenClaw itself" is OpenA2A's own disclaimer as the record quotes it; "its highest so far" and "the January count can show whether December's level holds" are the record's. Resolved.
- **Must-fix 5 (the day's line).** It now reads "Reviewed: pushes were still missing from 79 of 116 sampled hours of GitHub's public event archive, and a second read of the worm records left every wave's figures unchanged. Unreviewed: Hugging Face's counters held, and PyPI's robot check again kept us from all eight reported packages." Both sentences have verbs; the archive part is now the sample's figure; each part carries the right label (LH046 0.4 and LH041 1.1 reviewed today; the LH063 and LH066 reads unreviewed); "kept us from" no longer suggests PyPI hid the packages; "public" is not said of the Hugging Face repositories, so the horizon gate of 4 December is kept. "every wave's figures unchanged" holds: LH041's waves.csv, clusters.csv, timeline.csv, seeds.csv and spotcheck.csv are byte-identical in both views (Findings, "D, the tables"); only summary.json and records.csv differ, and neither is a wave's figure. "sampled hours" for files is fair, each file being one hour. 46 words after the date, as R-0271's own text; a little over the "about 40" of notes/editor/plan.md, which R-0271 accepted. Resolved.
- **Editor's departures, against the records.**
  - "after initial prompting" (Anthropic item): the record's In short says "that, after initial prompting, its model wrote". True to the record (R-0271's optional 6).
  - The worm item's first sentence, "the same records, and every table of our measures unchanged, which is stability rather than confirmation": the record's "selected exactly the same records ... and gave every table of the brief's measures unchanged, which is stability, not confirmation". True to the record (R-0271's optional 8).
  - "Hugging Face's counters held": R-0271 checked the LH063 read of 7 December (all five 200, counts and body hashes identical to 6 December's). True; see optional finding 3.
  - "in runs of up to 18 files in a row": true; see optional finding 2.
- **Status-label edits.**
  - studies/LH046/LH046.md: the In short drops "and the re-check's reviews come next"; the essay line under "What this means" reads "(reviewed 7 December)". Both agree with the header and version line (R-0261, R-0265, R-0268). The Corrections line for 0.4 already reads "reviewed the same day". One stale line remains in Next (optional finding 1).
  - studies/LH042/LH042.md: the Answer's first line now reads "(version 0.4, 7 December 2026, reviewed the same day)", agreeing with the review field and the In short. The Corrections line for 0.4 still says "written by a research subagent, unreviewed", but it describes the version as written, and line 105 of the same entry records the reviews that followed; it is history, not a stale label.
  - studies/LH041/LH041.md: the Answer now opens "(reviewed 7 December 2026; not released as a piece)", agreeing with the In short and header. The Corrections line for 1.0 says "unreviewed" of that edition, which is right.
  - investigations/ai-cost-and-spread.md: the bullet's label is now "Reviewed (record 0.4)", matching its continuation's "version 0.4, reviewed 7 December".
- **Header rules on every added line.** No U+2012 to U+2015 dashes (checked by code point). No LH, P, R or L codes outside link paths. No -ize spellings or American forms; "per cent". Three front marks (7 December GH Archive, 6 December, 5 December; the fourth match of "| front |" is the header comment's own example), and none leaves the week before 11 December. Items dated 1 to 7 December only, newest first. No claim in Lighthouse's voice that harm is happening or a named system is compromised. Each item is one or two sentences.

## Findings

### No must-fix

### 1. Optional, outside the block: LH046's Next still says the re-check's reviews come next

studies/LH046/LH046.md, first bullet of Next: "The re-check of 8 November to 6 December is done (version 0.4); its evidence review and reader-and-inference review come next (due rows LH046-recheck-record-evidence-review and after)." This contradicts the header (R-0271 optional 10 named it). Replace with:

> - The re-check of 8 November to 6 December is done (version 0.4) and was reviewed on 7 December (R-0261, R-0265, R-0268).

### 2. Optional: "18 files in a row"

GH Archive has one file per hour, so "18 files in a row" can read as 18 consecutive hours, when the run is of sampled files six hours apart and spans about four and a half days. The misreading understates the run rather than overstating it, so it is not a must-fix. If wanted, in the GH Archive item replace "in runs of up to 18 files in a row" with:

> in runs of up to 18 sampled files in a row

### 3. Optional: "Hugging Face's counters held"

"held" is true but bare, and a reader may take it as no one fetching the files, which the 4 December gate warned against. A replacement that stays within the gate and keeps the line at 46 words: "Hugging Face's counters didn't move" (one word longer), or leave as is.

## What could not be checked

- No web page was read, and neither the rendered front page nor the site build was looked at.
- No figure was recomputed; 79 of 116, the run of 18, nine dated waves, 360,360 and 86.7 per cent were taken from the records, as in R-0271.
- The LH063 and LH066 reads behind the day's unreviewed sentence were taken as R-0271 described them, not re-opened.
