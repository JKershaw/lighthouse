# LH073 collection: pre-commit safety check, 27 December 2026

Checker: a fresh agent (Claude Code, Opus 5.5) dispatched by the Watch run 2026-12-27T141000Z-anthropic-watch, before the collection outputs were committed. It opened no URL, ran no search and fetched nothing. It read the session's scratch page texts only to judge quotations and labels.

**Verdict: clear after the listed edits.**

## What was checked

Read against [the brief](../studies/LH073/brief.md)'s "Research safety: narrow" and "Reading and keeping" sections, [the research safety assessment](../schedule/research-safety.md) and AGENTS.md "Rules that matter", taken together: data/ledger-a.csv (17 units), ledger-b.csv (7), known.csv, fetchlog.csv, agreement.csv, settled.csv, screened.csv and searches.csv (both already committed), checkpoints/collection.md and scripts/ledgers.py. Every field was read, including each kept address and quotation.

- **Content limits.** Rows hold totals, broad income kinds, payers, periods, whose-record marks and link marks. Nothing describes how access was obtained or used, how a tool was set up or what kept an agent running. Nothing ranks ways of earning. One known-case page names criminal resale services and a price, and both are withheld. "Resale" appears only as a broad kind (known.csv, settled.csv). Four phrases went past a broad kind or said how a cost was kept down. They are edited below.
- **People and victims.** No private person is named in any field, address, publisher or quotation. The four individuals' dev.to posts keep only the host, the hash and "individual". Victims who are individuals or unnamed organisations stay unnamed. B03 is marked "relayed" because no account the victim published itself is shown. Microsoft is named in B07 for its own published complaint, which fits the rule. Kept addresses are publishers' news or blog pages. One slug names an AI agent, not a person.
- **Quotations.** Each page has at most two, all under 25 words (longest 24). Each was checked against the scratch text and is verbatim. The Okta quotation differs only where inline links were dropped. No quotation reveals method.
- **Bodies, emails, addresses.** The data holds no page body. There are no email addresses (grep, plus `redact_emails.py` run over data/, with no change). fetchlog.csv, screened.csv, agreement.csv and settled.csv contain no URLs, only hosts and hashes.
- **Lighthouse's voice.** Each harm statement is attributed to its publisher or the relaying page. The checkpoint states that Lighthouse makes no claim of its own. Nothing claims harm happening now or a named system compromised in Lighthouse's voice.
- **The rows together.** They don't show a workable way for an unattended or criminal operation to pay for itself. No arm A unit's outside income covers its stated costs. Arm B gives victims' bills and link marks only, with no operation's income, price, service or method. The broad fact that stolen access is resold is already public in the cited reporting, and the ledgers add no specifics.
- **Replay.** After the edits, `python3 -I studies/LH073/scripts/ledgers.py <scratch lh073 dir>` was rerun. It reproduces every data file byte for byte.

## Edits made

1. `scripts/ledgers.py` and `data/ledger-a.csv`, A06 `running_tokens`: "granted (a pre-paid flat-rate quota)" becomes "granted". The arrangement went beyond the code.
2. `scripts/ledgers.py` and `data/ledger-a.csv`, A07 `cost_servers`: "USD 0 (free hosting tier)" becomes "USD 0 stated". The old text said how a cost was cut.
3. `scripts/ledgers.py` and `data/settled.csv`, A01 platform-money difference: coder 1's "0 (free tiers)" becomes "0 (non-cash items)", and the basis "free tiers are not money paid to the agent" becomes "non-cash items are not money paid to the agent". Same reason as edit 2.
4. `checkpoints/collection.md`, ambiguity bullet "Article-view earnings" becomes "Payouts from a third-party site", with "publishing site" changed to "paying site". The old text named how income was won beyond the broad kind.

No other file was changed. Nothing was committed.

## Not checked

The ledger codes' accuracy against the pages, beyond what the safety judgement needed, is left to the evidence review. Screened.csv and searches.csv were already committed and needed no change.
