# R-0269: fresh recheck of the resolution of R-0259 and R-0263, LH042 record 0.4

**In short.** I read once what the resolution of the evidence review (R-0259) and the reader-and-inference review (R-0263) wrote into LH042's record 0.4 and brief, and checked it against the retained files. Every changed figure reproduces. 55 and 44 per cent of the total's rise of 152,472, the 3 / 2 / 4 step classes, and C97's 11,676, 11,891 and 429 all match. Each review problem is resolved, and the post hoc labels give their comparisons and their test. No organisation or country is named in the record or the brief. The new amendment is post hoc, stays within ten requests and changes nothing already read. I made two small consistency corrections, listed below. I also found a parsing defect in R-0263's script, which leaves the record's figures unchanged.

Rechecker: a fresh review subagent in Claude Code (Opus 5.5, claude-opus-5-5, as reported by its harness), 7 December 2026, for schedule row LH042-interim-2026-12-recheck, Research run 2026-12-07T151000Z-anthropic-research. I did not write or review LH042 before this. This is one reading, not a chain: my own changes below go to no further reader.

**Version read:** studies/LH042/LH042.md at **f1bb5676f2e09c128ad7b049322a2cf47554d420** (`git log -1 --format=%H -- studies/LH042/LH042.md`), against 65b5f7f (the version R-0259 read). My edits are uncommitted in the working tree.

## What I read

Offline only, with no network request. I read notes/R-0259-lh042-interim-evidence.md and notes/R-0263-lh042-interim-reader.md with their Resolution sections, and `git diff 65b5f7f HEAD -- studies/LH042/LH042.md studies/LH042/brief.md`. In the brief I read the amendment of 17 November, for the ten-request limit and the rule's timing. I read schedule row LH042-index-2027-01 (that row only) and the record's Next section. I also read review/r0263_breakdown.py and its output, review/r0259_reproduce_output.txt, data/steps.txt, data/index_reads.csv, the C96 and C97 rows of data/counts.csv, Rapid7's retained body (data/research-2026-12-07T1418Z/001.body), and the retained November and December index pages. In the index pages I viewed the organisation lists masked, letters shown as x, for the parsing check. I checked the commit stats of bd6f895 and f1bb567.

## What I checked, and code

- **Replays.** `python3 -I studies/LH042/review/r0263_breakdown.py` reproduces review/r0263_breakdown_output.txt byte for byte. `sh studies/LH042/replay.sh` ran offline both before and after my edits, exiting 0 with `problems: 0` and the palette check passed. Neither run changed any generated file.
- **My own calculation.** studies/LH042/review/r0269_names_and_shares.py, output in review/r0269_names_and_shares_output.txt. Run it from the repository root with `python3 -I studies/LH042/review/r0269_names_and_shares.py`. It recomputes the shares independently and checks the files for names, printing counts, never names. It also re-parses the top-ten lists with a parser that allows commas inside names.

## Findings

### Figures (fine)

- **Total rise.** 410,097 − 257,625 = 152,472.
- **Organisations.** The two largest rises among organisations listed in both months are +53,527 and +30,684, together +84,211, which is 55.2 per cent of the rise.
- **Countries.** The two largest country rises are +36,640 and +31,105, together +67,745, which is 44.4 per cent.
- **Entries new to the December lists.** These can't have risen more than their December figure, at most 8,216 for organisations and 10,828 for countries. That is below each second-largest rise, so "the two whose figures rose most" holds.
- **Both organisations.** Both were in November's list, as R-0263 says.
- **Step classes for the OpenClaw category (S42).** The classes are 3 larger, 2 not distinguishable and 4 not assessable, with December's step (+154,488) among the four. This matches data/steps.txt, the r0259 reproduction and the replay.
- **Timing of the rule.** The brief's amendment of 17 November says the rule was "written after outcomes were read", from nine monthly points, which are eight steps. So "after the first eight steps had been seen" and "not yet tested on a step it was fixed before" are both right. The one later step, December's, is not assessable.
- **C97.** Rapid7's retained page says "Full filtered sample: 11,676 hosts in 115 countries". It also says "14,064 findings across 11,891 IP addresses", and that one step "removed 1,513 findings on 429 hosts". 11,891 − 429 = 11,462. The record's new wording quotes Rapid7's own term and doesn't explain the gap, which is correct.
- **Commit cited in Corrections.** bd6f895 does change LH042.md, so the citation holds.

### Each review problem

