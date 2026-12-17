"""r316 (17 Dec 2026, idea i314): naye listed (<=2 saal) sector shares US sector jhatke par purane peers se zyada girte? aur baad me?
PEHLE LIKHA NIYAM: US sector ETF din <= -3% (SEMIS <= -4%), cooldown 10 US din. Map -> Indian industry (list1000.csv):
 SEMIS->Capital Goods+Consumer Durables+IT? (no: SEMIS->Capital Goods, Consumer Durables), TECH->Information Technology, PHARMA/HEALTH/BIOTECH->Healthcare,
 METALS->Metals & Mining, ENERGY->Oil Gas, FIN->Financial Services, AUTO_EV->Automobile, INDUSTRIAL->Capital Goods, REALESTATE->Realty, CONSUMER->Consumer Services.
 r1 = pehla India session US din ke baad. Har share: excess vs u1000 EW market. Young = r1 par listing ke 730 din ke andar (first date >= 2004).
 Measure (event-level): young_avg - old_avg on r1 (reaction), r1->+5, r1->+20 (drift, jo act karne layak hai).
 Chance: same industry, 3000 random date-sets (same count) -> young-old difference; two-sided p. Eras 2004-15 / 2016-26. Liquidity D hata. Survivorship: aaj ki list (young losers jo index se nikal gaye gayab -> drift upar ki taraf biased)."""
import pandas as pd,numpy as np,glob,os
R='/home/claude/u500'; M='/home/claude/market-data'; rng=np.random.default_rng(316)
liqD=set(l.strip() for l in open(f'{M}/paper/avoid_liquidity_D.txt') if l.strip() and not l.startswith('#'))
L=pd.read_csv(f'{R}/u1000/list1000.csv').set_index('symbol')
rets={};first={}
for f in glob.glob(f'{R}/u1000/daily/*.csv.gz'):
    s=os.path.basename(f).split('.')[0]
    if s in liqD or s not in L.index: continue
    d=pd.read_csv(f,parse_dates=['date']).set_index('date'); p=d['adj'].where(d['adj']>0,d['close'])
    r=p.pct_change(); r[r.abs()>=0.4]=np.nan; rets[s]=r; first[s]=d.index[0]
P=pd.DataFrame(rets).sort_index(); P=P[P.index>='2004-01-01']; mkt=P.mean(axis=1)
X=P.sub(mkt,axis=0); C=X.fillna(0).cumsum(); ix=P.index
first=pd.Series(first)
MAP={'ETF_US_SEMIS':(-4,['Capital Goods','Consumer Durables']),'ETF_US_TECH':(-3,['Information Technology']),'ETF_US_PHARMA':(-3,['Healthcare']),
 'ETF_US_BIOTECH':(-4,['Healthcare']),'ETF_US_METALS':(-4,['Metals & Mining']),'ETF_US_ENERGY':(-3,['Oil Gas & Consumable Fuels']),
 'ETF_US_FIN':(-3,['Financial Services']),'ETF_US_AUTO_EV':(-4,['Automobile and Auto Components']),'ETF_US_INDUSTRIAL':(-3,['Capital Goods']),
 'ETF_US_REALESTATE':(-3,['Realty']),'ETF_US_CONSUMER':(-3,['Consumer Services'])}
def g(f): d=pd.read_csv(f'{M}/data/global/{f}.csv',parse_dates=['date']).set_index('date'); return d['adj'].where(d['adj']>0,d['close'])
def diff_at(pos,syms,young_mask_fn):
    out=[]
    for j in pos:
        if j+21>=len(ix) or j<1: out.append((np.nan,)*3); continue
        day=ix[j]; ages=(day-first[syms]).dt.days
        y=[s for s in syms if 0<=ages[s]<=730 and first[s]>=pd.Timestamp('2004-01-01')]; o=[s for s in syms if ages[s]>730]
        y=[s for s in y if not np.isnan(X.at[day,s])]; o=[s for s in o if not np.isnan(X.at[day,s])]
        if len(y)<1 or len(o)<3: out.append((np.nan,)*3); continue
        r1=X.loc[day,y].mean()-X.loc[day,o].mean()
        d5=(C.iloc[j+5][y]-C.iloc[j][y]).mean()-(C.iloc[j+5][o]-C.iloc[j][o]).mean()
        d20=(C.iloc[j+20][y]-C.iloc[j][y]).mean()-(C.iloc[j+20][o]-C.iloc[j][o]).mean()
        out.append((r1*100,d5*100,d20*100))
    return np.array(out)
rows=[];allE=[]
for etf,(th,inds) in MAP.items():
    if not os.path.exists(f'{M}/data/global/{etf}.csv'): continue
    u=g(etf).pct_change()*100; ev=[];last=None
    for d,v in u.dropna().items():
        if v<=th and d>=pd.Timestamp('2004-01-01') and (last is None or (u.index.get_loc(d)-u.index.get_loc(last))>10): ev.append(d); last=d
    syms=[s for s in P.columns if L.at[s,'industry'] in inds]
    pos=[ix.searchsorted(d,side='right') for d in ev]
    A=diff_at(pos,syms,None); ok=~np.isnan(A[:,0])
    if ok.sum()<3: continue
    # chance
    cand=np.arange(30,len(ix)-22); sims=[]
    B=diff_at(rng.choice(cand,min(400,len(cand)),replace=False),syms,None); B=B[~np.isnan(B[:,0])]
    for _ in range(3000): sims.append(B[rng.integers(0,len(B),ok.sum())].mean(axis=0))
    sims=np.array(sims); obs=A[ok].mean(axis=0)
    p=[(np.abs(sims[:,k]-sims[:,k].mean())>=abs(obs[k]-sims[:,k].mean())).mean() for k in range(3)]
    rows.append(dict(etf=etf,n=int(ok.sum()),r1=obs[0],d5=obs[1],d20=obs[2],base_r1=B[:,0].mean(),base_d5=B[:,1].mean(),base_d20=B[:,2].mean(),p_r1=p[0],p_d5=p[1],p_d20=p[2]))
    for k,j in enumerate(pos):
        if ok[k]: allE.append(dict(etf=etf,date=ix[j],r1=A[k,0],d5=A[k,1],d20=A[k,2]))
O=pd.DataFrame(rows).round(3); pd.set_option('display.width',250); print(O.to_string(index=False))
E=pd.DataFrame(allE); E['era']=np.where(E.date.dt.year<=2015,'2004-15','2016-26')
print('POOLED events',len(E)); print(E.groupby('era')[['r1','d5','d20']].agg(['count','mean']).round(2))
print('pooled mean',E[['r1','d5','d20']].mean().round(2).to_dict(),'t',(E[['r1','d5','d20']].mean()/E[['r1','d5','d20']].std()*np.sqrt(len(E))).round(2).to_dict())
print('scenario r1<=-1 (young fell more):',E[E.r1<=-1][['d5','d20']].agg(['count','mean']).round(2).to_dict())
print('base pooled', O[['base_r1','base_d5','base_d20']].mean().round(2).to_dict())
dd=os.path.dirname(os.path.abspath(__file__)); O.to_csv(f'{dd}/r316_by_etf.csv',index=False); E.to_csv(f'{dd}/r316_events.csv',index=False)
