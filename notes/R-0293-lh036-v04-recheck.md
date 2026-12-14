title: Fresh recheck of what LH036 version 0.4's evidence review and reader-review resolution wrote
kind: review
date: 2026-12-14
reviewer: a fresh Claude Code review subagent, Opus 5.5 (claude-opus-5-5) as its harness reports it, not independently checked; dispatched by the Research run of 14 December 2026, row LH036-interim-2026-12-14-recheck. Model disclosure: the exploit and the post LH036 follows are Anthropic's, and this reviewer runs on an Anthropic model.
version rechecked: studies/LH036/LH036.md 0.4 at 2d5bab1 (changes since 4a2f0ec, 0.4 as first committed)
verdict: cleared

**In short.** One reading of what R-0289 and the resolution of R-0292 wrote into LH036 0.4. Every changed claim holds against the retained files. I made three minimal corrections: an unlabelled post hoc word in the In short, SUSE's unit in the Answer and the comparison, and the review labels. Cleared.

## What I read

The diff from 4a2f0ec to 2d5bab1; notes/R-0289-lh036-v04-evidence.md; notes/R-0292-lh036-v04-reader.md, including its Resolution; studies/LH036/LH036.md in full at 2d5bab1; studies/LH036/brief.md; AGENTS.md's Rules and Evidence; studies/LH036/review/r0191_epss_same_day.out and r0292_suse_only_affected.out; the SUSE and EPSS sections of the record against v04_figures.out as quoted there; and studies/LH064/LH064.md (In short, Answer, the target row of its table and its interpretation). Offline. I opened no URL. I made no new calculation: each figure checked is read directly from a retained output.

## Checked

- **0.29 to 0.59 per cent; none of the 17 other flaws doubled.** r0191_epss_same_day.out: CVE-2026-99288 0.00289 to 0.00591 (factor 2.045). Of the other 17 (19 less this flaw and the comparison flaw), 16 are unchanged and CVE-2026-113212 rose by 1.07. Supported. The In short labels it post hoc ("a check made after the scores were seen"), and the Answer counts it as one date.
- **The 84.** LH064 0.3, Answer: 84 CVEs stepped between the 20 and 21 November files under its primary rule, fixed in advance (77 up, 7 down). Its bare factor-of-two sensitivity, which is LH036's rule, gives the same 84. The two followed kernel flaws are 2 of the 84. That pair ranks tied for third of 29 day pairs, at 2.90 times the median, and far below 23 to 25 November (2,252 and 7,929). The record attributes the count to LH064 and uses it to claim no link or cause ("nothing shows the two moves are linked"). This matches LH064's own statement that the count neither isolates the two jumps nor groups them. The In short's "so the day was busy but not unique" took up LH064's "among the month's busiest", which LH064 labels post hoc (three comparisons), without the label. It is now changed (below).
- **SUSE.** r0292_suse_only_affected.out: 121 entries with a main kernel package, 44 Released and 73 only Affected. Several plain or older entries sit beside a Released LTSS or ESPOS entry (SLES 12 SP5, SLES 15 SP4 to SP6, HPC 15 SP4 and SP5). The In short now names the unit as product entries on SUSE's tracker, says the count is not a share of SUSE systems and says that maintenance status was not read. Supported. The listing is a description of the denominator, made after the counts, and tests nothing. The Answer and the comparison still said "products", and are now changed (below).
- **Siemens.** The changed passages don't touch it. The In short still calls it a supplier's statement, not CISA's assessment, and the Answer calls it not evidence of exploitation.
- **Absolutes in the title, In short and Answer.** "By 14 December", "CISA's catalogue of 11 December", "first time in the 59 days we hold", "no tracker page we read" and "unchanged since 19 November" are each bounded to reads up to 14 December, or to EPSS dates up to 13 December. The title is the brief's question.
- **Harm or compromise.** No claim in Lighthouse's voice. EPSS stays "a statistical model's forecast and not a report that anyone has exploited the flaw".
- **Either direction (brief).** The changed wording is no easier, or harder, on Anthropic or on the exploit's significance than the sources allow. The 84 is set beside the 81-point jump without being read as explaining it away, and the SUSE wording neither inflates the shortfall nor hides it.
- **Status lines.** At 2d5bab1 the header, In short, Answer and Limits agreed: evidence review cleared, reader review resolved, recheck to follow. They are now updated to name this recheck.
- **Combined disclosure.** The changed passages add a published count of score movements, a vendor tracker's product names and review labels. They add nothing about how the flaw works or is exploited. Clears; no scope review needed.

## Changed in studies/LH036/LH036.md

1. **In short:** "a count fixed in advance (LH064) found 84 ... so the day was busy but not unique" now reads "a count under a rule fixed in advance (LH064) found 84 ..., tied for third of November's 29 day pairs and far below its two busiest". The new wording gives LH064's pre-set rank in place of its unlabelled post hoc reading.
2. **Answer (Fixes) and the comparison the brief names:** "121 products" is now "121 product entries". The Answer adds "(entries, not a share of SUSE systems)", matching the In short.
3. **Review labels** in the header, In short, Answer and Limits now name this recheck.
4. **Corrections:** a dated line for this recheck. No figure changed and no conclusion changed.

## Not checked

- I did not re-derive LH064's counts, which rest on its own reviews (R-0206 to R-0208). Nor did I rerun r0292's script; I read only its output.
- The investigation page and programme.md still say "SUSE 44 of 121" without the unit. The resolution leaves that for the publish row, and I edited neither.

## Spend

Unknown here: this subagent was not given a token count.
