# R-0342: reader-and-inference review of LH072

## What a reader would believe, written before reading the record

**Principal finding.** Python's download log had been counting small metadata requests along with packages. Counted properly, most new versions of 23 of 37 leading libraries, not 26, were half of the downloads within two days. That is still most of these libraries, though perhaps not of a different set. The old figures were a little too high, by about six points, and the general picture (a quick jump, then older versions persisting) survives.

**Observed.** 28 libraries counted again, nine carried over; requests at 49 and pandas at 22 on 12 May; litellm reversed, with 15 of 46 at half where there had been none; the four security fixes lower, with PHP's order beside them unchanged.

**Explained.** The six points are the metadata requests: they went to new versions more than package fetches did. Nobody says why litellm goes the other way.

**Caused.** Nothing outright. A reader would infer that installers looking at new versions inflated them, and that the nine libraries not counted again were safe to leave.

**Limits a reader would notice.** Month-on shares, build-server shares, the lower rankings and `mcp` aren't recounted. Six of the libraries said to have none at half haven't been reread, so the "eleven" is open. A download is a fetch, not an installation. The interval is wide. Whether fewer pass further down is no longer established. The bodies still give 26, 55, 28 and "eleven", so a reader who skips the notices keeps them.

## What the round establishes

The measurement answers its question: on package files 23 of 37 libraries pass, not 26, with nine carried over, and PHP's order beside the four fixes holds on days 1, 14 and 30. The texts give those figures correctly and offer no cause for the six-point fall. What a reader believes matches the evidence on the main count. It goes wrong at the edges of half: two texts still lead with single releases as cases of "half within two days" that the recount either contradicts or puts in serious doubt, and one new figure is wrong.

My checks are [code](../studies/LH072/review/reader_checks.py) and [output](../studies/LH072/review/reader_checks.txt), offline, from retained files. The readings by band of share are post hoc and describe; they test nothing.

## Material claim problems

1. **A wrong figure for `mcp`, which makes its place at half look safer than it is.**
   - Passage: articles/what-a-download-shows.md and its short form, notice of 25 December: "Its share the day after release was 48 per cent of all requests, and 54 the day after that, so its place either side of half is in doubt". Also proposals.md, L-0351: "whose title rests on 48 and 54 per cent".
   - Evidence: LH005.md's daily table and its data/clickpy_mcp_daily_by_version_window.csv give 48.1 per cent on 3 April and 51.0 on 4 April. The 54.0 is 8 April. The piece's own body says "the day after 51".
   - Proposed: "Its share was 48 per cent of all requests the day after release and 51 the day after that. A fall of about six points would put it below half on both days, so whether it reached half within two days is in doubt". L-0351: "48 and 51 per cent".

2. **Titles and summaries still state `mcp`'s half as a finding.**
   - Passages: the title of articles/what-a-download-shows.md, "A new release was half of a library's downloads within two days"; its short form's summary, "A new release reached half of a widely used library's downloads within two days"; the summary of articles/where-software-updates-go.md, "A new version of a widely used library reached half its downloads within two days". Each summary adds only that the downloads "haven't been recounted".
   - Evidence: of the 27 release-days LH072 read, litellm aside, whose share of all requests was 46 to 52 per cent, none was at half on package files (five libraries; post hoc). `mcp` sat at 48 and 51. It could behave like litellm, so this is doubt, not a refutation.
   - Proposed title: "A new release was half of a library's logged requests within two days, but the log can't say where it was installed or whether anyone ran it" (the short form carries the same title). Proposed summaries: replace "downloads" with "logged requests" in the quoted clause, and end "..., and whether it was half of the downloads alone is in doubt: this library hasn't been recounted without them."

