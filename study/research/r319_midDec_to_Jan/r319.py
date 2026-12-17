# r319 (17 Dec 2026) - gold/silver: mid-December weakness -> end-January?
# RULE (written before running): entry = last close on/before 16 Dec each year; exit = last close on/before 31 Jan next year (~31 trading days).
# Split: (a) metal fell >=2% from 30 Nov close to 16 Dec ("weak Dec") vs not; (b) DXY up vs down in same window.
# Chance = all 31-day forward returns in that era (same series). Eras 2000-14 / 2015-26. Series USD, INR (x USDINR), KWD (x USDKWD).
import pandas as pd, numpy as np
R='/home/claude/market-data'
def g(f): return pd.read_csv(f'{R}/data/global/{f}.csv',parse_dates=['date']).set_index('date').close.astype(float)
gold,silv,dxy=g('CMD_GOLD'),g('CMD_SILVER'),g('FX_DOLLAR_INDEX')
inr,kwd=g('FX_USDINR'),g('FX_USDKWD')
ser={}
for n,s in [('GOLD',gold),('SILVER',silv)]:
    ser[n+'_USD']=s
    ser[n+'_INR']=(s*inr.reindex(s.index).ffill()).dropna()
    ser[n+'_KWD']=(s*kwd.reindex(s.index).ffill()).dropna()
def last(s,d):
    x=s[:d]; return x.iloc[-1] if len(x) else np.nan
out=[]
for name,s in ser.items():
    fwd=(s.shift(-31)/s-1)*100
    for y in range(s.index[0].year,2026):
        a,b,c=last(s,f'{y}-11-30'),last(s,f'{y}-12-16'),last(s,f'{y+1}-01-31')
        if np.isnan(a) or np.isnan(c) or s.index[0]>pd.Timestamp(f'{y}-11-25'): continue
        dd=(last(dxy,f'{y}-12-16')/last(dxy,f'{y}-11-30')-1)*100
        out.append(dict(series=name,year=y,dec=(b/a-1)*100,ret=(c/b-1)*100,dxy=dd,era='2000-14' if y<=2014 else '2015-26'))
    for era,(lo,hi) in {'2000-14':('2000','2014'),'2015-26':('2015','2026')}.items():
        out.append(dict(series=name,year='CHANCE',era=era,ret=fwd[lo:hi].mean()))
T=pd.DataFrame(out); T.to_csv(f'{R}/study/research/r319_midDec_to_Jan/r319_rows.csv',index=False)
Y=T[T.year!='CHANCE']; C=T[T.year=='CHANCE'].set_index(['series','era']).ret
for (sname,era),grp in Y.groupby(['series','era']):
    ch=C[(sname,era)]
    for lab,m in [('all',grp.dec>-1e9),('weakDec(<=-2%)',grp.dec<=-2),('notWeak',grp.dec>-2),('weakDec&DXYup',(grp.dec<=-2)&(grp.dxy>0))]:
        x=grp[m].ret
        if len(x)==0: continue
        print(f'{sname:11s} {era} {lab:15s} n{len(x):2d} avg {x.mean():+5.1f} up {100*(x>0).mean():3.0f}% chance {ch:+4.1f}  yrs {list(grp[m].year) if lab.startswith("weakDec") else ""}')
# 2026 status
for n in ['GOLD_USD','SILVER_USD']:
    s=ser[n]; print('2026', n, 'Nov30->Dec16 %.1f%%'%((last(s,'2026-12-16')/last(s,'2026-11-30')-1)*100), 'DXY %.1f%%'%((last(dxy,'2026-12-16')/last(dxy,'2026-11-30')-1)*100))
