"""Mechanical route inventory of a real Eleventy build (notes/site-architecture/01-assessment.md).
Usage, from the repository root after a build whose log was saved:
  (cd site && LIGHTHOUSE_NOW=2026-12-11T20:31:38Z npm run build) > build.log 2>&1
  python3 -I notes/site-architecture/route_inventory.py build.log site/_site routes.csv route-families.md
Reads only the build log and the output directory; writes the two named files."""
import sys, os, re, csv, collections
log, site, out_csv, out_md = sys.argv[1:5]
rows = []
for line in open(log, encoding="utf8"):
    m = re.match(r"\[11ty\] Writing \./site/_site/(\S+) from \./(\S+)( \(virtual\))?", line)
    if not m: continue
    out, src, virt = m.group(1), m.group(2), bool(m.group(3))
    route = "/" + out
    if route.endswith("/index.html"): route = route[:-len("index.html")]
    rows.append((route, out, src, virt))

def family(route, src, virt):
    if virt:
        name = src.split("/")[-1].replace(".njk", "")
        return {"knowledge-record": "map: knowledge record page", "study": "study page (derived)",
                "topic-feeds": "feed: section/investigation/story", "feed": "feed: all content"}.get(name, f"derived index: {name}")
    p = src
    if p == "README.md": return "front page"
    if p.startswith("articles/short/"): return "piece: short form"
    if p.startswith("articles/drafts/"): return "piece: draft (articles/drafts)"
    if re.match(r"articles/[^/]+\.md$", p): return "piece: full finding"
    if re.match(r"essays/[^/]+\.md$", p): return "essay"
    if p.startswith("essays/"): return "essay: supporting file"
    if re.match(r"investigations/[^/]+\.md$", p): return "investigation page"
    if p.startswith("watch/"): return "developing story (watch/)"
    if p.startswith("site/"): return "site-authored page (site/*.md)"
    if p.startswith("studies/"):
        parts = p.split("/")
        if len(parts) == 3: return "study: top-level file (brief/record/README)"
        sub = parts[2]
        if sub in ("checkpoints", "readings"): return "study: checkpoint"
        if sub == "data": return "study: retained data/document"
        return f"study: other subdir ({sub})" if sub in ("scripts","analysis","drafts","reviews") else "study: other subdir"
    if p.startswith("notes/"):
        base = p.split("/")[1]
        if re.match(r"R-\d+", base): return "note: review (R-*)"
        if base == "horizon": return "note: horizon sweep/plan"
        if base == "editor": return "note: editor"
        if base.startswith("closeout"): return "note: closeout"
        if base == "knowledge-lineage": return "note: knowledge-lineage"
        if "/" in p[len("notes/"):]: return "note: other subdirectory"
        return "note: other top-level"
    if "/" not in p: return "root document"
    if p.startswith("schedule/"): return "schedule docs (schedule/*.md)"
    if p.startswith("scripts/"): return "scripts docs"
    return "other: " + p.split("/")[0]
fam = collections.Counter(); ex = {}
with open(out_csv, "w", newline="") as f:
    w = csv.writer(f); w.writerow(["route", "output_file", "source", "virtual", "family"])
    for r in sorted(rows):
        fa = family(r[0], r[2], r[3]); fam[fa] += 1; ex.setdefault(fa, r[0])
        w.writerow([r[0], r[1], r[2], "yes" if r[3] else "no", fa])
# passthrough (non-template) outputs
written = {r[1] for r in rows}
other = collections.Counter()
for d, _, files in os.walk(site):
    for fn in files:
        rel = os.path.relpath(os.path.join(d, fn), site)
        if rel in written: continue
        other[os.path.splitext(fn)[1].lower() or fn] += 1
with open(out_md, "w") as f:
    f.write(f"Templates written: {len(rows)}\n\n| family | routes | example |\n|---|---:|---|\n")
    for k, v in sorted(fam.items(), key=lambda x: -x[1]): f.write(f"| {k} | {v} | `{ex[k]}` |\n")
    f.write("\nNon-template outputs by extension:\n\n| ext | files |\n|---|---:|\n")
    for k, v in other.most_common(): f.write(f"| {k} | {v} |\n")
