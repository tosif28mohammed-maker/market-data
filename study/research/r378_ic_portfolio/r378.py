"""r378 (22 Dec 2026) — CHAMPION v3 (F&O): paper WEEKLY_IC ko PORTFOLIO star par + kab haarta hai (scenario).
Input: r374_trades.csv (asli Nifty weekly option bhaav, HF vigneshvi, paper niyam: VIX 14-22, ±1σ short, 2% wing, 2x stop, 4pt kharch).
PEHLE LIKHA (nateeje se pehle):
 A) PORTFOLIO: har signal hafte 1 lot (65). Poonji = sabse bada wing (pt) x 65 x 1.2 (margin ka andaza, ~max nuksaan + 20%).
    Roop A0: khaali poonji par 0%; A1: poonji liquid fund/pledge par 6.5%/saal (andaza). Tax: saal ka shuddh F&O munafa x 31.2%
    (business income 30% slab + cess maana; ghata usi saal me kat-ta). Tulna: Nifty index (NIFTYBEES jaisa, dividend ~1.2%/s jodkar, LTCG 12.5% ant me).
    Map: CAGR, max girawat, Sharpe (hafta), sabse bura saal. DEV 2021-23 alag, HOLD 2024-25 alag.
 B) SCENARIO (sirf DEV): jeet vs haar hafte — halaat: VIX, VRP = ATM IV - 20 din realised vol, pichhle 5 din Nifty %, pichhle din |Nifty %|,
    pichhli raat S&P %, credit/risk. Har halaat median par 2 hisse; farq ka t + shuffle (2000 baar) se mauka; 6 jaanch -> Bonferroni p<0.05/6.
    Economic kaaran wala pehle se chuna filter: VRP>0 (seller ko tabhi poora inaam jab IV > asli hilna). Sirf yahi ek filter HOLD par dekha jayega.
"""
import os,numpy as np,pandas as pd
H=os.path.dirname(os.path.abspath(__file__));RT=os.path.abspath(H+'/../../..')
R=pd.read_csv(RT+'/study/research/r374_weekly_ic_paper/r374_trades.csv',parse_dates=['e'])
R=R[(R.vix>=14)&(R.vix<=22)].copy()           # paper niyam
LOT=65
N=pd.read_csv(RT+'/data/NIFTY.csv',parse_dates=['date']).set_index('date').close
S=pd.read_csv(RT+'/data/global/US_SP500.csv',parse_dates=['date']).set_index('date').close
nret=N.pct_change();rv20=nret.rolling(20).std()*np.sqrt(252)*100
# d0 = expiry se pichhla Nifty din
def prev_day(e):
    i=N.index.searchsorted(e)-1;return N.index[i]
R['d0']=R.e.apply(prev_day)
# ATM IV ka andaza: sigma = sp*iv*sqrt(T/365) -> iv; T = calendar din
R['T']=(R.e-R.d0).dt.days.clip(lower=1)
R['sp']=N.reindex(R.d0).values
R['iv']=R.sigma/R.sp/np.sqrt(R['T']/365)*100
R['rv20']=rv20.reindex(R.d0).values
R['vrp']=R.iv-R.rv20
R['p5']=(N/N.shift(5)-1).reindex(R.d0).values*100
R['p1']=nret.abs().reindex(R.d0).values*100
sret=S.pct_change()*100
R['spx']=[sret[:d].iloc[-1] if len(sret[:d]) else np.nan for d in R.d0]   # S&P ka aakhri band jo d0 tak tha (andaza; d0 raat ka nahi)
R['cr']=R.credit/R.risk
R['pnl']=R.paper*LOT
out=[]
def P(*a):
    s=' '.join(str(x) for x in a);print(s);out.append(s)
# ---------- A) portfolio
def port(df,yld,nm):
    cap=float(df.wing.max())*LOT*1.2
    df=df.sort_values('e');wk=pd.Series(df.pnl.values,index=df.e)
    yrs=sorted(df.e.dt.year.unique())
    eq=cap;curve=[];yr_ret={}
    for y in yrs:
        start=eq;g=wk[wk.index.year==y]
        for d,v in g.items():
            eq+=v;curve.append((d,eq))
        eq+=cap*yld          # poonji par byaaj (andaza)
        gain=eq-start
        if gain>0: eq-=gain*0.312
        yr_ret[y]=(eq/start-1)*100
        curve.append((pd.Timestamp(f'{y}-12-31'),eq))
    c=pd.Series([v for _,v in curve],index=[d for d,_ in curve])
    span=(df.e.max()-df.e.min()).days/365.25
    cagr=((eq/cap)**(1/max(span,0.5))-1)*100
    dd=((c/c.cummax())-1).min()*100
    wr=df.pnl/cap
    # Sharpe: sab kaarobaari hafte (signal na ho to 0)
    allw=pd.Series(wr.values,index=df.e.values).resample('W').sum()   # signal na ho to 0
    sh=allw.mean()/allw.std()*np.sqrt(52) if allw.std()>0 else np.nan
    P(f'{nm}: poonji Rs{cap:,.0f} | CAGR tax-baad {cagr:+.1f}% | max girawat {dd:.1f}% | Sharpe(tax-pehle) {sh:.2f} | saal: '+', '.join(f'{y} {r:+.1f}%' for y,r in yr_ret.items()))
    return cap
