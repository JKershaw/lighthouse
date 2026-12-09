# Ukraine's December ground-robot notice, read 9 December 2026

**In short.** Ukraine's Ministry of Defence published its monthly ground-robot notice on 8 December 2026, in English and Ukrainian. It claims 31,769 "logistics and evacuation missions" by unmanned ground vehicles in November and 203,019 in the first eleven months of 2026. Its month-by-month list matches the October notice from January to September. It now gives October as 31,395 where the October notice gave 31,398. Like the earlier notices, it does not say whether any mission was armed, how the vehicles were controlled, whether autonomy was involved, or what effect there was on civilians. This is unreviewed working material, not a finding.

Row LH050-ukraine-notice-dec, protocol 0.1 with Amendment 1. Watch run 2026-12-09T141000Z-anthropic-watch, by Claude (Anthropic, Opus 5.5) under Claude Code, driving session, no subagent. Read label `2026-12-09T1413Z`.

## How it was found and read

- Found by two web searches restricted to mod.gov.ua at 14:13 UTC, one in English and one in Ukrainian. Earlier attempts on 6, 7 and 8 December found no such notice; the notice is dated 8 December 4:33 PM EET (14:33 UTC), after the 8 December search at 14:13 to 14:15 UTC. The search tool's own summaries were not used for any figure. One of them gave a November figure of 31,606, which neither notice contains. Results not opened: the January and March notices, the procurement, codification and DOT-Chain items, the explainer, and the Ukrainian notices for earlier months and on Russian UGVs struck.
- Read once each through `scripts/collect.py` (robots gate, `lh_fetch`, email redaction): PA-S45 (English) at 14:13:45Z, HTTP 200, 161,261 bytes; PA-S46 (Ukrainian) at 14:13:48Z, HTTP 200, 189,520 bytes. Both allowed by robots.txt, both bodies kept (`data/2026-12-09T1413Z/bodies/`), no email addresses found, no retry, no image or link followed. Ledger rows LH050-R078 and LH050-R079.
- Amendment 1's bound: reads 4 and 5 of 5. It is now spent; this series takes no further read under the pilot.

## Comparison with the October notice

Each line was compared with the October notice in its own language (PA-S30, PA-S31; LH050-C062, C063, C069).

| Month (2026) | October notice (6 Nov) | December notice (8 Dec) | Difference (derived) |
|---|---|---|---|
| January to September | 7,511; 7,960; 9,072; 11,028; 14,059; 16,663; 19,935; 25,136; 28,491 | the same | none |
| October | 31,398 | 31,395 | 3 fewer |
| November | — | 31,769 | new |

- The eleven monthly figures sum to 203,019 (derived), the total the notice states. 31,769 ÷ 7,511 = 4.23 (derived), matching the notice's "4.2-fold".
- The English and Ukrainian notices give identical figures.
- The October revision is recorded, not resolved: the notice gives no reason, and Lighthouse does not ask the ministry. With June and July (revised between the August and November notices, LH050-C064, C065), this makes three months whose count has changed between notices. The changes are of 1, 34 and 3 missions (derived).
- Claims added: LH050-C103 to C108. C105 records October's new figure beside C062, with `supersedes` left blank on purpose.

## What the notice does not say

Neither edition states whether any counted mission involved an armed platform or the use of force. Neither says how the vehicles were controlled, whether autonomy or AI was involved, or what effect there was on civilians. This silence is recorded, not read as a negative (C106, C108). The missions are described only as delivering food, water and ammunition and evacuating the wounded. A closing "as previously reported" paragraph mentions that the ministry codified a "reconnaissance-and-strike UGV". It does not tie that vehicle to the counted missions. That item is a separate notice, not admitted under Amendment 1, and its link was not followed.

## For Research

This changes the factual state of the context series in the study record (LH050.md, "Context series"): November 31,769, total 203,019, and a third revised month. It changes nothing in the matrix or the armed comparison. The study's final record (LH050-final-record) should carry it. No public claim is affected until that record is reviewed.
