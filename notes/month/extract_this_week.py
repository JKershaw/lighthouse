"""Collect every distinct This week item dated in a month from the git history
of site/this-week.md, with the first and last commit that carried it.
Usage: python3 -I notes/month/extract_this_week.py 2026-11 > out.tsv
Needs history back to the month's start (git fetch --shallow-since=...)."""
import subprocess, sys, re
month = sys.argv[1]
revs = subprocess.run(["git", "log", "--reverse", "--format=%H %ad", "--date=short",
                       "--", "site/this-week.md"], capture_output=True, text=True, check=True).stdout.split("\n")
seen = {}
for line in filter(None, revs):
    h, d = line.split()
    body = subprocess.run(["git", "show", f"{h}:site/this-week.md"], capture_output=True, text=True).stdout
    for l in body.splitlines():
        m = re.match(r"- (\d{4}-\d{2}-\d{2}) \| (\w+) \|(?: front \|)? (.*)", l)
        if m and m.group(1).startswith(month):
            key = (m.group(1), m.group(2), m.group(3).strip())
            if key not in seen:
                seen[key] = [h[:7], h[:7]]
            seen[key][1] = h[:7]
print("date\tkind\tfirst_commit\tlast_commit\ttext")
for (d, k, t), (a, b) in sorted(seen.items()):
    print(f"{d}\t{k}\t{a}\t{b}\t{t}")
