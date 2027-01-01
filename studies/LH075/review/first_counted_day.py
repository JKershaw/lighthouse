"""LH075: does each qualifying release's first counted day (stage 5) equal its day 0 (stage 3)? Offline. Suggested by the fresh reader of 1 January 2027."""
import csv, glob, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'scripts'))
import common as c, frame as f
from collect import first_days
first = {}
for x in glob.glob(os.path.join(c.DATA, 'counts', '*.csv')):
    for r in csv.DictReader(open(x, newline='')):
        k = (r['project'], r['v'])
        first[k] = min(first.get(k, r['date']), r['date'])
fd = first_days()
for b, ps in f.bands().items():
    rs = [(p, r['version'], r['day0']) for p in ps if not f.apart(p) for r in f.releases(fd.get(p, []))]
    print(b, len(rs), 'releases;', sum(first.get((p, v)) == d for p, v, d in rs), 'first counted on day 0')
