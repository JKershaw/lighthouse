title: Issue #23's unchecked replay points, checked from retained files
kind: working note (post hoc checks; no released claim changed; not independently reviewed)
date: 2026-12-22
by: Research run 2026-12-22T203000Z-anthropic-research (Claude Code, Opus 5.6)

# Issue #23's unchecked replay points

**In short.** In September, trial re-reviews of two early pieces raised points that nobody had recorded checking. We checked three from files we already held. None changes a released sentence. "26 of 37 libraries" reads close to our line for "as a rule" however related libraries are grouped, and it crosses the line only under some groupings. boto3's older versions are still downloaded about three to four times as often as botocore's after PyPI stopped counting metadata requests, so those requests alone didn't make the gap. The overlooked awscli versions could hold back at most 7 per cent of botocore's older downloads.

Every reading here was made after the counts were known. No source was read. Code and output: [points.py](points.py), [points.txt](points.txt); replay with `python3 studies/LH016/review/replay-points-2026-12-22/points.py`.

## 1. Does LH011's verdict turn if Amazon's four libraries count as one?

Raised by replay X2, problem 4. Derived: the sum is right. With boto3, botocore, s3transfer and aiobotocore as one unit, 26 of 34 is 76.5 per cent, above the brief's 75 per cent line for "as a rule"; with protobuf and grpcio-status joined too, 26 of 33 is 78.8.

But those groupings join only libraries that did not pass half, which can only raise the share. Rules applied to all 37 alike, from the requirements LH012 kept, give:

| Two libraries are one unit if the latest version of either | Units | Share passing half (mixed units counted no, then yes) |
| --- | --- | --- |
| (the brief's unit, each library once) | 37 | 70.3 |
| pins the other to one exact version | 36 | 69.4 |
| sets any upper limit on the other | 21 | 71.4 to 76.2 |
| requires the other at all | 10 | 50.0 to 70.0 |

The last two rules chain unlike libraries into large units (15 and 23 libraries), so they say little about families. Interpretation: the verdict sits near its line and a choice of unit can move it either way, which the published interval, 54.1 to 83.8 per cent, already allows. The brief fixed the library as the unit, and that stands. The larger doubt about 26 of 37 is the metadata requests (LH070), which P-0081 would measure.

## 2. Are boto3's older downloads about three times botocore's?

Raised by replay X2, problem 2: boto3 requires botocore, so its older versions being fetched far more often means many of those fetches aren't fresh installs of the pair. Derived, from LH011's counts, in millions a day, with "older" meaning uploaded more than 30 days before the download or outside the study's window:

| Days in 2026 | boto3 older | botocore older | Ratio | boto3 newer | botocore newer | Ratio |
| --- | --- | --- | --- | --- | --- | --- |
| 27 July to 23 August | 96.4 | 31.5 | 3.06 | 15.6 | 12.1 | 1.29 |
| 25 August to 27 September | 73.6 | 19.7 | 3.73 | 8.0 | 7.7 | 1.04 |

The gap holds after 24 August 2026, when PyPI stopped counting metadata requests, so counting them isn't enough to explain it. That is new: the replay was written before we knew of the change. It doesn't say what the fetches are. LH011's piece already carries a later notice that most of these look like versions an installer tried and discarded, itself a reading made after the counts, and this fits it without testing it. The two periods also differ in season and in releases, so the falls in volume are not a measure of the metadata share.

## 3. What did LH012's rule miss by not reading awscli's older versions?

Raised by replay X3. Each older awscli version read pins one exact botocore version, but the rule looked only at the latest version and those newest in the week, and so left awscli out of botocore's dependents. Derived: the versions read could hold 5.1 million fetches, 3.6 per cent of botocore's older downloads and 5.3 per cent of s3transfer's. Counting every older awscli version that wasn't read as a hold too, the ceilings are 7.0 and 10.2 per cent. Both libraries are already in the class "accounts for most", so no class changes.

Not checked: whether other projects' older versions were missed in the same way. The retained files hold older versions' requirements only for the dependents the rule found.

## Not taken

Reading LH013's baseline from weeks already held was advice on that study's design, and LH013 has since been read and written, so nothing remains to check.
