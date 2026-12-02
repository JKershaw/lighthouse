# Reader-and-inference review of the synthesis, Where does a software update go once it is released? (version 1.0 with six notices)

Date: 2 December 2026. Reviewer: a fresh Opus 5.5 subagent, for P-0011. Stage one of two: read only the full piece, its short form and README.md's section "The watch" (README.md has no section named "Current focus"; "The watch" is its nearest equivalent describing current work).

## What a reader would believe, written before reading the record

**Principal finding, said back.** When a Python library releases a new version, software that asks for a range of versions takes it within days, at the pace of the download log, while software that pins a version or keeps a lockfile holds exactly that version and moves over weeks, often through a bot's change. Whether a fix that announces itself as a security fix is taken up faster is unsettled.

**Observed.** One mcp release reached about half of daily downloads from its first full day; the first of nine watched projects moved six days later. Images built from ranges held the new version; all 29 built from pins held the pinned one. Of 102 pins to security fixes, 73 moved, median about nineteen days, with no burst after advisories. Fixes came out before their advisories in all 68 cases read. The notices widen the two-day pace to 26 of 37 top libraries, but find it less common lower down.

**Explained.** The reader takes "installers settle open ranges on the newest release" as the cause of the fast half, though it is flagged "we think". Pins moving "when something moves it" reads as near causal. The mcp advisory burst is presented as a one-off, not a mechanism.

**Limits a reader would notice.** No record reaches what ran; downloads are fetches, not installs; samples are small and chosen by rule; why any project moved is unknown; the notes question's readings were post hoc and low powered. The README's current-work section is about PHP, so a reader may not know this account is still current. The notices are dense, and a reader may struggle to tell which figures still stand.

## Stage two: against the record

Read on 2 December 2026: the records LH002, LH005 to LH010, LH011 to LH015 and LH017 (each main record file; for LH005 and LH008 and LH010 also retained data), the investigation page, programme.md's Next, and row php-account-rev and its gate php-advisory-gate in schedule/due.csv (php-account-rev has no brief). The check below is kept as code and output: studies/LH010/review/P0011-synthesis-checks.py and .txt.

### What the round establishes

The measurements behind the piece stand as the records give them, and the stage-one reader's account matches the records in most places. One release of mcp was about half of daily downloads from its first full day (LH005, 48.1 per cent on 3 April). Images built from a lockfile or pin held exactly what it named, 29 of 29 (LH007). Pinned repositories moved to four security fixes over weeks, 73 of 102, median 18.7 days, with no burst after the advisory (LH008). Whether fixes whose notes say so draw pins sooner is unsettled (LH010 version 0.3: pooled ratio 1.46, interval 0.52 to 3.96, library medians p = 0.89). Every one of the six notices reports its record faithfully, labels its post hoc readings and keeps fetches apart from installations. The weak point is explanation, not measurement. The piece's one causal mechanism for the fast half, installers resolving open ranges, is offered with support that doesn't tell it apart from other explanations. Two passages also say more than the records do.

### Material claim problems

1. **The uv figure is offered as support for the range-resolution mechanism, but it doesn't support it.** Passage: articles/where-software-updates-go.md, "What carried it, we think, was installers settling open ranges on whatever was newest at the moment they ran: about four in five of the new version's downloads came through one installer, uv, and tools that usually install from a lockfile took it far less." Evidence: studies/LH005/data/mcp_installer_and_file_type_window.csv (check output, item 1). uv made 81.3 per cent of 1.27.0's downloads from 3 to 22 April, but it also made 79.2 per cent of all mcp downloads on those days. Within each installer the new version's share was about the same: 58.9 per cent of uv's and 53.1 per cent of pip's. pip passed half on day 1, uv only on day 6 (LH005 Findings). The "far less" tools, Poetry and PDM, made 0.8 per cent of downloads. LH005 says the log doesn't record which mode, fresh resolution or lockfile, a download came from. So the figure only shows that uv dominates this library's downloads. It's equally consistent with fresh environments that cache nothing, which weigh heavily in a fetch count, or with a few large consumers (LH005 Limits; LH012's point about fetch weighting). A reader comes away thinking the uv share is evidence for the mechanism. The short form carries the same mechanism ("That speed came, we think, from software that asks for a range of versions"), though without the figure. Resolution: add that uv's share of the new version matches its share of all the library's downloads, and that the log can't say whether a download came from resolving a range. Keep "we think". The image evidence (LH006, LH007) is the stronger support for "ranges take it within days", so cite that instead.

2. **"The fix comes first; the warning follows" reads as a general rule.** Passage: articles/where-software-updates-go.md, "in every one of 68 high or critical advisories against the 200 most downloaded Python projects between late March and late August, the fix had been published on an earlier day. The fix comes first; the warning follows." Evidence, in three parts:
   - The 68 are GitHub-reviewed records that name a fixed version (LH008 Findings), so an advisory with no fix can't enter the count.
   - In LH010's wider list, top 500 and any severity, 215 of 227 such records qualified. In 11 the fix was not on PyPI a calendar day earlier, and in 1 it was not on PyPI at all (check output, items 2 and 3). The 11 include nltk, where GitHub's advisory came about three weeks before the fix.
   - "The warning" means GitHub's advisory. pyjwt's CVE records were published by NVD 18 days before it (LH008), and LH010 found earlier GitHub records for nltk, tornado and pip.

   The 68 figure is correct for its frame, and "What held" scopes it properly ("In the high or critical advisories we read"). The aphorism doesn't. Resolution: scope it, for example "in the advisories GitHub had reviewed and that named a fix", and add LH010's 215 of 227. Note that GitHub's notice wasn't always the first public one.

