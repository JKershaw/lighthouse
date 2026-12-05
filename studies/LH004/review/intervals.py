"""R-0247 reviewer check: intervals behind the absolutes in the xz pieces.
Dates are those the LH004 record (v0.4) attributes to its sources. Replay: python3 -I intervals.py"""
from datetime import date
d = lambda s: date.fromisoformat(s)
checks = [
    ("5.6.0 release to Freund disclosure ('nearly five weeks')", "2024-02-24", "2024-03-29"),
    ("5.6.1 release to disclosure", "2024-03-09", "2024-03-29"),
    ("Debian unstable uptake to rollback ('about a month')", "2024-02-26", "2024-03-28"),
    ("Release to Debian unstable ('two days later')", "2024-02-24", "2024-02-26"),
    ("First valgrind errors to disclosure ('three weeks later')", "2024-03-04", "2024-03-29"),
]
for label, a, b in checks:
    n = (d(b) - d(a)).days
    print(f"{label}: {n} days = {n/7:.2f} weeks")
before, after = 0.299, 0.807
print(f"Freund timing: {after} - {before} = {after-before:.3f} s ('half a second')")
