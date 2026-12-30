"""r541 (31 Dec 2026 raat deep) — 4 intraday Nifty option niyam, HF vigneshvi WEEK 1-min (2021-2025, ATM±10). Kharch 1.5pt/tang aana-jaana.
PEHLE LIKHA (DEV 2021..2024-06, HOLD 2024-07..2025-12; PASS: DEV ausat>0 t>=2, HOLD>0, kharch 2x par DEV>0):
 C1 FC-B1AACD hourly rolling ATM straddle (Som/Mangal/Shukra): 9:16 ₹20 ke paas CE+PE hedge kharid (din bhar); har ghante 9:16,10:17,11:17,12:17,13:17,14:17 ATM straddle becho, har tang SL 25%, slot ant 10:16..15:15 par band.
 C2 AI-06ECBD expiry din 10:00 ATM straddle, tang SL 30%; SL wali taraf 100pt OTM par ek baar dobara (14:00 tak), 15:15 band.
 C3 AI-D53726 expiry din 13:30 IC: 0.4 delta CE/PE becho, 0.2 delta kharido (data iv se BS delta), 15:15 band.
 C4 FC-D2B8A7 expiry din 10:00 IC: ATM se pehla OTM strike (50pt) becho, +50 aage kharido; 15:15 band; VIX tihai-war bhi.
 Mahina-expiry ke baad wala weekly chakra hataya (HF galti)."""
import glob,numpy as np,pandas as pd
from math import log,sqrt
from scipy.stats import norm
W='/home/claude/hf/opt/NIFTY/WEEK/'
P=pd.concat([pd.read_parquet(f,columns=['datetime','close','iv','strike_price','spot','option_type']) for f in sorted(glob.glob(W+'*.parquet'))])
P['t']=P.datetime+pd.Timedelta(hours=5,minutes=30);P.drop(columns=['datetime'],inplace=True);P['d']=P.t.dt.normalize();P['hm']=(P.t.dt.hour*100+P.t.dt.minute).astype('int16');P['ot']=P.option_type.str[0];P.drop(columns=['option_type'],inplace=True)
P=P[(P.hm>=915)&(P.hm<=1515)].drop_duplicates(['t','strike_price','ot']).sort_values('t')
days=sorted(P.d.unique());dset=set(days)
def wexp(d):
    wd=1 if d>=pd.Timestamp('2025-09-01') else 3
    e=d+pd.Timedelta(days=(wd-d.weekday())%7)
    while e not in dset and e>d: e-=pd.Timedelta(days=1)
    return e
def last_wd(y,m,wd):
    e=pd.Timestamp(y,m,1)+pd.offsets.MonthEnd(0)
    while e.weekday()!=wd: e-=pd.Timedelta(days=1)
    while e not in dset and e>pd.Timestamp(y,m,1): e-=pd.Timedelta(days=1)
    return e
MEXP=sorted({last_wd(d.year,d.month,1 if d>=pd.Timestamp('2025-09-01') else 3) for d in days});MEXP=[e for e in MEXP if e in dset]
bad=set()
for me in MEXP:
    i=days.index(me)
    if i+1<len(days):
        we=wexp(days[i+1])
        for d in days[i+1:]:
            if d>we: break
            bad.add(d)
V=pd.read_csv('/home/claude/market-data/data/INDIAVIX.csv',parse_dates=['date']).set_index('date').close
def leg(pv,ot,k,t0,slm,tend=None):
    s=pv[(ot,k)].loc[t0:tend].ffill().values
    if not len(s) or np.isnan(s[0]): return None
    h=np.where(s>=slm*s[0])[0]
    return s[0],(s[h[0]] if len(h) else s[-1]),(h[0] if len(h) else None)
