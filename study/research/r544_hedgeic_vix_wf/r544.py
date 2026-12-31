# r544 i458: paper HEDGE_IC VIX neechli seema 11 -> 14/15 ? WALK-FORWARD (rule likha nateeje se pehle, 31 Dec 2026)
# Data: r535 base HEDGE_IC saude (HF WEEK 1-min, 1 sigma + wing200 + stop, kharch shamil), 2021-2025 hafte, paper VIX 11-22.
# Niyam W (walk-forward): har saal Y (2022..2025) ke shuru me, pichhle saare saalon (<Y) par seema L in {11..17} chuno jo
#   KUL point (sum pnl) sabse zyada de (kam se kam 20 saude bache); saal Y me sirf VIX>=L par sauda.
# Niyam R (relative, aarthik kaaran: premium apne haal ke VIX ke hisaab se patla): VIX >= pichhle 52 hafton ke VIX median * k, k in {0.9,1.0}
#   (k pehle se tay: 1.0 mukhya, 0.9 jaanch).
# PASS shart (pehle se): W ka kul point 2022-25 me BASE se zyada AUR har-hafta Sharpe behtar AUR max DD kam; HOLD (Jul24-2025) me W >= BASE.
# Note: base saude r535 se; seema chunav me 2024H2+ bhi 'pichhla' ban jaata hai 2025 ke liye — walk-forward me yah jaayaz (sirf ateet).
import pandas as pd, numpy as np
T=pd.read_csv('../r535_hedgeic_noise/r535_base_trades.csv',parse_dates=['e']).sort_values('e').reset_index(drop=True)
def st(p):
    p=np.asarray(p,float)
    if len(p)<2: return dict(n=len(p),sum=p.sum(),mean=np.nan,t=np.nan,sh=np.nan,dd=np.nan)
    c=np.cumsum(p); dd=(c-np.maximum.accumulate(np.r_[0,c])[1:]).min()
    return dict(n=len(p),sum=round(p.sum(),1),mean=round(p.mean(),2),t=round(p.mean()/p.std(ddof=1)*np.sqrt(len(p)),2),dd=round(dd,1))
# weekly series incl. zero weeks for Sharpe (cash weeks = 0)
def sharpe(mask):
    p=np.where(mask,T.pnl,0.0); return round(p.mean()/p.std(ddof=1)*np.sqrt(52),2)
rows=[]; W=np.zeros(len(T),bool); chosen={}
for Y in range(2022,2026):
    past=T[T.yr<Y]; best=None
    for L in range(11,18):
        s=past[past.vix>=L]
        if len(s)<20: continue
        if best is None or s.pnl.sum()>best[1]: best=(L,s.pnl.sum())
    chosen[Y]=best[0]; W|=((T.yr==Y)&(T.vix>=best[0])).values
base=(T.yr>=2022).values
# relative
med=T.set_index('e').vix.rolling('364D',min_periods=20).median().shift(1).values
R10=base&(T.vix.values>=med*1.0); R09=base&(T.vix.values>=med*0.9)
F15=base&(T.vix.values>=15); F14=base&(T.vix.values>=14)
hold=(T.e>='2024-07-01').values
print('chuni seema saal-war:',chosen)
for nm,m in [('BASE 2022-25',base),('W walk-fwd',W),('R median x1.0',R10),('R median x0.9',R09),('fixed 14 (dekha hua)',F14),('fixed 15 (dekha hua)',F15)]:
    a=st(T.pnl[m]); h=st(T.pnl[m&hold])
    yrs={y:round(T.pnl[m&(T.yr==y).values].sum(),0) for y in range(2022,2026)}
    print(f"{nm:22s} n{a['n']} kul {a['sum']:+.0f} ausat {a['mean']:+.2f} t{a['t']} Sharpe(hafta,52) {sharpe(m)} DD {a['dd']} | HOLD n{h['n']} kul {h['sum']:+.0f} | saal {yrs}")
# shuffle: W jitne hafte random chuno (same years count), kul pnl percentile
rng=np.random.default_rng(7); sims=[]
idx=np.where(base)[0]; k=W.sum()
for _ in range(5000): sims.append(T.pnl.values[rng.choice(idx,k,replace=False)].sum())
print('W kul vs utne hi random hafte: percentile',round((np.array(sims)<T.pnl[W].sum()).mean(),3))
# fail_why: W ke chhode hafte (VIX<L) me kya hua
skip=base&~W
print('chhode hafte n',skip.sum(),'kul',round(T.pnl[skip].sum(),1),'saal-war',{y:(int((skip&(T.yr==y).values).sum()),round(T.pnl[skip&(T.yr==y).values].sum(),0)) for y in range(2022,2026)})
# part 2 (nateeje ke baad, jaanch): chhode hafton me aadha size (skip ki jagah)
p=np.where(W,T.pnl,np.where(base,0.5*T.pnl,0.0))[base]
c=np.cumsum(p); dd=(c-np.maximum.accumulate(np.r_[0,c])[1:]).min()
print('HALF-size VIX<L: kul',round(p.sum()),'Sharpe',round(p.mean()/p.std(ddof=1)*np.sqrt(52),2),'DD',round(dd,1),'HOLD kul',round(np.where(W,T.pnl,0.5*T.pnl)[base&hold].sum()))
b=T.pnl.values[base]; c=np.cumsum(b); i=np.argmin(c-np.maximum.accumulate(c)); print('BASE DD tal ka hafta',T.e[base].iloc[i].date())
