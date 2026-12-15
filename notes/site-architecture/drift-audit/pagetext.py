#!/usr/bin/env python3
"""Print the visible text of one built page, as a reader sees it, without markup.

    python3 -I notes/site-architecture/drift-audit/pagetext.py /investigations/software-updates/

Run from the repository root after `cd site && npm run build`. Reads site/_site only.
Links are kept as "text <href>" so a reader can follow where each claim points.
"""
import html, os, re, sys

path = sys.argv[1].strip("/")
f = os.path.join("site", "_site", path, "index.html") if not path.endswith(".html") else os.path.join("site", "_site", path)
raw = open(f, encoding="utf-8").read()
raw = re.sub(r"<(script|style|svg)\b.*?</\1>", " ", raw, flags=re.S)
raw = re.sub(r"<a\b[^>]*href=\"([^\"]+)\"[^>]*>(.*?)</a>", lambda m: f"{m.group(2)} <{m.group(1)}>", raw, flags=re.S)
raw = re.sub(r"</(p|li|h[1-6]|div|section|tr|dt|dd|header|footer|nav)>", "\n", raw)
text = html.unescape(re.sub(r"<[^>]+>", " ", raw))
lines = [re.sub(r"[ \t]+", " ", l).strip() for l in text.splitlines()]
print("\n".join(l for l in lines if l))
