"""LH066: how the eight package names are taken from Island's post at run time, held in memory only,
and checked against the committed SHA-256 hashes (brief.md, "Names"). Imported by collect.py and
count.py. Nothing here prints or writes a name; names go only to the caller, in memory.

Primary method (campaign): the table on Island's post whose header row is
"Created (UTC) | Package | Role | PyPI account | Status"; from each data row's Package cell, the first
token (up to whitespace or a comma), which is the package name, the rest being a version. Names are
de-duplicated by their PEP 503 normalised form, keeping the first spelling and the order of first
appearance. Cross-check (waves): the table whose header row starts "Wave | Front package | Helper";
the names in its Front package and Helper columns, row by row, front before helper. A read uses the
names only if both methods give the same eight normalised names and each matches a committed hash.
The hash is of the PEP 503 normalised name (UTF-8), so a change of letter case on Island's page does
not break verification; the spelling used in a request is the campaign table's first spelling.
"""
import hashlib
import html
import re

PKG = re.compile(r"[A-Za-z0-9](?:[A-Za-z0-9._-]*[A-Za-z0-9])?")


def _text(fragment):
    t = html.unescape(re.sub(r"(?s)<[^>]+>", " ", fragment))
    return re.sub(r"\s+", " ", t).strip()


def normalise(name):
    """PEP 503 normalised name: lower case, each run of -, _ and . as one -."""
    return re.sub(r"[-_.]+", "-", name).lower()


def sha(name):
    return hashlib.sha256(normalise(name).encode("utf-8")).hexdigest()


def _tables(s):
    for t in re.findall(r"(?is)<table.*?</table>", s):
        rows = [re.findall(r"(?is)<t[hd][^>]*>(.*?)</t[hd]>", r) for r in re.findall(r"(?is)<tr.*?</tr>", t)]
        rows = [[_text(c) for c in r] for r in rows if r]
        if rows:
            head = rows[0]
            # Island's tables repeat each column's header inside its data cells (a label for narrow
            # screens), so a data cell reads "Package <name> <version>"; the label is removed here.
            for r in rows[1:]:
                for i, c in enumerate(r):
                    if i < len(head) and head[i] and c.lower().startswith(head[i].lower()):
                        r[i] = c[len(head[i]):].strip()
            yield rows


def _dedup(seq):
    seen, out = set(), []
    for x in seq:
        if x and PKG.fullmatch(x) and normalise(x) not in seen:
            seen.add(normalise(x))
            out.append(x)
    return out


def _first_token(cell):
    return re.split(r"[\s,]+", cell.strip(), maxsplit=1)[0] if cell.strip() else ""


def campaign(s):
    for rows in _tables(s):
        head = [h.lower() for h in rows[0]]
        if head[:2] == ["created (utc)", "package"] and "status" in head:
            return _dedup(_first_token(r[1]) for r in rows[1:] if len(r) > 1)
    return []


def waves(s):
    for rows in _tables(s):
        head = [h.lower() for h in rows[0]]
        if head[:3] == ["wave", "front package", "helper"]:
            out = []
            for r in rows[1:]:
                if len(r) > 2:
                    out += [_first_token(r[1]), _first_token(r[2])]
            return _dedup(out)
    return []


def names_from_island(body, hashes):
    """(labels -> spelling, report). report holds only counts and booleans. labels is None unless both
    methods give the same eight normalised names and every one matches the committed hash for its
    label, in the campaign table's order."""
    s = body.decode("utf-8", "replace")
    a, b = campaign(s), waves(s)
    same = sorted(normalise(x) for x in a) == sorted(normalise(x) for x in b)
    ok = len(a) == len(hashes) == 8 and same and all(sha(a[i]) == hashes["P%d" % (i + 1)] for i in range(8))
    report = {"campaign_count": len(a), "waves_count": len(b), "methods_agree": same,
              "all_match_committed_hashes": ok}
    return ({"P%d" % (i + 1): a[i] for i in range(8)} if ok else None), report
