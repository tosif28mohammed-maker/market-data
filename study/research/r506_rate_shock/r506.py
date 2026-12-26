"""r506 (26 Dec 2026) CHAMPION-3 par 'US rate-shock' overlay — NIYAM NATEEJE SE PEHLE LIKHA.
Aarthik kaaran: US 10Y tezi se chadhe + dollar mazboot = EM se videshi paisa nikalta (FPI constraint / risk premium); 24 Dec 2026: US 10Y>4.9%, DXY>106, Fed hike bets.
Signal (har mahine ke aakhri din, sirf us din tak ka data): SHOCK = US_10Y 63 din badlav >= +0.50 pt AUR DXY 63 din badlav > 0.
A: SHOCK mahine me champion ke dono equity hisse (Nifty, COMBO20) aadhe -> nakad 4.5%/saal. Gold waisa.
B: wahi, par nikla paisa gold me.
Kharch 0.15% badle hisse par; tax overlay ke liye NAHI gina (overlay ke paksh me bias -> PASS ke liye saaf jeet chahiye).
PASS: dev (..2024-06) Sharpe > champion-3 aur DD kam aur CAGR champion-3 se >= -0.5pt; monthly farq t>=2 (2 variant -> Bonferroni t>=2.24); holdout CAGR champion-3 se kam nahi.
Scenario: SHOCK vs baaki mahino me agla mahina N/C/G; shuffle (mahine ulat-pulat 2000x) se chance."""
import sys,os;H='/home/claude/market-data/study/champion';sys.path.insert(0,H)
import numpy as np,pandas as pd,champion_v2_survfree as V
P=V.prep();HO=V.HO;NB=(1+P['nf'].pct_change().fillna(0)+V.DIV).cumprod();c,_=V.sim(P,'COMBO',20,0,0)
R=pd.DataFrame({'N':NB,'C':c,'G':P['g']}).dropna().pct_change().dropna()
rd=lambda f:pd.read_csv(f'/home/claude/market-data/data/global/{f}.csv',parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index().close
y=rd('US_10Y').reindex(R.index,method='ffill');dx=rd('FX_DOLLAR_INDEX').reindex(R.index,method='ffill')
def shock_series(th=.5):
    s=((y-y.shift(63))>=th)&((dx-dx.shift(63))>0)
    me=R.index.to_series().groupby(R.index.to_period('M')).max()
    f=pd.Series(np.nan,index=R.index);f[me.values]=s[me.values].astype(float);return f.shift(1).ffill().fillna(0).astype(bool)  # agle din se lagu
CASH=.045/250
def run(mode,th=.5):
    sh=shock_series(th);v=np.array([1/3,1/3,1/3]);o=[];yr=R.index[0].year;state=False
    for d,r in zip(R.index,R.values):
        tot=v.sum()
        if d.year!=yr: v=np.array([1/3,1/3,1/3])*tot*(1-.0015*0.1);yr=d.year;state=None  # saalana barabar
        want=bool(sh[d]) and mode!='base'
        if state is None or want!=state:
            tot=v.sum();base=np.array([1/3,1/3,1/3])*tot
            if want:
                nv=base.copy();free=(nv[0]+nv[1])/2;nv[0]/=2;nv[1]/=2
                if mode=='B': nv[2]+=free;cash=0
                else: cash=free
            else: nv=base;cash=0
            tr=np.abs(nv-v[:3]).sum()+abs(cash-(v[3] if len(v)>3 else 0));nv=nv*(1-.0015*tr/max(tot,1e-9))
            v=np.append(nv,cash*(1-.0015*tr/max(tot,1e-9)));state=want
        if len(v)==3: v=np.append(v,0.)
        v=v*np.append(1+r,1+CASH);o.append(v.sum())
    return pd.Series(o,index=R.index)
res={}
for m in ['base','A','B']:
    n=run(m);res[m]=n
    print(m,'dev',V.met(n[n.index<HO]),'hold',V.met(n[n.index>=HO]))
mo=lambda n:n.resample('ME').last().pct_change().dropna()
for m in 'AB':
    x=mo(res[m])-mo(res['base'])
    for nm,z in [('dev',x[x.index<HO]),('hold',x[x.index>=HO])]: print(m,nm,'farq %/saal',round(z.mean()*1200,2),'t',round(z.mean()/z.std()*len(z)**.5,2) if z.std()>0 else 0)
sh=shock_series();mf=sh.resample('ME').last();Rm=(1+R).resample('ME').prod()-1
print('SHOCK mahine',int(mf.sum()),'of',len(mf),'| dev',int(mf[mf.index<HO].sum()),'hold',int(mf[mf.index>=HO].sum()))
print('SHOCK mahino ki list',[str(d.date())[:7] for d in mf[mf].index])
rng=np.random.default_rng(0)
for k in 'NCG':
    a=Rm[k]*100;s=mf.reindex(a.index).fillna(False).astype(bool)
    for nm,msk in [('dev',a.index<HO),('hold',a.index>=HO)]:
        aa=a[msk];ss=s[msk];
        if ss.sum()==0: print(k,nm,'koi shock nahi');continue
        d0=aa[ss].mean()-aa[~ss].mean();pl=[aa[rng.permutation(ss.values)].mean()-aa[~rng.permutation(ss.values)].mean() for _ in range(2000)]
        print(f'{k} {nm}: SHOCK mahina {aa[ss].mean():+.2f}% (n{int(ss.sum())}) baaki {aa[~ss].mean():+.2f}% farq {d0:+.2f} chance-pctile {(np.array(pl)<d0).mean():.2f}')
for th in [.3,.75]:
    for m in 'A':
        n=run(m,th);print('sensitivity th',th,m,'dev',V.met(n[n.index<HO]),'hold',V.met(n[n.index>=HO]))
