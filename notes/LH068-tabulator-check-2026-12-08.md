# LH068 tabulator: fresh check against the brief, 8 December 2026

- **Title:** LH068 tabulator check (studies/LH068/scripts/tabulate.py against studies/LH068/brief.md, protocol 0.1)
- **kind:** tabulator check
- **date:** 2026-12-08
- **checker:** Claude Opus 5.5 (claude-opus-5-5), in Claude Code, as a subagent; it wrote none of the brief, collector, synth or tabulator. Read-only on the repository except this note; no network request; synthetic data only (scripts/synth.py and the invented fixtures below); LH041's data was not read or run.

**In short.** The tabulator implements most of the brief faithfully, and it prints no package name and no code. Five things must be fixed before it analyses a wave. (1) The post hoc view keeps packages whose every version falls outside the window in the reading rule's denominator, where LH041's code dropped them, and this flips choice 1's verdict on synthetic data. (2) The stop flag treats a provisional structure poll as final. (3) R9 leaves trusted-publisher versions out of (b)'s three-group readability count, which the brief does not. (4) Latency and "document at first read" use a read that came before the record or never looked at the version. (5) Two (b) figures have denominators that count unknowns as "no" or narrow the measure. The other R-readings are sound.

## What was checked

Read in full: the brief; tabulate.py (574 lines); collect.py (the input format: meta.json, qualifying.csv with `has_ranges` 0/1 and `;`-joined versions, npm-extract.jsonl.gz with per-version `time/listed/doc/publisher/publisher_is_maintainer/trusted_publisher/attestation`, per-package `status`, which can be 200, 404, 410, 401/403/429, "not fetched", "unavailable" or "unread after wall", plus a `parse_error` key on 200); synth.py; LH041 tabulate.py lines 140–240 (cluster block, post hoc filter); LH041 review/simultaneous_starts.py; LH041 review/groupings_b_unknown.py.

Item by item against the brief:

| Brief item | Verdict |
|---|---|
| Trigger: first t with ≥10 distinct packages in (t−72h, t]; anchor = earliest in span | Correct (tabulate.py:150–165). Fixtures: 9 packages at T0 + 1 at exactly T0+72h gives no wave; 1 s earlier gives a wave anchored at T0; ten records at one instant give trigger = anchor = that instant. |
| Membership [anchor−3d, anchor+14d]; later wave triggered only after the earlier close | Correct (169–173). R2 also draws a later wave's *members* only after the earlier close (no record in two waves). The brief does not say this; it is a reading that removes no record from the population and does not change a measure. Acceptable. |
| Late-recorded earlier wave (>½ of registry-dated versions before anchor−3d); not toward stop | Correct (367–371, 556). See suggestion S5 on labelling. |
| Structure poll: last retained poll on/after close with every member active; else last before close, later-recorded members unknown; no packument/placeholder → unknown | Correct as a choice of poll at a given as-of (375–402). "Active" matches collect.py's selection (R5). But see must-fix M2: the poll is provisional until a later poll shows it is the last. |
| Brief's view: all registry-dated versions | Correct (411). |
| Post hoc view (choice 1) | Versions are filtered correctly. The package denominator is not LH041's: **M1**. |
| Choice 2 reported, not tested | Correct (491). |
| Choice 3: gaps between consecutive group starts, ≤60 s and =0, in both views | Correct, and the same computation as LH041 simultaneous_starts.py (sorted starts, gaps, `g == 0`, `g <= 60`). Times are cut to whole seconds by `ts()`, as LH041's `%SZ` table was. Also printed under b′, which is extra and harmless. |
| Choice 4 (b′): drop a code on >10% of known-maintainer packages; package left with no code → unknown; reading rule reapplied | Correct, and the same as groupings_b_unknown.py (`c > 0.10 * len(known_m)`, denominator = packages with known maintainers before any drop, all-dropped package not eligible) (206–216). Under the post hoc view the denominator inherits M1. |
| Reading rule (unknown if <½ have registry time and known maintainers; reach ≥2 / 1 / 0) | Same as LH041's (226–230). |
| (b) linkage only through the same (package, version) with a surviving document at both polls | Correct (189–197; R8). Using other waves' versions to link is within the brief's rule. |
| (b) groups each class published in; spans; b′ grouping | Correct for non-trusted versions (R9). The readability count is changed: **M3**. |
| (b) shares | Publisher observed, current maintainer and trusted publisher are correct. Attestation has the wrong denominator: **M5**. |
| Trusted-publisher versions out of span detection, reported apart | Correct (254–256). |
| Service-like classes | Correct (427–436). An unknown `publisher_is_maintainer` (None) correctly prevents "never a maintainer". |
| Unlinked classes; "weak" if unlinked hold >¼ of observed versions | Classes are detected correctly (263). The denominator for "weak" leaves out trusted versions: S1. |
| (b) readable: ≥3 groups with an observed publisher and observed ≥½ of registry-dated in-window versions | Coverage half is correct and includes trusted versions; the group count excludes them: **M3**. |
| Choice 1 / choice 4 verdicts | Logic is correct (466–470). The choice 1 verdict is wrong in practice through M1. |
| Missing evidence: missed poll, 404, unread, wall, publisher unknown, registry time unknown, ranges only, withdrawn | Handled. Fixture c5 (429 wall, unread after wall, no `time` entry, a ranges-only record, a record with an empty package) ran without error and counted as the brief says. Withdrawn records are read from the as-of poll (R1), which is equivalent to "from the first poll that sees it withdrawn" for any as-of run. |
| Coverage per poll and per wave | Present. Two per-wave items are wrong: **M4**. |
| No package name beside a code | Confirmed. No output file or stdout line contains a package name or a poll code. Classes are renumbered C001…. grep over the synth run's tables and stdout and the fixtures' tables for `pkg-NNNN`, `pNNNN`, `mNNNN` and the fixture names found nothing. |

