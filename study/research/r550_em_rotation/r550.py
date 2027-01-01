# r550 i23 (1 Jan 2027): EM rotation spread ka ulatna? NIYAM nateeje se pehle likha.
# Aarthik kaaran: FPI EM-allocation benchmark-relative hain; AI-theme jaisi bheed me Taiwan/Korea me paisa jaata, India peeche chhoot-ta;
#  jab spread bahut khinche to rebalance / valuation se ulatna (mean reversion) — YA rotation chalti rahe (momentum). Dono disha jaanchenge.
# Spread S20 = India USD 20d (Nifty/USDINR) - ausat(TAIEX 20d, KOSPI 20d) [local currency; KRW/TWD data nahi = caveat].
# Sanket: S20 apne pichhle (expanding, kam se kam 750 din) vitaran ke 10% se neeche (India bahut peeche = LAG) ya 90% se upar (LEAD).
# Nateeja: agle 20/60 din (a) spread badlav (India - TW/KR) aur (b) Nifty INR return; entry = sanket ke agle din close; events non-overlapping (cooldown = horizon).
# DEV 2004-2024-06, HOLD 2024-07+. Chance: S20 series ko circular shift 500x, LAG events ka ausat fwd spread percentile.
# PASS shart: DEV t>=3 (ya BH), dono dauron (2004-14, 2015-24H1) me ek disha, chance <5%, HOLD me disha same.
import pandas as pd,numpy as np
G='/home/claude/market-data/data/'
def px(p):
    d=pd.read_csv(p,parse_dates=['date']).set_index('date');c=d['adj'].where(d['adj']>0,d['close']);c=c[~c.index.duplicated()].sort_index();return c
nf=px(G+'NIFTY.csv'); inr=px(G+'global/FX_USDINR.csv'); tw=px(G+'global/TW_TAIEX.csv'); kr=px(G+'global/KR_KOSPI.csv')
idx=nf.index
# Nifty.csv 2007 se; pehle ka hissa: Sensex
sx=px(G+'global/IN_SENSEX.csv'); ind=pd.concat([sx[sx.index<nf.index[0]]/sx.loc[:nf.index[0]].iloc[-1]*nf.iloc[0],nf]); ind=ind[~ind.index.duplicated()]
D=pd.DataFrame({'in':ind,'inr':inr.reindex(ind.index).ffill(),'tw':tw.reindex(ind.index).ffill(limit=3),'kr':kr.reindex(ind.index).ffill(limit=3)}).dropna()
D=D[D.index>='2003-01-01']; D['usd']=D['in']/D.inr
r=lambda s,h: s/s.shift(h)-1
S20=r(D.usd,20)-(r(D.tw,20)+r(D.kr,20))/2
def fwd(h):
    sp=(D.usd.shift(-h-1)/D.usd.shift(-1)-1)-((D.tw.shift(-h-1)/D.tw.shift(-1)-1)+(D.kr.shift(-h-1)/D.kr.shift(-1)-1))/2
    ni=D['in'].shift(-h-1)/D['in'].shift(-1)-1; return sp,ni
q10=S20.expanding(750).quantile(.10).shift(1); q90=S20.expanding(750).quantile(.90).shift(1)
def events(mask,h):
    out=[];last=None
    for d in S20.index[mask.fillna(False).values]:
        if last is None or (S20.index.get_loc(d)-S20.index.get_loc(last))>=h: out.append(d);last=d
    return pd.DatetimeIndex(out)
def summ(ev,h,lab):
    sp,ni=fwd(h); a=sp.reindex(ev).dropna(); b=ni.reindex(ev).dropna()
    base_sp=sp.dropna(); base_ni=ni.dropna()
    t=lambda x:(x.mean()/x.std(ddof=1)*np.sqrt(len(x))) if len(x)>2 else np.nan
    return f"{lab} n{len(a)} spread {a.mean()*100:+.2f}% (aam {base_sp.mean()*100:+.2f}) t{t(a-base_sp.mean()):.2f} up{(a>0).mean()*100:.0f}% | Nifty {b.mean()*100:+.2f}% (aam {base_ni.mean()*100:+.2f}) t{t(b-base_ni.mean()):.2f}"
print('aaj S20:',round(S20.iloc[-1]*100,2),'% | q10',round(q10.iloc[-1]*100,2),'q90',round(q90.iloc[-1]*100,2),'| date',S20.index[-1].date())
for h in (20,60):
    for nm,m in (('LAG',S20<q10),('LEAD',S20>q90)):
        ev=events(m,h)
        for era,(a,b) in {'DEV':('2004','2024-06-30'),'E1 04-14':('2004','2014-12-31'),'E2 15-24H1':('2015','2024-06-30'),'HOLD':('2024-07-01','2027')}.items():
            e=ev[(ev>=a)&(ev<=b)]; print(h,nm,summ(e,h,era))
# chance for LAG 20 / LEAD 20 dev spread
rng=np.random.default_rng(1); 
for nm,sg in (('LAG',-1),('LEAD',1)):
  for h in (20,60):
    sp,_=fwd(h); ev=events((S20<q10) if sg<0 else (S20>q90),h); ev=ev[(ev>='2004')&(ev<='2024-06-30')]; real=sp.reindex(ev).mean()
    dv=sp[(sp.index>='2004')&(sp.index<='2024-06-30')].dropna(); sims=[]
    for _ in range(500):
        k=rng.integers(250,len(dv)-250); sh=np.roll(dv.values,k); sims.append(pd.Series(sh,dv.index).reindex(ev).mean())
    print('chance',nm,h,'real',round(real*100,2),'pctile',round((np.array(sims)<real).mean(),3))
