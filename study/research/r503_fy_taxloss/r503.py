"""r503 (25 Dec 2026) i432 FY-end tax-loss selling (India, 31 March).
NIYAM (results se pehle likha): T0 = 15 Mar ya usse pehle ka aakhri kaam-din. Universe: pichhle 60 din median turnover >=2 cr, 250 me >=200 din trade.
Score = 1 Apr (pichhla saal) se T0 tak return. LOSERS = neeche ka 10%. Benchmark = sab eligible EW.
A: T0 -> 31 Mar ka aakhri din (bikri dabav, ummeed <0). B: Mar-aakhri -> April ka 5/10/20 wa din (rebound, ummeed >0).
PASS: B10 excess DEV (2004-2024, 21 saal) kharch 0.35% baad >0, saal-t>=3, >=65% saal +; HOLD 2025-2026 same disha;
placebo: baaki 11 mahina-ant par same niyam (score=pichhle ~11.5 mahine), March-April ka B10 placebo-ausat se upar (farq t>=2)."""
import sys,numpy as np,pandas as pd
sys.path.insert(0,'/home/claude/market-data/study/champion');import surv_panel as sp
R,TV,ON=sp.load();R=R.astype('float64');D=R.index
def nth_after(d,n):   # d ke baad n-wa kaam-din
    i=D.searchsorted(d,side='right')+n-1;return D[min(i,len(D)-1)] if i<len(D) else None
def last_le(d):
    i=D.searchsorted(d,side='right')-1;return D[i]
def cum(a,b,cols):    # a close -> b close
    x=R.loc[(D>a)&(D<=b),cols].fillna(0);return (1+x).prod()-1
def event(t0,start,end_a,cost=0.0035,deep=.1):
    i0=D.get_loc(t0);w=slice(max(0,i0-250),i0+1)
    on=ON.iloc[w].sum();tv=TV.iloc[max(0,i0-60):i0+1].median()
    el=[s for s in R.columns if on.get(s,0)>=200 and tv.get(s,0)>=2]
    if len(el)<100: return None
    sc=cum(start,t0,el);q=sc.quantile(deep);L=sc[sc<=q].index
    out=dict(t0=t0,n=len(el),nL=len(L),mkt_fy=sc.mean(),med_tv=None)
    out['A']=cum(t0,end_a,L).mean()-cum(t0,end_a,el).mean()
    for k in (5,10,20):
        b=nth_after(end_a,k)
        if b is None: out[f'B{k}']=np.nan;continue
        out[f'B{k}']=cum(end_a,b,L).mean()-cum(end_a,b,el).mean()-cost
    # size split inside losers
    tvL=tv[L];big=tvL[tvL>=tvL.median()].index;sm=tvL[tvL<tvL.median()].index;b=nth_after(end_a,10)
    if b is not None:
        bench=cum(end_a,b,el).mean();out['B10_big']=cum(end_a,b,big).mean()-bench-cost;out['B10_small']=cum(end_a,b,sm).mean()-bench-cost
    return out
rows=[]
for y in range(2004,2027):
    t0=last_le(pd.Timestamp(f'{y}-03-15'));ea=last_le(pd.Timestamp(f'{y}-03-31'));st=last_le(pd.Timestamp(f'{y-1}-03-31'))
    e=event(t0,st,ea)
    if e: e['year']=y;e['kind']='MAR';rows.append(e)
# placebo: baaki mahine (t0 = mahine ki 15, end = mahine ka aakhri din, score ~11.5 mahine)
for y in range(2004,2027):
    for m in range(1,13):
        if m==3: continue
        me=pd.Timestamp(year=y,month=m,day=1)+pd.offsets.MonthEnd(0)
        if me>D[-1]-pd.Timedelta(days=40): continue
        t0=last_le(pd.Timestamp(year=y,month=m,day=15));ea=last_le(me);st=last_le(me-pd.DateOffset(years=1))
        e=event(t0,st,ea)
        if e: e['year']=y;e['kind']=f'M{m:02d}';rows.append(e)
X=pd.DataFrame(rows);X.to_csv('/home/claude/market-data/study/research/r503_fy_taxloss/r503_events.csv',index=False)
def t(s): s=s.dropna();return s.mean()/(s.std(ddof=1)/np.sqrt(len(s))) if len(s)>2 else np.nan
M=X[X.kind=='MAR'];dev=M[M.year<=2024];hold=M[M.year>=2025]
pd.set_option('display.width',200)
print(M[['year','n','nL','mkt_fy','A','B5','B10','B20','B10_big','B10_small']].round(4).to_string(index=False))
for nm,g in (('DEV',dev),('HOLD',hold)):
    print(nm,'n',len(g),{k:(round(g[k].mean()*100,2),round(t(g[k]),2),round((g[k]>0).mean(),2)) for k in ('A','B5','B10','B20','B10_big','B10_small')})
P=X[(X.kind!='MAR')&(X.year<=2024)]
print('PLACEBO other months DEV n',len(P),{k:(round(P[k].mean()*100,2),round(t(P[k]),2)) for k in ('A','B10')})
print('by month B10 %:',P.groupby('kind').B10.mean().mul(100).round(2).to_dict())
# Mar minus placebo same-year avg
pm=P.groupby('year').B10.mean();d=(dev.set_index('year').B10-pm).dropna();print('MAR-B10 minus placebo same year: mean',round(d.mean()*100,2),'t',round(t(d),2))
# scenario: market FY up/down
for nm,g in (('FY bazaar neeche (EW<0)',dev[dev.mkt_fy<0]),('FY bazaar upar',dev[dev.mkt_fy>=0])):
    print(nm,'n',len(g),'A',round(g.A.mean()*100,2),'B10',round(g.B10.mean()*100,2),'t',round(t(g.B10),2))
