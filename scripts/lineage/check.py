#!/usr/bin/env python3
"""Offline integrity checks for the built pilot, not a browser interaction test."""
import json
import argparse
import subprocess
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote,urlsplit

ROOT=Path(__file__).resolve().parents[2]
SITE=ROOT/'site/_site'
class Tags(HTMLParser):
    def __init__(self):super().__init__();self.links=[];self.ids=set();self.images=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:self.ids.add(a['id'])
        if tag=='a' and 'href' in a:self.links.append(a['href'])
        if tag=='img':self.images.append(a)

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--prefix', default='')
    prefix=parser.parse_args().prefix.rstrip('/')
    subprocess.run(['python3','scripts/lineage/extract.py','--check'],cwd=ROOT,check=True)
    graph=json.loads((ROOT/'notes/knowledge-lineage/graph.json').read_text())
    failures=[];count=0
    records=[str(p.parent.relative_to(SITE)) for p in (SITE/'map/knowledge-lineage/records').glob('*/index.html')]
    for route in records+['map/knowledge-lineage','map/knowledge-lineage/trails','map/knowledge-lineage/evidence','notes/knowledge-lineage/README','notes/knowledge-lineage/evaluation']:
        file=SITE/route/'index.html'
        if not file.exists(): failures.append(str(file));continue
        tags=Tags();tags.feed(file.read_text())
        for href in tags.links:
            u=urlsplit(href)
            if u.scheme or u.netloc:continue
            if prefix and u.path.startswith('/') and not u.path.startswith(prefix+'/'):
                failures.append(f'{route}: link lacks requested prefix {href}')
            route_path=u.path[len(prefix):] if prefix and u.path.startswith(prefix+'/') else u.path
            target=SITE/unquote(route_path).lstrip('/') if route_path.startswith('/') else file.parent/unquote(route_path)
            if not u.path:target=file
            if target.is_dir():target=target/'index.html'
            if not target.exists():failures.append(f'{route}: {href}');continue
            if u.fragment and target.suffix=='.html':
                other=Tags();other.feed(target.read_text())
                if unquote(u.fragment) not in other.ids:failures.append(f'{route}: missing fragment {href}')
            count+=1
        for img in tags.images:
            src=img.get('src','')
            if src.startswith('/'):
                relative=src[len(prefix):] if prefix and src.startswith(prefix+'/') else src
                if not (SITE/relative.lstrip('/')).exists():failures.append(f'{route}: missing image {src}')
            if not img.get('alt'):failures.append(f'{route}: image lacks alt')
    ids={n['id'] for n in graph['nodes']}
    for edge in graph['edges']:
        if edge['subject'] not in ids or edge['object'] not in ids:failures.append(edge['id'])
    scores=json.loads((ROOT/'notes/knowledge-lineage/adjudication.json').read_text())
    overview=json.loads((SITE/'map/knowledge-lineage/overview.json').read_text())
    result=dict(comparison_applies_to='Original pilot 0.1, not a new test of overview 0.2',path_prefix=prefix or '/',local_links_checked=count,failures=failures,baseline_score=sum(q['baseline'] for q in scores['items']),assisted_score=sum(q['assisted'] for q in scores['items']),score_denominator=len(scores['items']),pilot_graph=dict(nodes=len(ids),edges=len(graph['edges']),candidates=len(graph['candidates'])),overview_catalogue=dict(nodes=len(overview['nodes']),**overview['counts'],unassigned=len(overview['unassigned'])),browser_test='not completed: browser launch/socket and cloud-localhost access unavailable')
    # Results go to the build's ignored folder; the tracked check-results*.json
    # in notes/knowledge-lineage/ are the pilot's retained results and stay as written.
    out=ROOT/'site/.generated'/('lineage-check-prefix.json' if prefix else 'lineage-check.json')
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result))
    if failures:raise SystemExit(1)
if __name__=='__main__':main()