def nifty_bench(a,b,nm):
    x=N[a:b];yrs=(x.index[-1]-x.index[0]).days/365.25
    tot=(x.iloc[-1]/x.iloc[0])*(1.012**yrs);gain=tot-1;tot_after=1+gain*(1-0.125) if gain>0 else tot
    dd=((x/x.cummax())-1).min()*100
    yr=x.resample('YE').last().pct_change()*100;first=x.resample('YE').last().iloc[0]/x.iloc[0]*100-100
    w=x.resample('W').last().pct_change().dropna();sh=w.mean()/w.std()*np.sqrt(52)
    P(f'{nm} Nifty(NIFTYBEES jaisa): CAGR tax-baad {(tot_after**(1/yrs)-1)*100:+.1f}% | max girawat {dd:.1f}% | Sharpe {sh:.2f} | pehla saal {first:+.1f}%, baaki '+', '.join(f'{d.year} {v:+.1f}%' for d,v in yr.dropna().items()))
P('=== A) PORTFOLIO (1 lot, paper niyam) ===')
for nm,a,b in (('DEV 2021-23','2020-12-01','2024-01-01'),('HOLD 2024-25','2024-01-01','2026-01-01')):
    m=(R.e>=a)&(R.e<b);d=R[m]
    for yld,tag in ((0.0,'A0 byaaj 0%'),(0.065,'A1 byaaj 6.5%')):
        port(d,yld,f'{nm} {tag}')
    nifty_bench(a,b,nm)
# ---------- B) scenario, sirf DEV
P('\n=== B) SCENARIO (DEV 2021-23 sirf) ===')
D=R[R.e<'2024-01-01'].dropna(subset=['vrp','p5','p1','spx']).copy()
P(f'DEV n{len(D)}, haar {int((D.paper<0).sum())}; jeet ka ausat {D.paper[D.paper>0].mean():+.1f}pt, haar ka ausat {D.paper[D.paper<0].mean():+.1f}pt')
rng=np.random.default_rng(7)
feats=['vix','vrp','p5','p1','spx','cr']
for f in feats:
    med=D[f].median();hi=D[D[f]>med].paper;lo=D[D[f]<=med].paper
    diff=hi.mean()-lo.mean()
    sims=[];v=D.paper.values;k=len(hi)
    for _ in range(2000):
        p=rng.permutation(v);sims.append(p[:k].mean()-p[k:].mean())
    pv=(np.abs(sims)>=abs(diff)).mean()
    P(f'{f:4s} median {med:+6.2f}: upar n{len(hi)} ausat {hi.mean():+6.1f} haar% {(hi<0).mean():.0%} | neeche n{len(lo)} ausat {lo.mean():+6.1f} haar% {(lo<0).mean():.0%} | farq {diff:+6.1f} shuffle-p {pv:.3f} {"(Bonferroni paar)" if pv<0.05/len(feats) else ""}')
P('Haar ke 10 sabse bure hafte (DEV):')
for _,r in D.nsmallest(10,'paper').iterrows():
    P(f"  {r.e.date()} {r.paper:+6.1f}pt VIX {r.vix:.1f} VRP {r.vrp:+.1f} p5 {r.p5:+.1f}% p1 {r.p1:.1f}% SPX {r.spx:+.1f}%")
# ---------- pehle chuna filter VRP>0: DEV aur HOLD
P('\n=== Pehle chuna filter VRP>0 ===')
A=R.dropna(subset=['vrp'])
for nm,a,b in (('DEV','2020-12-01','2024-01-01'),('HOLD','2024-01-01','2026-01-01')):
    m=(A.e>=a)&(A.e<b)
    for lab,mm in (('sab',m),('VRP>0',m&(A.vrp>0)),('VRP<=0',m&(A.vrp<=0))):
        x=A[mm].paper
        if len(x)==0: P(nm,lab,'n0');continue
        t=x.mean()/(x.std()/np.sqrt(len(x))) if len(x)>2 else np.nan
        P(f'{nm} {lab:7s} n{len(x):3d} jeet {(x>0).mean():.0%} ausat {x.mean():+5.1f}pt t {t:+.2f} bura {x.min():+6.1f} jod {x.sum():+6.0f}')
open(H+'/out.txt','w').write('\n'.join(out))
R.to_csv(H+'/r378_trades_feat.csv',index=False)
# ---------- C) (jod, 22 Dec, nateeje ke baad — varnan, tuning nahi): poonji 2x, Nifty se rishta, 80/20 mel
P('\n=== C) poonji 2x (asli margin zyada ho sakta hai), Nifty se rishta, 80% Nifty + 20% IC ===')
for nm,a,b in (('DEV 2021-23','2020-12-01','2024-01-01'),('HOLD 2024-25','2024-01-01','2026-01-01')):
    m=(R.e>=a)&(R.e<b);d=R[m].copy();d['wing']=d.wing*2
    port(d,0.065,f'{nm} poonji 2x byaaj 6.5%')
    cap=float(R[m].wing.max())*LOT*1.2
    icw=pd.Series((d.pnl/cap).values,index=d.e.values).resample('W-FRI').sum()
    nw=N[a:b].resample('W-FRI').last().pct_change()
    j=pd.concat([icw,nw],axis=1,keys=['ic','n']).dropna();j=j.fillna(0)
    ic_all=icw.reindex(nw.index).fillna(0);both=pd.concat([ic_all,nw],axis=1,keys=['ic','n']).dropna()
    blend=0.8*both.n+0.2*(both.ic+0.065/52);c=(1+blend).cumprod();cn=(1+both.n).cumprod()
    f=lambda s,c:(f"CAGR(tax-pehle) {(c.iloc[-1]**(52/len(s))-1)*100:+.1f}% DD {((c/c.cummax())-1).min()*100:.1f}% Sharpe {s.mean()/s.std()*np.sqrt(52):.2f}")
    P(f'{nm}: rishta(signal hafte) {j.ic.corr(j.n):+.2f} | sirf Nifty {f(both.n,cn)} | 80/20 {f(blend,c)}')
open(H+'/out.txt','w').write('\n'.join(out))
