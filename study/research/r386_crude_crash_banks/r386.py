"""r386 (23 Dec 2026) — CNBC-TV18 (AI-A75B81): crude ~20% tez girne (yuddh-viram jaisa) ke baad Bank aur Realty kharido, 1-2 mahine.
KARAN: sasta tel -> mehngai/CAD kam -> RBI dar katauti ki umeed + rupaya mazboot -> rate-sensitive (bank, realty) ko fayda.
NIYAM PEHLE LIKHA (r051 wala hi ghatna-niyam): E15 = Brent 20-din return <= -15% (pichhle 40 din me pehli baar); E20 = <= -20%.
 Start = agla Indian close. Naap 20/40 satra: BANKNIFTY minus NIFTY; Realty tokri (DLF,GODREJPROP,OBEROIRLTY,PRESTIGE,PHOENIXLTD,SOBHA,BRIGADE,MAHLIFE,SUNTECK, survfree,
 jo us din trade hue) minus top-500 barabar ausat. Chance: 1000 baar utni hi random tareekhein (2004-Jun24). Daur 2004-12 / 2013-Jun24. Mandi-saath (S&P 20d<=-5%) alag.
 PASS = E15 par dono me se ek 40d >= +2% aur chance p<=0.01 (BH 8 jaanch), dono daur +; phir holdout (Jul24+) sirf dekhna."""
import sys,os,numpy as np,pandas as pd
RT='/home/claude/market-data';sys.path.insert(0,RT+'/study/champion');import surv_ohlc as O
P=O.load();c=P['c'];on=P['on'];v=P['v'];r=c.pct_change(fill_method=None).where(on).clip(-.5,1)
T=(c*v/1e7).where(on).rolling(125,min_periods=80).median();rk=T.rank(axis=1,ascending=False)
ew=r.where(rk<=500).mean(axis=1)
RL=[s for s in ('DLF','GODREJPROP','OBEROIRLTY','PRESTIGE','PHOENIXLTD','SOBHA','BRIGADE','MAHLIFE','SUNTECK') if s in c];print('realty',RL)
rl=r[RL].mean(axis=1)
g=lambda f:(lambda s:s[~s.index.duplicated()].sort_index().dropna())(pd.read_csv(f'{RT}/data/{f}.csv',index_col='date',parse_dates=True).close)
bn=g('BANKNIFTY').pct_change();nf=g('NIFTY').pct_change();br=g('global/CMD_BRENT')
try: sp=g('global/IDX_SPX')
except Exception: sp=None
ix=ew.index[(ew.index>='2004-01-01')];bnx=(bn-nf).reindex(ix);rlx=(rl-ew).reindex(ix)
b20=br/br.shift(20)-1
def events(th):
    ev=[];last=None
    for d,x in b20.items():
        if d<pd.Timestamp('2004-01-01') or not x<=th: continue
        if last is not None and (d-last).days<56: continue
        last=d;n=ix[ix>d]
        if len(n): ev.append(n[0])
    return ev
def fwd(s,d,k):
    i=ix.get_loc(d);w=s.iloc[i+1:i+1+k];return w.sum()*100 if w.notna().sum()>=k*.7 else np.nan
HO=pd.Timestamp('2024-07-01');rng=np.random.default_rng(1);pool=ix[(ix<HO-pd.Timedelta(days=70))]
for th in (-0.15,-0.20):
    ev=events(th);dev=[d for d in ev if d<HO-pd.Timedelta(days=70)];ho=[d for d in ev if d>=HO]
    print(f'\n=== Brent 20d <= {th:.0%}: ghatna DEV {len(dev)} holdout {len(ho)} ->',[str(d.date()) for d in ev])
    for nm,s in (('BANK-NIFTY',bnx),('REALTY-EW500',rlx)):
        for k in (20,40):
            x=np.array([fwd(s,d,k) for d in dev]);m=np.nanmean(x)
            ch=np.array([np.nanmean([fwd(s,d,k) for d in rng.choice(pool,len(dev))]) for _ in range(1000)])
            e1=np.nanmean([fwd(s,d,k) for d in dev if d.year<=2012]);e2=np.nanmean([fwd(s,d,k) for d in dev if d.year>=2013])
            hx=[round(fwd(s,d,k),1) for d in ho]
            print(f' {nm:12s} {k}d ausat {m:+.2f} jeet {(x>0).mean():.0%} chance {ch.mean():+.2f} p {(ch>=m).mean():.3f} | 2004-12 {e1:+.2f} 2013-24 {e2:+.2f} | holdout {hx}')
