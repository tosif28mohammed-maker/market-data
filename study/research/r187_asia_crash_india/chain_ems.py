"""r187 chain step (korea-chips chain): Kospi/TAIEX <=-4% day -> Indian electronics/EMS & semis-linked names
d0 and 5/20d excess vs equal-weight all-stock market. Names: DIXON KAYNES SYRMA AMBER CGPOWER AVALON MOSCHIP SPEL(if present)
vs Indian IT (TCS INFY HCLTECH WIPRO TECHM). Liquidity filter from ni_common."""
import sys; sys.path.insert(0,'study')
import ni_common as N, pandas as pd, numpy as np
P=N.load(); a=P['a']; idx=a.index
r1=(a.pct_change(fill_method=None)*100).where(lambda x:x.abs()<40); mk=r1.mean(axis=1)
def L(p): return pd.read_csv(p,parse_dates=['date']).set_index('date')['close']
kr=L('data/global/KR_KOSPI.csv').pct_change().mul(100).reindex(idx); tr=L('data/global/TW_TAIEX.csv').pct_change().mul(100).reindex(idx)
ev=((kr<=-4)|(tr<=-4)).fillna(False); evd=idx[ev.values]
F,M=N.fwd(P,hs=(5,20)); 
groups={'EMS/semis':['DIXON','KAYNES','SYRMA','AMBER','CGPOWER','AVALON','MOSCHIP','SPEL','HBLENGINE','DATAPATTNS'],
        'IT':['TCS','INFY','HCLTECH','WIPRO','TECHM','LTIM','PERSISTENT','COFORGE','MPHASIS']}
for g,names in groups.items():
    names=[n for n in names if n in a.columns]
    d0=r1[names].sub(mk,axis=0).loc[evd]
    e5=F[5][1][names].loc[evd]; e20=F[20][1][names].loc[evd]
    for era,s in [('ALL','2002'),('2016+','2016'),('2023+','2023')]:
        x0=d0.loc[s:].stack(); x5=e5.loc[s:].stack(); x20=e20.loc[s:].stack()
        print(g,era,'names',len(names),'n',len(x0),'d0 excess',round(x0.mean(),2),'5d ex',round(x5.mean(),2),'20d ex',round(x20.mean(),2),'20d win',round((x20>0).mean()*100))
