"""r335 (19 Dec 2026) — IPO niyam ASLI survivorship-free list par (NSE past issues 2016-26, mainboard; panel me 99%).
PEHLE LIKHA: A listing-high (pehla din close*; panel close-only) ke upar pehla close, 120 din ke andar (r284). B AI-CBD297: pehle 20 din ka high; us ke neeche 60-250 din, phir pehla close upar.
C r305 guardrail: post-listing max se 30% neeche pehli baar (pehla saal). E listing close se kharid (SSS-04). F 6 mahine (lock-in khatm) ke baad kharid.
Placebo: usi IPO ka (ya kisi aur IPO ka) usi umar ka din = 'IPO umar' ausat. PASS: excess>0, median>0, t>=3, placebo se upar, portfolio NIFTYBEES +3pp -> tab holdout."""
import sys,json,glob;sys.path.insert(0,'/home/claude/market-data/study/champion')
from ev_lib import *
p=P('2015-06-01');L=pd.DataFrame(json.load(open(sorted(glob.glob(RT+'/data/ipo/raw/*_past.json'))[-1])));L['ld']=pd.to_datetime(L.listingDate,format='%d-%b-%Y',errors='coerce');L=L[L.ld.notna()&(L.securityType=='Equity')]
f=p.ON.idxmax();L=L[L.symbol.map(lambda s:s in p.pos and p.ON[s].any() and abs((f[s]-r).days)<=10 if (r:=L.ld[L.symbol==s].iloc[0]) is not None else False)].drop_duplicates('symbol');print('IPO',len(L),L.ld.dt.year.value_counts().sort_index().to_dict())
G={k:[] for k in 'ABCEF'};PL={k:[] for k in 'ABC'};rng=np.random.default_rng(335);age={k:[] for k in 'ABC'};SER={}
for s in L.symbol:
    x=p.X[s].loc[f[s]:].dropna();SER[s]=x;v=x.values;G['E'].append((s,x.index[0]))
    if len(v)>125: G['F'].append((s,x.index[125]))
    k=np.where(v[1:121]>v[0])[0]
    if len(k): G['A'].append((s,x.index[k[0]+1]));age['A'].append(k[0]+1)
    if len(v)>80:
        hh=v[:20].max();t0=v[:20].argmax();k=np.where(v[t0+1:]>hh)[0]
        if len(k) and 60<=k[0]+1<=250: G['B'].append((s,x.index[t0+1+k[0]]));age['B'].append(t0+1+k[0])
    cm=np.maximum.accumulate(v[:250]);k=np.where(v[:250]<.7*cm)[0]
    if len(k): G['C'].append((s,x.index[k[0]]));age['C'].append(k[0])
sy=list(SER)
for q in 'ABC':
    for a in age[q]*5:
        s=sy[rng.integers(len(sy))]
        if len(SER[s])>a: PL[q].append((s,SER[s].index[a]))
nm=dict(A='A listing-high breakout',B='B 3-12 mah base breakout',C='C 30% neeche (avoid)',E='E listing din kharid',F='F 6 mah baad kharid');H=(20,60,120,250)
for q in 'ABCEF':
    p.ev(G[q],H,lab=nm[q])
    if q in PL: p.ev(PL[q],H,lab='   placebo IPO usi umar')
    for a in (('2016','2021'),('2021','2024-07')): p.ev(G[q],(60,250) if q in 'CEF' else (20,60),lab=f'   {q} {a[0]}-{a[1]}',per=a)
for q in 'AB':
    p.trade(G[q],.08,.2,60,lab=nm[q]);p.trade(G[q],.1,.25,120,lab=nm[q])
    for h,sl in ((20,.08),(60,.1),(120,None)): p.port(G[q],h,K=10,sl=sl,a='2016-06-01',lab=nm[q])
    p.trade(PL[q],.1,.25,120,lab='   placebo')
p.port(G['F'],250,K=20,a='2016-06-01',lab=nm['F']);p.port(G['E'],250,K=20,a='2016-06-01',lab=nm['E'])
import pickle;pickle.dump(G,open('/tmp/r335_G.pkl','wb'))
