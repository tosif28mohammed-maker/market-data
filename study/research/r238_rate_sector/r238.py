"""r238: A AI-97A79B RBI hike cycle (last repo change = hike) -> rate-sensitive (Credit Services, Mortgage Finance, Auto Manufacturers, Auto Parts, Real Estate) EW vs u500 EW, monthly relative return; cut cycle compare.
B AI-2E42ED F&O stocks: breakout (20d high close) vs reversal (20d low close then next day up) -> 10/20d excess; survivorship-free F&O futures panel 2010-26.
C AI-98FF00 sector EW (info.csv sector) 200DMA ke paas (<=3%) panic (5d <= -6%) then 4 higher closes -> pullback (first down day) buy -> 20/60d sector rel vs EW."""
import sys,glob,numpy as np,pandas as pd
sys.path.insert(0,'/home/claude/market-data/study'); import ni_common as N
P=N.load(); a=P['a']; r1=a.pct_change(fill_method=None); r1=r1.where(r1.abs()<0.5); mkt=r1.mean(axis=1)
info=pd.read_csv('/home/claude/market-data/data/fund/info.csv').set_index('symbol')
ind=info.industry.reindex(a.columns); sec=info.sector.reindex(a.columns)
rs=ind.isin(['Credit Services','Mortgage Finance','Auto Manufacturers','Auto Parts'])|sec.eq('Real Estate')
rsr=r1.loc[:,rs.values].mean(axis=1)
rep=pd.read_csv('/home/claude/market-data/data/macro/rbi_repo_changes.csv',parse_dates=['date']).set_index('date').chg
last=rep.reindex(a.index,method='ffill')
rel=(rsr-mkt).fillna(0)
mrel=(1+rel).resample('ME').prod()-1; lm=last.resample('ME').last()
for lab,mask in (('hike cycle',lm>0),('cut cycle',lm<0)):
    x=mrel[mask]*100; print(f"A rate-sensitive vs EW monthly, {lab}: {x.mean():+.2f}%/month (pos {(x>0).mean()*100:.0f}%, n{len(x)}) | by era "+' '.join(f"{a_}-{b_}:{x[(x.index.year>=a_)&(x.index.year<=b_)].mean():+.2f}" for a_,b_ in ((2003,2012),(2013,2020),(2021,2026))))
# first 6 months after first hike of a cycle
starts=[d for d,c in rep.items() if c>0 and (rep[:d].iloc[:-1].tail(1).values<=0).all()]
out=[]
for d in starts:
    i=a.index.searchsorted(d)
    if i+126<len(a): out.append((d.date(),round(((1+rel.iloc[i:i+126]).prod()-1)*100,1)))
print('A first hike of cycle -> 6m rate-sensitive rel %:',out)
# B
F=pd.concat([pd.read_csv(f,usecols=['date','symbol','fut_close']) for f in sorted(glob.glob('/home/claude/nh/fo/*.csv.gz'))]); F['date']=pd.to_datetime(F.date)
PX=F[~F.symbol.str.contains('NIFTY')].pivot_table(index='date',columns='symbol',values='fut_close',aggfunc='last').sort_index()
rr=PX.pct_change(fill_method=None); rr=rr.where((rr.abs()<=0.25)|rr.isna(),0.0); I=(1+rr.fillna(0)).cumprod().where(PX.notna())
em=rr.mean(axis=1); EI=(1+em.fillna(0)).cumprod()
def ex(H): return (I.shift(-H)/I-1).sub(EI.shift(-H)/EI-1,axis=0)*100-0.1
bo=(I>=I.rolling(20).max().shift(1).mul(1.0))&(I.shift(1)<I.rolling(20).max().shift(2))
lo20=I<=I.rolling(20).min().shift(1); rev=lo20.shift(1,fill_value=False)&(I>I.shift(1))
for H in (10,20):
    e=ex(H); print(f"B F&O {H}d excess: breakout {e[bo].stack().mean():+.2f} (n{int(bo.sum().sum())}) | reversal {e[rev].stack().mean():+.2f} (n{int(rev.sum().sum())}) | all {e.stack().mean():+.2f}")
# C
SI={}
for s,cols in sec.dropna().groupby(sec.dropna()).groups.items():
    if len(cols)>=8: SI[s]=(1+r1[list(cols)].mean(axis=1).fillna(0)).cumprod()
S=pd.DataFrame(SI); M=(1+mkt.fillna(0)).cumprod(); s200=S.rolling(200).mean()
near=(S/s200-1).abs()<=0.03; panic=(S/S.shift(5)-1<=-0.06)
up4=(S.diff()>0).rolling(4).sum()==4
res=[]
for col in S.columns:
    s=S[col]; i=250
    while i<len(s)-61:
        if near[col].iloc[i] and panic[col].iloc[i]:
            j=i+1; found=None
            while j<i+15 and j<len(s)-61:
                if up4[col].iloc[j]:
                    k=j+1
                    while k<j+10 and s.iloc[k]>=s.iloc[k-1]: k+=1
                    found=k; break
                j+=1
            if found:
                for H in (20,60):
                    res.append((col,s.index[found].year,H,((s.iloc[found+H]/s.iloc[found])/(M.iloc[found+H]/M.iloc[found])-1)*100))
                i=found+20; continue
        i+=1
C=pd.DataFrame(res,columns=['sec','y','H','rel'])
print('C sector 200DMA panic->4 up->pullback buy:',C.groupby('H').rel.agg(['count','mean',lambda x:(x>0).mean()*100]).round(2).to_string())
