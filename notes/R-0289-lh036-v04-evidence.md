title: Evidence review of LH036 version 0.4 (interim, to the read of 14 December 2026)
kind: review
date: 2026-12-14
reviewer: a fresh Claude Code review subagent, Opus 5.5 (claude-opus-5-5) as its harness reports it, not independently checked; dispatched by the Research run of 14 December 2026, row LH036-interim-2026-12-14-evidence-review. Model disclosure: the exploit and the post LH036 follows are Anthropic's, and this reviewer runs on an Anthropic model.
reviewed: studies/LH036/LH036.md, version 0.4, as committed at 4a2f0ec (`git log -1 --format=%h -- studies/LH036/LH036.md`)
verdict: cleared

**In short.** I checked LH036's interim record against the raw bodies it keeps, reproducing its important figures with my own script, offline. Every figure I checked matched. I made one wording fix to the opening, where the 21 November comparison had lost a size and the word "other", and updated the review labels. Cleared; a reader-and-inference review and a recheck follow.

## What I read

AGENTS.md (step 4, Rules, Evidence); notes/writing.md ("Shared style and openings", "Briefs and study records"); studies/LH036/brief.md with its amendments of 8 and 26 November; the record at 4a2f0ec; analysis/v04_figures.py and .out; checkpoints of 3, 7, 10 and 14 December; and the retained raw bodies of all fourteen reads (EPSS, KEV, CVE record, NVD, OSV, Debian, Ubuntu, Red Hat and SUSE), decompressed in memory. I also read studies/LH054/data/tables.json for the quoted comparison values, and review/r0191_epss_same_day.out to check the 21 November comparison in the In short. No network request was made, and no vendor page or URL from a body was opened.

## Reproduction

The script is [reproduce.py](R-0289-lh036-v04-evidence/reproduce.py), with its output in [reproduce.out](R-0289-lh036-v04-evidence/reproduce.out). Replay: `python3 -I notes/R-0289-lh036-v04-evidence/reproduce.py`. I wrote it without reusing tabulate.py or v04_figures.py. It parses the raw bodies directly.

- **EPSS.** 59 dates from 16 October to 13 December, with no gap. Each date's value comes from the earliest read holding it, and no later read disagrees. There were 58 day pairs: 9 rises, 48 unchanged, 1 fall. There are two steps: 25 October (factor 2.3515) and 21 November (factor 105.7014; percentile 0.56731 to 0.99664). The fall of 11 December is 0.86655 to 0.81643, a factor of 0.9422 and 5.012 points down (percentile 0.99744 to 0.99672). By the events, it falls 57, 48, 45 and 43 days after E0 to E3, and 20 days after the 21 November step. Max/first is 525.2, last/first 494.8 and last/0.8213 is 0.9941. The fall was first held by the read of 14 December. All match the record.
- **Post hoc count.** "11 December is the only fall" is a single statement made over 58 day pairs. The record says this ("one reading, made over the series' 58 day-on-day pairs") in the Answer and Findings. It names where the fall is next read (the interim of 28 December and the record after the stop) and says no test can be designed from one flaw's series. That meets the rule.
- **KEV.** I checked all fourteen catalogue bodies: 13 distinct versions. In each, the CVE is not among `vulnerabilities[].cveID` and its identifier does not occur anywhere in the bytes. The five reads since 30 November held 2026.11.27, 2026.11.30, 2026.12.04, 2026.12.09 and 2026.12.11, with release times and entry counts (1808, 1810, 1814, 1821, 1826) as stated.
- **CVE record.** At every read, the CNA vector is the 9.8 vector and the CNA's own dateUpdated is 2026-10-24T14:08:46Z. The CVE Program's ADP container gained the SonicWall reference with its dateUpdated of 2026-12-01T16:07:58Z (first at the read of 3 December). Siemens's container (`siemens-SADP`, `x_adpType` "supplier", dateUpdated 2026-12-08T12:59:39Z) is first at the read of 10 December. It has no metrics. It lists one product, "SENTRON 7KT PAC1261 Data Manager", affected from "0" to less than "*" (custom; default status unknown), and one reference, SSA-427637. Distinct references: 12, then 13, then 14. No container from a CISA provider at any read, and no SSVC string. The bodies of 10 and 14 December are byte-identical.
- **NVD and OSV.** NVD moved from Analyzed to Modified (2026-12-01T17:17:46) and then 2026-12-08T13:21:00. Its references went 12, 13, 14. Its only metric is the CNA's, Secondary, 9.8. Its `affected` gains a block from Siemens's organisation id, which matches the container's orgId. The bodies of 10 and 14 December differ only in the response timestamp. OSV references went 15, 16, 17 and related 177, 177, 175, 175, 175, with modified times as stated.
- **Debian.** At the 14 December read, the six suites for `linux` (the "sid, forky" row counted as two) are fixed except bookworm (6.1.176-1, vulnerable). linux-6.12 is fixed in bookworm (security). Advisory ids are DLA-4841-1, DLA-4850-1 and DSA-6568-1. The version ranges from the first read to the last match the record.
- **Ubuntu.** For `linux`, 7 of 7 affected releases are released from the 23 November read on, and trusty is not affected. There are 32 notices. The six USNs naming `linux` and their unzoned times match. No entry is needed at the last read. Three derivative kernels are pending (linux-azure-nvidia and linux-xilinx on noble, linux-xilinx-zynqmp on jammy).
- **Red Hat.** Per read, the products, advisories, rows, distinct rows and Affected rows match the record's table at all fourteen reads, including the 3 December 46/38 and the 10 December 50/39. RHSA-2026:95754 is removed by 3 December. RHSA-2026:97873 is added by 10 December, with four RHEL 9 rows (kernel 5.14.0-741.20.1.el9_9, dated 2026-11-11). "RHEL AI" is absent from 26 November. The earliest release_date is 1 November.
- **SUSE.** I wrote my own classifier on the status table (main packages kernel-default, kernel-source, kernel-rt and kernel-64kb). It gives 112, 112, 115, 115, 119, 121 and then 121 counted products. Released goes 19, 19, 36, 38, 38, 42 and then 44 from 19 November. Only Affected is 73 from 16 November. Row states at 14 December: 511/86/2/5. There are 199 advisory stamps, the earliest 29 October 12:04:53 UTC. ESSA-2026:0244 is stamped 7 December 16:09:24 UTC. Liberty 9.6 EMS has 41 packages starting at kernel 5.14.0-570.144.3.el9_6. The page stamps match.
- **Day counts.** Counting from E0 on 15 October, the read of 14 December is day 60 and the read of 30 November day 46. E0 plus 90 days is 13 January 2027 (a Wednesday), so the last Monday or Thursday read on or before it is 11 January 2027, day 88. The other counts are E2 to 1 November, 5 days; to 19 November, 23; and to the SUSE stamp of 29 October, 2.
- **LH054 comparison flaw.** 0.00716 on every date from 9 to 13 December, as quoted.

