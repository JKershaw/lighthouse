#!/usr/bin/env python3
"""R-0220: independent reproduction of LH037 v0.1's vendor dates, day counts,
panel selection and route outcomes, from the retained bodies only.

Offline, standard library. Written by the evidence reviewer of 3 December 2026;
it does not import or call the study's own tabulator. Every date is extracted
from a retained body with a regular expression written here, not taken from a
checkpoint. Run: python3 -I studies/LH037/review/r0220_reproduce.py
"""
import gzip, html, json, re, sys
from collections import Counter
from datetime import date, datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
S = ROOT / "studies" / "LH037"
D = S / "data"
DAY0 = date(2026, 10, 21)
LAST = "read-2026-12-03T1414Z"
BASE = "read-2026-11-01T1420Z"


def body(read, name):
    return gzip.open(D / read / f"{name}.raw.gz").read().decode("utf-8", "replace")


def text(b):
    b = re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", " ", b)
    b = html.unescape(re.sub(r"(?s)<[^>]+>", " ", b))
    return re.sub(r"\s+", " ", b)


def day(d):
    return (d - DAY0).days


MON = {m: i + 1 for i, m in enumerate(
    ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"])}
out = []


def row(vendor, what, d, src, note=""):
    out.append((vendor, what, d.isoformat(), day(d), src, note))


# Cisco: header and revision history, from the advisory at the last read
t = text(body(LAST, "cisco__cisco-sa-php-october26"))
m = re.search(r"First Published: (\d{4}) October (\d+) (\d\d:\d\d) GMT", t)
row("Cisco", "first published", date(int(m[1]), 10, int(m[2])), "cisco advisory header", m[3] + " GMT")
rh = t[t.index("Revision History Version Description Section Status Date"):]
revs = re.findall(r"(1\.\d+) (.*?) (?:Affected Products|-|Header, Affected Products|Summary, Affected Products) (Interim|Final) (\d{4})-([A-Z]{3})-(\d\d)", rh)
for v, desc, st, y, mo, dd in revs:
    if "fix" in desc.lower() or v in ("1.0", "1.1", "1.3", "1.8"):
        row("Cisco", f"rev {v} ({st}): {desc.strip()[:90]}", date(int(y), MON[mo], int(dd)), "cisco revision history")
fx = sorted((int(v.split(".")[1]), v) for v, desc, st, y, mo, dd in revs if "fix" in desc.lower())
out.append(("Cisco", "CHECK: revisions whose description mentions a fix, oldest first: " + ", ".join(v for _, v in fx), "", "", "", ""))

# Fortinet: page fields and timeline, last read; baseline remediation sentence
t = text(body(LAST, "fortinet__FG-IR-26-186"))
m = re.search(r"Published Date (\w{3}) (\d+), (\d{4})", t)
row("Fortinet", "published date", datetime.strptime(f"{m[1]} {m[2]} {m[3]}", "%b %d %Y").date(), "fortiguard page")
for y, mo, dd, desc in re.findall(r"(\d{4})-(\d\d)-(\d\d): ([^0-9]{5,90})", t):
    row("Fortinet", "timeline: " + desc.strip(), date(int(y), int(mo), int(dd)), "fortiguard timeline")
tb = text(body(BASE, "fortinet__FG-IR-26-186"))
out.append(("Fortinet", "CHECK: baseline page says it remediated its own cloud services",
            str("has remediated this issue in following FortiClient Cloud Services" in tb), "", "", "undated on the page"))

# Google: bulletin feed, Apigee image name, blog metadata, release notes
fb = body(LAST, "google__gcp_security_bulletins_feed")
for e in re.findall(r"<entry>(.*?)</entry>", fb, re.S):
    ti = re.findall(r"<title>(.*?)</title>", e)[0]
    if ti in ("GCP-2026-070", "GCP-2026-072", "GCP-2026-090"):
        et = text(html.unescape(e))
        p = re.search(r"Published: (\d{4})-(\d\d)-(\d\d)", et)
        row("Google", f"{ti} published", date(int(p[1]), int(p[2]), int(p[3])), "bulletin feed")
        for y, mo, dd in re.findall(r"(\d{4})-(\d\d)-(\d\d) Update:", et):
            row("Google", f"{ti} update note", date(int(y), int(mo), int(dd)), "bulletin feed")
ab = body(LAST, "google__apigee-gcp-2026-072")
im = re.search(r"apigee-devportal-drupal-(\d{4})(\d\d)(\d\d)(\d\d)(\d\d)", ab)
row("Google", "Apigee patched image (date from image name)", date(int(im[1]), int(im[2]), int(im[3])), "apigee bulletin", im[0])
bb = body(LAST, "google__blog-php-2026-10")
bt = re.search(r"2026-10-2\dT\d\d:\d\d:\d\d", bb)[0]
row("Google", "blog timestamp in page", datetime.fromisoformat(bt).date(), "blog page", bt)
for nm in ("google__cloud-run-release-notes", "google__cloud-run-functions-release-notes", "google__appengine-php-gen2-release-notes"):
    rt = text(body(LAST, nm))
    # split on date headings, keep October entries that mention the October builds or the 'incorrect' flag
    parts = re.split(r"(?<!entry for )((?:October|November) \d\d, 2026)", rt)
    for h, seg in zip(parts[1::2], parts[2::2]):
        dd = datetime.strptime(h, "%B %d, %Y").date()
        if dd.month != 10:
            continue
        flags = []
        if "8.2.35" in seg: flags.append("names 8.2.35..8.5.12")
        if "This note is incorrect" in seg: flags.append("marked 'This note is incorrect'")
        if "All supported versions of PHP 8.2 and later are patched" in seg: flags.append("'all supported ... patched'")
        if flags:
            row("Google", f"{nm.split('__')[1]} entry", dd, "release notes", "; ".join(flags))

# Oracle: Linux CVE pages (both CVEs, baseline and last), alert revision history
for rd in (BASE, LAST):
    for c in ("109618", "109619"):
        b = body(rd, f"oracle__oracle_linux_{c}")
        rel = re.search(r"Release Date:?\s*(?:</[^>]+>\s*)*(?:<[^>]+>\s*)*(\d{4}-\d\d-\d\d)", b)
        rows = []
        for r in re.findall(r"<tr[^>]*>(.*?)</tr>", b, re.S):
            cells = [re.sub(r"\s+", " ", text(x)).strip() for x in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", r, re.S)]
            if len(cells) >= 3 and cells[1].startswith("ELSA"):
                rows.append(cells)
        dates = sorted({c2[2] for c2 in rows})
        ol = sorted({re.search(r"version (\d+)", c2[0])[1] for c2 in rows}, key=int)
        out.append(("Oracle", f"{rd[5:]} CVE-2026-{c}: release date {rel[1] if rel else '?'}; erratum dates {dates}; OL versions {ol}", "", "", "", ""))
        if rd == LAST and c == "109618":
            row("Oracle", "Oracle Linux CVE page release date", date.fromisoformat(rel[1]), "oracle linux page")
            row("Oracle", "earliest erratum date", date.fromisoformat(dates[0]), "oracle linux page")
        ol7 = [c2 for c2 in rows if "version 7" in c2[0]]
        if ol7:
            out.append(("Oracle", f"CHECK: {rd[5:]} CVE-2026-{c} lists Oracle Linux 7: {ol7}", "", "", "", ""))
at = text(body("read-2026-11-05T1414Z", "oracle__alert-cve-2026-109618"))
for y, mo, dd, note in re.findall(r"(\d{4})-(\w+)-(\d\d) (Rev \d\. [A-Za-z ]+?\.)", at):
    row("Oracle", "alert " + note, datetime.strptime(f"{y} {mo} {dd}", "%Y %B %d").date(), "alert, read 5 Nov (last 200)")

# Zyxel, D-Link, Splunk
t = text(body(LAST, "zyxel__statement-2026-10-28"))
y, mo, dd = re.search(r"(\d{4})-(\d\d)-(\d\d): Initial release", t).groups()
row("Zyxel", "initial release", date(int(y), int(mo), int(dd)), "zyxel statement")
t = text(body(LAST, "d-link__SAP10524"))
m = re.search(r"Published on: (\d+) (\w+) (\d{4}) (\d+:\d\d) GMT", t)
row("D-Link", "SAP10524 published", datetime.strptime(f"{m[1]} {m[2]} {m[3]}", "%d %B %Y").date(), "d-link statement", m[4] + " GMT")
t = text(body(LAST, "splunk__SVD-2026-1013"))
p = re.search(r"Published: (\d{4}-\d\d-\d\d)", t)[1]
row("Splunk", "SVD-2026-1013 published", date.fromisoformat(p), "splunk advisory")
for dd, desc in re.findall(r"(\d{4}-\d\d-\d\d): (Updated the Description\. Updated Smartlook to remedied\.)", t):
    row("Splunk", "changelog: " + desc, date.fromisoformat(dd), "splunk advisory")

# Palo Alto Networks: from LH031's retained CSAF (overlap disclosed by LH037)
csaf = json.loads((ROOT / "studies/LH031/data/vendor-2026-11-30T1418Z/csaf.raw").read_text())
tr = csaf["document"]["tracking"]
row("Palo Alto Networks", "CSAF initial_release_date", datetime.fromisoformat(tr["initial_release_date"].replace("Z", "+00:00")).date(), "LH031 csaf", tr["initial_release_date"])
for h in tr["revision_history"]:
    if "as these versions are released" in h["summary"]:
        ts = datetime.fromisoformat(h["date"].replace("Z", "+00:00"))
        row("Palo Alto Networks", f"CSAF rev {h['number']} first 'as these versions are released' (stamp as UTC)", ts.date(), "LH031 csaf", h["date"])
        pdt = ts + timedelta(hours=7)
        row("Palo Alto Networks", f"CSAF rev {h['number']} if stamp is Pacific daylight time", pdt.date(), "LH031 csaf", pdt.isoformat())
        break

# Panel selection, from LH031's retained KEV catalogue
kev = json.loads((ROOT / "studies/LH031/data/read-2026-10-23T1845Z/feed.raw").read_text())
cnt = Counter(v["vendorProject"] for v in kev["vulnerabilities"]
              if "2023-01-01" <= v["dateAdded"] <= "2026-10-20" and v["vendorProject"] != "PHP")
ranked = cnt.most_common()
cut = ranked[19][1]
panel = [(k, n) for k, n in ranked if n >= cut]
sel = json.load(open(S / "selection.json"))

# Route outcomes at the last read and the Synacor redirect
log = json.load(open(D / LAST / "read_log.json"))
syn = text(body(LAST, "synacor__zimbra_security_center"))
syn_prev = text(body("read-2026-11-30T1418Z", "synacor__zimbra_security_center"))

with open(Path(__file__).with_name("r0220_output.txt"), "w") as f:
    def p(*a):
        print(*a, file=f)
    p("R-0220 reproduction of LH037 v0.1 (offline; day 0 = 2026-10-21)\n")
    p("Panel selection from LH031 KEV catalogue", kev["catalogVersion"], ": vendors counted", len(cnt), "; cut at 20th", cut,
      "; panel size", len(panel), "; 21st", ranked[20])
    p("  ", panel)
    p("  matches selection.json:", [(x["vendorProject"], x["kev_entries"]) for x in sel["panel"]] == panel,
      "; vendors_counted matches:", sel["vendors_counted"] == len(cnt))
    p("\nVendor dates extracted from retained bodies:")
    for v, w, d, n, src, note in out:
        p(f"  {v:20s} {w:85s} {d:12s} day {n!s:4s} [{src}] {note}")
    p("\nRoute outcomes at", LAST)
    for x in log:
        p(f"  {x['vendor']:20s} {x['name']:45s} {x.get('status', x.get('error','')[:40])!s:6s} {x.get('bytes','')}")
    p("\nSynacor at last read: 'Redirected from' present:", "Redirected from" in syn,
      "; 'Zimbra Security - News & Alerts' present:", "Zimbra Security - News & Alerts" in syn, "; bytes", [x["bytes"] for x in log if x["vendor"] == "Synacor"])
    p("Synacor at 30 Nov: 'Zimbra Security - News & Alerts' present:", "Zimbra Security - News & Alerts" in syn_prev, "; CVE ids present at either read:", bool(re.search(r"10961[89]", syn + syn_prev)))
print(open(Path(__file__).with_name("r0220_output.txt")).read())