3. **The release that opens Two days for most as the case past half didn't reach it.**
   - Passage: articles/two-days-for-most.md and its short form, notice of 25 December: "On 12 May 2026 the new version of requests was 49 of every hundred downloads, not 55". The opening sets requests, past half, against pandas, below it.
   - Evidence: studies/LH072/data/release_shares.csv, requests 2.34.0: 49.0 per cent on day 1 and 48.7 on day 2. It is one of the 15 releases that stopped passing. The library passes on its two patch releases. The notice's 49 leaves a reader to suppose it crossed the next day.
   - Proposed: "On 12 May 2026 the new version of requests was 49 of every hundred downloads, not 55, and it was 49 the next day too, so it didn't reach half within two days; pandas's was 22, not 28."

4. **The closeness to the line has dropped out of the public texts.**
   - Passage: the same notice in Two days for most, Rarer further down and Where software updates go, with short forms: "23 of the 37 most downloaded libraries, not 26. That's still most of these 37".
   - Evidence: LH072.md, "How close it is": 25 pass with the line at 49 per cent, 21 at 51, 17 at 52, and "it would be wrong to read much into 23 rather than 22 or 25". Of the 20 passing libraries read again, ten have a median first-day share between 49 and 55 per cent. A reader takes 23 as a firm class of libraries well past half, as the older chart draws them. The interval given is about a different set of libraries and doesn't say this.
   - Proposed, after "not 26": "Many sit close to that line: at 49 per cent instead of 50 it would be 25, and at 51, 21." In LH011 and LH014 too if the notices are to stay the same.

5. **The front page keeps the step down the rankings without the warning.**
   - Passage: README.md: "further down it was so for fewer, 25 of the 52 ... and 9 of the 35", then "Counting package files alone, it is 23 of the 37 at the top, not 26, and the libraries further down haven't been recounted". The In short of investigations/software-updates.md and the summaries of articles/rarer-further-down.md and its short form do the same.
   - Evidence: LH072.md, drafted change 2: 23 of 37 "can't be set beside" the other two, and whether the step holds for package files alone "isn't established". Only the notices inside the piece and LH014 say so. A front-page reader will compare 62 per cent with 48 and 26.
   - Proposed, at the end of each: "..., and the libraries further down haven't been recounted, so whether fewer pass there isn't established for package files alone."

## Readability

1. The notices don't say which three libraries changed side. In Two days for most, add "aiohttp, pydantic and rpds-py no longer pass"; otherwise the summary's "eleven" and 23 of 37 don't add up for a reader.
2. "except litellm's, which is mostly much higher" is a puzzle left open. One clause would close it: "because most requests for its older versions were for metadata" (92 per cent, post hoc).
3. The paragraph packs many figures. The litellm and "six of those" sentences could go in the pieces where litellm doesn't appear.

## Next step

P-0082 is a sound choice. It is outward, close to the charter's question and already gated, and nothing in L-0351 expires as far as the record knows. Its brief should say what would be learned if every account shows one side only, the answer its gate expects. One change: take `mcp` 1.27.0 out of L-0351 as a small dated repair, because a released title rests on it and the read is a few queries on two days. The lower bands can wait. Leaving the nine carried-over libraries is reasonable: turning any of them needs a fraction above anything seen outside litellm.

## Disclosure

Clears. Counts of requests for ordinary public libraries, with nothing added by joining the texts.

*Reviewer: a fresh subagent in Claude Code, on Claude Opus 5.6 (claude-opus-5-6, as the harness reports it), 25 December 2026. No network request was made. In stage 1 it opened only the texts the task listed: the three pieces on the pace named there in full, the notices and "Beside Python" of the others, and the README's opening and Findings; the harness had already put AGENTS.md in its context. The first section was saved before anything else was opened, except a directory listing of studies/LH072 made in the same command after it was written. In stage 2 it read what the task named, LH005's record and counts, and the short forms.*

## Resolution, by the driving session

25 December 2026. All five material problems are taken, in the wording proposed or close to it; the `mcp` figure was checked against LH005's table (48.1 on 3 April, 51.0 on 4 April). Readability 1 and 2 are taken; 3 is not, because the notices are the same text in each piece. `mcp`'s recount stays in L-0351, marked as able to go first, since the gate of 25 December didn't cover it. What was opened in stage 1 is the reviewer's own statement; the transcript wasn't checked.
