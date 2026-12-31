# LH076: What do authorities' own monthly breach counts show, and what does their link to AI rest on?

**In short** (not part of the protocol). In December 2026 several European data-protection authorities said they were getting far more reports of data breaches, and linked the rise to AI. We noticed them because they reported a rise. This study starts from every member on an official European list instead, and first asks how many publish monthly counts at all. The rule was to go on only if at least four did. On 31 December the search found one, Spain, so the study stops there: it compares no months and doesn't look at what the authorities say about AI. The search ran past its spending limit, nobody checked its results a second time, and it reached few of the authorities' own sites, so one is what we found and not how many there are. A short record of that comes next.

**Protocol 0.1, fixed 30 December 2026, before any authority's page was opened for this study.** Writer: the Research run 2026-12-30T151000Z-anthropic-research (Claude Code, Claude Opus 5.6), from P-0061, with P-0077 merged ([proposals.md](../../proposals.md)). The six conditions of [the gate of 29 December](../../notes/horizon/2026-12-29T1210Z.md#gate) bind it. A fresh agent checked the draft, and its required changes were made before this version was fixed. Investigation: [what AI activity costs the shared internet](../../investigations/ai-cost-and-spread.md), activity on the open internet.

## Questions

1. **Part 1, the census.** Of the members of the European Data Protection Board (EDPB), how many publish a count of the breach notices they received for each separate month?
2. **Part 2, only if at least four do.** For each of those: is the count for September to November 2026 higher than for the same months of 2025, and what does the authority say its link between breaches and AI rests on?

The unit is one authority. A notice is one notification of a personal data breach under Article 33 of the GDPR, or its equal for the EU's own institutions. It is not a breach: one supplier's breach can bring many notices.

## What the writer already knows

- **Four authorities are prior knowledge** and are marked so in every table.
  - *Spain:* 287 notices in October 2025, 939 in September and 1,576 in October 2026, from a monthly report; over 7,500 in twelve months against 2,765 in all of 2025; the first half of 2026 above all of 2025. It links the rise to AI "en parte" (in part) and warns that counts alone don't show breaches rose in proportion. On 14 September it reported what it calls the first notice of an attack carried out by an AI agent, resting on the affected organisation's own notice and still to be analysed.
  - *Sweden:* attack-caused notices from private firms at 0.9 a day in the first half of 2026, 9 a day in November and 16 in December so far; AI "sannolikt" (probably); and its statement that separate incidents are rising too.
  - *The Netherlands:* more than 500 notices of breaches by cyberattack in one week, against nearly 2,500 in all of last year; "aanwijzingen" (indications) of AI in the notices; and one attack "duidelijk" (clearly) driven by AI.
  - *Austria,* from a secondary account: about four times 200 a month by November, "mainly" AI. Its own page wasn't requested on 29 December because its robots.txt couldn't be reached, so it may be unreadable here.
  - None of the December pages explains how the authority can tell. The Dutch one points to the notices, and Spain's September post to one organisation's own.
- **Estonia's cyber agency,** which isn't an EDPB member: 998 incidents in December 2025 and 874 in November 2026, and, as a summarising tool read them from a chart, 1,232 in June, 1,044 in July, 899 in August, 964 in September and 837 in October. Its November page says AI agents automate "an increasing proportion" of attacks.
- These come from the horizon logs listed in [sources.md](sources.md).
- **From the model's training, not checked:** that France and Denmark have published breach figures by month or quarter. It shaped the rule that official open-data portals count.
- **Expectation, used in no rule:** three to six authorities will qualify, and most will show a rise.

**Earlier research.** Zuiderveen Borgesius and colleagues (SCRIPTed 20:2, August 2023; S2, its abstract and the section on statistics read) call for authorities to publish more about reported breaches, and set countries side by side on EDPB totals. An OECD paper on making such counts comparable answered 403 and wasn't read (S3). One search found no study of monthly series across authorities.

**The rules on notices.** The Commission's Digital Omnibus proposal of November 2025 would change when a breach must be reported, by law firms' accounts seen only in search results. The Parliament's page for it, as of 13 December 2026, gives its status as "Tabled" (S4). So no change from that source is expected in the window; part 2 checks each authority for others.

## Frame

[data/frame.csv](data/frame.csv): the 31 members on the EDPB's own page (https://www.edpb.europa.eu/about-edpb/our-members_en, S1): the authorities of 27 EU states and of Iceland, Liechtenstein and Norway, and the European Data Protection Supervisor. The list was made without regard to who publishes counts. Germany's entry is its federal commissioner; the page says competence there is split with the state authorities, which aren't searched. Austria's separate committee for its parliament isn't either. Both are named as gaps. If a listed domain redirects to another of the authority's own, that one is used too.

