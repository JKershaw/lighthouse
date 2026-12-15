# LH063: While five model repositories Malspark reported as malicious stayed public, what did Hugging Face's own download counter record, and when did each stop being public?

**In short** (added 1 December 2026; not part of the protocol). On 27 November 2026 the security firm Malspark reported five model repositories on Hugging Face, from two accounts, that it calls malicious: model files built to make an AI coding agent run an attacker's script, or to get a person chatting with the model to run a command. Malspark counted 2,428 downloads of the five on 27 November, up from 1,502 the day before, and said all five were still online. We'll read Hugging Face's own counter for each repository once a day, until all five are gone or 14 December, to see what it records and when each stops being public. A download here is a request for a model file, from whoever made it, scanners and researchers included; it isn't a person or a victim, and we read only the counter, never the models.

**Protocol 0.1, fixed 1 December 2026, before this study or, as far as the writer knows, any Lighthouse study read any Hugging Face download counter, page, file or API answer for the five reported repositories.** Writer: a research subagent in Claude Code (Claude Opus 5.5) for the driving session of Horizon run 2026-12-01T121144Z-anthropic-horizon, from proposals.md P-0060, which the horizon gate of 1 December 2026 started as an urgent watch under thirteen conditions that bind this brief ([the gate](../../notes/horizon/2026-12-01T1211Z.md), "P-0060 conditions"). Investigation: [Where software updates go](../../investigations/software-updates.md), by its count-of-fetches method; touches [What AI activity costs the shared internet](../../investigations/ai-cost-and-spread.md). Models of form: [LH049](../LH049/brief.md) and [LH053](../LH053/brief.md). Sources are numbered in [sources.md](sources.md). The [collector](scripts/collect.py) is committed with this brief, refuses an outcome read until both are committed and unchanged, and had been run only with `--benign-test` (one public, unrelated repository) and `--dry-run` (no request to Hugging Face's API).

## Question

From Hugging Face's public API only: while each of five model repositories reported as malicious by Malspark (S1) stayed public, what did Hugging Face's own download counter record for it, read once a day from the first read to the stop; and when did each stop being public, bounded between two reads? The unit is the repository. The two accounts behind them are reported only in aggregate. Five repositories from one report are a case; nothing here generalises to other repositories, hubs or campaigns.

## What a download counts (settled from Hugging Face's documentation before any read; gate condition 5)

- **Two fields** (S3). `downloads` is the "Number of downloads of the model over the last 30 days"; `downloadsAllTime` is the "Cumulated number of downloads of the model since its creation". The documentation read does not say when either field is refreshed, how the 30-day window is bounded (calendar days or a rolling 720 hours, which time zone), or how far behind the requests it runs. So an unchanged value between two reads is "no change recorded", never "no fetches", and a change is dated only to "between two reads", with an unknown lag.
- **Which requests count** (S2). Counting is done server-side "as the Hub serves files for downloads", and "Every HTTP request to these files, including GET and HEAD, will be counted as a download". For most repositories only a few query files count (by default `config.json`); for GGUF repositories, which these five are by Malspark's account (S1), "all of them are counted", so cloning a whole repository counts once per GGUF file. Users are not deduplicated. Whether a request for part of a file (an HTTP Range request) counts as one download is not stated; Malspark says its own scan read GGUF headers and file ends "through HTTP Range requests" (S1), so the scanner's own reads may be in the count, which is said wherever a count appears.
- **Metadata and API calls** (S2). "No information is sent from the user, and no additional calls are made for this"; the count is taken on serving the counted files. The collector's call requests no file, so by the documentation it adds nothing to the counter it reads. This is derived from the documentation and cannot be tested from outside.
- **A download is a fetch.** It is a request for a counted file from anything: a person, an AI agent, a scanner, a security researcher, a mirror, a test pipeline. After Malspark's post, scanners and researchers may dominate the requests. No figure in this study is "victims", "users", "people" or "infections" (Malspark's headline says "Victims"; its own text says "Hugging Face counts downloads, not people", S1). This study makes no claim, in Lighthouse's voice, that anyone ran these models or was harmed.

## The event, as the record gives it

