"""r263 (i311): US AI-capex/semis fear day -> Indian power-equipment / data-centre suppliers.
RULE WRITTEN BEFORE RESULTS (13 Dec 2026):
 Event E1: ETF_US_SEMIS daily return <= -4% (US date d). Cooldown 10 US trading days.
 Event E2: E1 AND US_CAT <= -2.5% same day (capex/industrial fear, like 10 Dec 2026 CAT -7.5%).
 India timing: d0 = last India session <= d (India closed before US crash);
   r1 = reaction day = first India session > d  (close d0 -> close r1)
   drift = close r1 -> close r1+5 / +20 (what you can actually act on after the first reaction).
 Basket (fixed list, chosen before results): transformer/wire/genset/grid/data-centre suppliers.
 Measure: basket equal-weight return minus u1000 equal-weight market (liquidity D removed).
 Chance: same measures on 3000 random sets of dates (same count), two-sided p.
 Eras: 2003-12 / 2013-20 / 2021-26. Scenarios: India market on r1 (down<-0.5 / flat / up>+0.5),
   Nifty vs 200DMA, basket prior 60d excess (hot theme top half vs not), semis next US day further fall.
 Costs: delivery 0.25% round trip subtracted from drift trades. Survivorship: today's list (caveat).
"""
import pandas as pd, numpy as np, glob, os, sys
R='/home/claude/u500'; M='/home/claude/market-data'
BASKET=['KSHINTL','TARIL','VOLTAMP','APARINDS','KIRLOSENG','POLYCAB','KEI','CGPOWER','SIEMENS','ABB','BHEL',
 'HBLENGINE','TDPOWERSYS','CUMMINSIND','GENUSPOWER','TRITURBINE','RRKABEL','FINCABLES','SCHNEIDER','TECHNOE',
 'KPIL','QPOWER','ATLANTAELE','ANANTRAJ','NETWEB','BLUESTARCO']
liqD=set(l.strip() for l in open(f'{M}/paper/avoid_liquidity_D.txt') if l.strip() and not l.startswith('#'))
def load(f):
    d=pd.read_csv(f,parse_dates=['date']).set_index('date')
    p=d['adj'].where(d['adj']>0,d['close'])
    r=p.pct_change(); r[r.abs()>=0.4]=np.nan
    return r
rets={}
for f in glob.glob(f'{R}/u1000/daily/*.csv.gz'):
    s=os.path.basename(f).split('.')[0]
    if s in liqD: continue
    rets[s]=load(f)
P=pd.DataFrame(rets).sort_index(); P=P[P.index>='2003-01-01']
mkt=P.mean(axis=1)
B=[b for b in BASKET if b in P.columns]; print('basket',len(B),B)
bas=P[B].mean(axis=1); ex=(bas-mkt).fillna(0)
cumex=ex.cumsum()  # additive excess
ix=P.index
def g(f): d=pd.read_csv(f'{M}/data/global/{f}.csv',parse_dates=['date']).set_index('date'); return d['adj'].where(d['adj']>0,d['close'])
semi=g('ETF_US_SEMIS').pct_change(); cat=g('US_CAT').pct_change()
nif=pd.read_csv(f'{M}/data/IN_SENSEX.csv' if os.path.exists(f'{M}/data/IN_SENSEX.csv') else f'{M}/data/global/IN_SENSEX.csv',parse_dates=['date']).set_index('date')['close']
n200=(nif>nif.rolling(200).mean()).reindex(ix,method='ffill')
def events(cond):
    ds=cond[cond].index; out=[]; last=None
    us=semi.index
    for d in ds:
        if d<pd.Timestamp('2003-03-01') or d>ix[-25]: continue
        if last is not None and us.get_loc(d)-us.get_loc(last)<10: continue
        out.append(d); last=d
    return out