## Other checks

- **Absolutes in the title, In short and Answer.** "First time in the 59 days we hold", "only date in the series read", "thirteen versions read", "no tracker page we read", "nothing turned fixed ... in the four reads since" and "never gained a CISA ADP container" are each bounded to the reads and hold in them. The title is the brief's question.
- **Labels.** Observation, derived figures and interpretation are labelled where a reader could confuse them: the Siemens container's interpretation is set apart, the factors are marked derived, and the fall and both before-and-after lists are marked post hoc.
- **Siemens.** The record never presents the container as CISA's or as evidence of exploitation. It says, in the In short, the Answer, Measure 3 and Limits, that it is a supplier's statement about its own product, that it carries no score or SSVC values, and that SSA-427637 was not opened. "Affected in every version" in the Answer is a fair reading of "0" to less than "*". Measure 3 gives the exact fields.
- **Either direction.** I found nothing easier on Anthropic, or on the exploit's significance, than the sources allow, except the In short point fixed below. The fall is reported as a 5-point move in a forecast, "not a step", with no cause, and the score stays at 81.64 per cent. No harm or compromise claim is made in Lighthouse's voice. The study's limits say it cannot tell whether anyone exploited the flaw.

## Found and changed

1. **In short, the 21 November comparison (fixed).** Version 0.4 compressed 0.3's sentence to "the day a person-found kernel flaw we follow for comparison doubled and 17 flaws we follow from Anthropic's post did not". This dropped the comparison flaw's size (0.29 to 0.59 per cent; review/r0191_epss_same_day.out: 0.00289 to 0.00591). R-0191 had required that size, so that "doubled" beside an 81-point jump doesn't read as a like move, which would understate the jump. It also dropped "other", so this flaw, itself one of those Anthropic's post concerns, read as outside that group. Both are restored, matching the Answer.
2. **Review labels (updated).** The header, In short, Answer and Limits said the version was unreviewed. They now name this evidence review and say a reader-and-inference review and a recheck follow.
3. **Corrections.** I added an entry for this review under the 0.4 entry. No figure changed and no conclusion changed.

## Noted, not changed

- The In short runs to two paragraphs and seven sentences, against writing.md's two to four. Version 0.3 had the same shape and it was cleared by R-0191 and R-0192. This is for the reader review to weigh.
- "Version 0.3 as last committed is at commit 1b92a6c" names the root of a shallow clone (a schedule commit), not the commit that last changed 0.3. The text at that commit is 0.3, so the pointer works.

## Not checked

- I did not independently re-derive the extracted-text hashes of Anthropic's and AlmaLinux's pages (Measure 5). These rest on v04_figures.out and the checkpoints.
- I did not re-derive the SUSE row-level changes outside the count (container and image names, Bugzilla state) or Red Hat's repeat-row details before 30 November. These rest on the checkpoints and on R-0187.
- I did not check the commits before 1b92a6c, which are absent from this shallow clone. Nor did I check LH038's or LH064's figures, which are quoted as those studies give them.
- I did not open the SonicWall page, Siemens's SSA-427637 or any vendor or advisory page, as the brief and safeguards require.

## Spend

Unknown here: this subagent was not given a token count.