C1=[];C2=[];C3=[];C4=[]
for d,g in P.groupby('d'):
    if d in bad: continue
    e=wexp(d);isexp=(d==e);wd=d.weekday()
    if not(isexp or wd in (0,1,4)): continue
    pv=g.pivot_table(index='t',columns=['ot','strike_price'],values='close').sort_index().ffill()
    sp=g.groupby('t').spot.last().reindex(pv.index).ffill()
    def atm(hm):
        ix=pv.index[(pv.index.hour*100+pv.index.minute)<=hm]
        if not len(ix): return None,None
        t=ix[-1];return t,int(round(sp[t]/50)*50)
    vix=V[V.index<d].iloc[-1]
    if wd in (0,1,4) and not isexp:
        t0,_=atm(916)
        if t0 is not None:
            row=pv.loc[t0];tot=0;ok=True
            for ot in 'CP':
                s=row[ot].dropna()
                if not len(s): ok=False;break
                k=(s-20).abs().idxmin();tot+=float(pv[(ot,k)].ffill().iloc[-1])-float(s[k])-1.5
            if ok:
                for a,b in ((916,1016),(1017,1116),(1117,1216),(1217,1316),(1317,1416),(1417,1515)):
                    ta,K=atm(a);tb=pv.index[(pv.index.hour*100+pv.index.minute)<=b][-1]
                    for ot in 'CP':
                        if (ot,K) not in pv: ok=False;break
                        r=leg(pv,ot,K,ta,1.25,tb)
                        if r is None: ok=False;break
                        tot+=r[0]-r[1]-1.5
                if ok: C1.append(dict(d=d,pnl=tot))
    if isexp:
        t0,K=atm(1000)
        if t0 is not None and ('C',K) in pv and ('P',K) in pv:
            tot=0;ok=True
            for ot,sg in (('C',1),('P',-1)):
                r=leg(pv,ot,K,t0,1.30)
                if r is None: ok=False;break
                tot+=r[0]-r[1]-1.5
                if r[2] is not None:
                    t1=pv.loc[t0:].index[r[2]]
                    if t1.hour*100+t1.minute<=1400:
                        K2=int(round((sp[t1]+sg*100)/50)*50)
                        if (ot,K2) in pv:
                            r2=leg(pv,ot,K2,t1,1.30)
                            if r2: tot+=r2[0]-r2[1]-1.5
            if ok: C2.append(dict(d=d,pnl=tot,vix=vix))
        t0,K=atm(1330)
        if t0 is not None:
            snap=g[g.t==t0];S=float(sp[t0]);T=(6.0/24+0.02)/365
            def dl(r):
                if r.iv<=0: return np.nan
                s=r.iv/100;d1=(log(S/r.strike_price)+(s*s/2)*T)/(s*sqrt(T));return norm.cdf(d1) if r.ot=='C' else norm.cdf(d1)-1
            snap=snap.assign(delta=snap.apply(dl,axis=1)).dropna(subset=['delta'])
            pick={}
            for ot,sgn in (('C',1),('P',-1)):
                s=snap[snap.ot==ot]
                if len(s)<3: break
                for tag,tgt in (('s',0.4),('b',0.2)):
                    r=s.iloc[(s.delta.abs()-tgt).abs().argsort().iloc[0]];pick[(ot,tag)]=float(r.strike_price)
            if len(pick)==4 and pick[('C','s')]<pick[('C','b')] and pick[('P','s')]>pick[('P','b')]:
                val=lambda tt_:sum((1 if tag=='s' else -1)*float(pv[(ot,k)].loc[:tt_].ffill().iloc[-1]) for (ot,tag),k in pick.items())
                C3.append(dict(d=d,pnl=val(t0)-val(pv.index[-1])-6,vix=vix))
        t0,K=atm(1000)
        if t0 is not None:
            kc=int(np.ceil((sp[t0]+1)/50)*50);kp=int(np.floor((sp[t0]-1)/50)*50)
            ks=[('C',kc,1),('P',kp,1),('C',kc+50,-1),('P',kp-50,-1)]
            if all((o,k) in pv for o,k,_ in ks):
                v=lambda tt_:sum(s_*float(pv[(o,k)].loc[:tt_].ffill().iloc[-1]) for o,k,s_ in ks)
                C4.append(dict(d=d,pnl=v(t0)-v(pv.index[-1])-6,vix=vix,cr=v(t0)))
tt=lambda x:x.mean()/x.std()*np.sqrt(len(x)) if len(x)>2 else np.nan
def rep(nm,R,c2):
    R=pd.DataFrame(R)
    for a,b,lab in (('2020-12-01','2024-07-01','DEV'),('2024-07-01','2026-01-01','HOLD')):
        x=R[(R.d>=a)&(R.d<b)];y=x.pnl;y2=y-c2
        print(f"{nm} {lab}: n{len(y)} ausat {y.mean():+.2f}pt t {tt(y):+.2f} | kharch2x {y2.mean():+.2f} (t {tt(y2):+.2f}) | jeet {(y>0).mean():.0%} jeet/haar {y[y>0].mean():+.1f}/{y[y<=0].mean():+.1f} bura {y.min():+.0f}")
    return R
R1=rep('C1 hourly rolling straddle (FC-B1AACD)',C1,21);R2=rep('C2 expiry 10:00 straddle 30% SL + re-entry (AI-06ECBD)',C2,4.5);R3=rep('C3 expiry 13:30 IC 0.4/0.2 delta (AI-D53726)',C3,6);R4=rep('C4 expiry 10:00 IC 50/50 (FC-D2B8A7)',C4,6)
R4['vt']=pd.qcut(R4.vix,3,labels=['kam','beech','oonchi']);print('C4 VIX tihai',R4.groupby('vt',observed=True).pnl.agg(['count','mean']).round(2).to_dict('index'))
for n,R in (('c1',R1),('c2',R2),('c3',R3),('c4',R4)): R.to_csv(f'r541_{n}.csv',index=False)
