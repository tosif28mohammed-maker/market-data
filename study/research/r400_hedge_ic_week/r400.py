"""r400 (23 Dec 2026 Wed deep, i422): paper HEDGE_IC — poora hafta ±1σ short + wing short se +200/+300/+500 pt. r384 ka proxy/kharch/stop. Wing data (ATM±500) se bahar ho to us minute ka INTRINSIC (spot se) = bachav kam aanka -> nuksaan zyada dikhe (rudhivadi). Kharch 4 tang x 1pt.
PEHLE LIKHA PASS: DEV ausat>0, t>=2, zyadatar saal +; HOLD same disha. Saath me gayab/bahar-wing ginti.
--- r384: — paper OPT_SELL (naked strangle ±1σ, poora hafta) asli bhaav par. d06 next_ideas #1: 'naked strangle dono niyam me ghaate me'.
PEHLE LIKHA NIYAM: paper me entry expiry din ke close par agle hafte ke liye; HF data me expiry din par naya contract nahi -> PROXY:
 expiry ke AGLE din 9:20 par naye weekly ke short CE/PE: spot ± max(50, 1σ), σ = spot*VIX/100*sqrt(din_baaki/365), 50 ke gunak (CE upar, PE neeche).
 VIX filter 11-22 (paper jaisa). Stop: nuksaan >= 2x credit (minute-minute, dono tang ka jod), warna expiry din 15:15 par band.
 Kharch 2 tang x 1pt = 2pt. Roop: (a) paper niyam, (b) bina stop, (c) IC roop wing ATM±500 tak (data seema).
 Data se bahar gayi tang (far OTM) ka bhaav = aakhri jaana hua (ffill) -> nuksaan thoda zyada dikhega, kam nahi.
 DEV 2021-01..2024-06, HOLD 2024-07..2025-12 (sirf aakhri jaanch). PASS: DEV ausat>0, t>=2, har saal zyadatar +; HOLD same disha.
 Portfolio: 1 lot ka ₹ P&L / margin ~₹1.2 lakh (naked) andaza."""
import glob,numpy as np,pandas as pd
RT='/home/claude/market-data';W='/home/claude/hf/opt/NIFTY/WEEK/'
P=pd.concat([pd.read_parquet(f,columns=['datetime','close','strike_price','spot','option_type']) for f in sorted(glob.glob(W+'*.parquet'))])
P['t']=P.datetime+pd.Timedelta(hours=5,minutes=30);P['d']=P.t.dt.normalize();P['hm']=P.t.dt.hour*100+P.t.dt.minute;P['ot']=P.option_type.str[0]
P=P[(P.hm>=915)&(P.hm<=1515)].drop_duplicates(['t','strike_price','ot']).sort_values('t')
days=sorted(P.d.unique());dset=set(days)
def expiry_of(d):
    wd=1 if d>=pd.Timestamp('2025-09-01') else 3
    e=d+pd.Timedelta(days=(wd-d.weekday())%7)
    while e not in dset and e>d: e-=pd.Timedelta(days=1)
    return e
EXP=sorted({expiry_of(pd.Timestamp(d)) for d in days})
V=pd.read_csv(RT+'/data/INDIAVIX.csv',parse_dates=['date']).set_index('date').close
G={k:g for k,g in P.groupby('d')}
out=[];miss=0
for j in range(len(EXP)-1):
    e0,e1=EXP[j],EXP[j+1]
    i=days.index(e0)
    if i+1>=len(days): continue
    d1=days[i+1]
    if d1>e1 or d1==e1: continue
    vix=V[V.index<e0].iloc[-1] if (V.index<e0).any() else np.nan
    x=G[d1];x9=x[x.hm<=920]
    if not len(x9): miss+=1;continue
    sp=float(x9.spot.iloc[-1]);T=max(1,(e1-d1).days);sig=sp*vix/100*np.sqrt(T/365)
    kc=int(np.ceil((sp+max(50,sig))/50)*50);kp=int(np.floor((sp-max(50,sig))/50)*50)
    rows=[];
    for dd in [d for d in days if d1<=d<=e1]:
        y=G[dd];rows.append(y[((y.ot=='C')&(y.strike_price>=kc))|((y.ot=='P')&(y.strike_price<=kp))])
    Y=pd.concat(rows);Y=Y[Y.t>=x9.t.iloc[-1]]
    pv=Y.pivot_table(index='t',columns=['ot','strike_price'],values='close').sort_index().ffill()
    spt=Y.groupby('t').spot.last().reindex(pv.index).ffill()
    if ('C',kc) not in pv or ('P',kp) not in pv: miss+=1;continue
    st=pv[('C',kc)]+pv[('P',kp)]
    if st.iloc[:5].isna().any(): miss+=1;continue
    o=dict(e=e1,d1=d1,vix=vix,sp=sp,kc=kc,kp=kp,credit=float(st.iloc[0]),move=float(G[e1].spot.iloc[-1])/sp-1)
    for w in (200,300,500):
        wc,wp=kc+w,kp-w;inC=('C',wc) in pv;inP=('P',wp) in pv
        vc=pv[('C',wc)] if inC else (spt-wc).clip(lower=0);vp=pv[('P',wp)] if inP else (wp-spt).clip(lower=0)
        icv=st-vc.ffill().fillna(0)-vp.ffill().fillna(0);c2=float(icv.iloc[0])
        o[f'out{w}']=int(not inC)+int(not inP)
        if c2<=0: o[f'ic{w}']=np.nan;continue
        h2=icv[icv>=3*c2];o[f'ic{w}']=c2-(float(h2.iloc[0]) if len(h2) else float(icv.iloc[-1]))-4;o[f'c{w}']=c2
    out.append(o)
R=pd.DataFrame(out);R.to_csv('r400_trades.csv',index=False);print('hafte',len(R),'gayab',miss)
vf=(R.vix>=11)&(R.vix<=22);tt=lambda x:x.mean()/x.std()*np.sqrt(len(x))
for nm,a,b in (('DEV 2021..2024-06','2020-12-01','2024-07-01'),('HOLD 2024-07..2025-12','2024-07-01','2026-01-01')):
    x=R[(R.e>=a)&(R.e<b)&vf]
    for w in (200,300,500):
        y=x[f'ic{w}'].dropna();print(f"{nm} wing+{w}: n{len(y)} credit {x[f'c{w}'].mean():.1f} ausat {y.mean():+.1f}pt t {tt(y):+.2f} jeet {(y>0).mean():.0%} bura {y.min():+.0f} | wing data-bahar tang ausat {x[f'out{w}'].mean():.2f} | saal {x.groupby(x.e.dt.year)[f'ic{w}'].sum().round(0).to_dict()}")
