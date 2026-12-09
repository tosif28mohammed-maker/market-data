"""r231: AI-9AF013 10-15% gold (INR) in Nifty portfolio -> drawdown/CAGR (annual rebalance, Nifty price+1.2% div).
AI-6B8D4A ETF trailing 1y winner ke peeche mat bhago: data/global ETF_* + country indices, har saal Jan top-3 1y winners vs bottom-3 vs all, next 1y.
AI-9AAF93 GSR 5y avg se >20% upar -> silver reversal (silver/gold rel 63/126/252d); AI-74DE01 GSR>=88 -> silver 3-6m."""
import glob,os,numpy as np,pandas as pd
G='/home/claude/market-data/data/'
rd=lambda f:pd.read_csv(f,parse_dates=['date']).set_index('date').close
nif=rd(G+'NIFTY.csv'); gold=rd(G+'global/CMD_GOLD.csv'); silv=rd(G+'global/CMD_SILVER.csv')
inr=pd.read_csv(G+'macro/usdinr_daily.csv',parse_dates=['observation_date']).set_index('observation_date').DEXINUS.apply(pd.to_numeric,errors='coerce')
gi=(gold*inr.reindex(gold.index).ffill()).dropna()
X=pd.concat([nif.rename('n'),gi.rename('g')],axis=1,sort=True).ffill().dropna()
rn=X.n.pct_change().fillna(0)+(1.012**(1/250)-1); rg=X.g.pct_change().fillna(0)
for wg in (0,0.10,0.15,0.20):
    eq=1.0; wn=1-wg; vals=[]; yr=X.index[0].year; a=wn; b=wg
    for d,x,y in zip(X.index,rn,rg):
        if d.year!=yr: a,b=eq*wn,eq*wg; yr=d.year
        a*=1+x; b*=1+y; eq=a+b; vals.append(eq)
    s=pd.Series(vals,index=X.index); Y=len(s)/250
    print(f"AI-9AF013 gold {int(wg*100):2d}%: CAGR {(s.iloc[-1]**(1/Y)-1)*100:.2f}% maxDD {(s/s.cummax()-1).min()*100:.1f}% worst-yr {s.resample('YE').last().pct_change().min()*100:.1f}%")
# ETF chase
fs=[f for f in glob.glob(G+'global/*.csv') if os.path.basename(f).split('_')[0] in ('ETF','EU','JP','HK','KR','SG','TW','CN','US','IN')]
px={}
for f in fs:
    nm=os.path.basename(f)[:-4]
    if nm.startswith('US_') and nm not in ('US_SP500','US_NASDAQ','US_DOW','US_RUSSELL2000','US_SOX'): continue
    if nm.startswith(('HK_ALI','HK_TEN','JP_NIP','JP_SOF','JP_SON','JP_TOY')): continue
    try: s=rd(f)
    except Exception: continue
    px[nm]=s
Pm=pd.DataFrame(px).sort_index().resample('YE').last()
r=Pm.pct_change()*100; rows=[]
for i in range(1,len(r)-1):
    prev=r.iloc[i].dropna(); nxt=r.iloc[i+1]
    ok=prev.index[nxt[prev.index].notna()]
    if len(ok)<12: continue
    pv=prev[ok].sort_values(); rows.append(dict(y=r.index[i+1].year,top=nxt[pv.index[-3:]].mean(),bottom=nxt[pv.index[:3]].mean(),all=nxt[ok].mean(),hot=(pv.iloc[-3:]>=50).sum()))
E=pd.DataFrame(rows); print(f"AI-6B8D4A {len(E)} saal ({len(Pm.columns)} indices/ETFs): next-yr top3 winners {E.top.mean():+.1f}% | bottom3 {E.bottom.mean():+.1f}% | all {E['all'].mean():+.1f}% | top3<all in {(E.top<E['all']).sum()}/{len(E)}")
# GSR
df=pd.concat([gold.rename('g'),silv.rename('s')],axis=1,sort=True).dropna(); df=df[(df.s>0)]; df['gsr']=df.g/df.s; rel=df.s/df.g
avg5=df.gsr.rolling(1250).mean()
def thin(mask,gap):
    idx=np.flatnonzero(mask.values); keep=[];last=-10**9
    for i in idx:
        if i-last>=gap: keep.append(i); last=i
    m=pd.Series(False,index=mask.index); m.iloc[keep]=True; return m
for lab,mask in (('AI-9AAF93 GSR >20% above 5y avg',df.gsr>=avg5*1.2),('AI-74DE01 GSR>=88',df.gsr>=88)):
    m=thin(mask&~mask.shift(1,fill_value=False),126); out=[]
    for H in (63,126,252):
        f=(rel.shift(-H)/rel-1)*100; out.append(f"{H}d {f[m].mean():+.1f} (up {(f[m]>0).mean()*100:.0f}%)")
    print(f"{lab}: n{int(m.sum())} dates {[str(d.date()) for d in m[m].index]} | "+' | '.join(out))