R1–R10: R1, R3, R4, R5, R6, R7, R8 and R10 fill mechanical gaps without changing a measure. R2 is acceptable (above). **R9 changes the readability measure** (M3).

## Must fix

**M1. The post hoc view's package denominator differs from LH041's choice 1 (tabulate.py:410–414, 226).** The brief fixes LH041's post hoc choice 1 "in advance". In LH041 tabulate.py (post hoc branch, around line 166) a record keeps only its versions with no registry time or an in-window one, and then `rs = [x for x in rs if x["vers"] or x["ranges"]]`. So a package whose every enumerated version is registry-dated outside the window, with no range, *leaves* the wave's npm packages: both the reading rule's denominator and b′'s 10% base. LH068's tabulator passes the same `npm_pk` to both views, so such packages stay in the denominator and count against "known". That pushes the post hoc reading toward "unknown" and manufactures "does not fit" on choice 1, most of all in late-recorded waves. Demonstrated, on synthetic data: fixture c4 (10 packages, 4 with only out-of-window versions) gives post hoc "unknown" (0.3) and choice 1 "does not fit"; with LH041's filter it gives "spread across clusters" (0.5) and "fits". synth.py's V02 goes from "unknown" (0.25) to "spread" (1.0), and V01's post hoc share from 0.968 to 0.992. Fix: compute the post hoc view's package list as LH041 did and pass it to `groups_and_reading` for `posthoc` and `posthoc_bprime`:

```python
ph_pk = sorted({r["package"] for r in mem if r["package"] and (
    r.get("has_ranges") in ("1", 1, True) or
    any(not rt[(r["package"], v)] or lo <= rt[(r["package"], v)] <= hi for v in r["versions"]))})
for view, ks, pks in (("brief", dated, npm_pk), ("posthoc", inwin, ph_pk)):
    pf = pfirst(ks)
    views[view] = groups_and_reading(pks, pf, maint, False)
    views[view + "_bprime"] = groups_and_reading(pks, pf, maint, True)
```

Also report the post hoc view's package and record counts in waves.csv. The choice 4 size test ("100 or more npm packages") can stay on the wave's full count. The docstring should say this follows LH041's filter.

**M2. The stop flag counts a provisional structure poll as final (tabulate.py:375–385, 561–563).** The structure poll is "the last retained poll on or after the close at which every member was active", so it can only be known once a later poll exists at which some member is no longer active, or once the as-of time is past the earliest end of a member's 21-day activity. At as-of 2026-12-28T1410Z the synth run reports structure poll 2026-12-28 and counts the wave "with a structure poll retained". At as-of 2027-01-03 the structure poll is 2027-01-03, and from 2027-01-04 it stays 2027-01-03 (output below). For a second wave, `stop_two_waves_met` would turn true at the first poll after the close. Stopping there would end polling about four days early and make that poll the structure poll, which changes a measure through the stop rule. Fix: mark the structure poll final only if a retained poll after `sp` exists (or `polls[-1]["started"] > min_q newest_q + 21 days`), print "(provisional)" otherwise, and count only final structure polls in `waves_counting_with_structure_poll_retained` and `stop_two_waves_met`.

**M3. R9 removes trusted-publisher versions from the "≥3 groups with an observed publisher" readability count (tabulate.py:254–256, 261, 266; docstring R9 lines 43–46).** The brief leaves trusted versions out of *span detection* only. Its readability rule is "at least 3 groups each have a malicious version with an observed publisher", and a trusted version has an observed publisher. The code's own coverage test (`observed`) includes them, so the two halves of the rule disagree. Fixture c3 (3 groups, one whose only observed version names a trusted publisher; coverage exactly ½) reads "inconclusive", groups with a publisher 2 of 3. Under the brief it is readable ("each group under its own publishers"). Fix: add the group to `groups_with_pub` before the `trusted` `continue`, and edit R9. Otherwise this is a brief amendment, not an implementation reading.

