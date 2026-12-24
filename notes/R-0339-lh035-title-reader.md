# Reader review of the corrected title and summary, "Who watches the internet"

## What a reader would believe, written before reading the record

**Finding, said back.** In November 2026 at least one partly free public instrument watched each of ten layers of the internet, 48 in all. None was shown to see its whole layer. That is not proof that none does, though most of the piece describes gaps, so a reader leaves thinking nearly all are partial. Certificates are the possible exception: the logs may be complete, and nobody here knows.

**Observed.** What instruments' pages and some papers say about themselves: 17 state no limit; at least 14 draw on another. The 1.3 per cent routing figure is a preprint's.

**Explained.** Gaps come from where an instrument stands, what it counts and who may read it. The full piece offers the first as its own untested reading, which misses about a third of cases; the short form states all three plainly, as findings.

**Caused.** Little. Shared sources mean one gap can run through several instruments. Why GitHub events went missing from GH Archive is unknown.

**Limits noticed.** Documentation, not data; not a census; known instruments left out; "free" read generously; 17 is a judgement. "None shown to" could mean that the instruments fall short or that the reading did. The correction explains this; the title alone does not.

**Front page.** The opening and Findings do not mention this piece. The opening says flatly that "no single instrument sees that world whole", of the internet where AI systems work; a reader of both could take it as the claim the piece has just withdrawn.

---

*Second stage, 24 December 2026, by a review agent on Opus 5.6 (claude-opus-5-6, as its harness reports), the same agent as the first. Read after the section above: the study record, its brief, parts of its data and kept pages, its review scripts, the LH035 passages in programme.md, line 34 of site/sections.md, and the figure rendered in light and dark. Not read: other notes, releases.md, commit messages, the papers themselves (only the record's extracts of them). No web request was made. The combined disclosure check raised no concern.*

## What the round establishes

The corrected claim is the one the evidence supports. The survey read what 48 instruments say, so it can say that none was shown to see its whole layer, and not that none does. `review/layer_limits.py`, run again, gives the kept output exactly: 17 of 48 state no limit, among them two of the three certificate rows. The title, both summaries, the record's Answer, the programme entry and the site line agree on this. I found no surviving statement of the old claim as current in the articles, essays, investigation pages or front page (a phrase search); the 7 November checkpoint in programme.md keeps the old title, as a dated entry may.

Could the measurements be right and the explanation wrong? For why instruments stop where they do, yes. The full piece says so: its reading by position is labelled as its own, untested, and missing about a third of cases. The short form gives three kinds of gap as a description, which the coding in `review/gap_kinds_output.txt` bears out as one reader's reading.

One worry from the first stage falls away. The front page's "No single instrument sees that world whole" is about the whole world AI systems work in, not one layer of it. No row here touches more than four of the ten layers (`data/instruments.json`, field `layers`), so that sentence is not the claim withdrawn.

## Material claim problems

**1. The certificates correction gives the evidence for completeness and leaves out the qualification on a page we kept.**

- *Passage.* articles/who-watches-the-internet.md and articles/short/who-watches-the-internet.md, correction of 24 December: "the public logs' page states no limit, and Cloudflare's glossary, which we had kept, says the companies that issue certificates are required to log all of them."
- *Evidence.* The glossary does say this (`data/reads-2026-11-06/15-I09-developers-cloudflare-com-radar-glossary.html`: "by requiring CAs to publicly log all certificates they issue"). But the logs' own page (`data/reads-2026-11-06/26-I16-certificate-transparency-dev-howctworks.html`) puts the pressure on browsers: "Some browsers, like Chrome and Safari, help enforce CT", with the number and choice of logs "determined by user agent policy". It also describes logging as something a certificate is submitted for. That does not show that any certificate is missing. It does show that the requirement, as that page describes it, comes through browsers' rules. A reader of the correction would believe in a flat duty to log everything, and so that the logs are probably complete.
- *Resolution.* After "required to log all of them", in both pieces, add: "The logs' own page describes something looser: some browsers, such as Chrome and Safari, help enforce logging." Keep "How many the logs miss, if any, we don't know." Add the same quotation to the record's Certificates finding, which now gives only the two pages that "point towards wide coverage".

**2. The routing paragraph offers the 1.3 per cent as a measure of what the archives miss.**

- *Passage.* articles/who-watches-the-internet.md, Routing: "Neither page says how much they miss. Research does: besides that 1.3 per cent, a 2023 preprint found..."
- *Evidence.* The 1.3 per cent is the share of networks that host a listening post (`data/literature.json`, L06), not the share of routes seen. One post passes on routes its network has learned from others, so the two can differ widely (how routing works, from my own knowledge; row I06 in `data/instruments.json` notes that about 32 per cent of posts are "full feeders", which send a full table). The same entry gives the paper's own limit: it "cannot know how much additional topology we might observe from VPs that do not peer with the public collection systems". So the research shows that links are missed, at least 192,000 of them, and not how much is missed. The wording predates this round, but this round's summary leans on the figure to support "none shown to see the whole", and a reader could take it that the archives see about 1 per cent of routing.
- *Resolution.* "Neither page says what they miss. Research shows that they miss something, though not how much in all: a 2023 preprint found..." Add one sentence: "The 1.3 per cent is where the listening posts sit, not the share of routes they see, since each can pass on routes learned from other networks." The figures stand.

Neither problem touches the title, the counts or the figure.

## Readability

1. In the full piece's summary, the colon after "the whole of its layer" makes private exploit evidence an example of not seeing a whole layer. It is a limit on who may read the data. A full stop there, then "Some limits are documented:", would separate the two.
2. Three notices, about 300 words, now stand between the opening and "That gap", which refers back to the paragraph above them. "The gap between an open record and what it can see" would read on its own.
3. The heading "Where each one stops" presumes the answer the correction withdrew. "What we found about where they stop" would fit.

## Next step

Rest the map, as the record and the 7 November checkpoint do, once the two passages are mended. More reading of the same kind cannot settle the open question: a page that is silent about its limits stays silent, and further rows would add instruments, not coverage.

The record's proposed test of the grouping (Next, item 4) would not separate the explanations either. The blind spots were written by the author of the grouping, so blind classing of vantage alone leaves the outcome column dependent on the idea being tested. The full piece now says that no such study is planned, and the record should not read as though one is ready.

If one follow-up is wanted, the cheapest that could change a stated conclusion is certificates: a bounded read of the browsers' published logging policies and of a paper that measures unlogged certificates, starting with L04, which returned HTTP 503. Whether L04 can be read now was not checked. It could turn "we don't know" into a sourced statement, but it would improve one layer of a map and need not come before an outward question.

## Resolution, by the driving session

Both material problems are fixed with the wording proposed: the certificates sentence in both notices and the record's Certificates finding, and the routing paragraph of the full piece. The optional points are left. The next step is accepted: the map rests, and the bounded certificates read goes to proposals.md.
