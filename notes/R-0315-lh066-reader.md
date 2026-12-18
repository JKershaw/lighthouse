# R-0315: reader review of LH066 record 0.2

Reader: a reviewer subagent in Claude Code, Opus 5.5 (claude-opus-5-5, as reported by the harness), 18 December 2026. Stage one read: lines 1 to 40 of studies/LH066/LH066.md (header, In short, Answer, the table and the paragraphs after it, ending at the secondary-clock paragraph); line 109 of investigations/software-updates.md; lines 1 to 37 of README.md (the opening, The watch, and the Findings section up to the Essays heading), located by a heading search of README.md. Nothing else was opened, no link was followed and no network request was made.

## What a reader would believe, written before reading the record

Principal finding, said back: Island, a security firm, named eight PyPI packages as malicious on 2 December 2026. Lighthouse could not see when any of them was taken down, because PyPI showed its automated reader a challenge page every time but once. PyPI's download logs, via ClickPy, show every package was still being downloaded up to 16 December, including the four Island calls removed. Each had a spike on its first day of downloads, then most drew only a handful a day.

Observed: download counts per day from ClickPy; OSV publication dates; repeated identical challenge pages from pypi.org; Island's table of statuses as Island states them.

Explained: four packages had an earlier public notice (OSV, October), so their "before and after" is measured from October, not Island's post. Downloads are not installs or infections; they include mirrors and scanners.

Caused: no cause is claimed. A reader might still take the lower post-notice averages for P1 to P4, and the rise around Island's 1 December report to PyPI, as the notice suppressing or provoking downloads; the text calls these descriptions without a test, and one comparison is marked post hoc.

Limits a reader would notice: removal times are wholly unknown; "fetched after removal" depends on ClickPy recording downloads of packages Island says were removed, which a reader cannot reconcile from these pages (served from where?); the reads were stopped early; maliciousness is Island's and OSV's claim, untested; the front page does not mention this study.

## Stage two