**M4. Latency and "document at first read" use the wrong read (tabulate.py:337–341, 446–452).** `first_read(name)` is the package's first 200 read at any poll. If the package had an earlier qualifying record (another wave, background, or a member published days before the version's own record), that read precedes the version's record, and its `record_versions` does not contain the version. Fixture c2b (10 packages each with an earlier record, then a wave record for a new version): median latency **−66.8 hours**, and "document at first read" 5 of 15, although every version's document was present when first read. Fix: for each key, use the first poll at which `ver[key]` has an entry (the package was read with that version in its record set), whatever the status. That is `ver[key][0]` for doc at first read, and its package entry's `read_utc` for latency. Count 404/410 reads as reads for "first poll that read its package", or say that only 200 counts.

**M5. Two (b) figures count unknown as no, or narrow the measure without a stated reading.**
- (a) `share_inwin_attestation` (tabulate.py:424, 488) divides by all in-window versions, including those whose document was never seen, for which attestation is unknown ("Unknown is never no"). Fix: denominator = in-window versions with a document seen at any poll. Print numerator and denominator.
- (b) The class count (tabulate.py:249–258, 275) is taken over registry-dated *in-window*, non-trusted versions only. The brief asks for "the number of distinct publisher classes … on the wave's malicious versions" (the in-window restriction is stated for the shares, not for this count). Fix: also report the class count over all the wave's versions with an observed non-trusted publisher, and say in a new R11 which count the outcome uses. Spans stay on the post hoc groups.

## Suggestions

- **S1** (273): "weak" uses observed versions minus trusted ones as its base. The brief says "observed versions". Either use `observed`, or state this in R9/R11. The difference only matters when trusted versions exist.
- **S2** (164): the anchor is the earliest `published` in the span, including rows with an empty package (records with no named package). Literal, but say so in R2, or anchor on rows with a package.
- **S3** (338–341, 353–355, 446): a 200 with `parse_error` counts as "read" although nothing was extracted, and a 410 lands in "unread or walled". Count parse errors apart, and 410 with 404 as "no registry record" (or state it).
- **S4** (365): `versions_not_enumerated_records` counts only records with ranges and no versions. A record with neither (collect.py writes it with `has_ranges` 0) is a package with nothing enumerated and is not counted anywhere. Count it too, or report it apart.
- **S5** (520–522, 533): for a late-recorded wave the brief asks that publishers be "labelled as read long after publication". Only the wave line carries a flag. Add the label to that wave's (b) lines and to waves.csv.
- **S6** (457): `ok_polls[-1]["started"].date()` fails if a retained meta.json lacks `started`. Guard it.
- **S7** (152–165): the trigger search is O(n²) per wave. That is fine at the expected size (a few thousand rows), but a two-pointer window would be safer if OSV publishes many qualifying rows.

## Test code and output (synthetic, invented data only)

Replay: `S=$(mktemp -d) && python3 -I studies/LH068/scripts/synth.py $S/data && python3 -I studies/LH068/scripts/tabulate.py --data $S/data --out $S/tables` reproduced studies/LH068/review/tabulate-dryrun-synthetic-output.txt line for line for the full as-of run.

M2, the structure poll moving with as-of (synth data):

```
asof 2026-12-28T1410Z:  structure poll 2026-12-28T1410Z  (counted "with a structure poll retained: 1")
asof 2027-01-03T1410Z:  structure poll 2027-01-03T1410Z
asof 2027-01-04T1410Z:  structure poll 2027-01-03T1410Z
```

Fixture builder (edge.py; run as `python3 -I edge.py <repo> <workdir>`):

