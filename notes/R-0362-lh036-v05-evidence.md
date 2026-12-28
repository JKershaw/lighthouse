title: Evidence review of LH036 version 0.5 (interim, to the read of 28 December 2026)
kind: review
date: 2026-12-28
reviewer: a fresh Claude Code review subagent, Opus 5.6 (claude-opus-5-6) as its harness reports it, not independently checked; dispatched by the Research run of 28 December 2026 (run 2026-12-28T151000Z-anthropic-research). Model disclosure: the exploit and the post LH036 follows are Anthropic's, and this reviewer runs on an Anthropic model.
reviewed: studies/LH036/LH036.md, version 0.5, and its summary in investigations/model-found-bugs.md, as committed at 7b05013
verdict: cleared, with the wording corrections below made in place

**In short.** I reproduced version 0.5's figures from the raw bodies it keeps, with my own offline script, and every figure I checked matched. The numbers needed no change; some of the words around CISA's "none" did. The opening gave CERT/CC's definition as if it were CISA's, and left out CISA's other two values. I corrected those and five smaller points, and nothing that must be fixed remains.

## What I read

The diff from 96989de to 7b05013 and the whole record; the brief with its amendments; the checkpoints of 17, 21, 24 and 28 December; schedule/research-safety.md; R-0289's note and script; and the retained bodies of the eighteen reads and of the SSVC context read. No network request was made and no link in a body was opened.

## Reproduction

The script is [reproduce.py](R-0362-lh036-v05-evidence/reproduce.py), with its output in [reproduce.out](R-0362-lh036-v05-evidence/reproduce.out). Replay: `python3 -I notes/R-0362-lh036-v05-evidence/reproduce.py`. It parses the raw bodies. It uses LH036's tables.json only for its hash (6b00170e…, as the record says) and key names, and LH054's for the comparison flaw.

- **EPSS.** 73 dates, 16 October to 27 December, with no gap and no later read disagreeing. Of 72 day pairs, 10 rose, 59 were unchanged and 3 fell. All fourteen runs, their percentiles and factors match. There are two steps (2.3515 and 105.7014). The falls are 0.9422, 0.9822 and 0.9963, and the rise of 15 December is 1.0614. Since 21 November the range is 0.81643 to 0.86655. The comparison flaw is at 0.00716 on all 19 dates from 9 to 27 December.
- **KEV.** Eighteen bodies, sixteen distinct versions. The CVE identifier is in none of them. The latest is 2026.12.23, with 1,867 entries.
- **CISA's container.** Absent at the sixteen reads to 21 December and present at those of 24 and 28 December. Title, provider, dateUpdated, role, version, timestamp and the three values are as stated, with no score, reference or product. The container is dated 69 days after E0 and 57 after E2; the timestamp inside it, 68 and 56.
- **NVD and OSV.** NVD is Modified, with lastModified 2026-12-23T05:20:02. Its only score is the CNA's (Secondary), beside CISA's `ssvcV203` entry, and it has 13 configuration entries. OSV changed only its modified time between 14 and 28 December.
- **Debian.** Five of six `linux` suites are fixed, and bookworm is vulnerable at 6.1.176-1. The versions and advisory ids match. The Project Zero link first appears on 21 December and is in neither the CVE record nor OSV.
- **Ubuntu.** Seven of seven affected releases are released for `linux`. There are 34 notices. The two Xilinx kernels were pending on 21 December and released on 24 December, with notices dated 23 December. One entry is still pending (linux-azure-nvidia, noble).
- **Red Hat.** 29 products, 34 advisories, 50 rows (39 distinct) and no Affected row; the table matches at every read. No product was added or lost after 23 November.
- **SUSE.** 45 of 122, with 73 only Affected, 4 Not affected and 606 rows (513 Released). Between consecutive reads from 23 November on, no row disappeared. The only new rows are SUSE Linux Micro 6.1's kernel-rt on 23 November and the two of the High Availability Extension 15 SP6 on 28 December. That product's name is in no earlier body. It sits under the Long Term Service Pack heading.
- **Days.** The read of 28 December is day 74. The last read, 11 January 2027, is a Monday and day 88; E0 plus 90 days is 13 January.

I also reran analysis/v05_figures.py; its output is identical to the committed file.

## CISA's "none"

The quotations match the retained CERT/CC page. "None" is worded the same in versions 1.0.0 and 1.1.0 of the value. Three things about the inference needed care:

- **Whose definition it is.** It is CERT/CC's. CISA's page says CISA uses its own customised decision tree, lists "Exploitation status" among its five values and doesn't define "none". The record's Limits said so; its opening did not.
- **What "none" rests on.** The CERT/CC page says the answer is "none" if adequate searches for exploit code find none. The record now says this.
- **Whether it conflicts with Anthropic's post.** The two versions define the next value up differently. Version 1.0.0 includes "private evidence of exploitation is attested but not shared"; version 1.1.0 does not. The post describes what it calls a proof of concept and shares no code that the brief's read found. So "doesn't conflict" was firmer than the pages allow, in the direction that smooths over a question about Anthropic's exploit.

## Changed

In LH036.md, all listed under its Corrections:

1. In short and Answer: whose definition of "none" it is, and that CISA's guide was not read. The In short also gives "yes" for automatable and "total" for technical impact; "none" alone was easier on the exploit's significance than CISA's entry is.
2. Answer: "doesn't conflict" is now "needn't conflict", with the reason.
3. Answer: "first statement about exploitation by any body in the panel" is narrowed to whether the flaw is being exploited. Anthropic's and AlmaLinux's posts in the panel both speak of the exploit.
4. In short: "Most of the fix had landed" now covers the fixes we have seen land, beside the 73 SUSE entries that list only Affected. "Nothing ties the jump" is now "nothing we read ties".
5. Qualifications the shortening had dropped are back: SUSE's 24 October release date in the In short (without it the sentence read harder on Anthropic's timing), which 17 flaws were compared, and that the 73 is not a count of fixes still owed.
6. Measure 5: the post's bytes changed at every read from 5 November to 24 December, not at every read since.
7. The comparison: the container's date and the assessment's date are told apart (57 and 56 days after E2). "The fall" is now "the falls".

In investigations/model-found-bugs.md: points 1 and, in the longer passage, that CISA's guide was not read. The page and the record now agree at the same certainty.

## Other checks

- **Absolutes.** The remaining ones in the In short and Answer are bounded to the reads or the panel, and hold there.
- **Disclosure.** Under schedule/research-safety.md I found no concern in what 0.5 adds.
- **Labels.** The review labels still say 0.5 is not yet reviewed. The driving session updates them after all the reviews.

## Not checked

- CISA's SSVC guide, the Project Zero page, the oss-security post of 3 November, and the SonicWall, Siemens and other vendor pages were not opened. So I can't say whether a public proof of concept existed on 22 December.
- The two SSVC bodies don't hash to the log's values. The log hashes the bytes received, and both stored bodies carry the placeholder for withheld email addresses, so I could not verify the received bytes.
- I didn't recompute the pages' extracted-text hashes, SUSE's container and image names, the move of SUSE's live-patch rows, or Ubuntu's reason texts. Those rest on the checkpoints. Byte changes to the two posts are from the read logs' hashes.
- LH038's, LH048's and LH064's figures are quoted as those studies give them. The brief's fixing commit was not checked.

## Spend

Unknown here: this subagent was not given a token count.
