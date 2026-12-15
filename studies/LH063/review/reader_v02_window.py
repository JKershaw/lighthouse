"""Reader-and-inference review R-0297, stage 2 (LH063 0.2). Post hoc reviewer check, not a measure of the brief.
Asks what the retained 30-day field would show at a later read under two states of Hugging Face's counter
for the five: (a) fields still recomputed, no counted request after read 1; (b) fields frozen for these five.
Assumes a rolling 30-day window, which the documentation does not state (brief, S3). Offline.
Run from the repository root: python3 -I studies/LH063/review/reader_v02_window.py"""
import glob, json, os
from datetime import datetime, timedelta
reads = sorted(glob.glob("studies/LH063/data/read-*/counts.json"))
first = json.load(open(reads[0]))["counts"]; last = json.load(open(reads[-1]))["counts"]
f = lambda c, k: sum(c[r][k] for r in c if c[r]["status"] == 200)
print("read 1  five 30d/all-time:", f(first, "downloads_30d"), "/", f(first, "downloads_all_time"))
print("read 14 five 30d/all-time:", f(last, "downloads_30d"), "/", f(last, "downloads_all_time"))
t1 = datetime(2026, 12, 1, 14, 14, 54)
mal26 = 1502  # Malspark, 'at the time of the scan on 26 November' (S1, theirs; field and time unnamed)
# Under (a), every counted request precedes read 1. Earliest roll-off of Malspark's 26 Nov total:
print("Malspark 26 Nov total, counted by end of 26 Nov at latest:", mal26)
print("under (a), 30-day five-sum at most", 4221 - mal26, "from about", (datetime(2026,11,27)+timedelta(days=30)).date(), "plus unknown lag")
print("under (a), 30-day five-sum 0 from about", (t1 + timedelta(days=30)).strftime("%Y-%m-%d %H:%M"), "UTC plus unknown lag")
print("under (b), 30-day five-sum stays", f(last, "downloads_30d"))
