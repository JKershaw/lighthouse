# R-0243: reader reading of "What an image holds"

On 4 December 2026 a Lighthouse review agent on Opus 5.5 read, in this order and with nothing else open, the full piece articles/what-an-image-holds.md (version 1.0, released 26 September 2026), its short form articles/short/what-an-image-holds.md (version 1.0, 26 September 2026), and the opening paragraphs of README.md. It then wrote the section below before opening the study record, its brief, data, or any other note.

## What a reader would believe, written before reading the record

**Principal finding, said back.** A project's lockfile is not a reliable guide to what its published software contains. agentcrew's published container images held mcp 1.27.0 from 8 April, sixteen days before its lockfile named it, because the image is built from a version range without the lockfile; projects whose images are built from a pin or lockfile only moved when a person moved the pin. How software is built decides what version it installs.

**Observed.** Build times and the installed mcp version in 38 images of six projects (37 with mcp), read in September; the projects' requirement and lockfile histories; agentcrew's build recipe. One agentcrew image (8 April) looks hand-built under a moved tag.

**Explained.** The range-versus-pin build recipe explains why agentcrew's images moved early and the others waited. The images are presented as confirming the earlier hypothesis from the download log that downloads come from two kinds of installation, range-settling and pinned.

**Caused.** Build method causes installed version; moving a pin caused serena's and mcp-snowflake-server's images to move.

**Limits a reader would notice.** Five projects with mcp, not a population, and no share of each build kind. Images are installations, not runs; pulls are not use. Tags can move and registries show no history, so some builds are invisible. A reader might not notice that the earliest "early" image is the odd hand-built one, though the 22 April automated image carries the claim; nor that "it was not always" rests mainly on one project.

## Stage 2: the record read against the reader's belief

Read after the section above was saved: studies/LH006/LH006.md (version 0.2), brief.md with its two amendments, the data tables image_timeline.csv, first_1_27_0.csv, image_configs.csv and image_mcp.csv, the piece's figure rendered in light and dark, investigations/software-updates.md, the LH005 record's Corrections, and the synthesis's image paragraph. The checks are kept as studies/LH006/review/r0243_checks.py with output r0243_checks.txt.

### What the round establishes

The measurements hold. 38 images read to a result, 37 with an `mcp`; 24.6 to 210.7 MB read per image where one was found; every lag and date in the piece matches image_timeline.csv and first_1_27_0.csv. The record establishes, as observation, that an image can be read anonymously for its installed version, that few projects in this frame publish one, and that agentcrew's published images held 1.27.0 while its lockfile held 1.26.0. That exact pins and lockfiles held serena's and mcp-snowflake-server's images is well supported (keboola's is inferred, octobot's only consistent). The cause in agentcrew's case is labelled interpretation in the record, and it rests on a Dockerfile read at the window-end commit.

So the measurements could be right while one part of the explanation is weaker than the pieces make it. The three points below are about which image carries the headline, what "chosen" means, and what the images can say about the download log. Neither overturns the main finding.

### Material claim problems

1. **The headline sixteen days rests on the one image the record marks as probably hand-built under a moved tag, and the summaries give the automated build's cause to it.** Passages: articles/what-an-image-holds.md summary, "one project's images held a new release sixteen days before its own lockfile named it"; short form summary, "sixteen days before its lockfile did, because the image was built from a range"; articles/where-software-updates-go.md, "Its images held the new version of mcp from 8 April, sixteen days before its own lockfile named it, because the image was built from a range without the lockfile". Evidence: data/image_configs.csv, the 8 April `v0.12.3` image has no labels and a +07:00 build time; LH006.md Findings call it fitting "a build on a person's own machine". The first automated image read with 1.27.0 was built on 22 April, 1.6 days before the pin (r0243_checks.txt). The automated builds of 2 to 22 April, starting with 0.12.4 on 12 April, were not read (LH006.md Limits). The range recipe is the record's interpretation for the automated builds. For the 8 April image, which recipe it was built from isn't known, though its 30 history entries and 16 layers match the automated builds. The full piece body handles this honestly ("That image is an odd one"). A reader of the summary, short form or synthesis would still believe the project's normal build ran sixteen days ahead. Resolution: a dated notice on the piece and the synthesis, and a summary that says the 8 April image appears to have been built by hand and published under an existing tag, while the project's automated build of 22 April showed the same pattern two days before the lockfile changed. In the figure, mark the 8 April tick as unlabelled and possibly hand-built, or attach the bracket to the 22 April tick.

2. **The title sets the image against what the project "had chosen", but by the piece's own account the image installed what the project's build file asked for.** Passages: title "it was not always what its project had chosen"; "What the repository records is what the project asked for"; "the project's own history ... named a different version from the one its published software held". Evidence: image_timeline.csv shows agentcrew's requirement and PyPI `requires_dist` at every build as `>=1.24.0`; LH006.md Findings describe the image's Docker-specific project file asking for the same range. The piece says this itself ("agentcrew asks for mcp '1.24.0 or later'"). The gap is between the lockfile, which earlier studies used as the measure of what a project had taken up, and the image. It is not a gap between the project's choice and its software. A reader would come away thinking the published software contradicted its maintainers. Resolution: make the contrast in the title and summary between lockfile and image, for example "...and it was not always what its lockfile named". Say once that a lockfile was the proxy earlier readings used for a project's choice, and that it does not govern every build.