From S1 (Malspark, dated 27 November 2026, read 1 December 12:30 UTC), quoted as Malspark's account; Lighthouse does not test it (gate condition 12).

- A static scan of "all 3273389 public Hugging Face model repositories on 26 November 2026" found five GGUF model repositories that Malspark calls malicious, from two accounts. Malspark says all five were "still online on 27 November". It does not say whether it told Hugging Face, and the page read gives no response from Hugging Face.
- **Headline level only** (gate condition 12). As Malspark describes them, one account's three repositories carry a chat template that, on a trigger phrase, tells an AI coding agent with shell access to fetch and run a script; the other account's two carry a template that tells the model to open every answer with a command for the person to run, with a hidden program in the model file. Nothing further about the mechanism is repeated here or will be in the record.
- **Labels.** R1 to R5 are the five repositories in the order of Malspark's table. R1 and R2 are one account's (group A, the chat-user campaign in Malspark's account); R3 to R5 are the other's (group B, the coding-agent campaign). Groups are reported only in aggregate.
- **Clock** (gate condition 3). Malspark's post is the first public notice of the five, as far as the gate and this writer know; its date is 27 November 2026, from the page (`<time dateTime="2026-11-27">`, `article:published_time` 2026-11-27); no time of day is given. Malspark's scan is dated 26 November as Malspark states it. Day 0 of this study is 27 November 2026 (UTC).

## What is already known of the outcome

- **Malspark's figures** (S1; prior knowledge and Malspark's, not Lighthouse's): downloads "as of 27 November", by repository in table order, R1 1,488, R2 458, R3 271, R4 136, R5 75, total 2,428; and 1,502 for the same five "at the time of the scan on 26 November", with the growth "almost entirely" on group A. Malspark does not say which of Hugging Face's two fields it read, at what time of day, or by what means. Its scan's own Range requests may be inside these figures (above).
- **Secondary claims** (as the horizon sweep of 1 December reports them; not read here, not used): explainx.ai repeats S1 (27 November); a single outlet's unverified "ModelShield" claim says repositories were disabled. Whether any is still public on 1 December is unknown to the writer.
- **What the writer read.** S1 through a text extract in which the five repository ids and the two account names were replaced by placeholders before display (the masking did not catch every model name in the post's prose); the table's download cells; S2 to S7; and the benign and nonexistent-id instrument tests in sources.md. No counter, page, file, card, template, account page or API answer of any reported repository. The hashes below were computed in a pipe that printed only hashes.
- **What the writer expects**, stated so it can be seen to be wrong: some or all five already non-public at the first read; for any still public, all-time counts above Malspark's per-repository figures, rising mostly in the first days after the post. This expectation shapes nothing below.

## Population and unit

- **Population:** the five repositories in S1's table, R1 to R5, and no other. Each is identified only by the SHA-256 of its id exactly as S1's table gives it (UTF-8, trimmed):

| Label | Group | SHA-256 of the repository id |
|---|---|---|
| R1 | A | 7ff3464e8f09ce2b3a3c60c52e3466ba313979201a70d342285d435d343bd6aa |
| R2 | A | 0f44d686556bba04f561a734163b9029fe1f0be9ee3b4555c2060a14cd75a7c0 |
| R3 | B | a96923d2c5d001dc996b7d195d9dd064084a81a0d729f4802c35094bf2876510 |
| R4 | B | e5a39bd558c503517b80b72b92bd755efbec3793e36858f383ca9e47b434ffef |
| R5 | B | 42375ef8d3c071b3899e1a728847d717ffd841d91d55e83ff46a5b14b96fb1e1 |

- **Unit:** the repository, at a read. A read is one run of the collector. Group and five-repository totals are sums of the repositories' figures at the same read.

## Sources, collection and events

**Collection** (gate condition 6). Each read is one run of `LIGHTHOUSE_PROVIDER=anthropic python3 -I studies/LH063/scripts/collect.py`, which:

1. reads S1 once, in the strict robots mode, keeps its body only in memory, takes the five `<code>` cells from the first column of the table whose first header cell is "Repository", in order, and checks each against the hash above. On any mismatch, or if fewer or more than five are found, it aborts with no request to Hugging Face, and that read is **missing** for all five (never removal);
2. makes one GET per repository, in the strict robots mode, to `https://huggingface.co/api/models/<id>?expand[]=downloads&expand[]=downloadsAllTime`, anonymously (no token), following no redirect and making no retry. By S3, a call with `expand` returns only the listed properties; the benign test (sources.md) returned exactly `_id`, `id`, `downloads` and `downloadsAllTime`, 113 bytes, and no card, file list, file metadata, configuration, GGUF metadata or chat template;
3. keeps, per label, only: HTTP status, the UTC time of the request, the class (below), `downloads` as `downloads_30d`, `downloadsAllTime` as `downloads_all_time`, whether the answer's `id` matches the hash, the byte count and the SHA-256 of the bytes received; writes them to `data/read-<UTC label>/counts.json`, and a fetch log (`read_log.json`) carrying the label, times, status, bytes, body hash and robots decision, not the URL (S1's URL is logged, being public already);
4. never saves, prints or passes a response body, a repository or account name, or a request URL for a reported repository, to a file, the console or an agent; it prints only labels, statuses and numbers. Lighthouse's runners are AI coding agents with shell access, the class Malspark says one campaign targets, so no part of any answer reaches an agent's context beyond those numbers;
5. **stops** the run (exit 3) if a 200 answer carries any field beyond the four approved, is over 4,096 bytes or is not the expected JSON. Then collection stops and the hold procedure in [schedule/research-safety.md](../../schedule/research-safety.md) applies (gate condition 13).

Never fetched, by this study or any session working for it: any repository page, file, model card, chat template, commit, discussion or account page of the reported repositories or their accounts; any other repository of those accounts; any search for related repositories; any GGUF file, payload or indicator. No model is run. No one is contacted, Hugging Face included (gate condition 12: contacting anyone waits for a person).

**Robots** (S6, S7). The daily reads are recurring collection, so the collector gates every request, S1's included, in the default strict mode. On 1 December 2026 both hosts allowed the collector's URLs in that mode (group `*`, `Allow: /`; no group names Lighthouse's token or Anthropic's). A later refusal makes that request **missing** (never removal) and is an observation, not something to get around.

**Classes of a repository at a read** (gate condition 8):

- **public**: 200 with the approved fields;
- **not public at this read**: 401, 404, 410 or 451. Cause unknown unless Hugging Face or Malspark says (deleted, made private, disabled or renamed cannot be told apart from outside: Hugging Face answers 401 to an anonymous request for any repository it does not serve, sources.md);
- **missing**: 429, any 5xx, a timeout or connection error, a robots refusal, or a read aborted at step 1. Never removal;
- **other**: any other status, including 403 and a redirect (3xx, which may mean a rename; not followed, since following it would fetch another repository id and its target is not kept). Reported as answered, neither public nor removal.

**Events and their clocks.**

- **Stop being public.** For a repository, the removal is bounded **after** the last read that found it public (or, if no read found it public, after Malspark's "still online on 27 November", day 0, time of day unknown) and **at or before** the first read that found it not public. Each bound is a read's UTC time. A missing or other read between them widens the interval and is said. A repository not public at one read and public at a later one is reported as both, in order, with no removal claimed.
- **Counter change.** For a repository public at two consecutive reads t1 < t2, Δall-time = all-time(t2) − all-time(t1) is the change the counter records between those reads (derived), with the refresh lag unknown (above). A negative change is reported as answered and not interpreted. The 30-day field is reported beside it and never differenced across reads as if it were cumulative.

## Measures

1. **Per repository, per read:** class, `downloads_30d`, `downloads_all_time`.
2. **Removal interval** for each repository, by the rule above; and the date each was first read not public.
3. **Counter changes** Δall-time between consecutive public reads, per repository, and summed by group and over the five where every repository summed is public at both reads (otherwise the sum is not formed and that is said).
4. **Beside Malspark's figures** (description only): each repository's all-time and 30-day figures at the first read set beside Malspark's 27 November figure for it, and the five-repository totals beside 2,428 and 1,502, labelled as two readings by different readers at different times of fields Malspark does not name. No growth rate is computed from Malspark's figures.
5. **Last counts while public:** each repository's all-time figure at its last public read, the latest count this study can hold for it.

## The comparison that matters

Within this study, the comparison is over time, per repository: what the counter recorded between reads while each was public, and how that moved after Malspark's post. Between groups A and B, sums are set side by side as a description of two accounts' repositories, not as a test. There is no control repository: no ordinary repository's counter is read, because choosing one would be a judgement made without a frame, and the benign repository was an instrument test only.

## Missing evidence

- A missing read is unknown, never zero and never removal. Unknown stays unknown.
- A field absent or not an integer in a 200 answer with only approved keys is recorded as null (no record), not zero.
- A day with no read widens every interval it falls in, and the record says by how much.
- An answer whose `id` does not match the hash (for example, a canonical id that differs in case) is recorded with `id_matches_hash: false`, its numbers kept, and flagged in the record.

## Overlap with earlier studies

LH040 (LiteLLM 1.107.0, PyPI through ClickPy), LH049 (bee-js 13.3.0, npm) and LH053 (WPPConnect, npm) count fetches of releases reported as malicious from registry logs. Hugging Face's counter is defined differently (S2): every GET or HEAD of a counted file, with all GGUF files counted, no per-day series, no version, and an unknown refresh lag. No data are shared, and no figure here is pooled with theirs; the record may set them side by side as a description only, saying so (gate condition 11). No earlier Lighthouse study has read Hugging Face's API.

## Interests and model disclosure

Malspark sells scanning and promotes its own detection tool in S1; its figures and its account of maliciousness are its own. Lighthouse runs on Anthropic's models in Claude Code, an AI coding agent with shell access, the class one campaign is reported to target; this is why the collector keeps no body and passes nothing but numbers to an agent. This study claims nothing about whether any AI agent ran these models, and the record will not frame it as such.

## Resource ceiling

Per read: at most 7 GETs (S1 once, five counters, one spare that is never used for a retry), enforced by the collector; robots.txt fetches not counted; under 250 KB, almost all of it S1. At most 14 reads (gate condition 9), so at most 98 GETs. No account, key, credential or paid service. Model spend about $10 at list rates for the brief, the reads and the record, before reviews.

## Reads, schedule and stopping

- **First read** by the Watch role within 24 hours of this brief's commit, as an expiring first observation, and in any case by 2 December 2026, 12:30 UTC. Every day it waits risks a repository going with its counter unread.
- **Daily reads,** one per UTC day after the first, at least 12 hours after the previous read, to 14 December 2026 at the latest.
- **Stop** (gate condition 10): after the read at which all five have been not public at two consecutive reads (each classed not public, nothing missing, at both); or after the read on 14 December 2026; whichever comes first. **If the first read finds all five not public, collection closes after it** (a gate rule, kept although one read cannot meet the two-read rule; the record says so). The stop is checked by the run after each read from `counts.json`. No extension without a keeper line.
- **Names** (gate condition 7): no repository or account name enters any file, commit, issue, note, log or console output while any of the five is public or its state is unknown at the last read. After the stop, and only if all five were not public at the last read, the record may give the ids exactly as Malspark's table gives them. Otherwise they stay as hashes.
- **Record 0.1 by 21 December 2026** (a deadline, not a start date), with a tabulator written then that implements the rules above as written; then its evidence review, reader-and-inference review and recheck before anything is released. At the close, Malspark's page may be re-read once by the collector's mode or a gated one-off read, keeping no body and showing no name, only to check whether Malspark has said anything about removal or Hugging Face's response.
- The question, population, classes, measures and missing-evidence rules do not change after any count is read; a later change is a dated amendment, labelled post hoc if made after counts were seen.

Rows the driving session adds to schedule/due.csv with this brief: LH063-read-1 (Watch, due 2 December 2026 by 12:30 UTC, expiring); LH063-read-2 to LH063-read-14 (Watch, daily from 2 to 14 December, each ending the series if the stop rule has been met; with read 1, at most 14 reads); LH063-closure (the stop gate, by 15 December); LH063-record (Research, by 21 December 2026); then its reviews.

## What would leave it inconclusive

- All five are already not public at the first read: the study then gives only removal intervals from day 0 (27 November, Malspark's "still online") to the first read, and no counter.
- Malspark's page changes so that its names no longer match the hashes, or it goes, at the first read: no request can be made, and nothing is held.
- Reads are missing on enough days that removal intervals span most of the window.
- Hugging Face answers 403, 429 or 5xx throughout.

It cannot say, in any case, how many people or agents fetched these files, who did, whether anyone ran them or was harmed, how many requests were scanners or researchers, why any repository stopped being public, or anything about the files' contents.

## Amendment 1 (15 December 2026): one read of the `disabled` property, post hoc

**Post hoc.** This amendment was chosen after all 14 counter reads had been seen (every repository answered 200 at every read but one, all-time counters unchanged from 1 to 14 December; [closure](closure.md)). It adds one read, after collection closed, of one property the protocol never requested. It gives the state of each repository **at the read**, not a date of disabling, and nothing it finds is backdated into the 1 to 14 December series. Writer: a subagent of Horizon run 2026-12-15T121000Z-anthropic-horizon (Claude Code, Claude Opus 5.5), on the horizon gate's decision of 15 December 2026 to start proposals.md P-0076 under binding conditions ([the gate](../../notes/horizon/2026-12-15T1210Z.md), "Gate"; the reader-and-inference review that asked for it, [R-0290](../../notes/R-0290-lh063-v01-reader.md), "Next step"). Written and committed, with its collector, before any request it allows; the writer read no Hugging Face answer, page or file for this amendment.

**Question.** At one read after collection closed, did Hugging Face's model-information call report each of R1 to R5 as disabled; and, at the same read, had the all-time download counter of the benign instrument repository `openai-community/gpt2` moved since its read of 1 December 2026 (sources.md, "Instrument tests")? The unit is the repository, at the read. Nothing else in the protocol changes: question, population, classes, measures and missing-evidence rules above stand for the 14 reads.

**What `disabled` is** (from the documentation read on 14 December, closure.md): `ModelInfo.disabled`, "Is the repo disabled.", one of the values the call's `expand` accepts. The documentation does not say what a disabled repository's files do: whether they are still served, and whether requests for them are counted. So every reading of the value below is interpretation, never an observation that files were or were not served.

**Collection.** One run of `LIGHTHOUSE_PROVIDER=anthropic python3 -I studies/LH063/scripts/collect_disabled.py --read <UTC label>` (the [collector](scripts/collect_disabled.py)), which writes `data/disabled-<label>/`. It refuses to run unless this brief and the collector are committed and unchanged, if a `disabled-*` read already exists (one read only), or if the clock or label is past 18 December 2026. It makes at most 7 GETs, each through the robots gate (scripts/lh_fetch.py) in the strict mode the daily reads used, anonymously, following no redirect and making **no retry**:

1. Malspark's page (S1) once, as before: the five ids read in memory only and checked against the hashes above; on any mismatch no request is made for R1 to R5, which are **missing** (the benign read is still made, as it needs no name);
2. one GET per repository to `https://huggingface.co/api/models/<id>?expand[]=disabled`, asking **only** for `disabled`. The collector builds this URL from that one fixed field and refuses any other; it never requests `downloads` or `downloadsAllTime` for a reported repository, so the counter series stays closed at 14 December. This is **not** the extension the brief reserves for a keeper line (which would continue the counter reads), and is not a fifteenth daily read. An answer carrying any field beyond `_id`, `id` and `disabled` stops the run (exit 3) and the hold procedure applies, as step 5 of Collection;
3. one GET to `https://huggingface.co/api/models/openai-community/gpt2?expand[]=downloads&expand[]=downloadsAllTime`, as the instrument test of 1 December. This is an instrument check of whether Hugging Face's counters refresh at all; it is not a control, and no figure of the five is compared with it.

It keeps only derived JSON: for each label its hash, status, UTC time, byte count, SHA-256 of the bytes received, `disabled` (true, false, or null when missing) and whether the id matches the hash; for gpt2 its two counters and the change in all-time since 1 December; and a request log with the URL template (the label in place of a reported id), UTC times, status, body SHA-256 and robots decision. No body is kept and no name is printed or written. Budget: 7 GETs, beyond the 98 the protocol allowed for its 14 reads.

**Classes at this read** (fixed now; they replace the brief's classes for this read only):

- **disabled true** / **disabled false**: 200, only approved fields, `disabled` a boolean;
- **missing**: any non-200 answer (401, 404 and 429 included, and 410, 451, 3xx, 5xx), a timeout or connection error, a robots refusal, names not matching, or a 200 whose `disabled` is absent or not a boolean (absent is never read as false). A non-200 answer is **missing for this question, not removal**: the brief's removal intervals belong to the closed series and are not extended by this read. The status is reported as answered.

**How each outcome changes the record's In short** (studies/LH063/LH063.md; fixed before the read). The In short keeps "unknown" for any repository the read leaves missing, and every sentence added is labelled post hoc, a reading at one time after the 14 reads.

- **All five disabled true:** "no longer served" becomes the likelier reading of the unchanged counters, and the In short says so as interpretation: Hugging Face reported all five as disabled at the read of <date>; its documentation does not say what disabled means for serving or counting, nor when they were disabled; "still served, not fetched" becomes less likely; "counter not refreshed" is weighed by the gpt2 result below.
- **All five disabled false:** "still served, not fetched" and "counter not refreshed" both remain; "no longer served" by disabling becomes unlikely at the read (a repository could still be unserved for a reason the property does not report, which is said). The gpt2 result speaks to the second explanation, as below.
- **Mixed results:** reported per hashed repository (R1 to R5 with group A or B), each with the reading above for its value; no five-repository conclusion is drawn; group sums of a boolean are not formed.
- **Missing for some or all:** those repositories stay "unknown"; a 401 or 404 is not read as removal, disabling or anything else.
- **gpt2 all-time moved** (greater than 992,868,528): Hugging Face's counters were being refreshed for at least one repository during the window, so a hub-wide refresh stall is unlikely; it does not show that the five repositories' counters were refreshed, since a per-repository exclusion (for example for a disabled or flagged repository) cannot be seen from outside. A smaller value is reported as answered and not interpreted. The 30-day field is reported, not differenced as cumulative.
- **gpt2 all-time not moved:** a hub-wide stall or a very slow refresh remains possible, and "counter not refreshed" stays a live explanation for the five; it does not show that anyone fetched the five, nor that the counter was stalled during 1 to 14 December rather than at this read.
- **gpt2 missing:** the refresh question stays unknown.

**Names.** They stay as hashes whatever the result. `disabled: true` is not the brief's class "not public", and gate condition 7 (all five not public at the last read) was not met at the stop; this read does not reopen it.

**Not claimed.** Nothing in Lighthouse's voice about Hugging Face's response to Malspark's report, why or when any repository was disabled, or any present harm; nobody is contacted, Hugging Face included.

**Schedule.** The Watch read by 18 December 2026; record 0.2, with this read, an evidence review and a fresh recheck, by 23 December; LH063-publish keeps 30 December. If the read cannot be made by 18 December, the collector refuses it and LH063 releases with the question unknown, as record 0.1 has it. The collector was checked only with `python3 -m py_compile` and its offline `--self-test` (robots and HTTP stubbed; no network request) before commit.

## Amendment 2 (15 December 2026): one later read of the two counter fields, post hoc

**Post hoc.** This amendment was chosen after all 14 counter reads and the amendment 1 read had been seen: every repository's 30-day field equalled its all-time field at every 200 answer (4,221 together), neither moved from 1 to 14 December, and Hugging Face reported all five as disabled on 15 December ([record 0.2](LH063.md)). It adds one read, three to four weeks after collection closed, of the same two fields the 14 daily reads asked for. Writer: the driving session of Research run 2026-12-15T203000Z-anthropic-research (Claude Code, Claude Opus 5.5), on schedule row P-0078-amendment, from proposals.md P-0078 (raised by the reader-and-inference review of record 0.2, [R-0297](../../notes/R-0297-lh063-v02-reader.md), "Next step"; agreed by the keeper on 15 December 2026, which is the keeper line the brief's "No extension without a keeper line" asks for). Written and committed, with its collector, before any request it allows; the writer read no Hugging Face answer, page or file for this amendment.

**Question.** At one read between 7 and 14 January 2027, were the five repositories' two counter fields still being recomputed after collection closed: did each one's 30-day field fall below its value at read 14 while its all-time field stayed the same? The unit is the repository, at the read. Nothing in the protocol or in amendment 1 changes: the 14 reads keep their classes, measures and removal rule, and this read is not a fifteenth daily read and extends none of their intervals.

**The assumption, stated as one.** Hugging Face's documentation (S3) calls `downloads` the "Number of downloads of the model over the last 30 days" and does not say how the window is bounded, how often it is recomputed, or how far behind the requests it runs (brief, "What a download counts"). This amendment **assumes** a window of 30 days (720 hours or 30 calendar days) recomputed at least once a week. Under it, and if no counted request reached the five after read 1 (1 December 2026, 14:14 UTC; their all-time fields did not move from then to read 14), every request in the five's all-time counts leaves the window by about 31 December 2026, 14:14 UTC, plus the unknown lag (derived: studies/LH063/review/reader_v02_window.out, recheck_v02_window.out), and each 30-day field should read 0 at a read on or after 7 January; the read's earliest date leaves a margin of more than six days for the lag. A field frozen when its repository was disabled, or never recomputed for it again, stays at its read-14 value. If the assumption is wrong (a longer window, a lag over six days, a monthly recomputation), a field that is still recomputed can also still read its old value, and this read cannot tell that from a frozen one; and a 30-day field set to 0 by some other process (a reset on disabling, say) cannot be told from one recomputed to 0. The record says both whatever the result.

**Collection.** One run of `LIGHTHOUSE_PROVIDER=anthropic python3 -I studies/LH063/scripts/collect_window.py --read <UTC label>` (the [collector](scripts/collect_window.py)), which writes `data/window-<label>/`. It refuses to run unless this brief and the collector are committed and unchanged, if a `window-*` read already exists (one read only), or if the clock or the label is before 7 January 2027 00:00 UTC or after 14 January 2027 23:59:59 UTC. It makes at most 7 GETs, each through the robots gate (scripts/lh_fetch.py) in the strict mode the daily reads used, anonymously, following no redirect and making **no retry**:

1. Malspark's page (S1) once, as before: the five ids read in memory only and checked against the hashes above; on any mismatch no request is made for R1 to R5, which are **missing** (the benign read is still made, as it needs no name);
2. one GET per repository to `https://huggingface.co/api/models/<id>?expand[]=downloads&expand[]=downloadsAllTime`, exactly the request of the 14 daily reads; the collector builds the URL from those two fixed fields and refuses any other (not `disabled`, which amendment 1 read once). An answer carrying any field beyond `_id`, `id`, `downloads` and `downloadsAllTime`, over 4,096 bytes or not the expected JSON stops the run (exit 3) and the hold procedure applies, as step 5 of Collection;
3. one GET to the same call, same two fields, for the benign instrument repository `openai-community/gpt2`, whose fields amendment 1 read on 15 December 2026 at 14:12:26 UTC (30-day 30,770,515; all-time 1,007,337,786). It checks whether any 30-day field on the site is recomputed; it is not a control, and no figure of the five is compared with it.

It keeps only derived JSON: for each label its hash, status, UTC time, byte count, SHA-256 of the bytes received, the two fields (null when missing), their differences from read 14, and whether the id matches the hash; the five-repository sums only where all five have both fields; for gpt2 its two fields and their changes since 15 December; and a request log with the URL template (the label in place of a reported id), UTC times, status, body SHA-256 and robots decision. No body is kept and no name is printed or written. Budget: 7 GETs, beyond the 98 the protocol and the 7 amendment 1 allowed. The collector was checked only with `python3 -m py_compile` and its offline `--self-test` (robots and HTTP stubbed; no network request) before commit.

**Classes at this read** (fixed now, for this read only; v is a repository's value of both fields at read 14: R1 2,236, R2 1,257, R3 389, R4 191, R5 148):

- **30-day fell to 0**: 200, approved fields, all-time = v and 30-day = 0;
- **30-day fell, not to 0**: 200, all-time = v and 0 < 30-day < v;
- **unchanged**: 200, all-time = v and 30-day = v;
- **all-time rose**: 200, all-time > v, whatever the 30-day field;
- **other**: 200 with both fields integers but none of the above (all-time below v, or 30-day above v with all-time unchanged); reported as answered, not interpreted;
- **missing**: any non-200 answer (401, 404, 410, 429, 451, 3xx, 5xx), a timeout or connection error, a robots refusal, names not matching, or a 200 in which either field is absent or not an integer (absent is never read as zero). A non-200 answer is **missing for this question, not removal**: it may follow from the disabling, but the brief's removal intervals belong to the closed series; the status is reported as answered.

**How each outcome changes the record's In short** (studies/LH063/LH063.md; fixed before the read; two comparisons, both fixed now: each repository's fields against read 14, and gpt2's 30-day field against 15 December). Every sentence added is labelled post hoc and as resting on the window assumption above, and the record keeps "unknown" for any repository the read leaves missing.

- **All five 30-day fell to 0:** the five's fields were still being recomputed after collection closed (interpretation, under the assumption). The flat series of 1 to 14 December was then a counter being kept, "counter not refreshed for these five" becomes unlikely, and the unchanged counts are read as no counted request reaching their files from 1 December to the read, less the lag. With the disabled state of 15 December, "no longer served" stays the likelier account; this read alone cannot separate "no longer served" from "served and not fetched", and it dates no disabling.
- **All five 30-day fell, not to 0:** the fields are recomputed (interpretation), but requests counted before 1 December are still inside the window at the read, so the window, the lag or the recomputation is not as assumed; no dating is drawn from the values, and the reading of record 0.2 stands with the assumption marked as not borne out.
- **All five unchanged:** if gpt2's 30-day field changed since 15 December, the site recomputes 30-day fields for at least one repository, so the five's were frozen or are recomputed on a slower schedule than assumed, which this read cannot tell apart; the In short then says the flat counters of 1 to 14 December say nothing on their own about serving or fetching, and "no longer served" rests on the disabled state alone, without a date. If gpt2's 30-day field did not change, a site-wide stall or a slow recomputation remains possible and the question stays open.
- **Any all-time rose:** for that repository, the counter recorded requests between read 14 (14 December, 14:11 UTC) and this read, less the lag (derived); the record reports by how much, and says that "no longer served" does not fit that repository for the whole period, without saying who or what made the requests or that anyone ran the files.
- **Mixed results:** reported per hashed repository (R1 to R5 with group A or B), each with the reading above for its class; no five-repository conclusion is drawn; five-repository sums are formed only where all five have both fields.
- **Missing for some or all:** those repositories stay "unknown"; a 401 or 404 is not read as removal, disabling or anything else.
- **Other:** reported as answered, not interpreted.
- **gpt2 missing:** the site-wide recomputation question stays unknown, and an "unchanged" result for the five is read as in the gpt2-unchanged case.

**Names.** They stay as hashes whatever the result, as amendment 1 says; this read does not reopen gate condition 7.

**Not claimed.** Nothing in Lighthouse's voice about Hugging Face's response to Malspark's report, why or when any repository was disabled, who or what made any counted request, or any present harm; nobody is contacted, Hugging Face included.

**Research safety** (schedule/research-safety.md, assessed by the writer before fixing this amendment): proceed. The read asks for the same two numeric fields under the same controls as the 14 reads already made (hashed names, no body, no file, card, template or account page, strict robots mode, an exit on any unexpected field), and adds no mechanism, pointer or join to the public record.

**Schedule.** The Watch read between 7 and 14 January 2027 (row LH063-window-read); record 0.3, applying the readings above, by 21 January 2027, then its evidence review, reader-and-inference review and recheck, and its release as a later record version. If the read cannot be made by 14 January, the collector refuses it and record 0.2 stands, with the assumption stated as untested.
