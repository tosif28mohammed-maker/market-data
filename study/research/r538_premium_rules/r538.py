"""r538 (30 Dec 2026 raat deep): teen 'fixed premium' option niyam, HF vigneshvi NIFTY WEEK 1-min (2021-2025, ATM±10).
 S1 FC-EFDC71: roz 9:17 CE aur PE jo ₹50 ke sabse paas, dono becho; har tang stop 25% / 50% (leg ka bhaav entry ka 1.25x/1.5x); 15:15 band.
 S2 AI-288FD8 (joshiQuant BTST sell): 9:20 par ₹100 ke sabse paas CE aur PE; jo pehle ₹50 (aadha) tak gire use 50 par becho; SL 75; agle din 9:20 band.
 S3 AI-29C545 (BTST buy): jo pehle 50% badhe (≥150) use khareedo; SL entry ka 50%; agle din 9:20 band.
PEHLE LIKHA: kharch 1.5pt/tang (aana-jaana). S2/S3 expiry din entry nahi (contract khatam). Mahina-expiry ke baad wala weekly chakra HATAYA (HF data me galat contract, r400).
 DEV 2021..2024-06, HOLD 2024-07..2025-12. PASS: DEV ausat>0 t>=2, HOLD >0, jeet%/ausat jeet-haar; kharch 2x par bhi DEV>0."""
import glob,numpy as np,pandas as pd
W='/home/claude/hf/opt/NIFTY/WEEK/'
P=pd.concat([pd.read_parquet(f,columns=['datetime','close','strike_price','spot','option_type']) for f in sorted(glob.glob(W+'*.parquet'))])
P['t']=P.datetime+pd.Timedelta(hours=5,minutes=30);P['d']=P.t.dt.normalize();P['hm']=P.t.dt.hour*100+P.t.dt.minute;P['ot']=P.option_type.str[0]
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
MEXP=sorted({last_wd(d.year,d.month,1 if d>=pd.Timestamp('2025-09-01') else 3) for d in days})
bad=set()
for me in MEXP:
    if me not in dset: continue
    i=days.index(me)
    if i+1<len(days):
        nx=days[i+1];we=wexp(nx)
        for d in days[i+1:]:
            if d>we: break
            bad.add(d)
G={k:g.pivot_table(index='t',columns=['ot','strike_price'],values='close').sort_index().ffill() for k,g in P.groupby('d')}
def nearest(row,ot,target):
    s=row[ot].dropna() if ot in row.index.get_level_values(0) else None
    if s is None or not len(s): return None
    k=(s-target).abs().idxmin();return k,float(s[k])
S1=[];S2=[];S3=[]
for i,d in enumerate(days):
    if d in bad: continue
    pv=G[d];e=wexp(d);dte=(e-d).days
    # S1
    r=pv[pv.index.hour*100+pv.index.minute<=917]
    if len(r):
        row=r.iloc[-1];c=nearest(row,'C',50);p=nearest(row,'P',50)
        if c and p and abs(c[1]-50)<25 and abs(p[1]-50)<25:
            sub=pv.loc[r.index[-1]:]
            for stp in (1.25,1.5):
                tot=0
                for ot,(k,px) in (('C',c),('P',p)):
                    s=sub[(ot,k)].ffill().values;h=np.where(s>=stp*px)[0];ex=s[h[0]] if len(h) else s[-1];tot+=px-ex-1.5
                S1.append(dict(d=d,dte=dte,stp=stp,pnl=tot))
    # S2/S3
    if d>=e or i+1>=len(days): continue
    d2=days[i+1]
    if d2>e or d2 in bad and d not in bad: continue
    r=pv[pv.index.hour*100+pv.index.minute<=920]
    if not len(r): continue
    row=r.iloc[-1];c=nearest(row,'C',100);p=nearest(row,'P',100)
    if not(c and p) or abs(c[1]-100)>30 or abs(p[1]-100)>30: continue
    after=pv.loc[pv.index>r.index[-1]]
    nxt=G[d2];nxt=nxt[nxt.index.hour*100+nxt.index.minute<=920]
    for kind,store in (('sell',S2),('buy',S3)):
        best=None
        for ot,(k,px) in (('C',c),('P',p)):
            s=after[(ot,k)].ffill()
            hit=s[s<=0.5*px] if kind=='sell' else s[s>=1.5*px]
            if len(hit) and (best is None or hit.index[0]<best[0]): best=(hit.index[0],ot,k,float(hit.iloc[0]))
        if best is None: continue
        t1,ot,k,en=best
        path=pd.concat([after.loc[after.index>t1,(ot,k)],nxt[(ot,k)] if (ot,k) in nxt else pd.Series(dtype=float)]).ffill().values
        if not len(path): continue
        if kind=='sell':
            h=np.where(path>=1.5*en)[0];ex=path[h[0]] if len(h) else path[-1];pnl=en-ex-1.5
        else:
            h=np.where(path<=0.5*en)[0];ex=path[h[0]] if len(h) else path[-1];pnl=ex-en-1.5
        store.append(dict(d=d,dte=dte,ot=ot,en=en,pnl=pnl,ret=pnl/en))
tt=lambda x:x.mean()/x.std()*np.sqrt(len(x)) if len(x)>2 else np.nan
def rep(nm,R,extra_cost):
    R=pd.DataFrame(R)
    for a,b,lab in (('2020-12-01','2024-07-01','DEV'),('2024-07-01','2026-01-01','HOLD')):
        x=R[(R.d>=a)&(R.d<b)];y=x.pnl;y2=y-extra_cost
        print(f"{nm} {lab}: n{len(y)} ausat {y.mean():+.2f}pt t {tt(y):+.2f} | kharch2x {y2.mean():+.2f} t {tt(y2):+.2f} | jeet {(y>0).mean():.0%} jeet/haar {y[y>0].mean():+.1f}/{y[y<=0].mean():+.1f} bura {y.min():+.0f}")
    return R
R1=pd.DataFrame(S1)
for stp in (1.25,1.5):
    x=R1[R1.stp==stp];rep(f'S1 stop{int((stp-1)*100)}%',x,3)
    x=x.assign(g=np.where(x.dte==0,'0DTE',np.where(x.dte<=2,'1-2DTE','3+DTE')));print('   DTE-war ausat',x.groupby('g').pnl.agg(['count','mean']).round(2).to_dict('index'))
R2=rep('S2 BTST sell',S2,1.5);R3=rep('S3 BTST buy',S3,1.5)
R1.to_csv('r538_s1.csv',index=False);R2.to_csv('r538_s2.csv',index=False);R3.to_csv('r538_s3.csv',index=False)
print('S2 CE/PE',R2.groupby('ot').pnl.agg(['count','mean']).round(2).to_dict('index'));print('S3 CE/PE',R3.groupby('ot').pnl.agg(['count','mean']).round(2).to_dict('index'))