3. **"What comes next" no longer matches the notices or the records.** Passage: articles/where-software-updates-go.md, "for eleven none was within the month we read" and "Whether what stays behind holds from week to week is the next question." Evidence:
   - LH011 Findings: no release of *ten* of the eleven reached half by day 30. Six of litellm's 46 did, all on one day, 1 May 2026, a correction already made in LH011 version 0.4.
   - LH013 answered the week-to-week question (32 of 37 within five points), as the body's own notice of 3 November says.

   A reader of the body meets an answered question presented as open, and a count the record corrected. Resolution: change to "for ten of them none was", or "for eleven none was within two days". Rewrite the closing sentence, or add a pointer from it to the 3 November notice and to where the investigation has gone since (the October fix studies on the investigation page).

### Readability

- The six notices sit between the opening and the body, about 900 words of dense text, before the first section. Consider one line above them saying that the figures below still stand and the notices widen them, with the notices themselves moved to a collapsible block or to just before "What comes next".
- LH008's comparison is missing: fixes drew 49 per cent of pinned pairs within 30 days against 23 per cent for an ordinary release of the same libraries, partly because many of the comparison repositories were dormant. It bears directly on "What moves a pin?" and would stop a reader concluding that being a security fix makes no difference.
- "Two paces" sets a download share (mcp) beside a repository lag (four other libraries) as if they were one speed. A clause saying they count different things, with a pointer to the 28 September notice, would help.

### Next step

The named next step, php-account-rev, has no brief. It is blocked on php-advisory-gate, which a run can re-test by 11 December 2026 by reading PHP's news page. It concerns the PHP account and can't distinguish any explanation in this synthesis, so waiting for the gate is right for that piece. For the synthesis itself, I recommend a bounded correction round now, without waiting:
- fix problems 1 to 3 above, with a dated Correction for the eleven-to-ten count;
- add a short notice placing the October fix studies (PHP, Node.js, WordPress) beside this account, or say plainly that the synthesis covers Python only to 3 November.

The explanations still open here are the fast-half mechanism and whether fixes' notes matter. Neither has new evidence in reach without an account or more time:
- The installer-version field LH013 points to is in BigQuery, which needs an account.
- The notes question needs more advisories than five months hold. By early 2027 the months since August could feed a fresh draw, with its clock and its handling of unreadable notes fixed in advance, as LH010's Next asks. That is worth proposing, not starting now.

### Combined disclosure

Clears: the piece, the short form, its two figures as linked and the linked records concern public package uptake, public advisories and ordinary maintenance, and carry no exploit detail, exposed host or re-identification. No scope review needed.

## Resolution, by the driving session

Research run 2026-12-02T203129Z-anthropic-research (Claude Code, Opus 5.5), 2 December 2026. Stage 1 was sent alone and stage 2 only after its section was written; by the reviewer's list of files opened, stage 1 read only AGENTS.md, the piece, its short form and README.md's "The watch" (README.md has no "Current focus" section). The reviewer's check is kept at studies/LH010/review/P0011-synthesis-checks.py with its output beside it; I read the output and the rows it cites (LH005 installer shares; LH010's 215 of 227 qualifying records and nltk's fix uploaded 8 July after its 16 June advisory; LH008 Method's NVD and PYSEC records a week after pyjwt's 21 May release; LH011's litellm correction of version 0.4).

All three material problems are accepted and fixed in articles/where-software-updates-go.md, now version 1.1, with a dated Correction notice under the byline and a `revised` header item:

1. The uv passage now says the log can't show the mechanism by itself, gives uv's share of all the library's downloads beside its share of the new version's, gives the within-installer shares (59 and 53 per cent, 3 to 22 April), keeps "tools that usually install from a lockfile took it far less" with its figure (about a fifth), and points to the images for the firmer evidence. "We think" stays.
2. "The fix comes first; the warning follows" is scoped to the advisories GitHub had reviewed and that named a fix, with LH010's 215 of 227, the one advisory three weeks before its fix, and pyjwt's earlier public records (18 days before GitHub's advisory: NVD and PYSEC about a week after the 21 May release, GitHub's on 15 June).
3. "for eleven none was within the month" is now ten, as LH011 version 0.4 and the two-day piece's correction of 29 September say; the closing sentence now says the week-to-week question was answered (the 3 November notice) and points to the investigation page for the PHP and Node.js work since October, saying this account covers the Python readings only.

The short form is unchanged: its mechanism sentence carries "we think", gives no uv figure, and states no fix-before-warning rule; its notice of 28 September speaks of two days, where eleven is right. Readability suggestions were not taken in this round. The next-step recommendation (wait on php-account-rev; propose a larger pre-set study of fix notes for 2027) is noted for programme.md's Next; no new proposal is added by this round, since P-0011's scope is review.

Combined disclosure: the reviewer recorded that this version clears; the changes add no source, host, mechanism or name, so the check stands for version 1.1.

The recheck by a fresh agent (notes/R-0218-synthesis-recheck.md) also read the matching investigation-page bullet, which the driving session had scoped the same way. It cleared version 1.1 after four edits, listed in its note: 224 of the 227 came after their fix (215 a day or more, nine the same day), and two came before it, nltk by about three weeks and pip by six days, where the resolution had said one. Released 2 December 2026; the investigation page's opening notes the correction.
