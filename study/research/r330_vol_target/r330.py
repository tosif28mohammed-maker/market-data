"""r330 (19 Dec 2026) — CHAMPION COMBO ki -59% girawat kam karna: VOLATILITY-TARGET (Barroso & Santa-Clara 2015; Moreira-Muir 2017). NIYAM PEHLE:
 KARAN: girawat ke daur me utaar-chadhaav pehle badhta hai aur tikta hai, par munafa utna nahi badhta -> us waqt kam hissa rakho.
 Hissa(mahine ke ant, agle din se) = min(1, lakshya / pichhle L din ka (apne hi portfolio ka) saalana utaar-chadhaav). Baaki paisa 4.5% cash. Lakshya 15% aur 12%... mukhya: lakshya 15%, L=60. Aas-paas: 12/18/20%, L=20/120.
 Sleeve: COMBO30 rank 101-500 aur COMBO20 rank 1-200 (surv_panel, delisted sahit, sleeve ke kharch+tax ke baad), NIFTYBEES, aur CHAMPION-3 (1/3 Nifty+COMBO+gold). Hissa badalne ka kharch 0.4% (mid)/0.15%, aur bikri hisse par anumanit STCG: 15% x (hissa ghata) x 12-mahine ka munafa(agar +).
 Tulna jo imaandar hai: usi AUSAT hisse par sthir mix (jaise hamesha 70% COMBO + 30% cash) — warna sirf kam-risk ka fayda dikhega. Aur shuffle: hisse ki katar ko mahino me ghumao (circular shift, 300).
 PASS: dev 2005..2024-06 Sharpe sthir-mix se >=+0.10, DD >=10 ank kam, shift-placebo 95 pct se upar, dono COMBO sleeve par, teeno daur me Sharpe kam nahi -> tabhi holdout."""
import sys,os,numpy as np,pandas as pd,warnings;warnings.filterwarnings('ignore')
H=os.path.dirname(os.path.abspath(__file__));RT=os.path.abspath(H+'/../../..');sys.path.insert(0,RT+'/study/champion')
import champion_v2_survfree as V
rp=lambda f:pd.read_pickle(f'/tmp/{f}.pkl')
NB=rp('r327_NB');CM=rp('r327_100_COMBO30');CB=rp('r327_0_COMBO20');g=V.rd('data/global/CMD_GOLD.csv');g=(g*V.rd('data/global/FX_USDINR.csv').reindex(g.index).ffill()).reindex(CM.index,method='ffill').bfill()
W=pd.DataFrame({'NIFTYBEES':NB,'COMBO30-MID':CM,'COMBO20-BIG':CB}).dropna();W=W[W.index<'2024-07-01'] if '--hold' not in sys.argv else W
x=W.pct_change().fillna(0);gg=g.reindex(W.index).pct_change().fillna(0)
def mix(cols):
    v=np.ones(len(cols))/len(cols);o=[];y=None
    for d,r in zip(W.index,np.column_stack(cols)):
        if y!=d.year: v=np.ones(len(cols))*v.sum()/len(cols);y=d.year
        v=v*(1+r);o.append(v.sum())
    return pd.Series(o,index=W.index).pct_change().fillna(0)
x['CHAMPION-3']=mix([x['NIFTYBEES'],x['COMBO20-BIG'],gg]);D=x.index;CASH=.045/250;me=np.array([i for i in range(len(D)-1) if D[i].month!=D[i+1].month])
A='2005-01-01';HS='2024-07-01'
def st(r,a=A,z=HS):
    r=r[(r.index>=a)&(r.index<z)];n=(1+r).cumprod();y=(r.index[-1]-r.index[0]).days/365.25;wk=(1+r).resample('W').prod()-1;return n.iloc[-1]**(1/y)*100-100,(n/n.cummax()-1).min()*100,(wk.mean()*52-.06)/(wk.std()*52**.5),((1+r).resample('YE').prod()-1).min()*100
fm=lambda t:'%.1f%%/DD%.0f/Sh%.2f/bura%.0f'%t
def expo(r,tg,L): s=r.rolling(L).std()*250**.5;return np.minimum(1,tg/s.values[me])
def run(r,e,c):
    w=np.full(len(r),np.nan);w[me+1]=e;w=pd.Series(w).ffill().shift(1).fillna(1.).values   # signal i, sauda i+1 close, asar i+2
    cum=(1+r).cumprod();g12=(cum/cum.shift(250)-1).clip(lower=0).fillna(0).values;dw=np.diff(w,prepend=w[0])
    return pd.Series(w*r.values+(1-w)*CASH-np.abs(dw)*c-np.maximum(-dw,0)*.15*g12/(1+g12),index=r.index),w
rng=np.random.default_rng(1)
for s in x:
    r=x[s];c=.004 if 'MID' in s else .0015;print(f"\n{s}: bina badlaav {fm(st(r))}")
    for tg,L in ((.15,60),(.12,60),(.18,60),(.20,60),(.15,20),(.15,120)):
        e=expo(r,tg,L);e=np.where(np.isnan(e),1,e);n,w=run(r,e,c);m=w[(D>=A)&(D<HS)].mean();fx=m*r+(1-m)*CASH;a=st(n);b=st(fx);o=f"  lakshya {tg:.0%} L{L}: {fm(a)} ausat-hissa {m:.2f} | sthir mix {fm(b)} | Sharpe farq {a[2]-b[2]:+.2f}"
        if (tg,L)==(.15,60):
            q=[];[q.append(st(run(r,np.roll(e,k),c)[0])) for k in rng.integers(12,len(e)-12,300)];q=np.array(q);o+=f" | shift-placebo: Sharpe pct {(q[:,2]<a[2]).mean():.2f}, DD pct {(q[:,1]<a[1]).mean():.2f} | daur Sharpe (VT-sthir) {[f'{st(n,p,z)[2]:.2f}-{st(fx,p,z)[2]:.2f}' for p,z in (('2005','2011'),('2011','2017'),('2017',HS))]}"
            mm=(n-fx);mm=mm[(mm.index>=A)&(mm.index<HS)].resample('ME').sum();o+=f" | farq {mm.mean()*1200:+.1f}/saal t{mm.mean()/mm.std()*len(mm)**.5:.1f}"
        print(o,flush=True)
