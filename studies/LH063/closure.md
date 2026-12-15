# LH063 collection closure, 14 December 2026

**In short.** LH063's collection is closed: the brief's stop rule was met by the read of 14 December 2026, the fixed last day. All 14 scheduled reads were made. At every read each repository either answered 200 to the counter call or, at one read, was missing; none was ever classed not public. The names therefore stay as hashes in the record (gate condition 7). Hugging Face's documentation, read again today, shows that the model-information call can return a `disabled` property, so an answer of 200 does not by itself show a repository was being served; the collector never requested that property. The record says "answered 200 to the counter call", not "public with no new fetches".

Written by the driving session of Research run 2026-12-14T151000Z-anthropic-research (Claude Code, Opus 5.5 as reported by the harness), row LH063-closure, at 15:13 UTC on 14 December 2026, from the retained files only, plus the documentation read below. No counter, page or file of any reported repository was read for this note.

## Stop rule (brief, "Reads, schedule and stopping")

The rule: stop after the read at which all five have been not public at two consecutive reads, or after the read on 14 December 2026, whichever comes first. Observation, from `studies/LH063/data/read-*/counts.json`:

| Read | Label | R1 | R2 | R3 | R4 | R5 |
|---|---|---|---|---|---|---|
| 1 to 7 | 2026-12-01T141454Z to 2026-12-07T141136Z | 200 | 200 | 200 | 200 | 200 |
| 8 | 2026-12-08T141112Z | 429 (missing) | 429 (missing) | 200 | 200 | 429 (missing) |
| 9 to 14 | 2026-12-09T141114Z to 2026-12-14T141123Z | 200 | 200 | 200 | 200 | 200 |

The two-read rule was never met; the read of 14 December (read 14, `read-2026-12-14T141123Z`, LH063-read-14 done by Watch run 2026-12-14T141000Z-anthropic-watch) is retained, so the date limb is met and collection is closed. No read remains open, so none is cancelled.

## Gaps

- **Read 8 (8 December):** R1, R2 and R5 answered 429 and are **missing** for that read (not removal, not zero). R3 and R4 answered 200. Every interval and counter change spanning read 8 for R1, R2 and R5 runs from read 7 to read 9 (about 48 hours), and the record says so.
- **No other missing, other or not-public reading** at any read, and no read was skipped. Every read made at most 7 GETs.
- **What the counter showed** (observation, for the record writer to tabulate): at every 200 answer the all-time counters were R1 2,236, R2 1,257, R3 389, R4 191 and R5 148, unchanged from read 1 to read 14. Under the brief, an unchanged value is "no change recorded", never "no fetches".
- **Not read:** any property of the five beyond `downloads` and `downloadsAllTime`, including `disabled`; any page, file or account. Malspark's page was read by the collector at each run for the names only; the optional close-out re-read the brief permits is left to the record row, which may make it once, keeping no body and showing no name.

## The handover of 4 December (L-0250): can the counter call answer 200 for a disabled repository?

Secondary search summaries reported by the horizon sweep of 4 December say the five were disabled by 28 November; this study did not read them and does not use them. The question handed over was whether Hugging Face's documentation allows a 200 answer to the collector's restricted call for a disabled repository, reading nothing more.

Read for this purpose (one-off, targeted reads through scripts/lh_fetch.py with provider `anthropic`, all allowed by group `*`; bodies held in the session scratchpad for reading only, not kept):

| Source | URL | Read (UTC) | Status, bytes, SHA-256 |
|---|---|---|---|
| S3 again: `huggingface_hub` reference, "HfApi" | https://huggingface.co/docs/huggingface_hub/package_reference/hf_api | 2026-12-14 15:12:00 | 200, 3,569,753, 9acdf4cb805ce0c92aa25ef84e36633c39e24abe554b0c0164b1b60a10c8b8a4 |
| Hub documentation, "Moderation" | https://huggingface.co/docs/hub/moderation | 2026-12-14 15:12:02 | 200, 197,887, 3fb1bc3868b4e2b717442a7b4e99e2770809b3c45caaec7468a108fb25de78db |
| S4 again: "Hub API Endpoints" | https://huggingface.co/docs/hub/api | 2026-12-14 15:12:02 | 200, 191,978, 167a37c6e64686613c67d1b8c0d42691292dd7b8d79bd7d4637b358acd126673 |

What they say (observation): the HfApi reference describes `ModelInfo.disabled` as "Is the repo disabled." and lists `"disabled"` among the values `model_info`'s `expand` parameter accepts, beside `"downloads"` and `"downloadsAllTime"`. Neither the reference, the Moderation page (which describes reporting a repository, not what happens to it) nor the API page says what HTTP status an anonymous call answers for a disabled repository, or whether a disabled repository's files are still served and counted.

What follows (interpretation): a property that says whether a repository is disabled, returned by the same call the collector made, implies that call can answer for a disabled repository; so the documentation does not exclude a 200 answer for a disabled repository, and it suggests one is possible. It does not establish that these five were disabled, or that they were served. The collector's class "public" therefore means **"answered 200 to the counter call"**, and the record uses that wording; it may not say the five stayed public or available. An unchanged counter is consistent both with no counted requests reaching served files and with files no longer being served; the documentation read cannot tell these apart, and the record says so. Whether the five were disabled is unknown to this study.

This reading was made after the counts were seen, and is labelled post hoc wherever the record uses it.

## Names (gate condition 7)

No repository answered not public at the last read (all five answered 200 at read 14), so the condition for giving names is not met. The ids stay as hashes in the record and everywhere else.

## Left for the record and for later

- LH063-record (by 21 December) writes record 0.1 from these files, with this closure's gaps and wording.
- Not taken here, and not part of this brief: one read of the `disabled` property for the five would answer the question above, but it would add a field the collector refuses by design, after outcomes were seen. It goes to proposals.md as a question for the next sweep, not as work.