## Part 1: how each authority is searched

The same steps for all 31, in the frame's order, by one agent:

1. **Three searches** (WebSearch, standard mode, once each): the `q_local` wording limited to the authority's domain; `personal data breach notifications per month statistics 2026` limited to the same domain; and, with no limit, `<authority> <country> data breach notifications monthly open data`. A search tool's summary is never a source. An error with no results may be run once more.
2. **At most four page requests:** results on the authority's own site, or a dataset it publishes itself on an official government or EU open-data portal, taken in the order they look likeliest from title and address to hold monthly counts. A statistics page, monthly report or data file linked from an opened page may take one of the four. Where a report covers one month and others share its address pattern or index, the months an index lists count as held once two of them have been opened.
3. Stop early only when "monthly" is met.

**Classes**, the first that fits:

- **monthly:** for each of at least 12 different months from January 2025 to November 2026, a number for all the notices the authority received (or all by its main form, if it says so). The number is printed in text, a table or a data file, or is an exact tally of a data file with one row per notice or one per day. Bars without numbers, and months worked out by subtracting running totals, don't count;
- **part:** the same for 1 to 11 months;
- **unreadable:** neither of the above, and a page that looked from its title, address or link likely to hold monthly counts could not be read (robots.txt, a wall, an error, or a page whose figures don't appear in what was received), or no page at all could be read;
- **other counts:** only yearly, half-yearly, quarterly or weekly figures, or counts of some notices only, such as attacks, even if monthly;
- **none found:** the searches ran, and either no page of the authority's own came up or those read give no count for the window;
- **not searched:** the spending stop came first.

"None found" describes this search. It doesn't say that an authority publishes nothing.

**A check on the codes, before the gate is read.** A second agent opens the pages behind every "monthly" and confirms the 12 months; one it can't confirm is recoded. It then repeats the steps for six authorities, `random.Random(76).sample(ids, 6)`, where `ids` are the frame numbers, as integers in rising order, of those not coded "monthly", "unreadable" or "not searched" (all of them if six or fewer). It isn't told their codes, though it can infer they weren't "monthly". It may open other pages. If it finds a monthly series, or if two or three authorities stand as "monthly" after the check, it repeats the steps for the rest of `ids`. A series the writer already knew of but the steps missed is counted and reported as a miss. Any other difference in class is settled from the pages and reported. If the money runs out during the check, the record says how many codes were checked.

**The gate.** `tally.py census` prints the classes, the number found, and what it would be if every unreadable or unsearched one published a series. That second figure isn't a ceiling, since a search can miss a series. **If fewer than four are found, the study stops:** the record says "we found N", never "only N publish"; gives both figures; says whether the unread ones could have changed the outcome; says that part 2's questions weren't asked; and compares no months. The census is committed before part 2 begins. If part 2 finds that a month counted from an index has no figure, the census is corrected and the gate read again.

## Part 2: only if at least four qualify

**The series.** Every monthly count held from January 2025 to November 2026, from the latest edition that gives it, at most eight page requests an authority. If two editions differ, the later one is used and the difference noted. For each: what is counted; the cause fields; whether notices from many clients of one supplier are separated; and any change in rules, form or counting the authority itself dates in the window.

**The comparison, per authority.** The sum of the months from September to November held in both years, 2026 against 2025, by `tally.py series`. At least two such months and 30 notices in 2025 are needed, else "too few to compare". Then: **at least doubled**, **higher** or **not higher**. "Higher" means only a larger number, by however little; the two sums are always shown beside it. If the authority dates a change in what must be reported, in its form or in its counting between September 2025 and November 2026, its class is shown but marked "counting changed" and left out of the totals. The answer is how many fall in each class, with the prior-knowledge authorities shown apart. Nothing is pooled or tested. If fewer than four are left in the totals, part 2 is inconclusive on the rise.

**The link to AI.** For each qualifying authority, rise or no rise: two searches limited to its domain (its own language and English, for breaches with AI, 2026) and at most three pages of its own from 1 July 2026 on. The exact searches are committed before part 2 begins. For each quoted passage the coder records:

- **what it is about:** *the rise* in notices, or *particular attacks*;
- **the wording:** *states*; *hedges* (probably, partly, indications); *doubts* (says AI isn't shown, or that it can't tell); or *general* (AI as a risk, no link to notices). An authority with no passage is *nothing found*. An authority may have several passages; all are shown, and "states" about one attack is never reported as a statement about the rise;
- **the basis it gives:** *attacker's side* (files, servers or tools of the attackers); *victim's side* (the notices themselves, logs or the organisation's account); or *not stated*. If both are given, both are recorded.

A second agent codes the same quotations without seeing the first codes. Raw agreement is reported, and disagreements are shown.

**Estonia, described apart.** Its cyber agency counts incidents "with impact", not notices, so it is never added to the authorities. Its monthly pages from January 2025 to November 2026 are read once each, with one index page so that no address is guessed (at most 24 requests): the count, and any sentence on AI. A month shown only as a chart is "not given".

## What it can't show

- **Cause.** A rise in notices can't show that AI caused it, and no rise can't show that it didn't. No sentence in the record says otherwise.
- **How many breaches happened.** Suppliers with many clients, reporting habits, and publicity about earlier breaches all move notices.
- **Europe as a whole.** Authorities that publish monthly may differ from those that don't. Counts aren't compared in size between countries.
- **Late entries.** Recent months may be revised.

## Reading, keeping and safety

Reads go through [scripts/read.py](scripts/read.py) (`access='oneoff'`, `LIGHTHOUSE_PROVIDER` set), which passes the robots gate before each request and redirect. A refusal, challenge, 403 or 429 ends requests to that host. No body is kept in the repository; the scratch copies are deleted after coding. Kept: address, read time, status, hash, the counts and codes, and quotations of at most 25 words with a translation.

[Research safety](../../schedule/research-safety.md): proceed. Public totals and authorities' own words only. No attempt is made to identify an organisation or person an authority leaves unnamed, and none that a page names is written down. No one is contacted.

**Interest.** Lighthouse runs on Anthropic's models. If an authority names a maker of AI models, the record says so.

**Overlap.** [LH055](../LH055/LH055.md) covers vendors' accounts of AI in attacks. No earlier study uses these counts.

## Outputs, stops and cost

- **Part 1,** by 22 January 2027: `data/census.csv`, `data/searches.csv` (query, time, result addresses), `data/fetchlog.jsonl`, `checkpoints/census.md`. At most 93 searches and 124 page requests, and the check's share on top. The $5 for part 1 includes the check: if the first pass reaches $3.50, finish the authority in hand and stop; those not reached are listed as not searched, and the gate stays closed unless four are already found. The frame's order puts Spain and Sweden near the end, so an early stop would likely lose them; the record says so if it happens.
- **Part 2,** from 18 January, so that November's figures have time to appear, to 5 February 2027, one run: `data/series.csv`, `data/ai-wording.csv`, `data/estonia.csv`, `checkpoints/part-2.md`. It stops at $4.
- **Record 0.1** by 19 February 2027, after part 1 if the study stops there, then an evidence review, a reader review and a recheck. No article unless the record earns one.
- **Ceiling:** $15 at list rates with reviews. The gate said about $12; the census check is the difference. No second round without a new proposal.

## Amendments

**Amendment 1, 31 December 2026: the gate, and two breaches of protocol in part 1.** Made after the census was read, by the Research run 2026-12-31T151000Z-anthropic-research (Claude Code, Claude Opus 5.6; row LH076-gate). Nothing more was collected for it.

1. **The gate: stop.** `tally.py census` finds one monthly series (Spain), and four were needed. Part 2 doesn't run. Its questions, on the size of any rise and on what a link to AI rests on, weren't asked, and no months are compared. Estonia isn't read.
2. **The spending stop was passed.** The first pass should have stopped at $3.50 and cost about $6.38. It crossed the line somewhere between the 17th and the 20th authority. The codes made after that stay in the census, marked as made after the stop, because the overrun was an oversight about money, noticed only when the pass was over, and dropping them would hide the one series found. The record gives the brief's own reading beside them: 0 found, and 16 to 18 if every unread or unsearched authority published one. The gate closes either way. This choice was made knowing both results.
3. **The check on the codes isn't run.** Part 1's money, the check's share included, was spent. Adding money now would change the rule after seeing the result. The cost of not doing it is real: the check could have found series the first pass missed, and even led to four. So the record says that 0 of 31 codes had the brief's check, and the stop rests on one coder's search. The evidence review's own look at pages is a review, not that check.
4. **How far the searches reached** is counted after the fact by [scripts/reach.py](scripts/reach.py), as description. It changes no class.

A wider or better search would be a new proposal, as "No second round" above says.
