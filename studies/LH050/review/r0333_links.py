"""R-0333: (a) which working-paper entries on the conference page carry a file link at each retained read;
(b) share of the article text in each Foundation report that final_check.py's rule (<p>, 60+ characters) sees,
and whether every block between the headline and the end of the article is the same at every read.
    python3 -I studies/LH050/review/r0333_links.py > studies/LH050/review/r0333_links.out
"""
import csv, os, re, html, importlib.util
H=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(os.path.dirname(os.path.dirname(H)))
S=os.path.dirname(H)
reads=list(csv.DictReader(open(os.path.join(S,'reads.csv'),newline='')))
def text(r): return open(os.path.join(ROOT,r['retained_path']),encoding='utf-8',errors='replace').read()
strip=lambda s:' '.join(html.unescape(re.sub(r'<[^>]+>','',s)).split())
print('(a) LINKS'); prev=None
for r in [r for r in reads if r['source_id']=='PA-S16' and r['retained_path'].endswith('.html')]:
    t=text(r); linked,un={},[]
    # every list item / paragraph holding a CCW symbol
    for m in re.finditer(r'<(li|p|div)\b[^>]*>((?:(?!<(?:li|p|div)\b).)*?CCW/CON[FV]\.VII/.*?)</\1>',t,re.S):
        b=m.group(2); lab=strip(b); sym=re.search(r'CCW/CON[FV]\.VII/\S+',lab)
        if not sym: continue
        k=sym.group().replace('CONV.VII','CONF.VII')+('' if 'WP.12' not in lab or 'Russian' not in lab else ' (Russian Federation)')
        h=re.search(r'href="([^"]+)"',b)
        if h: linked[k]=h.group(1)
        else: un.append(k)
    print(r['read_id'],r['observed_at'][:10],'entries',len(linked)+len(un),'linked',len(linked),'unlinked',len(un))
    if prev is not None:
        print('   gained link (already listed):',sorted(k for k in linked if k in prev[1]))
        print('   lost link:',sorted(k for k in prev[0] if k not in linked))
        print('   entries gone:',sorted((set(prev[0])|set(prev[1]))-set(linked)-set(un)),'entries new:',len((set(linked)|set(un))-set(prev[0])-set(prev[1])))
        print('   href changed:',sorted(k for k in linked if k in prev[0] and prev[0][k]!=linked[k]))
    prev=(linked,un)
print('   still unlinked at the last read:',prev[1])
sp=importlib.util.spec_from_file_location('p',os.path.join(H,'r0333_panel.py'))
src=open(os.path.join(H,'r0333_panel.py')).read().split('\nimport sys')[0]; g={'__file__':os.path.join(H,'r0333_panel.py')}; exec(src,g); blocks=g['blocks']
fc=open(os.path.join(S,'final_check.py')).read(); fc=fc[fc.index('class Paras'):fc.index("print('3.")]; f={'HTMLParser':g['HTMLParser']}; exec(fc,f)
print('(b) FOUNDATION REPORTS')
SPAN={'PA-S24':('US army','Business AM'),'PA-S25':('Humanoid','More'),'PA-S27':('Foundation','Get the TNW')}
import json,sys
for sid in ('PA-S24','PA-S25','PA-S27'):
    base=None
    for r in [r for r in reads if r['source_id']==sid and r['retained_path'].endswith('.html')]:
        t=text(r); b=blocks(t); x=f['Paras'](); x.feed(t); x.flush(); seen=set(x.out)
        i=next(i for i,z in enumerate(b) if z in seen or any(z in s for s in seen) and len(z)>60)
        last=max(i for i,z in enumerate(b) if len(z)>60 and any(z in s for s in seen))
        art=b[max(0,i-12):last+8]
        if base is None:
            base=art; print(sid,'first copy, blocks from 12 before the first counted paragraph to 7 after the last; * = not seen by final_check.py')
            for z in art: print('    ',' ' if any(z in s for s in seen) and len(z)>1 else '*',z[:140])
        print('  ',r['read_id'],r['observed_at'][:10],'gone',[z[:90] for z in base if z not in art],'new',[z[:90] for z in art if z not in base])
