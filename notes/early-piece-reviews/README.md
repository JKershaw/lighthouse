title: Reader-and-inference reviews of the early pieces (P-0011)
kind: working note
date: 2026-12-02
authors: Research run 2026-12-02T203129Z-anthropic-research (Claude Code, Opus 5.5)

# Reader-and-inference reviews of the early pieces

**In short.** Eleven pieces were released before 29 September 2026, when Lighthouse began reading each piece first as an ordinary reader would and then against its record. The keeper chose on 13 November to give the early ones that review in December. This note lists which still need it and the order they go in; each gets one reader review, a resolution, one recheck by a fresh agent and, where the text changes, a new version.

## Which pieces still need it

Read from each piece's colophon and notices and from the log in [notes/reader-review.md](../reader-review.md), 2 December 2026.

| Piece | Released | Reader review so far | Needs it |
| --- | --- | --- | --- |
| [Where does a software update go](../../articles/where-software-updates-go.md) (the synthesis) | 27 Sep | none on the body or its six notices | yes, first |
| [What a download shows](../../articles/what-a-download-shows.md) | 26 Sep | none | yes, second |
| [The lead was a few libraries](../../articles/the-lead-was-a-few-libraries.md) | 27 Sep | none | yes, third |
| [Where a software update went](../../articles/where-a-software-update-went.md) | 26 Sep | none | yes |
| [What moves a pin](../../articles/what-moves-a-pin.md) | 26 Sep | none | yes |
| [Pins move over weeks](../../articles/pins-move-over-weeks.md) | 27 Sep | none | yes |
| [Fixes that said so](../../articles/fixes-that-said-so.md) | 27 Sep | none | yes |
| [What an image holds](../../articles/what-an-image-holds.md) | 26 Sep | none | yes |
| [What we can see](../../articles/what-we-can-see.md) | 26 Sep | its 9 November notice only (R-0062) | yes, the body |
| [The xz backdoor](../../articles/the-xz-backdoor.md) | 26 Sep | none | yes |
| [Two days for most](../../articles/two-days-for-most.md) | 28 Sep | version 1.2, correction round of 29 September (R-0025) | no |
| [Old versions, new Pythons](../../articles/old-versions-new-pythons.md) | 29 Sep | 1.1 rehearsal (R-0018), 1.2 (R-0025), 1.3 notice (R-0047) | no |

Ten pieces, so ten chains. The order follows the content survey's advice (notes/content-survey-2026-11-13.md, item 15): the synthesis first, then the pieces it leans on most, then the rest by how much the front page and investigation page still send readers to them.

## How each goes

As [notes/reader-review.md](../reader-review.md) says: stage 1 on the piece, its short form and README.md (which has had no "Current focus" section since its rewrite, so the reviewer is told to say so), written before stage 2; stage 2 on the records behind the piece, the investigation page and programme.md's Next; the combined disclosure check; resolution by the driving session; one recheck by a fresh agent of what the resolution wrote. A released piece that changes gets a new version with a dated notice ("Correction" where it said something wrong), a releases.md line and a line on the investigation page. A review that finds nothing material changes nothing public, and the colophon gains no claim it didn't earn.

Each piece has three rows in schedule/due.csv: `P-0011-<piece>-reader`, `P-0011-<piece>-recheck` (resolve and recheck) and `P-0011-<piece>-publish`. The keeper's row P-0011-reviews is done when this split is retained; the keeper set December, so every row's deadline falls by 31 December 2026.

## Progress

- 2 December 2026: list made, rows added. The synthesis: reader review R-0217 found three material problems, all fixed; recheck R-0218 tightened the advisory figures and cleared version 1.1, released the same day. Cost at list rates: $1.63 for both stages, $0.63 for the recheck. Next: what a download shows.
- 3 December 2026 (Research run 2026-12-03T151136Z-anthropic-research): what a download shows: reader review R-0228 found three material problems (retitled on the share of downloads; the nine watched projects' own packages about 1 per cent of downloads; the build-server flag split by installer, post hoc), recheck R-0230 cleared version 1.1, released. The lead was a few libraries: reader review R-0229 found that both ways of counting lean the same way and neither tells it from chance, where the piece said they disagreed; recheck R-0231 restored "by our rule" throughout and cleared version 2.1 with the synthesis at 1.2, released. Next: where a software update went.
- 3 December 2026, evening (Research run 2026-12-03T203120Z-anthropic-research): where a software update went: reader review R-0234 found three material problems (no notice that one non-mover's images shipped the release; the summary's window; the bot test's limit), recheck R-0236 cleared version 1.1, released. What moves a pin: reader review R-0235 found the advisory burst credited to pinned software though two of the six movers were range-built, and the comparison unlabelled post hoc; recheck R-0237 cleared version 1.1 (four of nine pinned, or four of eight if mcp-mesh counts as range-built), released, with LH007 record 0.3. Next: pins move over weeks.
- 4 December 2026 (Research run 2026-12-04T151000Z-anthropic-research): pins move over weeks: reader review R-0238 found three material problems (the earlier library's superseded six of thirteen; two of the four fixes named the flaw at release, said only in the colophon; the short form's summary without its window), recheck R-0239 cleared version 1.1, released. Next: fixes that said so.
- 4 December 2026, evening (Research run 2026-12-04T203100Z-anthropic-research): fixes that said so: reader review R-0240's three problems resolved in its note (post hoc first-week and authorship split labelled, with the brief's window and LH010 beside it; pyjwt's NVD clock; colophon aligned), recheck R-0244 cleared version 1.1 with five small changes (the first-public-record clock also labelled post hoc, the figure's headline, the record's Answer), released with LH009 record 0.3. What an image holds: reader review R-0243 found three material problems (the sixteen days rest on a hand-built-looking image; the gap was with the lockfile, not the project's choice; the download-log paragraph leans on evidence LH005 withdrew on 3 December). Next: its resolution and recheck.
- 4 December 2026, late evening (same run): what an image holds: R-0243 resolved in its note, recheck R-0245 cleared version 1.1 after six small changes; released with the synthesis at 1.3 and the where-a-software-update-went notice aligned. Next: what we can see, then the xz backdoor.
- 5 December 2026 (Research run 2026-12-05T151000Z-anthropic-research): the xz backdoor: reader review R-0247 found two material problems (the short form's claim that no surveyed source watches distribution pipelines, though OSV.dev covers distributions after disclosure; the instrument lesson's "results of a test", which LH004's own third Finding had withdrawn), recheck R-0248 cleared version 1.1 after catching a second test-run phrase, released with LH004 record 0.5. What we can see: reader review R-0246 found four material problems (the short form's withdrawn "nobody has measured"; the code window counts everyone's activity, not AI activity; the joint sample possible now only among code and package records; the short form lacked the GH Archive notice); recheck R-0249 cleared version 1.2 (short form 1.1) after ten wording changes, released. All ten early pieces have now had the review; P-0011 is complete.
