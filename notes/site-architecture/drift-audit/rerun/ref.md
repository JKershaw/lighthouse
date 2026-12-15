# Drift audit, second run: physical authority and the reference pages (ref)

14 findings: 2 misleads a reader about a finding or its standing, 5 confusing, 7 cosmetic.
Cluster read 15 December 2026 from the site built at 2f6fc5c (HEAD c7e2a6a changes no file in this cluster) and the primary records; audit-rerun.out flagged nothing here. While this reading was under way, uncommitted edits appeared in the working tree, among them programme.md:29 (a sentence saying the Answered list is incomplete) and site/_includes/index-study.njk:10 (the latest-read badge). They are not in the built site and were not audited here. The line numbers below are unchanged by them.

### D-ref-1 The programme's LH007 answer still credits the advisory with six of thirteen first pins, which the 3 December correction withdrew
- Surfaces: A: programme.md:67 (/programme/, Answered), "Of 13 projects whose first 1.28.x pin was found, six made it 0.9 to 27.6 hours after three high-severity advisories against `mcp` were published ... four of those six were changes Dependabot wrote", with no post hoc label; B: articles/what-moves-a-pin.md:16, "> **Correction, 3 December 2026.** This piece credited pinned software with a burst of six moves after the advisory. Two of the six were projects whose images install from an open range ... of the nine projects built from a pin or lockfile whose first move we found, four moved in those 28 hours ... the reading that it moved them is post hoc"; C: studies/LH008/LH008.md:19, "corrected in LH007 on 3 December 2026 to 4 of the 9 pinned projects".
- Authority: studies/LH007/LH007.md:19 (Answer, version 0.3, reviewed R-0007, R-0235, R-0237): "the largest group of pin moves, four of the nine found, came within 28 hours"; LH007.md:124 (Corrections, version 0.3): two of the six were range-built, and the advisory comparison is post hoc.
- Kind: stale summary (and certainty mismatch: the comparison is now labelled post hoc in the record)
- Severity: misleads a reader about a finding or its standing
- Cause: programme.md's Answered is a hand copy of each record's Answer. The early-piece reviews (P-0011, keeper decision of 13 November) corrected the piece, record, short form and releases.md on 3 December. The programme was updated in the same rounds for LH003, LH004, LH006 and LH009, which carry dated "aligned"/"corrected" notes, but not for LH007. Nothing ties the programme paragraph to the record version it copies.
- Fix that would stop it recurring: make each Answered entry carry the record version it copies, and have the build (or the publish row's checklist) fail when that version is older than the record's current `version:`. Alternatively, generate the answer from the record's In short or Answer.

### D-ref-2 The programme's LH005 answer keeps the "not dependents' decisions" reading and the build-flag reading that version 0.3 narrowed
- Surfaces: A: programme.md:73 (/programme/), "carried the build-server flag on 11 per cent of its downloads against 49 per cent of the previous version's, which fits installers resolving open ranges at install time rather than dependents' decisions"; B: articles/what-a-download-shows.md:16, "> **Correction, 3 December 2026.** ... It also said the release spread not because the projects around it chose it. But the nine projects' own packages were about 1 per cent ... the log doesn't record whose choices carried the rest ... it offered the build-server flag as fitting builds that keep their pinned versions. Split by installer ... the pattern holds for uv and reverses for p[ip]"; C: releases.md:27, same.
- Authority: studies/LH005/LH005.md:19 (Answer, version 0.3, reviewed R-0005, R-0228, R-0230): the nine dependents' packages were 1.01 per cent, "too few to have carried it either way ... whose ranges, pins or direct installs did carry it is not recorded"; LH005.md:15 and :105, the CI-flag pattern "holds for one installer and reverses for another on a split read after the counts".
- Kind: stale summary (certainty mismatch: an interpretation the record narrowed is still stated as what the evidence fits)
- Severity: misleads a reader about a finding or its standing
- Cause: as D-ref-1. The 3 December correction round updated the record, the piece, the short form and releases.md but not programme.md's hand copy, and the programme paragraph names no record version.
- Fix that would stop it recurring: as D-ref-1. Add programme.md's Answered entry to the surfaces a correction round must update, with a version check that fails the build.

### D-ref-3 The programme's LH002 answer has no Later evidence line, though its piece carries one that changes how "four of the nine" reads
- Surfaces: A: programme.md:79, "Four of the nine dependents came to hold the new release within the window ... No source read ... says what anyone installed or ran", with no following *Later evidence* line; B: articles/where-a-software-update-went.md:17, "> **Later evidence, 3 December 2026.** Published container images ... showed one of the five projects we counted as not taking up the new version shipping it all the same ... So the four in nine below counts repositories, and a project's repository and the software it publishes can disagree."
- Authority: programme.md:29 sets the rule itself ("Where later evidence changes how an answer reads, a dated 'Later evidence' line follows it"). The notice on the released piece is the authority for the later evidence. The LH002 record (studies/LH002/LH002.md:17 onward) is unchanged.
- Kind: stale summary
- Severity: confusing
- Cause: the Later evidence lines in programme.md are hand-added. The round that added the piece's notice on 4 December (releases.md:17, "the later-evidence notice of articles/where-a-software-update-went.md aligned") had no step for the programme. Nothing derives the programme's Later evidence lines from the pieces' notices, although corrections.md already lists those notices by generating them.
- Fix that would stop it recurring: generate the programme's Later evidence lines (or a link to them) from the carrying piece's dated notices, as corrections.md already does.

### D-ref-4 The programme says every answer is dated, but most answers carry no date of writing or alignment
- Surfaces: A: programme.md:3, "each answer and each dated checkpoint below says when it was written or last brought into line with its record"; B: programme.md:67 (LH007), :73 (LH005), :79 (LH002), :71 (LH006) and most other Answered entries, which give no date of writing or alignment. LH003 ("wording aligned 5 December 2026") and LH004 ("corrected 5 December 2026") are the exceptions.
- Authority: the records' own version dates (for example studies/LH007/LH007.md:124, version 0.3 of 3 December 2026), which a reader cannot match against an undated answer.
- Kind: other (a self-dating claim the page does not keep)
- Severity: confusing
- Cause: the opening line describes a convention that only some update rounds followed. Because it is not enforced, a reader cannot tell that the LH007 and LH005 answers predate their records' current versions (D-ref-1, D-ref-2).
- Fix that would stop it recurring: require each Answered entry to state "record version N, aligned <date>" and check it mechanically (see D-ref-1). Otherwise remove the claim.

### D-ref-5 "The dated checkpoints below ... are not revised", yet the 2 December checkpoint was amended on 15 December
- Surfaces: A: programme.md:101, "The dated checkpoints below record decisions as they were made and are not revised."; B: programme.md:87 (Checkpoint, 2 December 2026, LH065), which includes "(the keeper closed it at the review of 15 December, so the cross-provider comparison stays inconclusive)" and "(not taken up at the review of 15 December, which closed the OpenAI arm; still open)".
- Authority: the checkpoint's own heading date (2 December) against the 15 December insertions. The insertions are true, but the page's stated rule says they should not be there.
- Kind: contradiction between surfaces
- Severity: cosmetic
- Cause: an update of 15 December put the keeper's decision into the old checkpoint, not into a new dated entry, while another sentence on the same page says checkpoints are frozen.
- Fix that would stop it recurring: record later decisions as new dated entries (or as a dated "Later:" line), and have the rule sentence name that convention.

### D-ref-6 The programme's closing paragraph still says the first public collection "will hold" LH002 and an account of the instruments
- Surfaces: A: programme.md:285, "The first public collection holds the charter, LH003 and LH004 with their pieces, and will hold LH001, LH002 or its feasibility result, and an account of the instruments"; B: programme.md:79 and :39, which list LH002 (piece released 26 September) and LH035 (the map of instruments, released 7 November) as answered.
- Authority: releases.md:88 (where-a-software-update-went.md, LH002, released 26 September 2026); studies/LH035/LH035.md (version 0.3, carried by articles/who-watches-the-internet.md, released 7 November 2026).
- Kind: stale summary
- Severity: cosmetic
- Cause: an undated planning sentence from the first days was never revisited after those releases.
- Fix that would stop it recurring: date forward-looking sentences in programme.md ("as of 25 September"), or move them into a dated checkpoint, so they read as history.

### D-ref-7 LH050's record still says no weekly read has been made and that the December Ukraine read is to come, beside lines saying both happened
- Surfaces: A: studies/LH050/LH050.md:107 (Limits, rendered at /studies/LH050/LH050/), "the weekly change log (the panel was locked on 16 November 2026 ... no weekly read has yet been made)"; B: LH050.md:115 (Next), "**Ukraine series.** One read of the December notice, 1 to 24 December, comparing each month with the October notice."; C: LH050.md:122 (Reads since this version), "Watch read Ukraine's ministry notice of 8 December once ... the final record will carry the November figure"; the study page /studies/LH050/ lists four weekly panel reads, and the investigation page's In short reports the 9 December notice read.
- Authority: schedule/due.csv rows LH050-watch-2026-11-19 to LH050-watch-2026-12-10 and LH050-ukraine-notice-dec, all `done`; studies/LH050/checkpoints/2026-12-09-ukraine-notice.md:11, "Amendment 1's bound: reads 4 and 5 of 5. It is now spent; this series takes no further read under the pilot."
- Kind: stale summary
- Severity: confusing
- Cause: the 15 December correction (LH050.md:126) brought "the Next lines on reviews, the policy reads and the armed comparison ... up to date" and relabelled the first Limits item, but did not sweep the rest of Limits and Next. Present-tense status lines inside a versioned record go stale while the version stays 0.1, and "Reads since this version" is the only place kept current.
- Fix that would stop it recurring: keep forward-looking status (Next, "not yet made") out of a record's versioned body, or date it to the version ("as of version 0.1, 16 November"). Have correction rounds sweep every status sentence, not only the ones a review named.

### D-ref-8 LH050's record calls R-0177 a reader review "of the essay"; it is the reader review of the article
- Surfaces: A: studies/LH050/LH050.md:113, "Both reader reviews of the essay built on this record (R-0176, R-0177) left reading the endorsed elements document ... for the closing checkpoint"; B: investigations/physical-authority.md:54 (/investigations/physical-authority/, Checkpoint), "The reader reviews of both pieces left two things for it".
- Authority: notes/R-0177-lh050-reader-reader.md:1-4, "R-0177: reader review of the armed-robots piece, stage one ... Row: LH050-reader-reader-review"; notes/R-0176-lh050-essay-reader.md:1 is the essay's reader review.
- Kind: contradiction between surfaces
- Severity: cosmetic
- Cause: a hand summary written in the 15 December correction round misattributed one of two review ids. Nothing checks a review id against the review note's subject.
- Fix that would stop it recurring: cite reviews by their row id (LH050-reader-reader-review, LH050-essay-reader-review), which names the subject. Or have the lineage check resolve each cited R-number to its `Reviewed:` file.

### D-ref-9 LH050's README still opens by calling the ledgers empty
- Surfaces: A: studies/LH050/README.md:3 (linked from /studies/LH050/ as "Recording claims about armed robots"), "**In short.** These empty ledgers are the instruments for the first study, not results."; B: studies/LH050/LH050.md header, "claims LH050-C001 to C078 (60 claims) and events LH050-E001 to E010 ... reads LH050-R001 to R039", and since then claims C103 to C108 and reads to R087 (checkpoints/2026-12-09-ukraine-notice.md, 2026-12-10-read.md).
- Authority: studies/LH050/claims.csv, events.csv and reads.csv (filled); the record header above.
- Kind: stale summary
- Severity: cosmetic
- Cause: the README was written at preparation (12 November) as a set of instructions, and nothing updates its In short once collection fills the ledgers. The study page surfaces it beside the record with no date.
- Fix that would stop it recurring: write study READMEs as workflow only, with no state claims. Alternatively, date their In short ("at preparation, 12 November").

### D-ref-10 The Reviewed badge's hover text says "before release" on records that are reviewed and not released
- Surfaces: A: site/lib/model.js:11, `reviewed: { label: 'Reviewed', title: 'Checked against its sources by fresh agents before release' }`, shown as the badge title on /studies/LH050/ ("A study Reviewed"), a record whose header says "status: not released"; B: glossary.md:73, "Reviewed means the current version of a piece or record has completed its reviews ... a reviewed record isn't necessarily released"; B2: site/_includes/base.njk:47, the footer key "Reviewed its current version has completed its reviews".
- Authority: studies/LH050/LH050.md header, "reviewed: 0.1 (...cleared 16 November 2026)" and "status: not released; carried by articles/armed-robots-who-decides.md".
- Kind: derived field wrong (site code)
- Severity: cosmetic
- Cause: three texts define the same badge (model.js STATUS title, base.njk status key, glossary.md). The STATUS title was written for pieces and not revised when records began to take the badge (model.js:27-29).
- Fix that would stop it recurring: give the badge one definition, in STATUS, render the footer key and the glossary entry from it, and word it for both pieces and records.

### D-ref-11 An unreviewed read more than seven days old is badged Provisional, which the glossary reserves for versions not yet reviewed
- Surfaces: A: site/_includes/index-study.njk:10, `{% set status = "live" if r.recent else "provisional" %}` with `recent` = 7 days (site/eleventy.config.js:158). For example /studies/LH053/ shows "Provisional Latest read, 29 November 2026 (unreviewed)". /studies/LH050/ will show the same after 17 December if no newer read lands. B: glossary.md:73, "Provisional means the current version hasn't completed its reviews, so it may change. Live means unreviewed, read today or recently, and dated"; base.njk:47, the same key.
- Authority: glossary.md:73 and :75 ("Unreviewed. Working material ... such as a watch log, a checkpoint").
- Kind: wrong review or release label
- Severity: cosmetic
- Cause: the template needs a badge for an old read, and the three-badge vocabulary has none. It reuses Provisional, whose glossary meaning (a version awaiting review) does not fit a dated read.
- Fix that would stop it recurring: give old reads no badge, or a plain "Unreviewed" label defined in the same STATUS table and glossary entry.

### D-ref-12 LH053's record says "This record is reviewed" at version 1.0; its study page badges it Provisional
- Surfaces: A: studies/LH053/LH053.md:16 (In short), "This record is reviewed: an evidence review, a reader review and a recheck by other agents found wording to fix ..."; LH053.md:20, "By the brief's rules as written (version 1.0, reviewed)"; LH053.md:3, "version: 1.0 (record; reviewed, not released, no piece ..."; B: /studies/LH053/, "A study Provisional".
- Authority: studies/LH053/LH053.md:5, "reviewed: 0.3 (R-0183, R-0184, R-0185); version 1.0 changed the version line, the In short's last sentence and the Answer's status label after the recheck, unread by any reviewer". By glossary.md:73 and model.js:27-29 (the `reviewed:` version must equal the current version), 1.0 is not Reviewed.
- Kind: certainty mismatch
- Severity: confusing
- Cause: the record's prose labels and the site's derived badge use two rules. The writer treated a status-only edit as inheriting the clearance; the site's derivation (model.js:29) does not. The study belongs to the software-updates investigation. It is reported here as an instance of applying the glossary's status definition.
- Fix that would stop it recurring: have records state review standing only in the `reviewed:` header and let the site render it, or make the build warn when a record's In short or Answer says "reviewed" while statusOf gives provisional.

### D-ref-13 Listings and piece headers show "Revised" for changes the pieces label as Corrections
- Surfaces: A: /articles/, "In one library, software built from open ranges ... Finding · 26 September 2026 · Revised 3 December 2026", and the piece page /articles/what-moves-a-pin/, "Revised 3 December 2026"; the same holds for fixes-that-said-so, pins-move-over-weeks, what-a-download-shows and where-software-updates-go. /essays/, "It was only a test ... Essay · interpretation · Revised · 8 November 2026". B: articles/what-moves-a-pin.md:16, "> **Correction, 3 December 2026.**"; essays/it-was-only-a-test.md:15, "> **Correction, 8 November 2026.**"; glossary.md:77-81, which distinguishes a Correction ("where the piece said something wrong") from Later evidence and from a revision.
- Authority: the pieces' own dated notices (above). corrections.md lists them as Corrections.
- Kind: derived field wrong (site code)
- Severity: confusing
- Cause: site/lib/repo.js:263-266 sorts the header's `revised:` items before the dated notices, and on a tie in time the `revised` kind wins, so revisedLabel becomes "Revised" rather than "Corrected" (UPDATE_LABELS, repo.js:253). When the revision date equals the entry date, site/_includes/compact-entry.njk:5 falls back to displayState, which site/lib/revisions.js:17 sets to a generic "Revised" whatever the notices' kind. Two derivations, neither of which prefers the stronger label.
- Fix that would stop it recurring: derive the listing label from the strongest notice of the latest date (Correction > Later evidence > Revised) in one function that the listing, the piece header and the feed all use.

### D-ref-14 The observations page's hand-kept table, stamped "last updated on 24 November", gives LH047 at version 0.3 when 0.6 was dated 23 November
- Surfaces: A: observations.md:3 (/observations/), "the hand-kept table below it was last updated on 24 November 2026 and is kept as it was written"; observations.md:43, LH047's row, "[the record](studies/LH047/LH047.md), version 0.3, after an evidence review and a reader-and-inference review"; B: programme.md:33 (LH047 answer), "The record is version 0.6, after an evidence review, a reader-and-inference review and a recheck".
- Authority: studies/LH047/LH047.md header, "version: 0.6", "date: 2026-11-23 (version 0.5 of the same day ...)", "reviewed: 0.6 (R-0124, R-0125, R-0126)".
- Kind: stale summary
- Severity: cosmetic
- Cause: the table-wide "last updated" stamp claims a currency that individual rows were not brought to. Rows were updated only when touched, so the stamp makes a stale row read as current on 24 November.
- Fix that would stop it recurring: date each row (as the generated index above it does), or drop version numbers from the frozen table and link to the generated study index for current versions.

## Patterns

1. Hand copies of record answers in programme.md (Answered, Later evidence lines) are outside the correction and publish path. The 3 December reader-review round updated records, pieces and releases.md but reached the programme for some studies only (D-ref-1, 2, 3). This is the most consequential cause.
2. Present-tense status sentences inside versioned or dated documents go stale while the version or stamp stays the same (LH050 Limits and Next, README, programme line 285, the observations stamp): D-ref-6, 7, 9, 14.
3. A page's statement about its own conventions (self-dating, frozen checkpoints) is not enforced, so it misleads when one round departs from it (D-ref-4, 5).
4. Status vocabulary is defined in three places (model.js STATUS, base.njk key, glossary.md) and applied by two rules (record prose and derived badge, the 7-day Live/Provisional switch), so labels diverge (D-ref-10, 11, 12).
5. Two derivations of the "latest update" label, with a tie-break that prefers the weakest label (D-ref-13).
6. Hand-written review citations are not checked against the review note's subject (D-ref-8).
