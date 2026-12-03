"""R-0226: extract D-Link SAP10524's assessment headings and mitigation wording from the retained bodies (offline)."""
import glob, gzip, html, re, sys
PHRASES = ["Not Affected", "Emergency Risk Mitigation Completed", "previously utilized a PHP-based architecture",
           "completed emergency remediation", "Web Application Firewall", "progressively replacing the existing PHP components",
           "end of November 2026"]
root = sys.argv[1] if len(sys.argv) > 1 else "studies/LH037/data"
for f in sorted(glob.glob(f"{root}/read-*/d-link__SAP10524.raw.gz")):
    t = gzip.open(f).read().decode("utf-8", "replace")
    t = re.sub(r"(?s)<(script|style).*?</\1>", " ", t)
    t = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", t)))
    counts = {p: t.count(p) for p in PHRASES}
    print(f.split("/")[-2], counts)
