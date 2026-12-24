"""R-0333: matrix recount, split over readable rows, Ukraine arithmetic from the bodies, and quotation check.
    python3 -I studies/LH050/review/r0333_checks.py > studies/LH050/review/r0333_checks.out   (needs pdftotext)
"""
import csv,os,re,html,glob,subprocess,collections
H=os.path.dirname(os.path.abspath(__file__)); S=os.path.dirname(H); ROOT=os.path.dirname(os.path.dirname(S))
C=collections.Counter
m=list(csv.DictReader(open(S+'/case_matrix.csv',newline='')))
print('1. MATRIX',len(m),dict(C(x['status'] for x in m)))
for c in ('foundation','armed-comparison','changi'): print('  ',c,dict(C(x['status'] for x in m if x['case_id']==c)))
rows=collections.defaultdict(list)
for x in m: rows[x['case_id'],x['configuration']].append(x)
good=[r for r in rows.values() if any(x['status']!='unavailable' for x in r)]
print('   rows',len(rows),'readable rows',len(good))
for label,fs in (('stage',['deployment evidence']),('control',['target selection','force authorisation','intervention'])):
    print('  ',label,dict(C(x['status'] for r in good for x in r if x['field'] in fs)))
def norm(s): return ' '.join(s.replace('’',"'").replace('‘',"'").replace('“','"').replace('”','"').replace('\u00a0',' ').split())
def page(p):
    t=open(p,encoding='utf-8',errors='replace').read(); t=re.sub(r'<(script|style)\b.*?</\1>',' ',t,flags=re.S)
    return norm(html.unescape(re.sub(r'<[^>]+>',' ',t)))
print('2. UKRAINE from the bodies')
fig={}
for k,p in {'24 Aug EN':'2026-11-13T1530Z/bodies/S32_mod_aug_en.html','6 Nov EN':'2026-11-13T1530Z/bodies/S30_mod_oct_en.html','6 Nov UK':'2026-11-13T1530Z/bodies/S31_mod_oct_uk.html','8 Dec EN':'2026-12-09T1413Z/bodies/S45_mod_nov_en.html','8 Dec UK':'2026-12-09T1413Z/bodies/S46_mod_nov_uk.html'}.items():
    t=page(S+'/data/'+p); en=k.endswith('EN')
    pat=r'(January|February|March|April|May|June|July|August|September|October|November): (\d{1,2},\d{3})' if en else r'(січень|лютий|березень|квітень|травень|червень|липень|серпень|вересень|жовтень|листопад) – (\d{1,2} \d{3})'
    v=[int(re.sub(r'\D','',b)) for a,b in re.findall(pat,t)]; fig[k]=v
    print('  ',k,v,'sum',sum(v),'| strike UGV mentioned:',bool(re.search('reconnaissance-and-strike|розвідувально-ударний',t)))
print('   EN = UK:',fig['6 Nov EN']==fig['6 Nov UK'],fig['8 Dec EN']==fig['8 Dec UK'])
print('3. QUOTATIONS in the record and surfaces against every retained body')
corpus={}
for p in glob.glob(S+'/data/*/bodies/*'):
    if p.endswith('.html') or p.endswith('.json'): corpus[os.path.relpath(p,S+'/data')]=page(p)
    elif p.endswith('.pdf'): corpus[os.path.relpath(p,S+'/data')]=norm(subprocess.run(['pdftotext',p,'-'],capture_output=True,text=True).stdout)
for f in ('studies/LH050/LH050.md','articles/armed-robots-who-decides.md','investigations/physical-authority.md','studies/LH050/checkpoints/2026-12-24-collection-stop.md'):
    t=norm(open(os.path.join(ROOT,f),encoding='utf-8').read()); q=sorted(set(re.findall(r'"([^"]{6,300})"',t)))
    miss=[]
    for x in q:
        y=x.rstrip('.,;')
        if not any(y.lower() in b.lower() for b in corpus.values()): miss.append(x)
    print('  ',f,len(q),'quoted strings; not found verbatim:'); [print('      ',x[:200]) for x in miss]
print('4. "control" and "human judg" statements about the expert group\'s report in papers read')
for k in ('S40_wp9_icrc.pdf','S41_wp10_holysee.pdf','S42_wp18_nam.pdf'):
    t=corpus['2026-11-21T1414Z/bodies/'+k]
    for a in re.finditer(r'control and human judg',t): print('  ',k,'...'+t[max(0,a.start()-200):a.end()+90]+'...')