```python
import csv, gzip, json, os, subprocess, sys
from datetime import datetime, timedelta, timezone
REPO, WORK = sys.argv[1], sys.argv[2]
TAB = os.path.join(REPO, "studies/LH068/scripts/tabulate.py")
T = lambda s: datetime.fromisoformat(s).replace(tzinfo=timezone.utc)
iso = lambda d: d.strftime("%Y-%m-%dT%H:%M:%SZ")

def write_polls(d, days, recs, pk, special=None):
    special = special or {}
    for day in days:
        label = day.strftime("%Y-%m-%dT%H%MZ"); p = os.path.join(d, label); os.makedirs(p, exist_ok=True)
        q = [r for r in recs if r["pub"] <= day]
        with open(os.path.join(p, "qualifying.csv"), "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["id","package","published","modified","n_versions","versions","has_ranges","origin_sources","first_import","terms"])
            for r in sorted(q, key=lambda r: (r["pub"], r["id"])):
                w.writerow([r["id"], r["package"], iso(r["pub"]), iso(r["pub"]), len(r["versions"]), ";".join(r["versions"]),
                            int(not r["versions"]), "syn", "", "generic:x"])
        act = {}
        for r in q:
            if r["package"] and r["pub"] >= day - timedelta(days=21):
                act.setdefault(r["package"], set()).update(r["versions"])
        with gzip.open(os.path.join(p, "npm-extract.jsonl.gz"), "wt") as f:
            for name in sorted(act):
                st = special.get(label, {}).get(name, 200)
                e = {"package": name, "status": 200 if st == "placeholder" else st,
                     "read_utc": iso(day + timedelta(minutes=2)), "bytes": 1, "sha256": ""}
                if e["status"] == 200:
                    e["maintainers"] = sorted(pk[name]["maint"]); e["placeholder"] = st == "placeholder"; e["record_versions"] = {}
                    for v in sorted(act[name]):
                        x = pk[name]["versions"].get(v, {})
                        doc = x.get("doc_until") is None or day <= x["doc_until"]
                        e["record_versions"][v] = {"time": iso(x["time"]) if x.get("time") else None, "listed": doc, "doc": doc,
                            "publisher": ("P" + x["pub"] + "@" + label) if doc else None,   # codes differ per poll
                            "publisher_is_maintainer": (x["pub"] in pk[name]["maint"]) if doc else None,
                            "trusted_publisher": x.get("trusted", False) if doc else None,
                            "attestation": x.get("att", False) if doc else None}
                f.write(json.dumps(e) + "\n")
        json.dump({"started": iso(day), "outcome": "poll retained", "counts": {}, "active_packages": len(act)},
                  open(os.path.join(p, "meta.json"), "w"))
# run(name, days, recs, pk, special, grep): writes the polls, runs tabulate.py, prints stdout and chosen waves.csv columns.
# Cases: c1 (9 at T0 + 1 at T0+72h), c1b (10th at T0+72h-1s), c1c (10 at one instant), c2/c2b (earlier records of the
# same packages), c3 (3 groups, one only trusted; coverage 1/2), c4 (4 of 10 packages only out-of-window; 404 x2,
# placeholder x1), c5 (429 wall, unread after wall, no time entry, ranges-only record, empty-package record).
```

(The full script, about 150 lines, was run from the session scratchpad. Every case is specified in the comment above and can be rebuilt from `write_polls`.)

Output, abridged to the lines that matter:

```
c1_boundary_72h_exact   no wave has triggered
c1b_boundary_inside     trigger 2026-12-12T23:59:59Z, anchor 2026-12-10T00:00:00Z
c1c_ties                trigger 2026-12-10T00:00:00Z, anchor 2026-12-10T00:00:00Z, npm_packages 10
c2b_negative_latency    latency_hours_median -66.8, latency_hours_max 20.2, versions_doc_at_first_read 5 (of 15),
                        versions_publisher_observed_any_poll 15
c3_trusted_readability  posthoc groups 3; (b) posthoc inconclusive; groups with a publisher 2 of 3; trusted apart 1;
                        share publisher observed 0.5
c4_posthoc_denominator  brief: spread across clusters (0.7); posthoc: unknown (0.3); choice 1: does not fit
  with M1's patch:      posthoc: spread across clusters (0.5); choice 1: fits
c5_missing              records 12, npm_packages 11, versions 10, registry time 10->7, not enumerated 2, packages read 9 of 11;
                        no error
synth V02 with M1's patch: posthoc spread across clusters (1.0) (was unknown, 0.25); choice 1: fits (was does not fit)
synth V01 with M1's patch: posthoc known share 0.992 (was 0.968)
```

M1's patch was applied to a copy of tabulate.py in the scratchpad, never to the repository.

## Not checked

- collect.py's network behaviour, lh_fetch.py, robots handling, the term regexes (LH041 waves.py) and the defanging. collect.py was read only as the input format.
- npm's trusted-publisher documentation (studies/LH068/readings/…) and whether `trustedPublisher` means what R9 and the brief assume.
- Behaviour on real OSV or registry data, and run time at large sizes.
- The ranking and selection of active packages over the 3,000 ceiling, and its effect on structure-poll "maintainers unknown".
- Whether the `--asof` filtering by label order matches poll start order if labels were ever written out of order.

## Recheck of the resolution (8 December 2026)

