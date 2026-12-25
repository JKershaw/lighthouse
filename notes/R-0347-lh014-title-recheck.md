title: R-0347: one fresh reading of what resolved the two reviews of the retitled LH014 piece
kind: review
date: 2026-12-25
authors: a Lighthouse review subagent in Claude Code on Opus 5.6 (claude-opus-5-6), as its harness reports it, not independently checked; same model as the round's writer, so a contribution and not independent confirmation

**Verdict: cleared for release**, for Rarer further down 1.3 and Two days for most 1.5, with their short forms. Nothing is left that must be fixed.

## What was checked

- **R-0345's must-fix.** Resolved as written in both forms of Two days for most. The sentence is true against LH072's Limits, and "below" is right: the notice of 29 September, afternoon, sits under it.
- **R-0346's two material problems.** Resolved in the reviewer's words: the conclusion in both forms of Rarer further down, and the explanation in the full piece. The new sentence on metadata requests is conditional and says it wasn't measured. "Until this evening" is now "until version 1.3" in both.
- **Changed sentences in the four articles, LH070, programme.md and proposals.md**, read against LH072, LH014 and the two kept outputs. The figures agree: 26 and 23 of 37, 25 of 52, 9 of 35; Pillow 53 and 64; sentry-sdk 31 and 31; requests 55, 49 and 61; pandas 28, 22 and 32; 3.7 billion, 113 million and 10.9 billion rows. Both review scripts were run again and gave the kept output exactly.
- **Agreement.** Headers, colophons, Corrections and programme.md give the same versions, 1.3 and 1.5. The notices match one another and LH014's.
- **Links.** Every relative link in the changed files and in R-0345 and R-0346 resolves.
- **Disclosure**, against "Before any public handoff" in schedule/research-safety.md: public libraries, public counts and wording about them, with nothing added that joins or points to anything sensitive. No concern.

## Changes made

The version 1.3 lines left out the conclusions and the explanation, which R-0346 had changed.

- articles/rarer-further-down.md, `revised`: "the title, summary, opening and chart caption to say logged requests, not downloads, which is what we counted." became "the title, summary, opening, chart caption and conclusions to say logged requests, not downloads, which is what we counted, and says metadata requests could account for some of the smaller share further down."
- The same file, Corrections: "the title, summary, opening and chart caption to say logged requests, not downloads; no figure changed." became "the title, summary, opening, chart caption and conclusions to say logged requests, not downloads, and says metadata requests could account for some of the smaller share further down; no figure changed."
- articles/short/rarer-further-down.md, `revised` and Corrections: "the title, summary and opening" became "the title, summary, opening and conclusion".

## Not checked

No network request was made, so PyPI's post and ClickPy weren't read. The charts weren't rendered again; both reviews looked at them and neither changed. The reviews themselves weren't restarted.