Stage two read (18 December 2026): studies/LH066/LH066.md in full, brief.md, sources.md, scripts/ (count.py's queries; the others by their header and role), analysis/ (summary.txt and every csv), data/ (counts.json, notices.json and island_status.json by their label-only fields; the read-* directories through analysis/m1_status.csv), review/r0314_output.txt in part; investigations/software-updates.md in full; programme.md from "## Next". No network request, no package name printed or written. The calculations below are in studies/LH066/review/r0315_windows.py, output in r0315_output.txt (replay: `python3 -I studies/LH066/review/r0315_windows.py`); they are a reviewer's post hoc checks, three comparisons, made after the counts were seen.

### Combined disclosure

Clears. The record, the investigation line and the brief together keep every name as a hash, give the mechanism at headline level only, and add statuses (Island's), dates and counts. The brief cites Island's public post, so anyone can map the hashes by reading it; Lighthouse adds nothing operational to what that post already says. The daily table lets a reader group packages by shared first days, which the record leaves unstated; that exposes no name or method.

### What the round establishes

Removal times are unobserved for all eight: 87 of 88 page reads were the same 3,038-byte challenge page, so the wall was observed, not the packages. ClickPy holds daily rows for all eight to 16 December. Each package's first day with a row is its largest or second-largest day. After its first week, six packages sit at medians of 0 to 6 a day and two at 8.5 and 15. Four packages were named in OSV's malware records in October (two of them on their first day with a row), and the other four on 4 December, after Island's post. The figures in the Answer and Findings match analysis/summary.txt and m2_daily.csv where I checked them. The record keeps its interpretations labelled. The stage-one reading above matches the record on the wall and the October notices, and parts from the evidence on the two points below.

### Material claim problems

1. **Logged fetches of packages "removed" read as files still delivered.** Passage: LH066.md In short, "Fetches were logged for all eight to 16 December, the last day counted, including the four Island's table lists as removed (one of them on 16 October). When any of them stopped being served stays unknown"; investigation line 109, "with fetches logged for all eight to 16 December, the last day counted, including the four Island's table lists as removed". Set side by side, these lead a reader (as at stage one) to believe that removed packages went on being downloaded, or that Island's removal statuses are doubtful. Evidence: the brief (Missing evidence) and Measure 4 both say that what a ClickPy row means for a removed project was not established, and Measure 4 calls it "what the logs hold, not who got a file"; that condition is absent from both summaries. r0315_output.txt adds a description: P5 to P8 had rows on all four together on 6 of the 42 days from 22 October to 2 December, then on every day from 4 to 16 December, at 1 to 10 a day, mostly 1 to 3. That pattern fits automated requests for every named package starting when the packages were publicised as well as it fits delivered files. Resolution: in the In short and the investigation line, add after the clause about the four listed as removed: "what such a row means for a project said to be removed was not established, so this shows neither that a file was delivered nor that Island's statuses are wrong". Optionally, add the daily-from-4-December pattern to Measure 4 as a description, labelled post hoc.

2. **Two week-either-side "rises" that the data cannot attribute.** Passages: LH066.md Answer, "Over the week either side, three of the four (P2, P3, P4) show more fetches in the week from the post than the week before", and "Around Island's report to PyPI on 1 December ... all four of P1 to P4 show more fetches over days 0 to +6 than days -7 to -1". Placed under named clocks, these read as responses to the post and to the report to PyPI. Evidence: the two "from" windows share six days, including 4 December, the day OSV published P1 to P4's records and (by Measure 2's post hoc reading) a top-three day for six of the eight. 4 December alone is 52, 55 and 56 per cent of P2's, P3's and P4's week from the post, and 46 to 54 per cent of their week from 1 December. Without that day, P4's week from the post is 29.7 a day against 38.3 before (r0315_output.txt; post hoc, not for publication as a finding). Resolution: after these two sentences, say that the windows overlap by six days and both contain 4 December, which holds about half of each "from" week for P2 to P4. Then say that neither comparison separates Island's post, its report to PyPI and OSV's records of 4 December. Add no new figure for it unless it is labelled post hoc with its count.

No other problem is material. The bounded first-notice search, the mirrors-included unit and the early stop are stated in the record, and the summaries do not contradict them.

### Readability

- In the In short, define a fetch as "a download request PyPI logged" in the sentence where the count is first mentioned, before the removed packages come up.
- The investigation line runs to about 200 words. It could drop "in a campaign it says has run in four waves since 25 September", which the record does not use.
- In the Answer's table header, add "(mean per day)" once rather than "(mean)" in each column.

### Next step

Rest LH066 after the two wording fixes, a recheck and release as a record. Write its checkpoint in programme.md's Next, which has none for LH066 yet, and take one cheap measurement repair as a proposal.

- **Removal timing.** No further collection can recover it. The page is walled, robots.txt refuses PyPI's JSON and simple routes, and getting around the wall is ruled out.
- **The 4 December reading.** No unread data on these packages can test it, as the record says. Testing it on another reported set would be a new outward study of small value.
- **What a log row means for a removed file.** This is the open question that matters, and it is shared. LH040 (1,502 fetches over 30 days after the poisoned LiteLLM release) and LH056 (237 later fetches of quarantined releases) rest on the same ClickPy rows. A bounded, outcome-independent read of PyPI's and ClickPy's own documentation on what the download log records (successful file responses only, or any request) could settle whether rows after removal mean files were delivered, for all three studies at once. It is available now and needs no new collection.

I recommend proposing that check in proposals.md, cross-referenced to LH040, LH056 and LH066, rather than continuing LH066.

## Resolution, by the driving session

Both material claim problems are resolved in record 0.3 as proposed: the In short and the investigation line now say that what a ClickPy row means for a project said to be removed was not established, so it shows neither delivery nor that Island's statuses are wrong; the Answer now says the two week-either-side comparisons share six days including 4 December, which holds 52, 55 and 56 per cent of P2's, P3's and P4's week from the post (post hoc, three comparisons, review/r0315_output.txt), and that neither separates Island's post, its report to PyPI and OSV's records. The optional post hoc description of P5 to P8's daily rows from 4 December is not added. The next-step recommendation is weighed in programme.md's Next. The driving session could not inspect the reviewer's transcript for files opened in stage one beyond its own report; the reviewer reports reading only the named lines.
