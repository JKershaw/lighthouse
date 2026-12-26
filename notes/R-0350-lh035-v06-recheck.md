# R-0350: recheck of LH035 record 0.6 and the map piece's notice of 26 December

**In short.** Cleared for release: version 0.6 of the record, 1.4 of the piece and 1.3 of the short form. Every must-fix is resolved. The new sentence saying the true gap was "at least that" went further than the paper allows, so I narrowed it; eight other small wording changes are listed below.

**Reviewer.** A fresh subagent in Claude Code, Opus 5.6 (claude-opus-5-6, as its harness reports), 26 December 2026.

**Checked**
- **Must-fixes.** R-0348's three and R-0349's one are resolved in both pieces, the record, programme.md and the table. Three places still gave the 9.5 per cent without saying that the logs were among the sources; they now do.
- **"At least that".** The arithmetic is right: a certificate no method saw was not in the logs, so counting it could only raise the share. But the sentence also took the 9.5 per cent itself as a floor. Certificates can be logged first in a preliminary form, a precertificate (general knowledge, not from the paper), and a search of the paper's text found no mention of them. If it counted those certificates as missing, 9.5 may be too high.
- **Pages.** I read the paper and Google's post again at 15:20 UTC through scripts/lh_fetch.py; both hashes match the readlog. The post says existing graphs stay on the website, as well as the API, until 20 May 2027, and in the public dataset indefinitely. No copy was kept in the repository.
- **Figures.** Both certificate scripts reproduce their kept output. sources.md was in step with its data before my edits, and I rebuilt it after them.
- **Agreement.** The two pieces, the record, programme.md, observations.md and site/sections.md give the same versions, dates and certainty.
- **Combined disclosure.** This version clears the check, my changes included.

**Changed**
- Piece, notice: "Certificates that none of its methods saw aren't counted, so the true gap in those twelve logs was at least that." is now "Certificates that none of the paper's methods saw aren't counted, and counting them could only make that share bigger."
- Piece, revision line for 1.4: "would stop mapping the dependencies of newly published versions" is now "would stop working out the full web of dependencies for newly published versions on four package registries". Direct dependencies are still listed.
- Piece, Why it matters: "a complete, free list" is now "a free and complete list". In a list set off by commas it read as two items.
- LH035.md, In short: "of those its authors saw" gained ", in the logs or elsewhere".
- LH035.md, Certificates: added at the end, "It doesn't say whether a certificate logged only in its preliminary form, a precertificate, was counted as logged; if not, 9.5 per cent may be too high."
- programme.md, LH035's answer: "of the certificates its authors saw then" gained ", in the logs or elsewhere".
- programme.md, checkpoint of 26 December: "the one row that rested on an extract" is now "the one row that rested wholly on an extract", since two other fields still rest on one.
- instruments.json, the certificate logs' row (I16): "certificates seen in early September 2016" is now "certificates seen, in the logs or elsewhere, around the start of September 2016".
- instruments.json, Open Source Insights' row (I29): "published after that date" is now "published from then on", since the change starts on the 14th.

**Left for the session**
- notes/closeout-2026-12-26-lh035.md still holds the placeholder "SPEND".

**Not checked**
- CISA's and Packagist's pages, which I compared only with the retained facts; whether the graphs stopped; a site build; the figure, which is unchanged.