- **R-0263 item 1 and R-0259 should-fix 2: resolved.** The In short now gives all three classes, "the spread of that month's totals", and when the rule was written. The long sentence is split.
- **R-0263 item 2: resolved.**
  - The new Answer paragraph is labelled post hoc: "one look at two breakdowns", so two comparisons. It says the breakdown is of the total, not the category, and names LH042-index-2027-01 as its test.
  - Its interpretation, "fits a rise concentrated in a few networks at least as well as a broad one", is hedged, and it adds that this "does not show where the category's own rise sits".
- **R-0263 item 3: resolved.** The In short qualifies "made one way" by the method as read on 8 November. The Answer and Limits say the methodology page wasn't re-read.
- **R-0259 should-fix 1: resolved.** Limits calls the December read's missing sweep reports a departure, the brief records it, and the January row states the sweep-report fetch.
- **R-0259 should-fix 3: resolved**, as above.
- **R-0259 should-fix 4** (the figure label) was left. It is cosmetic and doesn't block clearance.
- **The second post hoc reading** (December's step against June's range) still says "one comparison" and names its test.

### Wording

December's rise is not presented as more exposed gateways:

- The In short gives the category's level, says the category "need not be OpenClaw itself", and says December's step "can't be judged".
- The Answer names four open explanations side by side: more exposed gateways, a few networks answering on the port, a change in queries or indexing, and one high sweep.

The new text doesn't understate either. The level, the 75 per cent step and the series high stay stated where they were.

### Names

- **No names in the record or the brief.** The record, the brief, R-0259, R-0263, steps.txt, table.md and figure.svg name none of the organisations or countries in either top-ten list (0 matches each).
- **Countries are named in one review output.** review/r0263_breakdown_output.txt names the countries, but no organisation. It is a review's retained output, not the record or the amendment's derived file. These are public aggregates, not hosts, so I left it as it is.

### The new amendment

- It is labelled post hoc and says what had been seen.
- It applies to the January read only, and it changes no admission rule, series, class, reading date or stopping rule.
- Its methodology re-read sits inside the ten requests that the amendment of 17 November allows for a read, with the index page and archive counted. It does not set an order of priority if the sweep reports alone would use the ten requests. The January run will have to choose, and should record what it left unread.
- The "Note of a departure" records the departure and doesn't change it.

### Research safety

The resolution adds aggregate shares, with no hosts, addresses or names, and no mechanism. It raises no concern under schedule/research-safety.md.

### A parsing defect in r0263_breakdown.py (record unaffected)

- **The defect.** The script reads list names with `[^\d,]+?`, so a name that contains a comma is cut to the text after its last comma. In November's organisation list, two such names fall on one key and one entry (4,540) is lost.
- **Effect on its output.** The output's "top-10 sum Nov 122,451" should be 126,991, and the output omits that November-only entry.
- **Record unaffected.** A comma-tolerant re-parse (r0269 output) gives the same nine changes, the same top two and the same 55 and 44 per cent. The record cites neither the November sum nor that entry.
- **Not edited.** I left the script and its output alone, since the output was R-0263's. It does matter for the January read: the amendment's derived file should use a comma-tolerant parse.

### Minor, not edited

data/counts.csv still describes C97's class as "hosts with a finding among six products", while its unit and the record now use Rapid7's "full filtered sample". Changing it would touch the replayed table. The owner can align it when version 1.0 is written.

## Changed (small; to no further reader)

1. **studies/LH042/LH042.md, Next, January bullet.** I added the 7 December amendment's two additions: one re-read of the methodology page, and the shares without names, all within the ten requests. Next had mentioned only the sweep reports, so it disagreed with the Answer, Limits and the brief. No figure changed.
2. **studies/LH042/brief.md, amendment of 7 December, item 2.** As written, it said "country names may be kept". That disagreed with the item's own heading ("as shares, without names"), the record's Answer ("records these breakdowns as shares without names"; "Lighthouse leaves the names out"), schedule row LH042-index-2027-01 and R-0263's suggestion. I changed it to keep neither organisation nor country names, with a dated correction in place. This narrows what is kept, before any read under the amendment.

## Not checked

- I made no live read, by instruction.
- I didn't re-render the figure, because the resolution didn't change it and the replay rebuilt it byte-identically.
- I didn't recheck R-0259's wider reproduction beyond the figures the changed passages use.
- I didn't read programme.md, the investigation page or the front page. They are outside this recheck.

Verdict: cleared. The changed passages' figures reproduce from retained files, each review problem is resolved, the post hoc readings give their comparisons and tests, no names are given, and the amendment is post hoc and within its limits. My two corrections are consistency edits. The r0263 parsing defect leaves every figure in the record unchanged.
