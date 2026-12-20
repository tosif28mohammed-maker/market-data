"""r343 (20 Dec 2026) — gold/silver TREND niyam ka poora plateau + walk-forward (Tosif: gold/silver permanent study, Rs/KWD/USD me). Pehle likha:
 Asset: GOLD, SILVER x (USD, INR = xUSDINR, KWD = xUSDKWD). Niyam: (a) close > SMA(L), L 20..300 (har 10), (b) TSMOM: pichhle M mahine ka return > 0, M 1..12,
 (c) dono saath (SMA200 aur 6M TSMOM). Signal din ke close par, agle din se laagu. Bahar = cash 4%/saal (INR 6%), kharch 0.2% har badlav.
 Mapa vs buy&hold: CAGR, max DD, Sharpe. DEV 2004..2018, HOLDOUT 2019..aaj. Walk-forward: har saal pichhle saare saal (min 5) me best Sharpe wala L chuno, agle saal chalao.
 PASS: DEV me >=60% L roop buy&hold se Sharpe zyada (plateau) AUR walk-forward holdout me Sharpe >= buy&hold aur DD kam."""
import os,numpy as np,pandas as pd
RT=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../../..')
rd=lambda f:pd.read_csv(f'{RT}/data/global/{f}.csv',parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index().close
g,s,inr,kwd=rd('CMD_GOLD'),rd('CMD_SILVER'),rd('FX_USDINR'),rd('FX_USDKWD')
ix=g.index.union(s.index);ix=ix[ix>='2003-01-01']
A={}
for nm,p in (('GOLD',g),('SILVER',s)):
    p=p.reindex(ix).ffill();A[nm+'_USD']=(p,.04);A[nm+'_INR']=((p*inr.reindex(ix).ffill()).dropna(),.06);A[nm+'_KWD']=((p*kwd.reindex(ix).ffill()).dropna(),.04)
def bt(p,sig,cash,cost=.002):
    r=p.pct_change().fillna(0);w=sig.shift(1).fillna(0);c=w.diff().abs().fillna(0)*cost
    return (1+w*r+(1-w)*cash/252-c).cumprod()
def met(n):
    n=n.dropna();y=(n.index[-1]-n.index[0]).days/365.25;r=n.pct_change().dropna();return ((n.iloc[-1]/n.iloc[0])**(1/y)-1)*100,(n/n.cummax()-1).min()*100,(r.mean()*252)/(r.std()*252**.5)
P1,P2=('2004','2019'),('2019','2027');out=[]
for nm,(p,cash) in A.items():
    p=p[p.index>='2003-01-01'];res={}
    sl=lambda n,a,b:n[(n.index>=a)&(n.index<b)]
    bh=p/p.iloc[0];bd,bh2=met(sl(bh,*P1)),met(sl(bh,*P2))
    sig={}
    for L in range(20,310,10): sig[f'SMA{L}']=(p>p.rolling(L).mean()).astype(float)
    for M in range(1,13): sig[f'TS{M}']=(p/p.shift(21*M)-1>0).astype(float)
    sig['SMA200&TS6']=((p>p.rolling(200).mean())&(p/p.shift(126)>1)).astype(float)
    NAV={k:bt(p,v,cash) for k,v in sig.items()}
    dev={k:met(sl(n,*P1)) for k,n in NAV.items()};ho={k:met(sl(n,*P2)) for k,n in NAV.items()}
    sma=[k for k in sig if k.startswith('SMA') and '&' not in k];ts=[k for k in sig if k.startswith('TS')]
    pl_sma=np.mean([dev[k][2]>bd[2] for k in sma]);pl_ts=np.mean([dev[k][2]>bd[2] for k in ts]);dd_sma=np.mean([dev[k][1]>bd[1] for k in sma])
    # walk-forward L chunav (sirf SMA)
    yrs=sorted(set(p.index.year));wf=[];chosen={}
    for y in yrs:
        if y<2009: continue
        past=lambda k:met(NAV[k][(NAV[k].index.year>=2004)&(NAV[k].index.year<y)])[2]
        best=max(sma,key=past);chosen[y]=best;seg=NAV[best][NAV[best].index.year==y].pct_change().dropna();wf.append(seg)
    W=(1+pd.concat(wf)).cumprod()
    wd,wh=met(W[W.index<'2019']),met(W[W.index>='2019'])
    out.append(dict(asset=nm,BH_dev=f"{bd[0]:.1f}%/DD{bd[1]:.0f}/Sh{bd[2]:.2f}",BH_hold=f"{bh2[0]:.1f}%/DD{bh2[1]:.0f}/Sh{bh2[2]:.2f}",
        SMA200_dev=f"{dev['SMA200'][0]:.1f}/{dev['SMA200'][1]:.0f}/{dev['SMA200'][2]:.2f}",SMA200_hold=f"{ho['SMA200'][0]:.1f}/{ho['SMA200'][1]:.0f}/{ho['SMA200'][2]:.2f}",
        plateau_SMA=round(pl_sma,2),plateau_TS=round(pl_ts,2),SMA_DD_kam=round(dd_sma,2),
        WF_dev=f"{wd[0]:.1f}/{wd[1]:.0f}/{wd[2]:.2f}",WF_hold=f"{wh[0]:.1f}/{wh[1]:.0f}/{wh[2]:.2f}",WF_L_2019_26=','.join(sorted(set(v for y,v in chosen.items() if y>=2019))),
        TS6_hold=f"{ho['TS6'][0]:.1f}/{ho['TS6'][1]:.0f}/{ho['TS6'][2]:.2f}",COMBO_hold=f"{ho['SMA200&TS6'][0]:.1f}/{ho['SMA200&TS6'][1]:.0f}/{ho['SMA200&TS6'][2]:.2f}",
        aaj=f"SMA200 {'UPAR' if sig['SMA200'].iloc[-1] else 'NEECHE'}, TS6 {'+' if sig['TS6'].iloc[-1] else '-'} ({p.index[-1].date()})"))
T=pd.DataFrame(out);pd.set_option('display.width',300);pd.set_option('display.max_columns',30);print(T.T.to_string())
T.to_csv(os.path.dirname(os.path.abspath(__file__))+'/r343_table.csv',index=False)
