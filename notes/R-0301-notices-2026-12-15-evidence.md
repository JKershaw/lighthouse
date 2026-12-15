# R-0301: evidence review of three notices of 15 December 2026

**In short.** A fresh agent checked the three notices added on 15 December 2026, to the short form of where software updates go, to the piece on the dates of the model-found kernel flaw and to the essay on what the watch would see, with each one's `revised:` entry, colophon line and changed body text, and the changed sentence on the AI cost investigation page, against the full account and the latest reading they follow, LH036's record and SUSE table, R-0292, schedule rows LH038-revise and LH036-stop, LH038's brief, LH046's record 0.4 and its review notes. Every figure was reproduced from retained data with this review's own code: SUSE 42 of 121 at 16 November and 44 of 121 from 19 November to 14 December, and the long-term-support twin pattern already present at 16 November; GH Archive 79 of 116 re-check files from 8 November to 6 December, the three types always absent together, in 16 runs. Each notice says no more than its record, and each is the right kind. Three small fixes were made, none must-fix. Cleared.

- kind: review (evidence)
- date: 2026-12-15
- reviewer: a fresh review subagent in Claude Code, Opus 5.5 (claude-opus-5-5, as reported by its harness, not independently checked), dispatched by the driving session. It did not write the notices. A second agent's agreement is a review contribution, not independent confirmation. Cost: not measured by the reviewer.
- version reviewed: the four texts as committed at 256eeed (SHA-256 prefixes: articles/short/where-software-updates-go.md 3eea074cb74354e4; articles/model-found-flaw-dates.md 33eb684a8251a19c; essays/what-the-watch-would-see.md 00867dc9d6f21210; investigations/ai-cost-and-spread.md 0ff19a9563e1b7fe). After this review only the short form changed (now 70b0ba304fc87e8c, uncommitted).
- No network request was made and no credential was read. No outside source behind the records was opened; the checks rest on retained data, records, schedule rows and review notes.

## What I checked