- **Rechecker:** Claude Opus 5.5 (claude-opus-5-5), in Claude Code, as a subagent; a fresh agent that wrote none of the brief, the tabulator, its edits or the check above. Read: this note, the brief's measure, clock, coverage and stop paragraphs, `git diff HEAD -- studies/LH068/scripts/tabulate.py` (66 insertions, 26 deletions; working tree uncommitted at the time of reading), the edited regions of tabulate.py in full, and collect.py's packument extract (to confirm that a 200 with `parse_error` carries no `record_versions`, and that a record with no npm package is written with package "" and `has_ranges` 0). Read-only on the repository except this section; no network request; synthetic data only (synth.py and the invented fixtures below); LH041's data was not read or run.

**In short.** M1 to M5 are resolved, and so are S1, S3, S5 and S6; S4 is taken with one labelling nit. No edit changes a brief measure, and I found no new bug in the tabulator. One thing must still be done before the edit is committed: the saved dry-run output (studies/LH068/review/tabulate-dryrun-synthetic-output.txt) no longer matches what the replay prints, so it must be regenerated.

| Item | Verdict | Where, and evidence |
|---|---|---|
| M1 post hoc denominator | **Resolved** | tabulate.py:437–443 keeps a member record in the post hoc view only if it has a range or a version that has no registry time or an in-window one. This is LH041's filter as the check quotes it, applied per record and then collapsed to packages. The view's packages are passed to both `posthoc` and `posthoc_bprime`, so b′'s 10% base follows the view. Choice 4's size test still uses the full count (502), as R11 says. The view's package and record counts are in waves.csv, and its package count is on stdout. Fixture c4 now gives brief 0.7, post hoc "spread across clusters" 0.5, choice 1 "fits", which is the check's patched result. Synth V02 gives post hoc 1.0 "spread" and choice 1 "fits", and V01's post hoc share is 0.992, both as the check predicted. A record with a package, no versions and `has_ranges` 0 leaves the post hoc view (c5: 11 of 12 packages), as in LH041. |
| M2 provisional structure poll | **Resolved** | 404–410, 561–563, 600–603. Synth as-of sequence: at 2026-12-22 the poll is a fallback and marked provisional; at 12-28 and 01-03 the poll is 12-28, then 01-03, marked provisional, and counts 0. At 01-04 the poll is 01-03, final, and counts 1. For V02 the poll is 02-21, provisional as of 02-21 and final as of 02-22. A non-fallback poll is final once any later retained poll exists. That is right, because the loop keeps the *last* qualifying poll, so a later retained poll that exists must have failed the all-active test. Residual, not a bug of the edit: activity in R5 is renewed by *any* later qualifying record of the package (`pkg_records`), so a member republished after a poll that failed the test could make a still-later poll qualify and move the structure poll after it was marked final. The brief's "last retained poll" invites this. It does not touch the stop count unless the renewal comes after the stop, and a fallback poll marked final can similarly be replaced by a later qualifying poll, which does not count toward the stop. |
| M3 trusted versions in readability | **Resolved** | 270–271 adds the group before the trusted `continue`; R9 is edited to match. Classes and spans still exclude trusted versions, as the brief says. Fixture c3 (3 groups; 5 of 10 in-window versions observed; group C's only observed version names a trusted publisher) now reads "each group under its own publishers", groups with a publisher 3 of 3, trusted apart 1. |
| M4 latency / document at first read | **Resolved** | 480–486 use `ver[k][0]`, the first poll whose package entry lists the version. Only parsed 200s carry `record_versions` (collect.py), so this is the first parsed read with the version in its record set, which is what R7b states; 404/410 are not counted as reads, and R7b says so. Fixture c2b (10 packages with earlier non-member records 9 h apart, then a wave of new versions; one package's first read a parse error) gives a median latency of +14.2 h, a maximum of 38.2 h (the parse-error package, read the next day) and document at first read 10 of 10. The old code went negative here. Residual: if a *non-member* record lists the same (package, version) earlier, the version is read before its member record and the latency is negative. That is a true reading of a duplicated record, not a defect. Stale comment at about line 470 ("first poll that read the package (200)"); harmless. |
| M5(a) attestation base | **Resolved** | 454–455, 525–526: the base is in-window versions with a document seen at some poll. Numerator and denominator are in waves.csv (`inwin_attested`, `inwin_with_document_seen`); stdout prints only the share. c3: 1 of 5 = 0.2 (the old base would give 0.1). |
| M5(b) class count | **Resolved** | 457 adds `classes_all_wave_versions` over all the wave's versions with an observed non-trusted publisher; R12 says the outcome uses the in-window classes. c4: 4 classes in the outcome, 8 over all versions. The count is in waves.csv only, not on stdout. |
| S1 "weak" base | **Resolved** | 289 uses `observed`; R9 states it. |
| S3 parse errors, 410 | **Resolved** | 353–356 (`first_read` skips parse errors), 369–372 (separate columns for parse errors and for 404 with 410). c2b's polls.csv shows `packuments_200` 9 and `packuments_200_parse_error` 1 at the parse-error poll. |
| S4 nothing enumerated | **Resolved, nit** | 382 counts every member record with no versions. Package-less records (package "") are included, so c5 shows 3: one ranges-only, one with nothing enumerated, one with no package. The column name `versions_not_enumerated_records` fits; say in R12 or the column note that package-less records are included. |
| S5 late-recorded label | **Resolved** | 515 (`publishers_read_long_after_publication` in waves.csv) and 572–573 (the (b) lines); seen on synth V02. |
| S6 missing `started` | **Resolved** | 389 and 491 guard against a poll with no `started`; the remaining `ok_polls[-1]` (316) does not read `started`. |

Also checked: no output file names a package or a code. A grep of all fixture tables for the fixture package names found nothing; the new waves.csv columns are counts and booleans. Under b′, a post hoc view with fewer than 10 known-maintainer packages drops every code, because any code is then on more than 10% of them (synth V02 b′, c3, c4: share 0.0, "unknown"). This is the brief's rule applied to the view's base, as in LH041's groupings_b_unknown.py, not a defect. The writer should expect it on small or late-recorded waves.

**Must still be done.** Regenerate studies/LH068/review/tabulate-dryrun-synthetic-output.txt with the edited tabulator, and record why it changed. It now differs from the replay: post hoc lines for V01 and V02, choice 1 for V02 ("fits", was "does not fit"), V02's b′ lines, the new "post hoc view" counts, "(provisional)" in the as-of 2026-12-22 run, and the late-recorded labels. The check's "reproduced line for line" applies only to the version before the edit.

**Synthetic dry-run (full as-of run).** `S=$(mktemp -d) && python3 -I studies/LH068/scripts/synth.py $S/data && python3 -I studies/LH068/scripts/tabulate.py --data $S/data --out $S/tables` ran without error. Output, with the line about choice 3 removed:

```
waves: 2 (counting toward the stop: 1; with a structure poll retained: 1); stop on two waves met: False
V01  anchor 2026-12-14T12:00:00Z  close 2026-12-28T12:00:00Z  members 124 records, 124 npm packages
  structure poll 2027-01-03T1410Z; maintainers known for 124 of 124 packages; post hoc view 121 packages
  posthoc         spread across clusters   known share 0.992, groups 5, later 4, within 60 s 2, same second 2
  posthoc_bprime  spread across clusters   known share 0.992, groups 19, later 18, within 60 s 3, same second 2
  choice 1: fits | choice 2: holds by construction | choice 4: does not fit
V02  anchor 2027-02-01T09:00:00Z  close 2027-02-15T09:00:00Z  members 16 records, 16 npm packages  [late-recorded earlier wave]
  structure poll 2027-02-21T1410Z; maintainers known for 16 of 16 packages; post hoc view 4 packages
  posthoc         spread across clusters   known share 1.0, groups 4, later 2, within 60 s 2, same second 2
  posthoc_bprime  unknown                  known share 0.0, groups 0, later 0, within 60 s 0, same second 0
  choice 1: fits | choice 2: holds by construction | choice 4: no verdict (...)
  (b) posthoc         each group under its own publishers [publishers read long after publication]; classes 4, ...
  (b) posthoc_bprime  inconclusive [publishers read long after publication]; classes 4, ..., groups with a publisher 0 of 0, ...
```

As-of sequence (`--asof <label>`; stdout line, then summary.json's `waves_counting_with_structure_poll_retained`):

```
2026-12-22T1410Z  structure poll 2026-12-22T1410Z (fallback) (provisional)   counted 0
2026-12-28T1410Z  structure poll 2026-12-28T1410Z (provisional)              counted 0
2027-01-03T1410Z  structure poll 2027-01-03T1410Z (provisional)              counted 0
2027-01-04T1410Z  structure poll 2027-01-03T1410Z                            counted 1
2027-02-21T1410Z  V02 structure poll 2027-02-21T1410Z (provisional)          counted 1
2027-02-22T1410Z  V02 structure poll 2027-02-21T1410Z                        counted 1 (V02 is late-recorded, not counted)
```

**Fixtures.** The check's edge.py was not kept in full, so I rebuilt its cases from its `write_polls` and its case list. I extended the builder with a parse-error status, a `has_ranges` override and statuses that vary by day. Counts differ from the check's (for example, c2b has 10 versions, not 15) because the cases are rebuilt, not copied. Replay: `W=$(mktemp -d) && python3 -I edge2.py /home/user/lighthouse $W`.

```python
# Recheck fixtures for LH068 tabulate.py (synthetic, invented data only). Run: python3 -I edge2.py <repo> <workdir>
import csv, gzip, json, os, subprocess, sys
from datetime import datetime, timedelta, timezone
REPO, WORK = sys.argv[1], sys.argv[2]
TAB = os.path.join(REPO, "studies/LH068/scripts/tabulate.py")
T = lambda s: datetime.fromisoformat(s).replace(tzinfo=timezone.utc)
iso = lambda d: d.strftime("%Y-%m-%dT%H:%M:%SZ")
DAYS = [T("2026-12-09T14:10:00") + timedelta(days=i) for i in range(50)]

def write_polls(d, days, recs, pk, special=None):
    special = special or {}
    for day in days:
        label = day.strftime("%Y-%m-%dT%H%MZ"); p = os.path.join(d, label); os.makedirs(p, exist_ok=True)
        q = [r for r in recs if r["pub"] <= day]
        with open(os.path.join(p, "qualifying.csv"), "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["id","package","published","modified","n_versions","versions","has_ranges","origin_sources","first_import","terms"])
            for r in sorted(q, key=lambda r: (r["pub"], r["id"])):
                hr = r.get("ranges", int(not r["versions"]))
                w.writerow([r["id"], r["package"], iso(r["pub"]), iso(r["pub"]), len(r["versions"]), ";".join(r["versions"]), hr, "syn", "", "generic:x"])
        act = {}
        for r in q:
            if r["package"] and r["pub"] >= day - timedelta(days=21):
                act.setdefault(r["package"], set()).update(r["versions"])
        with gzip.open(os.path.join(p, "npm-extract.jsonl.gz"), "wt") as f:
            for name in sorted(act):
                sp = special.get(name, 200)
                st = sp(day) if callable(sp) else sp
                e = {"package": name, "status": 200 if st in ("placeholder", "parse_error") else st,
                     "read_utc": iso(day + timedelta(minutes=2)), "bytes": 1, "sha256": ""}
                if st == "parse_error":
                    e["parse_error"] = "ValueError"
                elif e["status"] == 200:
                    e["maintainers"] = sorted(pk[name]["maint"]); e["placeholder"] = st == "placeholder"; e["record_versions"] = {}
                    for v in sorted(act[name]):
                        x = pk[name]["versions"].get(v, {})
                        doc = x.get("doc_until") is None or day <= x["doc_until"]
                        e["record_versions"][v] = {"time": iso(x["time"]) if x.get("time") else None, "listed": doc, "doc": doc,
                            "publisher": ("P" + x["pub"] + "@" + label) if doc else None,
                            "publisher_is_maintainer": (x["pub"] in pk[name]["maint"]) if doc else None,
                            "trusted_publisher": x.get("trusted", False) if doc else None,
                            "attestation": x.get("att", False) if doc else None}
                f.write(json.dumps(e) + "\n")
        json.dump({"started": iso(day), "outcome": "poll retained", "counts": {}, "active_packages": len(act)},
                  open(os.path.join(p, "meta.json"), "w"))

COLS = ["records","npm_packages","posthoc_npm_packages","versions_not_enumerated_records","versions_in_window","structure_poll_final",
        "latency_hours_median","latency_hours_max","versions_doc_at_first_read","versions_publisher_observed_any_poll",
        "share_inwin_attestation","inwin_attested","inwin_with_document_seen","classes_all_wave_versions","choice1_posthoc_vs_brief"]
def run(name, recs, pk, special=None, days=DAYS):
    d = os.path.join(WORK, name); write_polls(os.path.join(d, "data"), days, recs, pk, special)
    r = subprocess.run([sys.executable, "-I", TAB, "--data", os.path.join(d, "data"), "--out", os.path.join(d, "t")], capture_output=True, text=True)
    print("=====", name, "rc", r.returncode); print(r.stdout.strip()); print(r.stderr.strip()[-800:])
    wp = os.path.join(d, "t", "waves.csv")
    if os.path.exists(wp):
        for row in csv.DictReader(open(wp)):
            print("  csv:", {c: row.get(c) for c in COLS})

def mk(n, pub, prefix="a", maint=None, vtime=None, ver="1.0.0", **kw):
    recs, pk = [], {}
    for i in range(n):
        name = "%s%02d" % (prefix, i)
        recs.append({"id": "R-%s" % name, "package": name, "pub": pub(i) if callable(pub) else pub, "versions": [ver]})
        pk[name] = {"maint": {maint(i) if maint else "m" + name}, "versions": {ver: dict({"time": (vtime(i) if vtime else (pub(i) if callable(pub) else pub)) - timedelta(hours=1), "pub": "u" + name}, **kw)}}
    return recs, pk

T0 = T("2026-12-10T00:00:00")
# c1 boundaries
r, p = mk(9, T0); r2, p2 = mk(1, T0 + timedelta(hours=72), "b"); run("c1_exact72h", r + r2, {**p, **p2})
r2, p2 = mk(1, T0 + timedelta(hours=72) - timedelta(seconds=1), "b"); run("c1b_inside", r + r2, {**p, **p2})
r, p = mk(10, T0); run("c1c_ties", r, p)

# c2b: earlier records of the same 10 packages (9 h apart, no trigger), then a wave of new versions; one parse error at the first read
r, p = mk(10, lambda i: T0 + timedelta(hours=9 * i))
W = T("2026-12-20T00:00:00")
for i in range(10):
    name = "a%02d" % i
    r.append({"id": "R2-%s" % name, "package": name, "pub": W, "versions": ["2.0.0"]})
    p[name]["versions"]["2.0.0"] = {"time": W - timedelta(hours=1), "pub": "u" + name}
first = T("2026-12-20T14:10:00")
run("c2b_latency", r, p, special={"a00": lambda day: "parse_error" if day == first else 200})

# c3: 10 packages in 3 maintainer groups; 5 of 10 versions observed; group C's only observed version trusted; one attested
r, p = mk(10, T0, maint=lambda i: "mA" if i < 4 else "mB" if i < 7 else "mC",
          vtime=lambda i: T0 + timedelta(hours=(0 if i < 4 else 5 if i < 7 else 10)))
gone = T("2026-12-01T00:00:00")
for i in (2, 3, 5, 6, 8, 9):  # docs gone before any read (A: 2 observed, B: 1 + 6 gone -> make B 2 observed below)
    p["a%02d" % i]["versions"]["1.0.0"]["doc_until"] = gone
del p["a05"]["versions"]["1.0.0"]["doc_until"]   # B observed: a04, a05
p["a07"]["versions"]["1.0.0"]["trusted"] = True     # C observed: a07 only, trusted
p["a00"]["versions"]["1.0.0"]["att"] = True
run("c3_trusted_readability", r, p)

# c4: 10 packages; 4 only out of window; 2 x 404 and 1 placeholder among the 6 in-window
r, p = mk(10, T0, maint=lambda i: "m%d" % i, vtime=lambda i: T("2026-11-01T00:00:00") if i >= 6 else T0 + timedelta(hours=i))
run("c4_posthoc_denominator", r, p, special={"a00": 404, "a01": 404, "a02": "placeholder"})

# c5: missing evidence; plus a package record with no versions and has_ranges 0 (S4)
r, p = mk(10, T0)
p["a03"]["versions"]["1.0.0"]["time"] = None
r.append({"id": "R-rng", "package": "rng", "pub": T0, "versions": []}); p["rng"] = {"maint": {"mr"}, "versions": {}}
r.append({"id": "R-none", "package": "", "pub": T0, "versions": [], "ranges": 0})
r.append({"id": "R-noenum", "package": "ne", "pub": T0, "versions": [], "ranges": 0}); p["ne"] = {"maint": {"mn"}, "versions": {}}
run("c5_missing", r, p, special={"a08": 429, "a09": "unread after wall"})
```

Output (waves.csv columns abridged; choice-3 lines removed):

```
c1_exact72h             no wave has triggered
c1b_inside              anchor 2026-12-10T00:00:00Z; one further cluster (1.0)
c1c_ties                anchor 2026-12-10T00:00:00Z, 10 npm packages; stayed in one cluster (1.0)
c2b_latency             latency_hours_median 14.2, latency_hours_max 38.2, versions_doc_at_first_read 10 (of 10);
                        polls.csv 2026-12-20T1410Z: packuments_200 9, packuments_200_parse_error 1
c3_trusted_readability  (b) posthoc each group under its own publishers; groups with a publisher 3 of 3; trusted apart 1;
                        attestation 0.2 (inwin_attested 1, inwin_with_document_seen 5); classes 4, classes_all 4
c4_posthoc_denominator  brief spread across clusters (0.7); posthoc spread across clusters (0.5); post hoc view 6 packages;
                        choice 1 fits; classes 4, classes_all_wave_versions 8
c5_missing              13 records, 12 npm packages, post hoc 11; versions_not_enumerated_records 3; packages read 10 of 12; rc 0
```

**Not rechecked.** Everything outside the diff: the trigger, membership, R1–R10 other than R5, R7 and R9, and the cluster block. These were taken as the check found them. Also not rechecked: S2 (now stated in R12) and S7 (not taken). A two-wave stop with a final structure poll was checked by reading the code (600–603) only; no fixture produced two counting waves. Not rechecked either: behaviour on real data, collect.py beyond the extract format, and the check's original fixture outputs, which were rebuilt rather than rerun byte for byte.
