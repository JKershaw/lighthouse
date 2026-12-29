"""LH075: the bands, the draw and the release rule, as the brief fixes them. Offline; imported by the others."""
import datetime as dt, hashlib, os, re, sys
from collections import defaultdict
from packaging.version import Version, InvalidVersion
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as c  # noqa: E402

TOOLING = ['pip', 'setuptools', 'wheel', 'uv', 'virtualenv', 'pipenv', 'pipx', 'poetry', 'poetry-core', 'pdm',
           'pdm-backend', 'hatchling', 'flit-core', 'build', 'setuptools-scm', 'scikit-build-core', 'maturin']   # LH011's 17
BANDS = {'T': (1, 50), 'A': (51, 500), 'B': (501, 5000)}
DRAW_B, SALT = 900, 'LH075-20261229:'
FIRST, LAST = '2026-10-13', '2026-11-25'          # first and last day 0
READ_FROM, READ_TO = '2026-10-12', '2026-11-30'   # days read, for eves, days 1 and 2, and the gap rule
APART_NAMES = {'litellm', 'agent-framework'}


def add(d, n):
    return (dt.date.fromisoformat(d) + dt.timedelta(n)).isoformat()


def ver(s):
    """A version that isn't a pre-release or development release, or None."""
    try:
        v = Version(s)
    except InvalidVersion:
        return None
    return None if v.is_prerelease else v


def apart(name):
    """Left out of every band and counted apart: two named libraries, and LH066's eight, known here only by hash."""
    with open(os.path.join(c.ROOT, 'studies', 'LH066', 'brief.md')) as f:
        hashes = set(re.findall(r'\b[0-9a-f]{64}\b', f.read()))
    n = c.norm(name)
    return n in APART_NAMES or hashlib.sha256(n.encode()).hexdigest() in hashes


def bands():
    """band -> list of names in reading order: T and A whole, B the first DRAW_B by salted hash."""
    tool, pos, out = {c.norm(t) for t in TOOLING}, 0, defaultdict(list)
    for r in c.rd('frame/ranking_2026_09.csv'):
        if c.norm(r['project']) in tool:
            continue
        pos += 1
        for b, (lo, hi) in BANDS.items():
            if lo <= pos <= hi:
                out[b].append(r['project'])
    for b in out:
        out[b].sort(key=lambda p: hashlib.sha256((SALT + p).encode()).hexdigest())
    out['B'] = out['B'][:DRAW_B]
    return {b: out[b] for b in 'TAB'}


def releases(first_days, lo=FIRST, hi=LAST):
    """[(version, first day)] -> qualifying releases. Versions first logged on one day are taken in version order."""
    vs = sorted(((d, ver(v), v) for v, d in first_days if ver(v)), key=lambda x: x[:2])
    out, top, top_day = [], None, None
    held = None                                    # newest version, and its first day, at the end of the day before
    day = None
    for d, v, s in vs:
        if d != day:
            day, held = d, (top, top_day)
        if top is not None and v > ver(top) and lo <= d <= hi:
            out.append(dict(version=s, day0=d, replaced=held[0], replaced_day=held[1]) if held[0] else None)
        if top is None or v > ver(top):
            top, top_day = s, d
    return [r for r in out if r]
