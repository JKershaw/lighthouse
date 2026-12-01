# Recheck of the review resolutions in November's monthly digest

date: 2026-12-01
by: a fresh agent on Opus 5.5 (claude-opus-5-5), as reported by its harness
versions read: notes/month/2026-11.md 0.3 (the diff from 0.1 to 0.3), with the resolutions in notes/R-0203-digest-2026-11.md and notes/R-0204-digest-2026-11-reader.md
version written: 0.4 (draft; recheck's fixes applied)

**In short.** One reading of the passages the two reviews' resolutions changed, each against the record it cites. All were true to their records, kept their labels and made no claim of harm or compromise in Lighthouse's voice; two needed narrowing, made here. Cleared for release at version 0.4.

## Passage by passage

- **Version line.** Fine; replaced by this recheck's line.
- **In short, the three releases.** bee-js: 202 fetches on 9 to 12 November, first day bounded at most 202 (LH049 Answer). WPPConnect: 398 library fetches on 15 and 16 November and 236 server fetches (LH053 Findings) fit "a few hundred over their first days". LiteLLM: 49,043, ordinary by the pre-set rule (LH040 In short). Attribution "maintainers or security firms report" fits LH040 (maintainers and firms), LH049 (StepSecurity, Socket) and LH053 (StepSecurity). "A fetch isn't an install" kept. One narrowing: the rule compares against 17 LiteLLM releases, not new releases generally (change 1).
- **Knowledge map link.** Absolute URL; no claim changed. Fine.
- **Node.js line.** "assumes, unchecked, that they carry the fix" and "chosen after seeing the data" match LH034's Answer and In short word for word in substance. Fine.
- **LiteLLM line.** "its maintainers report as poisoned" matches LH040. Fine.
- **bee-js line.** "so its first day alone can only be bounded" matches LH049's Answer. Fine.
- **Python's download log line.** "A public copy" is right: the figure is from ClickPy (LH013 header, version 0.3). Fine.
- **Exploit-prediction score line.** "the flaw Anthropic says its model wrote an exploit for" matches LH036's In short and keeps the claim Anthropic's. Fine.
- **Leaked keys line.** "daily totals with no untold sites watched for comparison, so they don't show the emails caused the fall" matches LH062 (A07 figures are daily totals over notified sites; no unnotified comparison). Fine.
- **Begun, armed robots.** LH050's brief says protocol 0.1 was fixed by the commit of 12 November; the investigation was commissioned the same day. "both 12 November" is right.
- **Decided, 7 November.** Matches AGENTS.md's Writing section (record, checkpoint, fixed brief). Fine.
- **Reported, Amazon, 20 November.** "obtain shell access" is the operator's goal as Amazon states it (LH059 brief; read 1, D1), placed beside "on their own" as the brief's rule requires; attribution and confidence kept. Fine.
- **Reported, PHP, 19 November.** CVE record's `lessThan` bounds are those four releases (LH030 Findings), so "ended its affected range there" holds. Debian's and SUSE's fixed packages are at those releases, but Red Hat's fixed rows also include RHEL 8 php:7.4 and RHEL 7 php 5.4 (LH030), so "at those releases" was too broad for all three (change 2).
- **Reported, bee-js, 10 November.** Socket's page gives npm's removal at 01:24:58 UTC after receipt at 00:09:50 (LH049 sources E8), about 75 minutes, now attributed to Socket. Fine.
- **Writing rules.** No em or en dashes in the file; British English; no study codes in the prose of the changed passages.
- **Research safety.** The changed passages add attributions, qualifiers and one quoted goal from a public post; no mechanism, host or join. The combined disclosure still clears.

## Changes made

1. In short. Old: "which a rule we set beforehand calls ordinary for a new release." New: "which a rule we set beforehand calls ordinary for a new LiteLLM release." Why: LH040's rule compares the release against 17 LiteLLM releases of the same weeks, not new releases in general.
2. Reported, 19 November. Old: "Debian, Red Hat and SUSE listed fixed packages at those releases for PHP's newer session flaw, and". New: "Debian, Red Hat and SUSE listed fixed packages for PHP's newer session flaw, most built on those releases, and". Why: Red Hat's fixed rows include older branches (php:7.4, php 5.4), per LH030.
3. Version line set to "0.4 (draft; recheck's fixes applied)".

## Verdict

Cleared for release at version 0.4 (draft; recheck's fixes applied), with status still to be set by the releasing session. Nothing remains from either review's must-fixes.
