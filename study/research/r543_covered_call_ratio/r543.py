"""r543 (31 Dec 2026 raat deep) — MONTH Nifty call niyam (HF vigneshvi MONTH 1-min, 2021-2025, ATM±10 = ±500pt).
 D3 FC-975B8E / AI-3A9C8E covered call: Nifty (ETF) rakho + har mahina-expiry ke agle din 10:00 mahine ka call becho jiska premium ~0.75% spot ke sabse paas (dawa 0.5-1.5%/mahina); expiry tak.
    Tulna: sirf Nifty rakhna. PASS: covered call ka saalana return >= B&H − 1% aur Sharpe behtar, DEV aur HOLD dono me.
 D2 AI-B435A3 1x2 call ratio: usi samay ATM call kharido, 2x ATM+300 call becho (net debit/credit), expiry tak. PASS: DEV ausat>0 t>=2, HOLD>0.
 Kharch 1.5pt/tang aana-jaana (expiry par settle = sirf ek taraf, phir bhi 1.5 rakha). Data-bahar strike = intrinsic."""
import glob,numpy as np,pandas as pd
B='/home/claude/hf/opt/NIFTY/MONTH/'
fs=[B+f'ATM{"" if k==0 else ("%+d"%k)}_CE.parquet' for k in range(-2,11)]
M=pd.concat([pd.read_parquet(f,columns=['datetime','close','strike_price','spot']) for f in fs])
M['t']=M.datetime+pd.Timedelta(hours=5,minutes=30);M['d']=M.t.dt.normalize();M['hm']=M.t.dt.hour*100+M.t.dt.minute
M=M[(M.hm>=915)&(M.hm<=1515)].drop_duplicates(['t','strike_price']).sort_values('t')
days=sorted(M.d.unique());dset=set(days)
def last_wd(y,m,wd):
    e=pd.Timestamp(y,m,1)+pd.offsets.MonthEnd(0)
    while e.weekday()!=wd: e-=pd.Timedelta(days=1)
    while e not in dset and e>pd.Timestamp(y,m,1): e-=pd.Timedelta(days=1)
    return e
MEXP=[e for e in sorted({last_wd(d.year,d.month,1 if d>=pd.Timestamp('2025-09-01') else 3) for d in days}) if e in dset]
G={k:g for k,g in M.groupby('d')};out=[]
for j in range(len(MEXP)-1):
    e0,e1=MEXP[j],MEXP[j+1];i=days.index(e0)
    if i+1>=len(days): continue
    d1=days[i+1];x=G[d1];x=x[x.hm<=1000]
    if not len(x): continue
    t0=x.t.max();sn=x[x.t==t0];S=float(sn.spot.iloc[0])
    ST=float(G[e1].spot.iloc[-1])
    sn=sn.assign(pp=sn.close/S)
    r=sn.iloc[(sn.pp-0.0075).abs().argsort().iloc[0]];K=float(r.strike_price);cc=float(r.close)
    cc_pnl=cc-max(ST-K,0)-1.5
    Ka=int(round(S/50)*50);Kb=Ka+300
    pa=sn[sn.strike_price==Ka].close;pb=sn[sn.strike_price==Kb].close
    rat=np.nan
    if len(pa) and len(pb):
        rat=-float(pa.iloc[0])+2*float(pb.iloc[0])+max(ST-Ka,0)-2*max(ST-Kb,0)-4.5
    out.append(dict(e=e1,S=S,ST=ST,K=K,prem_pct=cc/S,otm_pct=K/S-1,bh=ST/S-1,cc=(ST-S+cc_pnl)/S,ratio=rat))
R=pd.DataFrame(out);R.to_csv('r543_months.csv',index=False)
print('mahine',len(R),'premium ausat %',round(R.prem_pct.mean()*100,2),'strike OTM ausat %',round(R.otm_pct.mean()*100,2))
tt=lambda x:x.mean()/x.std()*np.sqrt(len(x))
for lab,m in (('DEV',R.e<'2024-07-01'),('HOLD',R.e>='2024-07-01')):
    x=R[m];n=len(x)
    for c in ('bh','cc'):
        ann=(1+x[c]).prod()**(12/n)-1;sh=x[c].mean()/x[c].std()*np.sqrt(12);dd=((1+x[c]).cumprod()/(1+x[c]).cumprod().cummax()-1).min()
        print(f"{lab} {c}: n{n} saalana {ann*100:+.1f}% Sharpe {sh:.2f} sabse bura mahina {x[c].min()*100:+.1f}% DD {dd*100:.1f}% | call kata (ST>K) {np.mean(x.ST>x.K):.0%}")
    y=x.ratio.dropna();print(f"{lab} ratio 1x2 (ATM/+300): n{len(y)} ausat {y.mean():+.1f}pt t {tt(y):+.2f} jeet {(y>0).mean():.0%} jeet/haar {y[y>0].mean():+.1f}/{y[y<=0].mean():+.1f} bura {y.min():+.0f}")
