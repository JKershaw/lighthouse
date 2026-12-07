# R-0264: LH048 interim, reader review, stage one

Reviewer: a Claude Code review subagent, Opus 5.5 (claude-opus-5-5) as reported by its harness, 2026-12-07. Read only LH048.md lines 1-28 (title, In short, header, Answer). README.md has no "Current focus" section (headings checked with grep, 2026-12-07); no other README section was read.

## What a reader would believe, written before reading the record

**Principal finding.** Of the five attack chains Anthropic says its model wrote, four flaws can be tracked. Over five weekly reads nothing changed in how they are rated and none is on CISA's list of exploited flaws. The one notable movement is the Linux flaw's exploit-prediction score, which leapt from under 1 per cent to about 82 per cent on 21 November and stayed high; the Safari flaw's score dipped and recovered, but that looks like a change across all scores, not about Safari.

**Observed.** Ratings, KEV listings and daily EPSS scores, read from public sources at stated times; the Linux jump; all 18 held series moving on 25 November and 1 December.

**Explained.** The Safari dip is explained (post hoc) as an EPSS-wide change that reverted. The Linux jump is not explained.

**Caused.** Nothing is claimed to have caused anything. A careful reader would still be tempted to link the Linux jump, 25 days after the post, to the post or to exploitation, and the text only partly heads that off ("a step near the post's date is a coincidence of dates" is said of steps near the post, not plainly of the 21 November jump).

**Limits noticed.** Interim and unreviewed; a prediction score is a forecast, not evidence of exploitation; absence from KEV is not absence of exploitation; Chrome and Android cannot be followed; the Safari flaw is matched by the study's rule, not named by Anthropic; the Linux readings overlap another study's; all writers and reviewers run on Anthropic's models.

## Stage two: against the record

Read on 2026-12-07: LH048.md in full, brief.md, README.md, for-driver.md, sources.md, the five checkpoints, data/tables.json, review/interim_digest.txt, the investigation page, programme.md's LH048 lines, and P-0064 and L-0255 located by search in proposals.md. I did not open the scripts' source or the raw bodies. My calculation is in studies/LH048/review/r0264_epss_days.py, with its output in r0264_epss_days.txt. The calculation is offline and reads only tables.json.

**What the round establishes.** The observations hold as stated, and the digest and tables agree with the record's figures. No rating changed. None of the flaws is in KEV in any of the five editions read. The Linux flaw's score rose by a factor of about 106 on 21 November, when only 2 of the 18 held series changed. All 18 series changed on 25 November and again on 1 December, and 16 of them returned exactly to their 24 November value. Four of the five chains' steps have no followable flaw. Stage one's reader picked up these observations correctly, along with the limits on EPSS and KEV. The Linux jump is left unexplained, which is honest. The text already puts the post's distance in days beside the jump, says nothing read gives a cause, and says that a step near the post is a coincidence of dates. So the risk I raised in stage one is not material.

**Material claim problems.**

1. *The Safari dip is explained as nothing specific to the flaw. The data support "during a broad change that reverted", not "not specific to it".* The passages:
   - LH048.md, In short: "the Safari flaw's fell to about a third on 25 November and came back to its earlier value on 1 December, on days when all 18 scores we hold moved".
   - LH048.md, Answer: "the Safari flaw's two steps look like one change across EPSS's scores that later reverted, not anything specific to that flaw".

   The evidence is in r0264_epss_days.txt. Between 24 and 25 November the other 17 series moved by ratios of 0.81 to 1.12. The Safari flaw moved by 0.346, about three times further than any other held series. On 1 December the others moved by ratios of 0.90 to 1.36, and Safari by 2.89. The 30 November checkpoint said the others moved "mostly by small amounts", and that qualifier has dropped out of the record and the In short. "All 18 moved" therefore establishes when the change happened, not how large it was. The measurements are compatible with a flaw-specific change carried by a broad, reverting update, for example a feature of this flaw that dropped out and came back. That would make the stated explanation wrong while every figure stays right. LH064's 7,929 steps on 25 November show that steps were common that day, but not that this one was generic. Proposed resolution:
   - In the In short, replace "on days when all 18 scores we hold moved" with wording such as: "on the same two days every score we hold moved, the others by much less, and 16 of the 18 returned to their 24 November value".
   - In the Answer, change the interpretation to "coincided with a change across EPSS's scores that reverted; whether anything specific to this flaw moved with it is not known". Keep the post hoc label.

2. None other.

**Readability** (optional).
- The In short gives scores in per cent, while the Answer and tables give fractions and percentiles. Say once that 0.8213 means 82.13 per cent.
- In the In short, after the Linux jump, add "when only one other of the 18 scores we hold moved" (2 of 18 changed that day). This is observed, and it helps a reader not read the jump as part of the 25 November episode.
- "Step" is first used in the Answer without saying that it means a change by a factor of two in a day. Put that meaning by the first use.

**Next step.** Issue #64's test, a count fixed in advance over EPSS's daily files for 30 November to 2 December, can confirm or refute the whole-catalogue reversion. It is available at any time: the files persist, as L-0255 notes. But a count of steps per day pair cannot tell problem 1's two explanations apart, because it does not show whether the same CVEs that fell on 25 November rose back on 1 December. L-0255 already shows upward steps on 1 December for CVEs that were not reverting.

I recommend fixing it in the brief, before opening any file, as a per-CVE measure over the whole file:
- the share of 24-to-25 November steppers whose 1 December score equals their 24 November score;
- the distribution of 24-to-25 November ratios;
- the Safari flaw's place in that distribution, labelled as a single case chosen post hoc.

Only this design separates the two explanations, and it is the step most likely to improve understanding. It need not be urgent. The wording fix in problem 1 resolves the release question now, and the test fits as a December extension of P-0064 at its current low priority. EPSS's release notes or model-version statements for these dates remain unchecked and cheap to check: LH064 saw a single model version in November.

Combined disclosure: clears.

## Resolution, by the driving session

Research run 2026-12-07T151000Z-anthropic-research, 7 December 2026. The material problem is accepted. The In short now says every held score moved on both days, the other 17 by much less (with the ratio ranges), 16 of 18 returned to their 24 November value, and whether anything specific to the Safari flaw moved is not known; the Answer's and Findings' post hoc readings say the steps coincided with a catalogue-wide change that reverted, cite review/r0264_epss_days.txt, and keep the post hoc label. Findings adds the reviewer's next-step point: issue #64's count could confirm the catalogue-wide change, and telling the readings apart needs the return share and the Safari flaw's place in the 25 November ratio spread fixed before reading (to be carried into the issue). The driving session replayed r0264_epss_days.py (output identical). Readability suggestions not taken in this round. The driving session did not inspect the reviewer's transcript for files opened in stage 1; the reviewer reports it read only the record's opening and Answer, and README.md has no "Current focus" section.
