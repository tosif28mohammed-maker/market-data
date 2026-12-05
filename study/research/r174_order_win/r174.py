# r174 (i07 improvised: 'बड़ा order announcement -> drift'; trigger: KSH Intl Rs1,850cr order +15%, BEML Rs768cr defence order, 4 Dec 2026)
# RULE WRITTEN BEFORE RESULTS (5 Dec 2026):
# Events: headlines in data/news/2026-*.csv (3 Nov - 4 Dec 2026) matching (bags|secures|wins|won|receives|bagged|lands|bag|secure|win)
#   ... (order|orders|contract|contracts|LoA); matched to symbol by company name (u1000+u2000 names) / symbol word.
#   One event per symbol per 5 trading days. d0 = trading day of publish (IST; after 15:30 IST -> next day).
# Measure (data/daily_all close, Dec 2024 - 4 Dec 2026): excess vs equal-weight all 1,415 stocks:
#   d0 = close(d-1)->close(d0) (reaction, not tradable); f1, f5, f10 = from d0 close (tradable: buy at close after news).
#   Cost 0.25% round trip on f-windows. Control: same stocks, 300 random other dates (chance level).
# Verdict: tradable drift only if f5 excess after cost >0, >55% positive, and outside random-date 90% band. n small -> at best UNCLEAR.
import pandas as pd, numpy as np, glob, re, os
R0='/home/claude/market-data'; OUT=os.path.dirname(os.path.abspath(__file__))
C=pd.read_csv(R0+'/data/daily_all/close.csv.gz',index_col=0,parse_dates=True).sort_index()
R=C.pct_change(fill_method=None).clip(-0.4,0.4); EW=R.mean(axis=1)
X=R.sub(EW,axis=0)  # daily excess
L1=pd.read_csv('/home/claude/u500/u1000/list1000.csv')[['symbol','company']]
L2=pd.read_csv('/home/claude/u500/u2000/list_extra.csv')[['symbol','company']]
NM=pd.concat([L1,L2]).drop_duplicates('symbol')
NM=NM[NM.symbol.isin(C.columns)]
GEN={'india','indian','the','limited','ltd','and','of','co','company','corporation','industries','international','enterprises'}
pats=[]
for s,c in zip(NM.symbol,NM.company):
    w=[x for x in re.findall(r'[a-z0-9&]+',str(c).lower()) if x not in GEN]
    if not w: continue
    name=' '.join(w[:2]) if len(w[0])<5 and len(w)>1 else w[0]
    if len(name)<4: continue
    pats.append((s,name))
# extra explicit aliases for common short names
pats+= [('KSHINTL','ksh international'),('PARAS','paras defence'),('RVNL','rvnl'),('IRCON','ircon'),('BEML','beml'),('BEL','bel'),('HAL','hal'),('NBCC','nbcc'),('RAILTEL','railtel'),('KEC','kec international'),('TRANSRAILL','transrail'),('LT','l&t'),('LT','larsen'),('SUBROS','subros'),('TEJASNET','tejas'),('DBL','dilip buildcon'),('PTCIL','ptc industries'),('SWSOLAR','sterling and wilson'),('JINDRILL','jindal drilling'),('BALUFORGE','balu forge'),('PACEDIGITK','pace digitek'),('APOLLO','apollo micro'),('GKENERGY','gk energy'),('JWL','jupiter wagons'),('SEAMECLTD','seamec'),('KERNEX','kernex'),('DCXINDIA','dcx systems'),('MINDACORP','minda corp'),('WABAG','wabag'),('SUZLON','suzlon'),('INSOLATION','insolation'),('COCHINSHIP','cochin shipyard'),('GRSE','garden reach'),('BHEL','bhel'),('BEL','bharat electronics'),('AURIONPRO','aurionpro'),('OMNI','omnitech'),('GOODLUCK','goodluck'),('RAYMOND','raymond'),('REFEX','refex'),('HLEGLAS','hle glascoat'),('TMCV','tata motors'),('MARINE','marine services'),('AVANTEL','avantel'),('PREMEXPLN','premier explosives'),('ACMESOLAR','acme solar'),('ADANIENSOL','adani energy solutions'),('BEML','beml'),('RVNL','rvnl')]
pats=[x for x in pats[-60:] if x[0] in C.columns]+[x for x in pats[:-60]]  # explicit aliases first (only symbols with prices)
rx=re.compile(r'\b(bags?|bagged|secures?|secured|wins?|won|receives?|received|lands?|bags)\b.*\b(orders?|contracts?|loa|work order)\b',re.I)
ev=[]
for f in sorted(glob.glob(R0+'/data/news/2026-*.csv')):
    z=pd.read_csv(f)
    for t,p in zip(z.title.astype(str),z.published.astype(str)):
        if not rx.search(t): continue
        tl=t.lower()
        if re.search(r'\b(tax|penalty|court|nclt|demand|gst|sebi|quash)',tl): continue
        m=re.search(r'\b(bags?|bagged|secures?|secured|wins?|won|receives?|received|lands?)\b',tl)
        subj=tl[:m.start()]  # winner = subject before the verb (fix 5 Dec: v1 matched customers)
        try: ts=pd.to_datetime(p,utc=True).tz_convert('Asia/Kolkata')
        except Exception: continue
        for s,name in pats:
            if re.search(r'\b'+re.escape(name)+r'\b',subj):
                ev.append(dict(sym=s,ts=ts,title=t[:140])); break