**1. articles/short/where-software-updates-go.md, version 1.1 (Correction).** Read `git show 256eeed` of the file; the full form's 3 December Correction (line 20), its corrected passages (lines 86 and 90) and colophon; articles/the-lead-was-a-few-libraries.md's title, summary, 3 December Correction and the library-by-library passage; studies/LH010/LH010.md's library-unit line (medians 3.21 announced, 2.74 silent, 30 libraries). The old sentence, "added up it leans that way, but counted one at a time we could not tell", set the two counts against each other as the full form's version 1.1 did; the new one, "across thirty libraries, by our own rule, it leaned that way whether the moves were added up or counted library by library, but neither way of counting could tell the lean from chance", is the full form's line 90 almost word for word and the lead piece's title. The notice adds no figure; "thirty libraries" is the count both pieces and LH010 give. The summary already said "still unsettled" and needs no change. Kind: Correction is right, since the sentence said something the evidence of the time did not support (the full form's own 3 December notice is a Correction for the same wording).

**2. articles/model-found-flaw-dates.md, version 1.1 (Correction, two halves).**

- *SUSE's count.* Against studies/LH036/LH036.md's In short (line 15), its SUSE table (lines 164 to 180) and note, the Corrections entry for R-0292 (line 245), and notes/R-0292-lh036-v04-reader.md, finding 2. Reproduced from studies/LH036/data/tables.json (code and output below): 121 entries with a main kernel package and 42 with a Released one at 16 November 14:19Z (34.7 per cent, so "about a third" is fair for how the old wording read), 44 at every read from 19 November to 14 December. The notice's description of the 121 ("entries on SUSE's tracker page, several of them older service packs or plain editions listed beside a long-term-support entry that is fixed", and which SUSE still maintains "wasn't read") is LH036's In short nearly verbatim and no stronger than R-0292's evidence. The same twin pattern was already in the 16 November data (17 only-Affected entries whose release has a Released LTSS, ESPOS or LTSS Extended Security entry, as at 14 December), so the old wording misled about evidence it already had: a Correction, not Later evidence. The body's changed sentence keeps 42 of 121 at 16 November and names the unit.
- *The further reading's date.* Against schedule/due.csv: LH038-revise, earliest 2027-01-14, latest 2027-01-31, depends on LH036-stop, note "one revision after LH036's stop (on or before 13 January 2027)"; LH036-stop, latest 2027-01-13, the last scheduled read on or before 13 January 2027 or the first at least 14 days after a KEV listing, whichever is earlier. studies/LH038/brief.md, line 59, says "revised once after LH036's stop (on or before 13 January 2027)", where the parenthesis can be read either way; the row, with `updated` 2026-11-04 and the brief's own date, resolves it to the stop. So the piece's "by 13 January 2027" was wrong when written on 27 November, and Correction is the right kind. "That date bounds when the twice-weekly watch stops" is accurate (13 January is the latest; a KEV listing could end it sooner), and "scheduled for 14 to 31 January 2027" is the row's window. The body's changed sentence says the same. The working tree now also clarifies LH038.md's In short and Next the same way, with a Corrections entry, a change by the driving session, not by this review.
- *The short form* (articles/short/model-found-flaw-dates.md) gives no SUSE count and no date for the further reading, so it makes neither corrected claim; the built page says "The full piece carries a Correction notice of 15 December 2026." site/learned.md's item for the piece makes neither claim either.

**3. essays/what-the-watch-would-see.md, version 1.1 (Later evidence).** Against studies/LH046/LH046.md version 0.4 (header, In short, the December re-check subsection, findings 11 to 13), notes/R-0062-lh046-reader.md (reader review, 9 November 2026), R-0261, R-0265 and R-0268 (evidence review, reader review and recheck of 0.4, all 7 December 2026), and the essay's body at lines 50 and 90. Reproduced from studies/LH046/data/recheck-2026-12-07T1414Z/hours.csv (code and output below): 116 files, 8 November 03:00 to 6 December 21:00 UTC at 03, 09, 15 and 21 UTC, read 7 December 14:14:46Z to 14:18:43Z; PushEvent, CreateEvent and DeleteEvent zero together in 79 (68.1 per cent), and in every file the three are all zero or all non-zero; 16 runs of 1 to 18 files, the longest 1 December 03:00 to 5 December 09:00. The notice's paraphrase of the body ("checked once, with its reader review still to come", a re-check "would show whether the gaps continue") matches line 90. "Reader review on 9 November", "read on 7 December and reviewed the same day", "a second sample, at other hours of day, not a replication", "counts of what the files hold, not of GitHub's activity" and "why ... is still unknown" are each the record's. Kind: Later evidence is right, since the essay's figures (26 of 176, 64 of 96) stand and the follow-up changes only how its open question reads.

**4. investigations/ai-cost-and-spread.md, line 64.** "On 9 November 2026 'Later evidence' notices ... were added to [the map] and [the survey], and on 15 December 2026 one saying the gaps continued to December was added to [the essay]." Checked against every piece and short form that links LH046 or names GH Archive: the map and the survey carry the 9 November notices, the essay the new one, and the GH Archive piece is itself the account of LH046. The survey's short form also carries the survey's notice (since its 5 December version 1.1); the sentence leaves that out but says nothing false. The essay link resolves.

**Absolutes and windows.** "Every one", "none", "always together" and "neither ... could tell" each come with their window or count (16 November; 19 November to 14 December; 8 November to 6 December; thirty libraries). No title or summary changed.

**Style.** British English throughout the added lines; no em or en dash (scanned by code point); no internal reference in the prose beyond the linked review note and record, as the pieces' earlier notices do.

**Rendering.** `cd site && npm run build` (1887 files, no error for these pages). In site/_site, each notice renders as `<aside class="notice notice-correction">` or `notice-later-evidence`, under the byline, after the site's "Revised, 15 December 2026" aside drawn from the `revised:` entry, with "Revised 15 December 2026" in the piece status and an entry in the revisions list. No figure changed, so no light or dark screenshot. `node site/content-check.mjs` first reported that site/learned.md's item for the model-found piece predated its notice; after the fix below it reports nothing.

## Code and output

Both scripts are offline, read only retained files, and run from the repository root with `python3 -I <script>`; they were kept in the reviewer's scratch directory, so the code is given here in full.

SUSE count (LH036):

```python
import json, re, collections
MAIN = {"kernel-default", "kernel-source", "kernel-rt", "kernel-64kb"}
t = json.load(open("studies/LH036/data/tables.json"))
def classes(read):
    prod = collections.defaultdict(set)
    for p, pkg, st in t["per_read"][read]["suse"]["states"]:
        if pkg in MAIN:
            prod[p].add(st)
    return prod
for read in sorted(t["per_read"]):
    prod = classes(read)
    rel = [p for p, s in prod.items() if "Released" in s]
    print(read, "entries", len(prod), "released", len(rel),
          "only Affected", sum(1 for s in prod.values() if s == {"Affected"}))
for read in ("2026-11-16T1419Z", "2026-12-14T1412Z"):
    prod = classes(read)
    rel = {p for p, s in prod.items() if "Released" in s}
    print(read, "share", round(len(rel) / len(prod), 3))
    for p in sorted(prod):
        if prod[p] == {"Affected"}:
            m = re.search(r"(1[256]) (SP\d)", p)
            if not m: continue
            key = m.group(1) + " " + m.group(2)
            twins = sorted(q for q in rel if key in q and re.search(r"LTSS|ESPOS|Extended", q))
            if twins:
                print("  only Affected:", p, "| Released alongside:", "; ".join(twins))
```

```
2026-11-01T0830Z entries 112 released 19 only Affected 81
2026-11-02T1526Z entries 112 released 19 only Affected 81
2026-11-05T1414Z entries 115 released 36 only Affected 73
2026-11-09T1430Z entries 115 released 38 only Affected 73
2026-11-12T1417Z entries 119 released 38 only Affected 77
2026-11-16T1419Z entries 121 released 42 only Affected 73
2026-11-19T1420Z entries 121 released 44 only Affected 73
  (the same, 121 / 44 / 73, at 23, 26 and 30 November and 3, 7, 10 and 14 December)
2026-11-16T1419Z share 0.347
  17 "only Affected" lines, among them:
  only Affected: SUSE Linux Enterprise Server 15 SP4 | Released alongside: SUSE Linux Enterprise High Performance Computing 15 SP4-ESPOS; SUSE Linux Enterprise High Performance Computing 15 SP4-LTSS; SUSE Linux Enterprise Server 15 SP4-LTSS
  only Affected: SUSE Linux Enterprise Server 12 SP5 | Released alongside: SUSE Linux Enterprise Server 12 SP5-LTSS; SUSE Linux Enterprise Server LTSS Extended Security 12 SP5
2026-12-14T1412Z share 0.364
  the same 17 lines
```

(The output is abridged where marked; the 17 lines cover SLES, SLED, HPC, Basesystem and Development Tools modules and Real Time at 15 SP4 to SP6, and SLES and HPC at 12 SP5. The twin list is this reviewer's grouping by release name, made after the counts were seen; it supports the record's description and tests nothing.)

GH Archive re-check (LH046):

```python
import csv
rows = [r for r in csv.DictReader(open("studies/LH046/data/recheck-2026-12-07T1414Z/hours.csv")) if r["set"] == "recheck"]
def key(r):
    d, h = r["label"].rsplit("-", 1)
    return (d, int(h))
rows.sort(key=key)
print("files", len(rows), "dates", key(rows[0]), "to", key(rows[-1]),
      "hours", sorted({key(r)[1] for r in rows}), "read", min(r["utc_read"] for r in rows), "to", max(r["utc_read"] for r in rows))
z = [all(int(r[c]) == 0 for c in ("PushEvent", "CreateEvent", "DeleteEvent")) for r in rows]
together = all(len({int(r[c]) == 0 for c in ("PushEvent", "CreateEvent", "DeleteEvent")}) == 1 for r in rows)
print("without push/create/delete", sum(z), "of", len(rows), "share", round(sum(z) / len(rows), 3), "always together", together)
runs, cur = [], []
for r, zz in zip(rows, z):
    if zz: cur.append(r["label"])
    elif cur: runs.append(cur); cur = []
if cur: runs.append(cur)
print("runs", len(runs), "lengths", sorted(len(x) for x in runs))
lng = max(runs, key=len); print("longest", len(lng), lng[0], "to", lng[-1])
```

```
files 116 dates ('2026-11-08', 3) to ('2026-12-06', 21) hours [3, 9, 15, 21] read 2026-12-07T14:14:46Z to 2026-12-07T14:18:43Z
without push/create/delete 79 of 116 share 0.681 always together True
runs 16 lengths [1, 1, 1, 1, 1, 2, 2, 3, 3, 3, 4, 6, 7, 10, 16, 18]
longest 18 2026-12-01-3 to 2026-12-05-9
```

## What I found

Nothing must be fixed. Every figure matches, each notice is the right kind and says no more than its record, and each renders as a notice.

## What I changed

1. articles/short/where-software-updates-go.md, the notice: "the pooled count by more" now reads "the added-up count by more". The short form never uses "pooled" and calls the same count "added up" two sentences earlier, so this is a plain-words fix, not a change of meaning.
2. releases.md, the 27 November release note: "(by 13 January 2027, since rescheduled to 14 to 31 January 2027, row LH038-revise)" now reads "(by 13 January 2027 as first written here; its schedule row, LH038-revise, sets 14 to 31 January 2027, after the watch stops)". Nothing shows a rescheduling: the row's window carries the brief's date of 4 November, and the piece's notice rightly treats "by 13 January" as a misreading. So "since rescheduled" told a different story from the Correction.
3. site/learned.md: added `checked: 2026-12-15 (notes/R-0301-notices-2026-12-15-evidence.md)`, as that file's comment asks of the review of a new notice. Item 3, on the model-found piece, states neither corrected claim and holds unchanged; no other item's piece has a notice after 8 December (content-check reported only this one).

## Left for the round that releases these

- The three colophon lines don't yet name their reviews; add this note and the reader-and-inference review when they are released. The short form's version 1.1 line also doesn't say who wrote the change, where the other two do; fill it from the round's own record rather than by assumption.
- Not changed in this round, and outside it: the model-found piece's "That revision will look at Debian's own advisories and Ubuntu's notices" is a little firmer than LH038's Next, which says the revision's ceiling is "better spent" on them and that it "still follows only addresses named by the follow rule". Worth a look when the piece is re-reviewed after that revision.
