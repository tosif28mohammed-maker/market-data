"""r228 metals/macro batch (gold/silver USD 2000-26, DXY, US10y, USDINR, India CPI, Sensex 1997-26).
A AI-04A5C5 GSR >= 85 (fresh cross) -> silver/gold relative 63/126/252d; vs all days.
B AI-73BA6A DXY 22-month (460d) high + US10y >= 4.5 -> gold 63/126/252d vs all days.
C AI-11F618 gold as inflation hedge: rolling 5y & 10y gold INR real return vs India CPI; correlation of 5y gold INR CAGR with 5y CPI CAGR; % periods gold real <0.
D AI-D4E7A1 silver lump-sum vs 6-month DCA (6 monthly tranches) -> 2y later value ratio, all monthly starts.
E AI-85A399 Graham: Sensex rolling 5y windows -- max drawdown and max rise from bottom distribution."""
import numpy as np,pandas as pd
G='/home/claude/market-data/data/'
rd=lambda f:pd.read_csv(G+f,parse_dates=['date']).set_index('date').close
gold=rd('global/CMD_GOLD.csv'); silv=rd('global/CMD_SILVER.csv'); dxy=rd('global/FX_DOLLAR_INDEX.csv'); sx=rd('global/IN_SENSEX.csv')
us10=pd.read_csv(G+'macro/us_10y_pct.csv',parse_dates=['observation_date']).set_index('observation_date').DGS10.apply(pd.to_numeric,errors='coerce')
inr=pd.read_csv(G+'macro/usdinr_daily.csv',parse_dates=['observation_date']).set_index('observation_date').DEXINUS.apply(pd.to_numeric,errors='coerce')
cpi=pd.read_csv(G+'macro/india_cpi_index.csv',parse_dates=['observation_date']).set_index('observation_date').iloc[:,0]
df=pd.concat([gold.rename('g'),silv.rename('s')],axis=1,sort=True).dropna(); df=df[(df.g>0)&(df.s>0)]
df['gsr']=df.g/df.s; rel=df.s/df.g
def fwdstats(mask,ser,lab):
    out=[]
    for H in (63,126,252):
        f=(ser.shift(-H)/ser-1)*100
        out.append(f"{H}d ev {f[mask].mean():+.1f} (up {(f[mask]>0).mean()*100:.0f}%, n{int(mask.sum())}) vs all {f.mean():+.1f}")
    print(lab,' | '.join(out))
ev=(df.gsr>=85)&(df.gsr.shift(1)<85)
idx=np.flatnonzero(ev.values); keep=[];last=-999
for i in idx:
    if i-last>=126: keep.append(i); last=i
m=pd.Series(False,index=df.index); m.iloc[keep]=True
print('A GSR>=85 episodes:',[str(d.date()) for d in df.index[keep]])
fwdstats(m,rel,'A silver/gold rel')
fwdstats(df.gsr>=85,rel,'A any day GSR>=85 rel')
b=pd.concat([gold.rename('g'),dxy.rename('d'),us10.rename('y')],axis=1,sort=True).ffill().dropna()
bm=(b.d>=b.d.rolling(460).max())&(b.y>=4.5)
bm2=(b.d>=b.d.rolling(460).max())
idx=np.flatnonzero(bm2.values); keep=[];last=-999
for i in idx:
    if i-last>=63: keep.append(i); last=i
m2=pd.Series(False,index=b.index); m2.iloc[keep]=True
print('B DXY 22m high days',int(bm2.sum()),'episodes',len(keep),'| with US10y>=4.5 days',int(bm.sum()))
fwdstats(m2,b.g,'B gold after DXY 22m high (episodes)')
fwdstats(bm,b.g,'B gold DXY22mH & US10y>=4.5 (days)')
# C
gi=(gold*inr.reindex(gold.index).ffill()).dropna().resample('ME').last(); cp=cpi.resample('ME').last().ffill()
x=pd.concat([gi.rename('g'),cp.rename('c')],axis=1).dropna()
for Y in (5,10):
    gr=(x.g/x.g.shift(12*Y))**(1/Y)-1; cr=(x.c/x.c.shift(12*Y))**(1/Y)-1; real=gr-cr
    z=pd.concat([gr,cr,real],axis=1).dropna()
    print(f"C gold INR {Y}y rolling: n{len(z)} real CAGR avg {z.iloc[:,2].mean()*100:.1f}% min {z.iloc[:,2].min()*100:.1f}% | real<0 in {(z.iloc[:,2]<0).mean()*100:.0f}% | corr(gold CAGR, CPI CAGR) {z.iloc[:,0].corr(z.iloc[:,1]):.2f}")
# D
sm=silv.resample('ME').last().dropna(); res=[]
for i in range(len(sm)-30):
    p=sm.iloc[i:i+6].values; end=sm.iloc[i+24]
    lump=end/sm.iloc[i]; dca=np.mean(end/p)
    res.append(lump/dca-1)
res=np.array(res); print(f"D silver lump vs 6m DCA (2y value): lump better {np.mean(res>0)*100:.0f}% of starts, avg diff {res.mean()*100:+.1f}%, worst {res.min()*100:.0f}% best {res.max()*100:.0f}%")
# E
sw=sx.resample('W-FRI').last().dropna(); W=260; mdd=[];mup=[]
for i in range(0,len(sw)-W,4):
    s=sw.iloc[i:i+W]; mdd.append((s/s.cummax()-1).min()); mup.append((s/s.cummin()-1).max())
mdd=np.array(mdd); mup=np.array(mup)
print(f"E Sensex 5y windows n{len(mdd)}: maxDD median {np.median(mdd)*100:.0f}% (>=33% in {(mdd<=-0.33).mean()*100:.0f}%), max rise from bottom median {np.median(mup)*100:.0f}% (>=50% in {(mup>=0.5).mean()*100:.0f}%)")
