#!/usr/bin/env python3
"""LH073: one gated one-off page read for the collection run (studies/LH073/brief.md).

Usage: LIGHTHOUSE_PROVIDER=anthropic python3 -I studies/LH073/scripts/read.py <url> <text-out-path>

Asks scripts/robots_gate.py in its one-off mode (access='oneoff', as the brief sets) immediately before the fetch and
before each redirect (no redirect is followed without its own gate). The page body is never written:
only its extracted text goes to <text-out-path>, which must lie outside the repository (a session's
scratch space, deleted once coding is done), with email addresses withheld. Prints one JSON line:
url, final_url, read_utc, status, bytes, sha256 (bytes received), text_sha256 (extracted text), note.
"""
import hashlib
import html.parser
import json
import os
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
from lh_fetch import urlopen, NotFetched, UA, redacted  # noqa: E402

SKIP = {"script", "style", "template", "noscript", "svg", "head"}
BLOCK = {"p", "li", "h1", "h2", "h3", "h4", "h5", "h6", "tr", "div", "section", "article", "br", "td", "dd", "dt", "blockquote"}


class Text(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out, self.line, self.skip, self.href = [], [], 0, None

    def flush(self):
        t = " ".join("".join(self.line).split())
        if t:
            self.out.append(t)
        self.line = []

    def handle_starttag(self, tag, attrs):
        if tag in SKIP:
            self.skip += 1
        elif tag in BLOCK:
            self.flush()
        if tag == "a":
            self.href = dict(attrs).get("href")

    def handle_endtag(self, tag):
        if tag in SKIP:
            self.skip = max(0, self.skip - 1)
        elif tag in BLOCK:
            self.flush()
        if tag == "a" and self.href and not self.skip:
            self.line.append(" <%s> " % self.href)
            self.href = None

    def handle_data(self, data):
        if not self.skip:
            self.line.append(data)


def extract(body, charset):
    p = Text()
    p.feed(body.decode(charset or "utf-8", errors="replace"))
    p.flush()
    return "\n".join(p.out) + "\n"


def main():
    url, out = sys.argv[1], os.path.abspath(sys.argv[2])
    if out.startswith(ROOT + os.sep):
        sys.exit("text-out-path must lie outside the repository")
    rec = {"url": url, "final_url": "", "read_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
           "status": "", "bytes": 0, "sha256": "", "text_sha256": "", "note": ""}
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        with urlopen(req, timeout=30, check_redirects=True, access="oneoff") as r:
            body = r.read(8 * 1024 * 1024)
            rec.update(status=r.status, final_url=r.geturl(), bytes=len(body), sha256=hashlib.sha256(body).hexdigest())
            ctype = r.headers.get("Content-Type", "")
            if "html" not in ctype and "text" not in ctype:
                rec["note"] = "not text: %s" % ctype
            else:
                text = redacted(extract(body, r.headers.get_content_charset()).encode()).decode()
                rec["text_sha256"] = hashlib.sha256(text.encode()).hexdigest()
                with open(out, "w") as f:
                    f.write(text)
    except NotFetched as e:
        rec.update(status="not_fetched", note=str(e))
    except urllib.error.HTTPError as e:
        body = e.read() or b""
        rec.update(status=e.code, bytes=len(body), sha256=hashlib.sha256(body).hexdigest(), note="HTTP error")
    except Exception as e:  # network failure: a missing reading
        rec.update(status="error", note="%s: %s" % (type(e).__name__, e))
    print(json.dumps(rec))


if __name__ == "__main__":
    main()