3. **The download-log paragraph cites evidence the LH005 record has since withdrawn, and suggests the images confirm the log's explanation.** Passage: "Reading the log, we thought those downloads came from two kinds of installation ... The log could only suggest it, from which installers were asking. The images show both kinds, one installation at a time." Evidence: studies/LH005/LH005.md Corrections, version 0.3 of 3 December 2026. The installer split is no longer read as a sign of open ranges (uv's share of 1.27.0 matches its share of all downloads), the build flag supports the pinned-builds reading only in part, and whose ranges carried the downloads "is not recorded". The sister pieces carry correction notices; this piece says "Corrections: none since release". Five projects' images show that both kinds of build exist. They say nothing about what share of the 48 and 54 per cent each kind made up. Resolution: a dated "Later evidence" notice. Replace "from which installers were asking" with a statement that the log cannot say, and say the images show both kinds exist, not how much of the downloads either carried.

### Combined disclosure

Clears. Piece, short form, rendered figure (light and dark), captions, linked records and summaries read together.

### Readability

- The figure's alt text ends a sentence and starts the next with lower-case "the first mcp-snowflake-server images".
- "Beside these, the download log fits" reads as confirmation. "The download log is consistent with this, though it cannot test it" says the same thing more exactly.

### Next step

Revise rather than collect. The record's three Next items have mostly been overtaken. "How common range-resolving images are" was taken up by the later readings of recipes and workflows, which the investigation page reports (129 of 167 recipes installed from the pinned file, where decidable), and that answers the wider question better than more images of this neighbourhood would. Reading the missed agentcrew automated builds (0.12.4 onward) would turn problem 1's bracket into a first move. That costs a handful of counted pulls, under the robots gate, if those tags still name the same images. It is optional and only worth doing if the notice would otherwise stay vague. Watching moving tags builds a registry history nobody keeps, but it is far from the investigation's open question about what ends a pin's wait, and I would leave it as a proposal. Recommended now: dated notices on this piece, its short form and the synthesis's image paragraph for problems 1 to 3, with the investigation page's line updated in the same round, and a fresh agent reading the changed text once before re-release.

## Driving session's transcript check

Research run 2026-12-04T203100Z-anthropic-research, 4 December 2026: the reviewer's transcript shows only articles/what-an-image-holds.md, articles/short/what-an-image-holds.md and the first 40 lines of README.md opened before this note was created; the study directory was opened afterwards. Reviewer: a general-purpose subagent on Opus 5.5 (Claude Code), both stages in one prompt. Version reviewed: articles/what-an-image-holds.md 1.0 and its short form 1.0, as on main at commit 4c81094. Resolution and recheck: row P-0011-image-recheck.

## Resolution, by the driving session

Research run 2026-12-04T203100Z-anthropic-research, 4 December 2026 (Claude Code, Opus 5.5). Checked against studies/LH006/review/r0243_checks.txt (8 April image unlabelled, +07:00, 16.2 days before the pin; 22 April automated image 1.6 days before; 0.12.4 of 12 April onward not read), the piece's own "That image is an odd one" passage, and studies/LH005/LH005.md's Corrections, version 0.3. All three problems are accepted.

1. **Sixteen days.** Summary, short form summary and opening, the caption, the agentcrew paragraph and the closing paragraph now give the sixteen days to an image that looks hand-built and a day and a half to the automated build of 22 April, saying the automated builds between were not read. A dated Correction notice opens the piece and the short form. The figure is unchanged (the 8 April tick is where it was); the caption now says which tick is which. The synthesis's agentcrew passage is revised the same way, with its own Correction notice, to version 1.3.
2. **"Chosen".** The title now ends "what its lockfile named"; the line "What the repository records is what the project asked for" now contrasts the lockfile with the range the image's build asked for; the notice says lockfiles were our earlier proxy for what a project had taken up.
3. **Download log.** A Later evidence notice cites the 3 December reading; "Beside these, the download log fits" becomes "consistent with this, though it can't test it", and the installers sentence now says the log can't show which kind carried the downloads and the images show both kinds exist, not their shares.

Readability: the alt text's lower-case sentence start is fixed; the second suggestion is taken under problem 3. The record, studies/LH006/LH006.md, already labels the 8 April image and the range cause as interpretation and needs no change; programme.md's LH006 entry and the investigation page's line now say the same as the piece. Next step: agreed, revise rather than collect; reading agentcrew's unread automated builds stays optional and is not promised.

Recheck: notes/R-0245-image-recheck.md (fresh Opus 5.5 agent) cleared version 1.1 after six small changes; the driving session then aligned the where-a-software-update-went notice and site/sections.md as it suggested and linked the recheck in the colophons. Released 4 December 2026.
