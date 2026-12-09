"""r220: test_queue technical batch 4 (u500 2003-26, event close entry, 20/60d excess vs EW, thinned 20d, placebo).
A AI-CB62F0 close > max high of prior 3 days (fresh) ; placebo: any liquid day.  (+trade: stop=3-day low, 2R target, 30d max)
B AI-80F496 20d-high breakout, then within 2-5 days low<=breakout level*1.01 and green candle close>breakout level -> entry ; placebo: breakout day itself
B2 AI-BE4742 = B + weekly higher-high structure (last weekly close > 13w ago & weekly high > prior 4w high)
C AI-A7FEFA 50DMA cross-up entries: 250d high within 3% above (resistance close) vs >=10% above
E AI-8F0675 downtrend (60d ret <= -15%) then close >= 1.01 * prior 20d max close ; placebo: same downtrend no breakout
F AI-4AC22A short-unwinding: Nifty >=10% below 120d high then +5% off 20d low -> next 60d F&O (point-in-time) vs non-F&O liquid"""
import sys,glob,numpy as np,pandas as pd
sys.path.insert(0,'/home/claude/market-data/study'); import ni_common as N
P=N.load(); F,mkt=N.fwd(P,(20,60)); a=P['a']; c=P['c']; v=P['v']; h=P['h']; l=P['l']; o=P['o']
adjr=a/c; 
liq=((c*v).rolling(20).mean()>2e7)
A=(h.shift(1).rolling(3).max()<a)&liq; A=A&~A.shift(1,fill_value=False)
hi20=a.rolling(20).max().shift(1); bo=(a>hi20)&liq; bo=bo&~bo.shift(1,fill_value=False)
B=pd.DataFrame(False,index=a.index,columns=a.columns)
for k in range(2,6):
    lv=hi20.shift(k)
    B|= bo.shift(k,fill_value=False)&(l<=lv*1.01)&(a>o)&(a>lv)
B=B&liq
wk=a.resample('W-FRI').last(); wh=h.resample('W-FRI').max()
whh=((wk>wk.shift(13))&(wh>wh.shift(1).rolling(4).max())).reindex(a.index,method='ffill').shift(1).fillna(False).astype(bool)
B2=B&whh
s50=a.rolling(50).mean(); x50=(a>s50)&(a.shift(1)<=s50.shift(1))&liq
gap=a.rolling(250,min_periods=200).max()/a-1
C=x50&(gap<=0.03)&(gap>0); Cp=x50&(gap>=0.10)
dn=(a/a.shift(60)-1<=-0.15)&liq
E=dn&(a>=1.01*a.rolling(20).max().shift(1)); Ep=dn&~E
rows=[]
for nm,ev,pl in (('A 3-day high breakout',A,liq),('B breakout retest green',B,bo),('B2 retest + weekly HH',B2,bo),('C 50DMA cross, resistance<=3%',C,Cp),('E downtrend 1% breakout',E,Ep)):
    rows+=N.evaluate(N.thin(ev.fillna(False),20),F,nm,hs=(20,60),placebo=N.thin(pl.fillna(False),20))
R=pd.DataFrame(rows); R=R[R.era.isin(['2003-12','2013-20','2021-26','ALL'])]
pd.set_option('display.width',250); print(R[['study','h','era','n','excess','placebo_excess','vs_placebo','win_vs_mkt','t_dates']].to_string(index=False))
R.to_csv('r220.csv',index=False)
# A trade sim: stop 3-day low, 2R target, 30d
ev=N.thin(A.fillna(False),20); res=[]
H=h.values; Lw=l.values; Av=a.values; s3=l.shift(1).rolling(3).min().values
for i,j in zip(*np.nonzero(ev.values)):
    e=Av[i,j]; st=s3[i,j]
    if not(e>st>0) or (e-st)/e>0.08: continue
    tp=e+2*(e-st); out=None
    for k in range(i+1,min(i+31,len(Av))):
        if Lw[k,j]<=st: out=st/e-1; break
        if H[k,j]>=tp: out=tp/e-1; break
    if out is None:
        k=min(i+30,len(Av)-1); out=Av[k,j]/e-1 if not np.isnan(Av[k,j]) else np.nan
    res.append((a.index[i].year,out*100-0.25))
T=pd.DataFrame(res,columns=['y','r']).dropna()
for lab,X in (('all',T),('2003-12',T[T.y<=2012]),('2013-20',T[(T.y>=2013)&(T.y<=2020)]),('2021-26',T[T.y>=2021])):
    w=X[X.r>0].r; lo=X[X.r<=0].r
    print(f"A trade {lab}: n{len(X)} avg {X.r.mean():+.2f}% win {len(w)/len(X)*100:.0f}% avgwin {w.mean():.2f} avgloss {lo.mean():.2f} ratio {w.mean()/-lo.mean():.2f}")
