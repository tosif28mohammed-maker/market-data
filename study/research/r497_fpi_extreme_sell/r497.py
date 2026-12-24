"""r497 (24 Dec 2026, i407) — FPI ka EK DIN ka CHARAM bikri din (jaise 21 Dec 2026 −9,430 cr) → Nifty aage 5/20 din.
Aarthik kaaran: majboor/ek-saath bikri (index rebalance, fund redemption, block exit) daam ko 'jaroorat se zyada' dabaati hai -> baad me waapsi (liquidity premium).
NIYAM PEHLE LIKHA: NSDL equity stock-exchange net (report T = sauda T-1, r348). Z = net / pichhle 250 din std (shift). Event: Z<=-2.5 (charam), dusra roop Z<=-3.5.
 Ek event ke baad 20 din tak naya event nahi (non-overlap). Entry report ke AGLE close par; 5 aur 20 din Nifty return − usi daur ka aam 5/20 din ausat.
 Kharch 0.05%. PASS: farq >0, t>=3 (4 jaanch: 2 roop x 2 khidki), 2016-19/2020-24H1 dono +, shuffle (random din, wahi ginti) 95 pct se upar.
 Scenario: Nifty 200DMA upar/neeche; pichhle 5 din Nifty <=-3% ya nahi; S&P pichhle 5 din <0 ya nahi. Holdout 2024-07+ sirf aakhir me dikhana.
 DII ka data 2016-24 nahi (sirf Nov 2026 se) -> 'DII ne bhar diya' wala hissa jaancha nahi ja sakta."""
import numpy as np,pandas as pd
S='/home/claude/survfree/adj/';R='/home/claude/market-data/data/'
f=pd.read_csv(S+'fpi_daily_nsdl.csv.gz',parse_dates=['DATE']);f=f[(f.ASSET=='Equity')&(f.ROUTE=='Stock Exchange')].groupby('DATE').NET_INR_CR.sum().sort_index()
rd=lambda s:pd.read_csv(R+s+'.csv',parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index().close
N=rd('NIFTY');SP=rd('global/US_SP500');HO=pd.Timestamp('2024-07-01')
D=N.index[(N.index>='2015-06-01')&(N.index<=f.index.max())];x=f.reindex(D).fillna(0)
print('FPI din',len(f),f.index.min().date(),f.index.max().date())
Z=x/x.rolling(250,min_periods=150).std().shift()
Nd=N.reindex(D);dma=(N>N.rolling(200).mean()).reindex(D);p5=(Nd/Nd.shift(5)-1);sp5=(SP/SP.shift(5)-1).reindex(D,method='ffill')
def fwd(h): return (Nd.shift(-1-h)/Nd.shift(-1)-1)*100-0.05
def events(m):
    out=[];last=-99
    for i,(d,v) in enumerate(m.items()):
        if v and i-last>20: out.append(d);last=i
    return pd.DatetimeIndex(out)
rng=np.random.default_rng(7);res=[]
for th in (-2.5,-3.5):
    ev=events((Z<=th)&Z.notna())
    for h in (5,20):
        y=fwd(h);base=y[(y.index>='2016')&(y.index<HO)].mean()
        for nm,(a,b) in {'DEV 2016-24H1':('2016','2024-07'),'2016-19':('2016','2020'),'2020-24H1':('2020','2024-07'),'HOLD':('2024-07','2027')}.items():
            e=[d for d in ev if a<=str(d.date())<b and pd.notna(y.get(d))];v=y[e]-base
            if not len(v): continue
            t=v.mean()/v.std()*np.sqrt(len(v)) if len(v)>2 else np.nan
            line=f'Z<={th} {h:2d}d {nm:14s} n{len(v):3d} farq {v.mean():+.2f}% t {t:+.2f} jeet {(y[e]>0).mean()*100:.0f}%'
            if nm.startswith('DEV'):
                pool=y[(y.index>='2016')&(y.index<HO)].dropna().values;sh=np.array([rng.choice(pool,len(v),replace=False).mean()-base for _ in range(5000)])
                line+=f' | shuffle pct {(sh<v.mean()).mean()*100:.0f}'
                for sn,mk in [('200DMA upar',dma),('200DMA neeche',~dma.astype(bool)),('Nifty 5d<=-3%',p5<=-.03),('Nifty 5d>-3%',p5>-.03),('SP 5d<0',sp5<0),('SP 5d>=0',sp5>=0)]:
                    ee=[d for d in e if bool(mk.get(d))];vv=y[ee]-base
                    if len(vv)>1: line+=f'\n      {sn:14s} n{len(vv):3d} {vv.mean():+.2f}%'
            print(line)
    print('event tareekhein (Z<=%s):'%th,[str(d.date()) for d in ev][:60])