def measure(d):
    i0=ix.searchsorted(d,side='right')-1; r1=i0+1
    if r1+20>=len(ix): return None
    react=cumex.iloc[r1]-cumex.iloc[i0]
    d5=cumex.iloc[r1+5]-cumex.iloc[r1]; d20=cumex.iloc[r1+20]-cumex.iloc[r1]
    mk=mkt.iloc[r1]; pre=cumex.iloc[i0]-cumex.iloc[max(i0-60,0)]
    braw20=(1+bas.iloc[r1+1:r1+21].fillna(0)).prod()-1
    return dict(us=d,india0=ix[i0],r1=ix[r1],react=react*100,d5=d5*100,d20=d20*100,mkt_r1=mk*100,pre60=pre*100,
                n200=bool(n200.iloc[i0]) if not pd.isna(n200.iloc[i0]) else None,braw20=braw20*100)
def chance(n,col,rng,obs):
    vals=[]
    for _ in range(3000):
        js=rng.integers(61,len(ix)-22,n); i0=js; r1=js+1
        if col=='react': v=(cumex.values[r1]-cumex.values[i0])
        elif col=='d5': v=(cumex.values[r1+5]-cumex.values[r1])
        else: v=(cumex.values[r1+20]-cumex.values[r1])
        vals.append(v.mean()*100)
    vals=np.array(vals); mu=vals.mean()
    p=(np.abs(vals-mu)>=abs(obs-mu)).mean(); return mu,p
rng=np.random.default_rng(263)
out=[]
for name,cond in [('E1 semis<=-4%',semi<=-0.04),('E2 semis<=-4% & CAT<=-2.5%',(semi<=-0.04)&(cat<=-0.025)),('E3 semis<=-3%',semi<=-0.03)]:
    ev=[m for m in (measure(d) for d in events(cond.fillna(False))) if m]
    D=pd.DataFrame(ev); D['era']=pd.cut(D.r1.dt.year,[2002,2012,2020,2027],labels=['2003-12','2013-20','2021-26'])
    print(f'\n==== {name}: n={len(D)}')
    for col in ['react','d5','d20']:
        mu,p=chance(len(D),col,rng,D[col].mean())
        print(f'  {col}: mean {D[col].mean():+.2f} median {D[col].median():+.2f} up% {(D[col]>0).mean()*100:.0f}  chance {mu:+.2f} p {p:.3f}')
    print('  eras:'); print(D.groupby('era',observed=True)[['react','d5','d20']].agg(['mean','count']).round(2).to_string())
    D['mscn']=pd.cut(D.mkt_r1,[-99,-0.5,0.5,99],labels=['India down','flat','India up'])
    print('  scenario India market on r1:'); print(D.groupby('mscn',observed=True)[['react','d5','d20']].agg(['mean','count']).round(2).to_string())
    print('  Nifty>200DMA:'); print(D.groupby('n200')[['react','d5','d20']].agg(['mean','count']).round(2).to_string())
    D['hot']=D.pre60>D.pre60.median()
    print('  basket hot (pre60 excess > median):'); print(D.groupby('hot')[['react','d5','d20']].agg(['mean','count']).round(2).to_string())
    D['bigreact']=D.react<=-1.0
    print('  reaction <= -1% (basket fell hard vs mkt):'); print(D.groupby('bigreact')[['d5','d20']].agg(['mean','count']).round(2).to_string())
    # tradeable: buy basket at r1 close when react<=-1, hold 20d, raw return minus cost
    t=D[D.bigreact]; 
    if len(t): print(f'  trade buy-basket after hard reaction: raw20 mean {t.braw20.mean()-0.25:+.2f} net, win {(t.braw20>0.25).mean()*100:.0f}%, n {len(t)}')
    D.to_csv(f'{M}/study/research/r263_ai_capex_fear/{name.split()[0]}_events.csv',index=False)
    out.append((name,D))
# last 2 / 6 months look
D=out[2][1]; print('\nE3 recent (2025-26):'); print(D[D.r1>='2025-01-01'][['us','r1','react','d5','d20','mkt_r1','pre60']].round(2).to_string())
