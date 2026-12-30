"""r537 (30 Dec 2026 raat deep): AI-6820D9 / FC-5578B9 'Nifty ATM straddle 3 DTE par becho, 1 DTE par kaato' (+ door OTM hedge).
Data HF vigneshvi NIFTY WEEK 1-min ATM±10 (2021-2025). Entry = expiry se 3 kaarobaari din pehle 9:20 (Thu expiry -> Mon), exit = 1 DTE (expiry se ek din pehle) 15:15.
PEHLE LIKHA: roop A naked straddle; B = A + ±500 wing (data ki aakhri strike = iron fly, '₹5 hedge' ke paas); C = A + stop jab straddle value >= 1.5x credit; D = B + stop 1.5x.
 Kharch 1.5pt/tang (aana-jaana). VIX filter nahi (claim me nahi); credit > 2.5x median wale hafte hata (HF mahina-hafta data galti, r400).
 DEV 2021..2024-06, HOLD 2024-07..2025-12. PASS: DEV ausat>0 t>=2, HOLD >0; jeet%, ausat jeet/haar, bura; kharch 2x par bhi."""
import glob,numpy as np,pandas as pd
W='/home/claude/hf/opt/NIFTY/WEEK/'
P=pd.concat([pd.read_parquet(f,columns=['datetime','close','strike_price','spot','option_type','strike_type']) for f in sorted(glob.glob(W+'*.parquet'))])
P['t']=P.datetime+pd.Timedelta(hours=5,minutes=30);P['d']=P.t.dt.normalize();P['hm']=P.t.dt.hour*100+P.t.dt.minute;P['ot']=P.option_type.str[0]
P=P[(P.hm>=915)&(P.hm<=1515)].drop_duplicates(['t','strike_price','ot']).sort_values('t')
days=sorted(P.d.unique());dset=set(days)
def expiry_of(d):
    wd=1 if d>=pd.Timestamp('2025-09-01') else 3
    e=d+pd.Timedelta(days=(wd-d.weekday())%7)
    while e not in dset and e>d: e-=pd.Timedelta(days=1)
    return e
EXP=sorted({expiry_of(pd.Timestamp(d)) for d in days});G={k:g for k,g in P.groupby('d')}
out=[]
for j in range(1,len(EXP)):
    e=EXP[j];ie=days.index(e);ia=ie-3;ib=ie-1
    if ia<0 or days[ia]<=EXP[j-1]: continue
    da,db=days[ia],days[ib];x=G[da];x0=x[x.hm<=920]
    if not len(x0): continue
    t0=x0.t.iloc[-1];atm=x0[(x0.t==t0)&(x0.strike_type=='ATM')]
    if not len(atm): continue
    K=float(atm.strike_price.iloc[0]);sp=float(atm.spot.iloc[0])
    Y=pd.concat([G[d] for d in days[ia:ib+1]]);Y=Y[Y.t>=t0]
    pv=Y.pivot_table(index='t',columns=['ot','strike_price'],values='close').sort_index().ffill()
    spt=Y.groupby('t').spot.last().reindex(pv.index).ffill()
    if ('C',K) not in pv or ('P',K) not in pv: continue
    st=(pv[('C',K)]+pv[('P',K)]).ffill()
    if st.iloc[:3].isna().any(): continue
    cr=float(st.iloc[0])
    wc,wp=K+500,K-500
    vc=pv[('C',wc)].ffill() if ('C',wc) in pv else (spt-wc).clip(lower=0)
    vp=pv[('P',wp)].ffill() if ('P',wp) in pv else (wp-spt).clip(lower=0)
    vc=vc.fillna((spt-wc).clip(lower=0));vp=vp.fillna((wp-spt).clip(lower=0))
    fly=st-vc-vp;fc=float(fly.iloc[0])
    o=dict(e=e,da=da,K=K,sp=sp,cr=cr,fcr=fc,mv=float(spt.iloc[-1])/sp-1)
    o['A']=cr-float(st.iloc[-1]);o['B']=fc-float(fly.iloc[-1])
    h=np.where(st.values>=1.5*cr)[0];o['C']=cr-(st.values[h[0]] if len(h) else float(st.iloc[-1]))
    h=np.where(fly.values>=fc+0.5*cr)[0];o['D']=fc-(fly.values[h[0]] if len(h) else float(fly.iloc[-1]))
    out.append(o)
R=pd.DataFrame(out);med=R.cr.median();print('hafte',len(R),'credit median',round(med,1),'hataye',(R.cr>2.5*med).sum())
R=R[R.cr<=2.5*med];R.to_csv('r537_trades.csv',index=False)
tt=lambda x:x.mean()/x.std()*np.sqrt(len(x));CO={'A':3,'B':6,'C':3,'D':6}
for nm,a,b in (('DEV','2020-12-01','2024-07-01'),('HOLD','2024-07-01','2026-01-01')):
    x=R[(R.e>=a)&(R.e<b)]
    for c in 'ABCD':
        for k in (1,2):
            y=x[c]-k*CO[c]
            print(f"{nm} {c} kharch{k}x: n{len(y)} ausat {y.mean():+.1f}pt t {tt(y):+.2f} jeet {(y>0).mean():.0%} jeet/haar {y[y>0].mean():+.1f}/{y[y<=0].mean():+.1f} bura {y.min():+.0f}")
    print(f'  {nm} credit ausat {x.cr.mean():.1f}, fly credit {x.fcr.mean():.1f}')
R['yr']=R.e.dt.year;print('saal (A,B kharch 1x)',R.assign(A=R.A-3,B=R.B-6).groupby('yr')[['A','B']].sum().round(0).to_dict('index'))
