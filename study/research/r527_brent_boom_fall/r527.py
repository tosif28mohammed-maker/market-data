"""r527 (30 Dec 2026 raat, Budhvaar deep) i453: 'Brent ke 1 saal >=+30% boom ke baad PEHLI tez girawat (20 din <=-10%)' -> crude-user share 60 din excess vs Nifty? (30 Dec 2026 jaisa: Brent $85, -4.9% 1 din)
Aarthik kaaran: input-cost girne ka fayda margin me 1-2 timahi baad dikhta; bazaar boom ke baad girawat ko 'abhi pakka nahi' maan kar dheere price karta (underreaction). r507 (chadhte Brent par wapsi) FAIL, r499/r181 = asar usi khidki me.
NIYAM PEHLE LIKHA: trigger din d: max(Brent/Brent[-250]-1, pichhle 63 din) >= +30% AUR Brent 20 din <= -10% AUR pichhle 120 din me koi trigger nahi.
 Basket EW (adj): TYRE (APOLLOTYRE MRF CEATLTD JKTYRE BALKRISIND), PAINT (ASIANPAINT BERGEPAINT KANSAINER), AVIATION (INDIGO SPICEJET), OMC (BPCL HINDPETRO IOC), SAB = sab milake.
 Kharid agle din close, 20/60 din; excess = basket - Nifty - 0.35% kharch (60d par Nifty div 0.3% bhi).
 Control: (a) har din unconditional; (b) 'sirf 20 din <=-10%' (bina boom); (c) shuffle 2000x random din. Dev ..2024-06, holdout baad.
 PASS: SAB 60d dev excess >=+3%, shuffle pct>=0.95, dono era (2003-13, 2014-24) +, holdout +, (b) se behtar. n chhota -> zyada se zyada analysis."""

import numpy as np,pandas as pd,os
U='/home/claude/universe500';R='/home/claude/market-data'
def px(s):
    for b in ('u1000','u2000'):
        f=f'{U}/{b}/daily/{s}.csv.gz'
        if os.path.exists(f):
            d=pd.read_csv(f,parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index();a=d.adj.where(d.adj>0)
            r=a.pct_change(fill_method=None);return r.where(r.abs()<.4)
B={'TYRE':'APOLLOTYRE MRF CEATLTD JKTYRE BALKRISIND GOODYEAR'.split(),'PAINT':'ASIANPAINT BERGEPAINT KANSAINER SHALPAINTS'.split()}
nf=pd.read_csv(f'{R}/data/NIFTY.csv',parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index().close
ix=nf.index[nf.index>='2003-01-01'];nr=nf.pct_change().reindex(ix)
br=pd.read_csv(f'{R}/data/global/CMD_BRENT.csv',parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index().close.reindex(ix,method='ffill')
HO=pd.Timestamp('2024-07-01');H=60;rng=np.random.default_rng(0)
def fwd(r,i): 
    z=r.iloc[i+1:i+1+H];return (1+z.fillna(0)).prod()-1 if len(z)==H else np.nan

B={'TYRE':'APOLLOTYRE MRF CEATLTD JKTYRE BALKRISIND'.split(),'PAINT':'ASIANPAINT BERGEPAINT KANSAINER'.split(),'AVIATION':'INDIGO SPICEJET'.split(),'OMC':'BPCL HINDPETRO IOC'.split()}
B['SAB']=sum(B.values(),[])
boom=(br/br.shift(250)-1).rolling(63,min_periods=1).max()>=.30;fall=br/br.shift(20)-1<=-.10
def evs(trig,gap=120):
    e=[];last=-999
    for i,t in enumerate(trig.values):
        if t and i-last>=gap: e.append(i);last=i
    return e
EA=evs(boom&fall);EB=evs(fall&~boom)
print('trigger din (boom+fall):',[str(ix[i].date()) for i in EA])
for name,syms in B.items():
    RR=pd.DataFrame({s:px(s) for s in syms if px(s) is not None}).reindex(ix);bk=RR.mean(axis=1).fillna(0)
    ex=(bk-nr.fillna(0))
    for HH in (20,60):

        H=HH;exf=pd.Series([fwd(ex,i) for i in range(len(ix))],index=ix)-.0035-(.003 if HH==60 else .001)
        def summ(E,lab):
            v=exf.iloc[E].dropna();dv=v[v.index<HO];hv=v[v.index>=HO]
            e1=dv[dv.index<'2014'];e2=dv[dv.index>='2014']
            return f"{lab}: dev n{len(dv)} {100*dv.mean():+.1f}% jeet {100*(dv>0).mean():.0f}% | era {100*e1.mean():+.1f}(n{len(e1)})/{100*e2.mean():+.1f}(n{len(e2)}) | hold n{len(hv)} {100*hv.mean():+.1f}%", dv
        s,dv=summ(EA,'BOOM+FALL');sb,_=summ(EB,'sirf FALL')
        pool=exf[(exf.index<HO)].dropna().values;q=np.array([rng.choice(pool,len(dv)).mean() for _ in range(2000)]) if len(dv) else np.array([0])
        print(f"{name:8s} h{HH} {s} | uncond {100*pool.mean():+.1f}% shuffle pct {(q<dv.mean()).mean():.2f} || {sb}",flush=True)
        if name=='SAB' and HH==60: print('  har event:',{str(k.date()):round(100*float(x),1) for k,x in exf.iloc[EA].items()})
