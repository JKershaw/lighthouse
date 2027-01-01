# LH075: the fresh reviewer's own recount of confirmed libraries and matching dates, 1 January 2027. Offline; imports none of the study's scripts.
#   python3 studies/LH075/review/recount_dates.py
import os,csv,glob,re,hashlib,collections
from packaging.version import Version
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
D=R+'/studies/LH075/data/'; L=R+'/studies/LH066/brief.md'
n=lambda s:re.sub('[-_.]+','-',s).lower()
def V(s):
    try: v=Version(s)
    except Exception: return None
    return None if v.is_prerelease else v
tool={n(x) for x in 'pip setuptools wheel uv virtualenv pipenv pipx poetry poetry-core pdm pdm-backend hatchling flit-core build setuptools-scm scikit-build-core maturin'.split()}
hs=set(re.findall(r'\b[0-9a-f]{64}\b',open(L).read()))
apart=lambda p:n(p) in('litellm','agent-framework') or hashlib.sha256(n(p).encode()).hexdigest() in hs
rk=[r['project'] for r in csv.DictReader(open(D+'frame/ranking_2026_09.csv')) if n(r['project']) not in tool]
h=lambda p:hashlib.sha256(('LH075-20261229:'+p).encode()).hexdigest()
B={'T':rk[:50],'A':rk[50:500],'B':sorted(rk[500:5000],key=h)[:900]}
print({b:len(v) for b,v in B.items()},'dup normalised names',len(rk[:5000])-len({n(p) for p in rk[:5000]}))
log=collections.defaultdict(dict);spell=0
rowsn=collections.Counter()
for x in glob.glob(D+'dates/*.csv'):
    for r in csv.DictReader(open(x)):
        rowsn[r['project'],r['version']]+=1
        v=V(r['version'])
        if v is None: continue
        d=log[r['project']]
        if v in d: spell+=1
        d[v]=min(d.get(v,'9'),r['first_day'])
print('dup rows in dates',sum(c>1 for c in rowsn.values()),'equal versions respelled',spell)
tab=collections.defaultdict(dict);tspell=0
for x in glob.glob(D+'check/*.csv'):
    for r in csv.DictReader(open(x)):
        v=V(r['version'])
        if v is None: continue
        d=tab[n(r['project'])]
        if v in d: tspell+=1
        d[v]=min(d.get(v,'9'),r['first_day'])
print('table respelled',tspell)
def rel(d):
    out=[]
    for v,day in d.items():
        if '2026-10-13'<=day<='2026-11-25':
            # higher than every version logged earlier; same-day ones in version order
            if all(w<v for w,e in d.items() if e<day) and any(e<day for e in d.values()): out.append((v,day))
    return out
from datetime import date,timedelta as T
for b,ps in B.items():
    c=t=aside=0; lack=same=both=lk=0; inb=0
    for p in ps:
        if apart(p): continue
        rs=rel(log[p]); tt=tab[n(p)]
        old=[v for v,d in log[p].items() if d<'2026-10-13']
        if old and max(old) in tt:
            lk+=1; trel=dict(rel(tt))
            for v,d in rs:
                if v in trel: both+=1; same+=trel[v]==d
                else: lack+=1
        if p=='boto3':
            k=[(v,d) for v,d in rs if not any((date.fromisoformat(d)+T(i)).isoformat()=='2026-11-17' for i in(-1,0,1,2))]
            print('boto3',len(rs),'kept',len(k),'mismatch all',sum(tt.get(v)!=d for v,d in rs),'kept mismatch',sum(tt.get(v)!=d for v,d in k)); rs=k
        if rs: t+=1; c+=all(tt.get(v)==d for v,d in rs)
    print(b,'confirmed',c,'of',t,'| stage4 libs',lk,'both',both,'same',same,'lacks',lack)
