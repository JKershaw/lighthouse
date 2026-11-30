# R-0190: recheck of the LH032 1.0 resolution of the reader review R-0188

**In short.** A fresh agent read once what the driving session wrote into the LH032 record to resolve the reader-and-inference review R-0188. The figures are exact and reproduce from the retained files. Three passages said slightly more than the evidence: the name sort's 59 entries weren't all repackaged PHP, the opening didn't flag that sort as rough and post hoc, and the README's pointer was paraphrased in a way that hid that PHP's next release had already happened. Each was narrowed in place. Verdict: cleared.

**Recheck by:** a Claude Code subagent, Opus 5.5 (`claude-opus-5-5`), 30 November 2026. No network requests; retained files only.
**What was read:** `git diff 15e550da 17b49aa2 -- studies/LH032/LH032.md` (the resolution's own edits; the hash a5c07fc5 named in the brief does not exist, and 15e550da is the commit "LH032 1.0: evidence review R-0186 cleared"); R-0188's Resolution section; studies/LH032/analysis/final_tables.out; studies/LH032/review/reader-r0188/fix_composition.py and .out; data/read-2026-11-30T1417Z/entries.json.gz and list/README.md; data/read-2026-11-02T1526Z/head-list-unanalysed/root-README.md; checkpoints 2026-11-23, 2026-11-26, 2026-11-30 and 2026-11-30-closure.

## What was checked

1. **Timing figures** against final_tables.out lines 47 and 56: n 219, median 108.8 h (4.53 days), quartiles 19.9 and 210.6 h, 136 by day 7, 186 by day 14, 219 by day 30, max 703.8 h (29.3 days, so "day 29" and "19 November" agree with head `476e2cadabb5`, 2026-11-19T22:15:28+01:00). Vulnerable at the last three reads: 211 (CVE-2026-109618) and 209 (CVE-2026-109619), lines 38 to 43. All exact. The resolution's "211 entries still Vulnerable" was right for the first flaw only; the second flaw's 209 is now given beside it.
2. **The reviewer's script.** `python3 -I studies/LH032/review/reader-r0188/fix_composition.py studies/LH032/data/read-2026-11-30T1417Z/entries.json.gz` reproduces fix_composition.out byte for byte (the script needs the entries file as its argument; the .out does not say which, and the 30 November read's file is the one that matches). Figures used in the record: 59 in the name group, median 44.1 h; 160 others, median 140.6 h, 134 by day 14. Exact.
3. **What the 59 are.** Listing all 59 shows five entries from The PHP Group itself (PHP core, CGI, FPM, LiteSpeed SAPI, fixed upstream releases; recorded 3.6 to 7.2 h after release), X-Cart hosted stores (703.8 h), the phpLDAPadmin Docker image (46.1 h) and phpMyFAQ Docker images (290.1 h): eight that are not PHP repackaged by someone else. Many repackaged PHP entries fall outside the rule (for example the AlmaLinux, Red Hat and Rocky `php:` modules, Fedora's and Homebrew's PHP, the Docker Official CLI, Apache and ZTS variants, Heroku and Azure runtimes). So "at least 59 ... to be PHP itself repackaged" was not exact: the group is mostly repackaged PHP, and it undercounts that kind. Sensitivity check, post hoc, the same single comparison: dropping the eight leaves 51 entries with the same median, 44.1 h, so the direction of the comparison is unchanged. Code and output:

```
python3 -I - <<'EOF'   # run from studies/LH032
import gzip,json,re,statistics
from datetime import datetime,timezone
REL=datetime(2026,10,21,13,30,tzinfo=timezone.utc)
d=json.load(gzip.open('data/read-2026-11-30T1417Z/entries.json.gz'))
cve="CVE-2026-109618"
fix=[e for e in d if e["first_recorded_per_cve"][cve]["Fix"]]
rl=[e for e in fix if re.search(r"\bphp\s*(8|7|-?fpm|package|runtime|core|interpreter|binar)", e["product"], re.I) or re.search(r"^php", e["product"], re.I)]
h=lambda e:(datetime.fromisoformat(e["first_recorded_per_cve"][cve]["Fix"]["time"])-REL).total_seconds()/3600
drop=('X-Cart','phpLDAPadmin / leenooks project','phpMyFAQ project')
excl=[e for e in rl if not (e['supplier']=='The PHP Group' or e['supplier'] in drop)]
hs=sorted(map(h,excl)); print(len(hs),round(statistics.median(hs),1))
EOF
51 44.1
```

4. **Labels and cause.** The Answer labels the sort as made after the outcomes were seen, one comparison, linked to the kept script; the opening's sentence on it carried no such label and now says it is a rough sort made after the figures were seen. No passage says why repackaged PHP was recorded faster or why the list stopped; "why it stopped isn't known" stays.
5. **The README pointer.** The only kept copy of the root README (2 November head) says to keep `session.upload_progress.enabled=0` "until the next regular PHP bugfix release" for CVE-2026-115560. The 23 and 26 November checkpoints quote the pointer as still present, with no mention of PHP's 19 November releases; the 30 November checkpoint says the README is "unchanged since the head commit", and the head was the same commit `476e2cadabb5` at the 23, 26 and 30 November reads, so the pointer was still there at the end of the window (by the runs' observations; no copy was kept after 2 November, and the 30 November read's list/README.md is the software directory's README, which has no such line). The resolution's wording, "still pointed readers to PHP's next regular release", read as if that release were still to come, when PHP's releases of 19 November had already happened; it now quotes the pointer, names the later flaw it concerns and says the README doesn't mention the 19 November releases.
6. **Plain opening and style.** The In short has no internal codes, reads plainly and is British English; no em or en dashes in the changed passages.

## What was changed in studies/LH032/LH032.md

- In short: the repackaged-PHP sentence now says it rests on a rough sort by product name made after the figures were seen.
- Answer, derived paragraph: "211 entries" becomes "211 entries (209 for the second flaw)"; "finds at least 59 of the 219 to be PHP itself repackaged" becomes a description of what the name group holds (mostly repackaged PHP, plus PHP's five upstream entries and three applications, missing other repackaged PHP), with the 51-entry sensitivity check and a link to this note.
- Interpretation: "211 entries were still Vulnerable" becomes "211 or 209 entries per flaw"; the README sentence now quotes "until the next regular PHP bugfix release", names the later flaw and says there was no mention of PHP's 19 November releases.
- Review header and Corrections: name this recheck and list its changes. No figure changed and the record's conclusions stand.

## Verdict

Cleared, with the minimal corrections above.