E=pd.DataFrame(ev).drop_duplicates(['sym','title'])
idx=C.index
def d0_of(ts):
    d=pd.Timestamp(ts.date())
    if ts.hour*60+ts.minute>15*60+30: d=d+pd.Timedelta(days=1)
    k=idx.searchsorted(d); return idx[k] if k<len(idx) else None
E['d0']=[d0_of(t) for t in E.ts]; E=E.dropna(subset=['d0']).sort_values('d0')
keep=[]; last={}
for r in E.itertuples():
    i=idx.get_loc(r.d0)
    if r.sym in last and i-last[r.sym]<5: continue
    last[r.sym]=i; keep.append(r.Index)
E=E.loc[keep]
def fwd(sym,i,h):
    if i+h>=len(idx): return np.nan
    return X[sym].iloc[i+1:i+h+1].sum()*100
rows=[]
for r in E.itertuples():
    i=idx.get_loc(r.d0)
    rows.append(dict(sym=r.sym,d0=r.d0.date(),title=r.title,ex_d0=X[r.sym].iloc[i]*100,f1=fwd(r.sym,i,1),f5=fwd(r.sym,i,5),f10=fwd(r.sym,i,10)))
T=pd.DataFrame(rows); T.to_csv(OUT+'/events.csv',index=False)
print('events',len(T))
for c in ['ex_d0','f1','f5','f10']:
    v=T[c].dropna(); cost=0 if c=='ex_d0' else 0.25
    print(c,'n',len(v),'mean',round(v.mean()-cost,2),'median',round(v.median()-cost,2),'pos%',round((v-cost>0).mean()*100,1))
# split by d0 reaction
T['react']=pd.cut(T.ex_d0,[-99,0,3,99],labels=['d0<=0','0-3','>3'])
print(T.groupby('react',observed=True)[['f1','f5','f10']].agg(['count','mean']).round(2))
# random-date control
rng=np.random.default_rng(11); sims=[]
syms=T.sym.values
for _ in range(300):
    v=[]
    for s in syms:
        i=rng.integers(20,len(idx)-12); v.append(X[s].iloc[i+1:i+6].sum()*100)
    sims.append(np.nanmean(v))
sims=np.array(sims); real=T.f5.dropna().mean()
print('f5 real',round(real,2),'random 5/95%',np.round(np.percentile(sims,[5,95]),2),'p(two-sided)',round(np.mean(np.abs(sims-sims.mean())>=abs(real-sims.mean())),3))
print(T.sort_values('d0').to_string(max_colwidth=70))
# ---- cleaned set (manual check 5 Dec: drop rows where name-match picked the wrong company / generic headline)
BAD={'IEX','SOLARINDS','SAIL','PFC','EMIL','ENRIN','KIMS','FLUOROCHEM','AHCL','TITAGARH','CYIENT','HDFCBANK'}
Tc=T[~T.sym.isin(BAD)].copy()
print('\nCLEAN events',len(Tc))
for c in ['ex_d0','f1','f5','f10']:
    v=Tc[c].dropna(); cost=0 if c=='ex_d0' else 0.25
    print(' ',c,'n',len(v),'mean',round(v.mean()-cost,2),'median',round(v.median()-cost,2),'pos%',round((v-cost>0).mean()*100,1))
print(Tc.groupby('react',observed=True)[['f1','f5','f10']].agg(['count','mean']).round(2))
sims=[]
for _ in range(300):
    v=[]
    for s in Tc.sym.values:
        i=rng.integers(20,len(idx)-12); v.append(X[s].iloc[i+1:i+6].sum()*100)
    sims.append(np.nanmean(v))
print(' clean f5 real',round(Tc.f5.dropna().mean(),2),'random 5/95%',np.round(np.percentile(sims,[5,95]),2))
Tc.to_csv(OUT+'/events_clean.csv',index=False)
