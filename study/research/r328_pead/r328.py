"""r328 (18 Dec 2026) — PEAD: nateeje ka surprise (SUE) -> agle 60 din. Data: survfree/adj results_sue (2016-26, mare hue shamil). Karan: nivesh karne wale khabar ko dheere pachate hain.
NIYAM PEHLE: universe = EVENT_DATE par ELIGIBLE aur 60-din turnover >=2 cr/din. Signal apne pichhle 90 din ke events ke muqable (aage ki jhaank nahi):
 S1 SUE_EPS top 20%; S2 SUE_EPS aur SUE_REV dono top 30%; S3 = S2 + nateeje wale din (EVENT session) ka return bazaar se +2% upar. Ulta: B1 SUE_EPS bottom 20% (avoid).
 Kharid EVENT ke AGLE session ke close par, 60 session rakho, kharch 0.5%. Portfolio: 40 jagah, barabar. EVENT_MASK din 0.
 PASS: dev (2017-07..2024-06) portfolio EW-universe se t>=3 + NIFTYBEES se +3pp + random-event placebo 95 pct; tabhi holdout.
 Chetavani: SUE ka EPS itihaas baad me sudhara ho sakta hai (dataset khud kehta: point-in-time nahi)."""
import pandas as pd,numpy as np,glob,os,warnings;warnings.filterwarnings('ignore')
S='/home/claude/survfree/adj/';RT=os.path.dirname(os.path.abspath(__file__))+'/../../../'
b=pd.concat([pd.read_parquet(f,columns=['DATE','SYMBOL','SERIES','CLOSE_ADJ','TURNOVER_MED60','EVENT_MASK','ELIGIBLE']) for f in sorted(glob.glob(S+'prices_*.parquet'))]);b['DATE']=pd.to_datetime(b.DATE);b=b.sort_values('SERIES').drop_duplicates(['DATE','SYMBOL'],keep='last')
pv=lambda c:b.pivot(index='DATE',columns='SYMBOL',values=c)
C=pv('CLOSE_ADJ');ok=(pv('ELIGIBLE').fillna(False).astype(bool))&(pv('TURNOVER_MED60')>=2);M=pv('EVENT_MASK').fillna(False).astype(bool);R=C.ffill(limit=10).pct_change(fill_method=None).where(C.notna()).mask(M,0.).clip(-.95,1);D=C.index;cs={s:i for i,s in enumerate(C)}
ew=R.where(ok.shift(1,fill_value=False)).mean(axis=1).fillna(0);E=pd.read_csv(S+'results_sue.csv.gz',parse_dates=['EVENT_DATE']).dropna(subset=['EVENT_DATE','SUE_EPS']);E=E[E.SYMBOL.isin(cs)].sort_values('EVENT_DATE')
E['i']=D.searchsorted(E.EVENT_DATE);E=E[E.i<len(D)-2];E['j']=E.SYMBOL.map(cs);E=E[ok.values[E.i,E.j]].drop_duplicates(['SYMBOL','QUARTER_END']);E['rx']=R.values[E.i,E.j]-ew.values[E.i]
def pct(c):
    o=[];d=E.EVENT_DATE.values;v=E[c].values
    for k in range(len(E)):
        a=np.searchsorted(d,d[k]-np.timedelta64(90,'D'));z=np.searchsorted(d,d[k],side='left');q=v[a:z];q=q[~np.isnan(q)];o.append((q<v[k]).mean() if len(q)>=100 and v[k]==v[k] else np.nan)
    return o
E['pe']=pct('SUE_EPS');E['pr']=pct('SUE_REV');E=E.dropna(subset=['pe']);print('events',len(E),E.EVENT_DATE.min().date(),E.EVENT_DATE.max().date())
SG={'S1 EPS top20':E.pe>=.8,'S2 EPS+REV top30':(E.pe>=.7)&(E.pr>=.7),'S3 S2+reaction':(E.pe>=.7)&(E.pr>=.7)&(E.rx>.02),'R sirf reaction>2%':E.rx>.02,'B1 EPS bottom20':E.pe<.2,'B2 dono bottom30+rx<-2%':(E.pe<.3)&(E.pr<.3)&(E.rx<-.02)}
Rv=R.fillna(0).values;cI=np.log1p(R.fillna(0)).cumsum().values;cE=np.log1p(ew).cumsum().values
def port(ev,K=40,H=60,cost=.005):
    by={};[by.setdefault(i,[]).append(j) for i,j in zip(ev.i+1,ev.j)];pos={};r=np.zeros(len(D))
    for t in range(len(D)):
        r[t]=sum(Rv[t,j] for j in pos)/K
        for j in [j for j,a in pos.items() if t-a>=H]: pos.pop(j);r[t]-=cost/2/K
        for j in by.get(t,[]):
            if len(pos)<K and j not in pos: pos[j]=t;r[t]-=cost/2/K
    return pd.Series(r,index=D)
HO='2024-07-01';A='2017-07-01';nf=pd.read_csv(RT+'data/NIFTY.csv',parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index().close;nf=nf.reindex(D.union(nf.index)).ffill().reindex(D).pct_change().fillna(0)+1.2/100/250
def met(r,a,z): r=r[(r.index>=a)&(r.index<z)];n=(1+r).cumprod();return f"{(n.iloc[-1]**(250/len(r))-1)*100:.1f}%/DD{(n/n.cummax()-1).min()*100:.0f}/Sh{(r.mean()*250-.06)/r.std()/250**.5:.2f}"
def cg(r): r=r[(r.index>=A)&(r.index<HO)];return ((1+r).prod()**(250/len(r))-1)*100
def tx(a,b,x,z): q=(a-b);q=q[(q.index>=x)&(q.index<z)].resample('ME').sum();return f"{q.mean()*1200:+.1f} t{q.mean()/q.std()*len(q)**.5:.1f}"
print('EW',met(ew,A,HO),'Nifty',met(nf,A,HO));dv=E[(E.EVENT_DATE>=A)&(E.EVENT_DATE<HO)]
for k,m in SG.items():
    e=E[m&(E.EVENT_DATE>=A)];x=e[e.EVENT_DATE<HO];x=x[x.i+61<len(D)];f=[]
    for h in (5,20,60): q=(np.exp(cI[x.i+1+h if h<60 else x.i+61,x.j]-cI[x.i+1,x.j])-np.exp(cE[x.i+1+h if h<60 else x.i+61]-cE[x.i+1]))*100;w=pd.Series(q,index=x.EVENT_DATE.dt.to_period('M').values).groupby(level=0).mean();f.append(f"{h}d {q.mean():+.2f}(med {np.median(q):+.1f}, mahina-t {w.mean()/w.std()*len(w)**.5:.1f})")
    p=port(e);n=len(x);pl=np.array([cg(port(dv.sample(n,random_state=s).sort_values('EVENT_DATE'))) for s in range(60)]);print(f"{k}: n{n} {' '.join(f)} | portfolio {met(p,A,HO)} vs EW {tx(p,ew,A,HO)} vs Nifty {tx(p,nf,A,HO)} daur {[met(p,a,z).split('%')[0] for a,z in ((A,'2020'),('2020','2022'),('2022',HO))]} random med/95 {np.percentile(pl,[50,95]).round(1)} pct {(pl<cg(p)).mean():.2f}",flush=True)
    pd.to_pickle((p,ew,nf),f'/tmp/r328_{k[:2]}.pkl')
