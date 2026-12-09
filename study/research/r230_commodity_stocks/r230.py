"""r230 commodity -> linked stocks (u500 adj; excess vs Nifty).
AI-3FDD68 copper sharp correction (-8% in 5d) -> cables (POLYCAB, KEI, FINCABLES, HAVELLS) 20d avoid? ; AI-9C84F4 copper at 250d high/surge +10%/20d -> cables margin risk.
AI-52BAB2 gold below 200DMA downtrend -> gold-loan NBFCs (MUTHOOTFIN, MANAPPURAM) avoid; AI-739416 gold strong bull (+15%/6m) -> NBFC vs jewellers (TITAN, KALYANKJIL, SENCO, PNGJL... jo mile); AI-FE0D44 gold 1-day drop >=1.5% after rally -> Muthoot next 1-5d.
AI-6A9E5C Brent>85 & USDINR at 250d high -> Nifty 'aggressive long'? 60d."""
import sys,numpy as np,pandas as pd
sys.path.insert(0,'/home/claude/market-data/study'); import ni_common as N
P=N.load(); A=P['a']
G='/home/claude/market-data/data/'
rd=lambda f:pd.read_csv(G+f,parse_dates=['date']).set_index('date').close
cu=rd('global/CMD_COPPER.csv'); gold=rd('global/CMD_GOLD.csv'); br=rd('global/CMD_BRENT.csv'); nif=rd('NIFTY.csv')
inr=pd.read_csv(G+'macro/usdinr_daily.csv',parse_dates=['observation_date']).set_index('observation_date').DEXINUS.apply(pd.to_numeric,errors='coerce')
def basket(syms):
    s=[x for x in syms if x in A.columns]; r=A[s].pct_change(fill_method=None).mean(axis=1); return (1+r.fillna(0)).cumprod(),s
nifr=nif.reindex(A.index).ffill()
def thin(mask,gap):
    idx=np.flatnonzero(mask.values); keep=[];last=-10**9
    for i in idx:
        if i-last>=gap: keep.append(i); last=i
    m=pd.Series(False,index=mask.index); m.iloc[keep]=True; return m
def ev(bk,mask,lab,hs=(5,20,60)):
    mask=thin(mask.reindex(bk.index).fillna(False).astype(bool),max(hs)); out=[]
    for H in hs:
        ex=(bk.shift(-H)/bk-1-(nifr.shift(-H)/nifr-1))*100
        out.append(f"{H}d ex {ex[mask].mean():+.2f} (pos {(ex[mask]>0).mean()*100:.0f}%) vs all {ex.mean():+.2f}")
    print(f"{lab:48s} n{int(mask.sum()):3d} | "+' | '.join(out))
cab,s1=basket(['POLYCAB','KEI','FINCABLES','HAVELLS','RRKABEL']); print('cables',s1)
cur=cu.reindex(A.index).ffill()
ev(cab,(cur/cur.shift(5)-1<=-0.08),'AI-3FDD68 copper -8%/5d -> cables')
ev(cab,(cur/cur.shift(20)-1>=0.10)&(cur>=cur.rolling(250).max()),'AI-9C84F4 copper +10%/20d at 250d high -> cables')
nb,s2=basket(['MUTHOOTFIN','MANAPPURAM','IIFL']); print('gold NBFC',s2)
jw,s3=basket(['TITAN','KALYANKJIL','SENCO','PNGJL','THANGAMAYL','RAJESHEXPO']); print('jewellers',s3)
gr=gold.reindex(A.index).ffill(); g200=gr.rolling(200).mean()
ev(nb,(gr<g200)&(gr.shift(1)>=g200.shift(1)),'AI-52BAB2 gold breaks below 200DMA -> gold NBFC')
ev(nb,(gr>g200)&(gr.shift(1)<=g200.shift(1)),'  control gold crosses above 200DMA -> gold NBFC')
bull=(gr/gr.shift(126)-1>=0.15)
rel=nb/jw
ms=pd.Series(A.index.to_period('M'),index=A.index); fm=(ms!=ms.shift(1))
for lab,m in (('gold bull months',bull&fm),('other months',(~bull)&fm)):
    f=(rel.shift(-21)/rel-1)*100; print(f"AI-739416 NBFC vs jewellers next month, {lab}: {f[m].mean():+.2f} (pos {(f[m]>0).mean()*100:.0f}%, n{int(m.sum())})")
g1=gr.pct_change(); mu=nb
ev(mu,(g1<=-0.015)&(gr/gr.shift(60)-1>=0.08),'AI-FE0D44 gold -1.5% day after +8%/60d -> NBFC',(1,5,20))
ir=inr.reindex(A.index).ffill(); brr=br.reindex(A.index).ffill()
X=(brr>85)&(ir>=ir.rolling(250).max())
f60=(nifr.shift(-60)/nifr-1)*100; m=thin(X.fillna(False),60)
print(f"AI-6A9E5C Brent>85 & USDINR 250d high -> Nifty 60d {f60[m].mean():+.2f} (up {(f60[m]>0).mean()*100:.0f}%, n{int(m.sum())}) vs all {f60.mean():+.2f}")
