"""r507 (26 Dec 2026) i391 'Brent ki badi teji ke baad crude-user (tyre/paint) share bazaar se peeche -> 60 din wapsi?' — NIYAM PEHLE LIKHA.
Aarthik kaaran: input-cost jhatka margin par 1-2 timahi lag se aata, company daam badha deti; bazaar jhatke ko aage tak kheench deta (overreaction) -> wapsi.
Basket: TYRE (APOLLOTYRE MRF CEATLTD JKTYRE BALKRISIND GOODYEAR), PAINT (ASIANPAINT BERGEPAINT KANSAINER SHALPAINTS). EW, adj bhaav.
Trigger (roz jaancho, sirf us din tak ka data): Brent 63 din >= +20% AUR basket 63 din return - Nifty 63 din <= -8%.
Kharid agle din close, 60 kaarobari din rakho, excess = basket - Nifty - 0.3% (Nifty div kami) - 0.35% kharch. Event ke baad 60 din tak naya event nahi (non-overlap).
Tulna: (a) same basket har din (unconditional 60d excess); (b) shuffle: utne hi random din 2000x. Dev ..2024-06, holdout 2024-07+.
PASS: dev excess >= +3% aur t>=3 (ya pctile>=0.99), dono era (2003-13, 2014-24) +, holdout +; per-share bhi zyadatar +."""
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
def study(name,syms):
    RR=pd.DataFrame({s:px(s) for s in syms}).reindex(ix);bk=RR.mean(axis=1).fillna(0)
    c63=lambda r:(1+r.fillna(0)).rolling(63).apply(np.prod,raw=True)-1
    trig=(br/br.shift(63)-1>=.20)&(c63(bk)-c63(nr)<=-.08)
    ex=(bk-nr.fillna(0));exf=pd.Series([fwd(ex,i) for i in range(len(ix))],index=ix)-.003-.0035
    ev=[];last=-999
    for i,(d,t) in enumerate(trig.items()):
        if t and i-last>=H and not np.isnan(exf.iloc[i]): ev.append(i);last=i
    E=exf.iloc[ev];print(f'\n== {name}: events {len(E)}  dates',[str(d.date()) for d in E.index])
    for nm,m in [('dev',E.index<HO),('hold',E.index>=HO),('2003-13',E.index<'2014-01-01'),('2014-24/6',(E.index>='2014-01-01')&(E.index<HO))]:
        e=E[m]*100
        if len(e): print(f' {nm}: n{len(e)} avg {e.mean():+.2f}% median {e.median():+.2f} jeet {(e>0).mean()*100:.0f}% t {e.mean()/e.std()*len(e)**.5 if len(e)>1 and e.std()>0 else 0:.2f}')
    base=exf[exf.index<HO].dropna()*100;print(f' unconditional dev 60d excess avg {base.mean():+.2f}%')
    d=E[E.index<HO]*100
    if len(d):
        pl=np.array([base.sample(len(d),random_state=int(k)).mean() for k in rng.integers(0,1e9,2000)]);print(f' chance pctile {(pl<d.mean()).mean():.3f}')
    # per share
    out=[]
    for s in syms:
        r=RR[s];x=pd.Series([fwd(r-nr.fillna(0),i) for i in ev],index=E.index)-.003-.0035;x=x.dropna()*100
        out.append(f'{s}:{x.mean():+.1f}(n{len(x)})')
    print(' per share:',' '.join(out))
    # scenario: winners vs losers circumstances
    df=pd.DataFrame({'ex':E*100,'brent63':(br/br.shift(63)-1).iloc[ev].values*100,'lag63':(c63(bk)-c63(nr)).iloc[ev].values*100,
                     'nifty_vs200':(nf/nf.rolling(200).mean()-1).reindex(ix).iloc[ev].values*100,'brent_next20':[(br.iloc[min(i+20,len(br)-1)]/br.iloc[i]-1)*100 for i in ev]},index=E.index)
    print(df.round(1).to_string())
    return E
A=study('TYRE',B['TYRE']);P=study('PAINT',B['PAINT']);C=study('TYRE+PAINT',B['TYRE']+B['PAINT'])
