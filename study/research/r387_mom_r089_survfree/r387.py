"""r387 (23 Dec 2026 Wed deep): r089 ka HUBAHU niyam survivorship-free panel (survfree, delisted sahit) par.
Pehle likha: har 21 satra, 126d median turnover se top-500 (aaj trade hua), score -> top-30 barabar, kharch 0.5% x naye naam ka hissa.
Score: MOM12-1, 52wH (close se), LOWVOL, MOMxLOWVOL, MOM+52wH, RANDOM; har ek +EW<200DMA cash (cash = 0 return; aur NIFTY roop).
DEV 2005-01..2024-06, HOLD 2024-07..2026-10. PASS (pehle likha): MOM dev excess vs EW-500 t>=2 AUR teeno daur + AUR CAGR r089 ke 41% ka kam se kam aadha."""
import sys,os,numpy as np,pandas as pd
RT='/home/claude/market-data';sys.path.insert(0,RT+'/study/champion')
import surv_panel as SP
R,TV,ON=SP.load();R=R[R.index>='2003-01-01']
bad=[c for c in R if any(k in c for k in ('BEES','ETF','LIQUID','GOLD','NIFTY','SENSEX','SILVER','-RE','CASE')) and c not in ('GOLDIAM','SKYGOLD')]
R=R.drop(columns=bad).clip(-.95,1).astype('float64');TV=TV.reindex(R.index)[R.columns].astype('float64');ON=ON.reindex(R.index)[R.columns]
I=(1+R.fillna(0)).cumprod();X=I.where(ON)
tov=TV.where(ON).rolling(126,min_periods=100).median()
mom=I.shift(21)/I.shift(252)-1
hi=X.rolling(252,min_periods=240).max();p52=I/hi
vol=R.where(ON).rolling(252,min_periods=200).std()
nf=pd.read_csv(RT+'/data/NIFTY.csv',parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index().close
N=nf.reindex(R.index.union(nf.index)).ffill().reindex(R.index)
D=R.index;idx=list(range(D.searchsorted(pd.Timestamp('2004-06-01')),len(D),21))
rng=np.random.default_rng(7)
def z(x): return (x-x.mean())/x.std()
S={'MOM12-1':lambda d,u:mom.loc[d,u],'52wH':lambda d,u:p52.loc[d,u],'LOWVOL':lambda d,u:-vol.loc[d,u],
   'MOMxLOWVOL':lambda d,u:z(mom.loc[d,u])-z(vol.loc[d,u]),'MOM+52wH':lambda d,u:z(mom.loc[d,u])+z(p52.loc[d,u]),'RANDOM':'rand'}
# EW top-500 index (roz) for regime filter
def run(fn,n=30,filt=None):
    out=[];prev=set();ewlvl=[1.]
    for a,b in zip(idx[:-1],idx[1:]):
        d,d2=D[a],D[b];t=tov.loc[d].where(ON.loc[d]).dropna();uni=list(t[t>=1].nlargest(500).index)
        seg=R.iloc[a+1:b+1][uni].fillna(0);g=(1+seg).prod()-1;bench=g.mean()
        nb=N.iloc[b]/N.iloc[a]-1
        inv=1
        if filt:
            ew=(1+R.iloc[max(0,a-260):a+1][uni].fillna(0).mean(axis=1)).cumprod()
            if ew.iloc[-1]<ew.rolling(200).mean().iloc[-1]: inv=0
        if not inv:
            out.append((d,0. if filt=='cash' else nb,bench,nb,0));prev=set();continue
        pick=list(rng.choice(uni,n,replace=False)) if fn=='rand' else list(fn(d,uni).dropna().nlargest(n).index)
        turn=len(set(pick)-prev)/n;out.append((d,g[pick].mean()-turn*.005,bench,nb,1));prev=set(pick)
    return pd.DataFrame(out,columns=['d','p','b','n','inv']).set_index('d')
def st(x):
    if len(x)<6: return None
    y=len(x)*21/252;cg=(1+x.p).prod()**(1/y)-1;cb=(1+x.b).prod()**(1/y)-1;cn=(1+x.n).prod()**(1/y)-1
    eq=(1+x.p).cumprod();dd=(eq/eq.cummax()-1).min();e=x.p-x.b;t=e.mean()/e.std()*len(e)**.5
    return f"CAGR {cg*100:5.1f} EW {cb*100:5.1f} NIFTY {cn*100:5.1f} DD {dd*100:6.1f} beatEW {(e>0).mean()*100:3.0f}% ex/mah {e.mean()*100:+.2f} t {t:+.1f}"
rows=[]
for k,f in S.items():
    for filt in ([None,'cash','nifty'] if k!='RANDOM' else [None]):
        df=run(f,filt=filt);lab=k+('' if not filt else f' +EW<200 {filt}')
        for part,x in (('DEV05-24H1',df['2005':'2024-06']),('2005-12',df['2005':'2012']),('2013-19',df['2013':'2019']),('2020-24H1',df['2020':'2024-06']),('HOLD24H2+',df['2024-07':])):
            s=st(x);print(f"{lab:26s} {part:11s} {s}",flush=True);rows.append((lab,part,s))
        df.to_csv(os.path.dirname(os.path.abspath(__file__))+f"/m_{lab.replace(' ','_').replace('<','lt')}.csv")
pd.DataFrame(rows,columns=['rule','part','stats']).to_csv(os.path.dirname(os.path.abspath(__file__))+'/r387_out.csv',index=False)
