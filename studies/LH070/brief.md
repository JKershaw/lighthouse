# LH070: When PyPI's public download log holds a row for a file, was the file delivered, and can such a row appear after the project was removed or quarantined?

**In short** (added 22 December 2026; not part of the protocol). Three of our studies report downloads of Python packages logged after the packages had been pulled for carrying malicious code. We never established what such a log line means: a file handed over, or only somebody asking for one. This short check reads the public code and documentation behind the log, from the servers that write it to the copy we count from, and says what each step records. It looks at no package and counts nothing. If the documents don't settle it, the answer is "not established".

**Protocol 0.1, fixed 22 December 2026, before any read under it.** Writer: the Research run 2026-12-22T151000Z-anthropic-research, in Claude Code on Claude Opus 5.6 (row P-0079-brief), under the eight conditions of the horizon gate of 22 December 2026 ([proposals.md, P-0079](../../proposals.md); [the gate](../../notes/horizon/2026-12-22T1210Z.md#gate)). Kind: a bounded repair of method. Investigation: [Where software updates go](../../investigations/software-updates.md).

## Questions

A **row** is a row of PyPI's public `file_downloads` table, which ClickPy copies. For a row with a project name:

1. **Q1.** Does it record a delivered file, or any request for one?
2. **Q2.** Which response statuses can produce one?
3. **Q3.** What happens after removal or quarantine: can a request for a file of such a project still produce a row, and would that row mean a file was served? Four cases, answered apart: a project or release deleted by its owner; one removed by PyPI's administrators as malware; a quarantined project; a quarantined release.

## What the writer already knows

- From copies LH013 keeps ([parser](../LH013/data/docs/linehaul_parser.py.txt), read 2 November; [loader](../LH013/data/installer-brief-docs/linehaul_main.py.txt), 10 November), reread today: linehaul turns the content network's log lines into rows. A newer line format carries method, status, bytes served and range; an older one carries none of them. The parser accepts any three-digit status and any method and filters on neither; it drops only lines it can't parse and user agents it ignores. The loader sets BigQuery to ignore fields its table lacks, so a status can be parsed and still not reach the table. Which requests are logged is decided before linehaul, in the network's configuration, which no Lighthouse study has read (LH013 tried one path on 10 November: 404).
- The packaging guide LH013 keeps (10 November) says linehaul writes an entry "for each download", and describes links to a file still being formed after a project or release "has been deleted from PyPI". ClickPy's README says every download "produces a row".
- LH040's source L10: a quarantined release is left out of the index interfaces. LH056's source E1: StepSecurity says it fetched quarantined files from PyPI's file host.
- The writer, a language model, recalls without a source that the network's configuration limits logging by path and perhaps by status. That recollection decides nothing; only what is read counts.
- So the writer expects Q1 and Q2 to be answerable from configuration, and Q3 only in part. The affected studies' counts are known and can't change here.

## Sources and reads

At most **ten** one-off reads, robots gate first, each logged with its UTC time in sources.md and, for code, the commit and its date. A shallow or bounded git read of one public repository counts as one read, and every file opened in it is listed. No code from it is run, and it is held outside this repository.

1. `pypi/infra`: the file host's content-network configuration, with the history of the logging lines since 1 September 2026 where a bounded fetch gives it.
2. `pypi/linehaul-cloud-function`: whether parser, loader and any table schema differ from LH013's copies.
3. `pypi/warehouse`, PyPI's own code and documentation: what deletion, malware removal and quarantine do to the index entry and to the stored file.
4. `ClickHouse/clickpy`: what its import keeps or drops.
5. PyPI's blog post introducing quarantine.
6. The Python enhancement proposal on limiting deletions from PyPI, if it says what happens to files.
7. Up to four more, only for a page or file one of these names as answering a question above.

No ClickPy or BigQuery query, no count, no package page, index page or file request, and no search for any affected package. Retained: short quoted lines with file, line and commit, and hashes of the files read; no whole file.

## How each answer is classed

Every answer has two parts, kept apart: **what the code or configuration permits** at the commit read, and **what production did** in the affected studies' windows (17 March to 16 December 2026). Published configuration is not proof of what was deployed. The second part is "established" only with a statement by the operator covering the time, "supported" where the repository's history shows the relevant lines unchanged through a window and says the configuration is applied from it, and otherwise "not established".

- **Q1, delivered file:** logging is limited to successful file responses. **Any request:** it is not. **Between:** some non-delivering answers are logged (a check with no body, a not-modified answer, part of a file); they are listed. Even a "delivered file" row means the network answered with file content, not that the client received all of it, installed it or ran it.
- **Q2:** the statuses the condition admits, or "not established".
- **Q3, each case:** whether the index still lists the file; whether the stored file is still served; and so whether a row can appear and what it would mean. Each is "stated by documentation", "follows from code read" or "not established". A missing statement is "not established", never "no".

## What it could change

[LH040](../LH040/LH040.md) (1,502 fetches of LiteLLM 1.107.0 after it was pulled; and its calibration on the March versions), [LH056](../LH056/LH056.md) (237 fetches of two quarantined versions on ten later days) and [LH066](../LH066/LH066.md) (four packages reported removed). All three say whether a logged fetch was served a file isn't known. Fixed now:

- **Q1 "delivered file", at least supported for the window:** the record proposes, for each study, a dated "Later evidence" line saying a row means the network answered with file content.
- **Q1 "any request" or "between":** the same, saying what else a row can be.
- **Not established for the window:** one line saying this check looked and could not establish it.

No count, date, rank or reading of those studies changes. The record drafts the lines; they are made only as those studies' own corrections, after this record's reviews and recheck (row LH070-apply).

## Safety, resources and end

Assessment: proceed, as the gate said. The record says whether documents describe a removed file as still served, but never how to find or fetch one, and names no address pattern. Nobody is contacted. No claim about PyPI's security or present harm.

Ceiling: about $15 at list rates, reviews included. Reads end at the tenth or on 8 January 2027, whichever is first; the record is due the same day, and the study ends with LH070-apply by 22 January 2027. No interim checkpoint: collection takes under two weeks. It is inconclusive for a question if the configuration can't be read, or doesn't show the logging condition. Later changes are dated amendments.

## Amendment 1, 22 December 2026, 15:16 UTC (post hoc: written after reads 1 to 5)

The reads answered more than was asked. PyPI's own post of 31 August 2026 says its download log also counted requests for metadata files until 24 August 2026, and that counts across that date "will not line up". Several earlier studies counted rows from before it. This amendment adds, without a new read:

- **The record reports the change of 24 August 2026** beside Q1, as the operator's statement and the configuration's history, and lists the studies and pieces whose counted days fall before it.
- **An offline check on counts already kept** ([scripts/check_retained.py](scripts/check_retained.py)): whether the step shows in the ClickPy daily totals LH011 kept, and whether LH056's comparison bounds rest on its two comparison releases from before the date. Descriptions only, two comparisons, both chosen after the post was read. "It counts nothing" in the opening is no longer strictly true: it makes no new count, and re-sums old ones.
- **Drafted notices** for the affected released pieces and records, reviewed with this record and made by row LH070-apply. How far the change moves any share is not measured here; that needs its own brief (proposals.md, P-0081).

The three questions, their classes and the ten-read limit do not change.
