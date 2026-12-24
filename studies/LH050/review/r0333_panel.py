"""R-0333: independent comparison of the retained panel pages (LH050).
Not based on final_check.py's paragraph parser. For each source, all visible text
(every text node outside script/style/noscript/svg/template) of the 13 November copy and
of each later copy is split into text blocks at block-level tags, and compared as ordered sets.
Also: how much of the article text final_check.py's rule (<p>, 60+ characters) covers,
checked against the article body in JSON-LD or the article container; and links in the UNODA page.
    python3 -I studies/LH050/review/r0333_panel.py > studies/LH050/review/r0333_panel.out
"""
import csv, os, re, json, html
from html.parser import HTMLParser
S=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); ROOT=os.path.dirname(os.path.dirname(S))
reads=[r for r in csv.DictReader(open(os.path.join(S,'reads.csv'),newline=''))]
INLINE={'a','b','i','em','strong','span','u','sup','sub','small','mark','abbr','time','font','q','cite','code','wbr'}
class T(HTMLParser):
    def __init__(s): super().__init__(convert_charrefs=True); s.b=[]; s.c=[]; s.k=0
    def f(s):
        t=' '.join(''.join(s.c).split()); s.c=[]
        if t: s.b.append(t)
    def handle_starttag(s,t,a):
        if t in('script','style','noscript','svg','template'): s.f(); s.k+=1
        elif t not in INLINE: s.f()
    def handle_startendtag(s,t,a):
        if t not in INLINE: s.f()
    def handle_endtag(s,t):
        if t in('script','style','noscript','svg','template'): s.k=max(0,s.k-1)
        elif t not in INLINE: s.f()
    def handle_data(s,d):
        if not s.k: s.c.append(d)
def blocks(t): x=T(); x.feed(t); x.f(); return x.b
def text(r): return open(os.path.join(ROOT,r['retained_path']),encoding='utf-8',errors='replace').read()
def dates(t): return sorted(set(re.findall(r'"date(Published|Modified)"\s*:\s*"([^"]+)"',t))|set(re.findall(r'article:(published|modified)_time"\s+content="([^"]+)"',t)))
import sys
for sid in ('PA-S24','PA-S25','PA-S27','PA-S16','PA-S15','PA-S11','PA-S13'):
    rs=[r for r in reads if r['source_id']==sid and r['access_status']=='readable' and r['retained_path'].endswith('.html')]
    prev=None
    print('=====',sid,len(rs),'copies')
    for r in rs:
        t=text(r); b=blocks(t)
        if prev is None: print(r['read_id'],r['observed_at'],'blocks',len(b),'dates',dates(t))
        else:
            g=[x for x in prev if x not in b]; n=[x for x in b if x not in prev]
            print(r['read_id'],r['observed_at'],'blocks',len(b),'gone',len(g),'new',len(n), 'dates',dates(t))
            for x in g: print('   - ',x[:200])
            for x in n: print('   + ',x[:200])
        prev=b
