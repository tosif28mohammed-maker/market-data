# r269 (14 Dec 2026) value chain copper -> cable/wire makers. RULE written first:
# signal = COMEX copper 21-day return <= -10% (first day, then 60-day gap). Outcome: EW cable basket (POLYCAB, KEI, FINCABLES, HAVELLS, APARINDS, RRKABEL where data)
# minus Nifty over next 20/60 trading days; also HINDCOPPER. Compare to copper >=+10% signals and to random dates (chance).
import pandas as pd,numpy as np,os
U='/home/claude/u500/u1000/daily/'
C=pd.read_csv('/home/claude/market-data/data/global/CMD_COPPER.csv',parse_dates=['date']).set_index('date').close
N=pd.read_csv('/home/claude/market-data/data/NIFTY.csv',parse_dates=['date']).set_index('date').close
def load(s):
    f=U+s+'.csv.gz'
    if not os.path.exists(f): return None
    d=pd.read_csv(f,parse_dates=['date']).set_index('date'); return d.adj.where(d.adj>0,d.close)
cab={s:load(s) for s in ['POLYCAB','KEI','FINCABLES','HAVELLS','APARINDS','RRKABEL']}; cab={k:v for k,v in cab.items() if v is not None}
P=pd.DataFrame(cab); idx=N.index[N.index>='2005-01-01']; P=P.reindex(idx); r=P.pct_change(fill_method=None); r=r.where(r.abs()<0.4)
bas=(1+r.mean(axis=1).fillna(0)).cumprod(); Nn=N.reindex(idx)
hc=load('HINDCOPPER').reindex(idx).ffill()
c21=(C/C.shift(21)-1).reindex(idx,method='ffill')
lines=[f'basket: {list(cab)}']
def ev(mask,gap=60):
    out=[];last=-999
    for i,t in enumerate(idx):
        if mask.iloc[i] and i-last>=gap: out.append(t);last=i
    return out
rng=np.random.default_rng(2)
for nm,m in [('copper21<=-10%',c21<=-0.10),('copper21>=+10%',c21>=0.10)]:
    E=ev(m.fillna(False))
    for h in (20,60):
        ex=[];hx=[]
        for t in E:
            i=idx.get_loc(t)
            if i+h>=len(idx): continue
            ex.append(bas.iloc[i+h]/bas.iloc[i]-Nn.iloc[i+h]/Nn.iloc[i]); hx.append(hc.iloc[i+h]/hc.iloc[i]-Nn.iloc[i+h]/Nn.iloc[i])
        ex=np.array(ex); allx=(bas.shift(-h)/bas-Nn.shift(-h)/Nn).dropna().values
        sims=[rng.choice(allx,len(ex)).mean() for _ in range(2000)]
        yrs=[t.year for t in E][:len(ex)]
        e1=ex[np.array(yrs)<=2014]; e2=ex[np.array(yrs)>=2015]
        lines.append(f'{nm} H{h}: n{len(ex)} cables-Nifty {ex.mean()*100:+.2f}% pos {(ex>0).mean():.0%} | chance pct {(np.array(sims)<=ex.mean()).mean():.2f} | eras <=14 n{len(e1)} {e1.mean()*100 if len(e1) else float("nan"):+.2f} / 15+ n{len(e2)} {e2.mean()*100 if len(e2) else float("nan"):+.2f} | HINDCOPPER-Nifty {np.nanmean(hx)*100:+.2f}')
    lines.append(f'   dates: {[str(t.date()) for t in E][-8:]}')
lines.append(f'now copper21={c21.dropna().iloc[-1]*100:+.1f}%')
print('\n'.join(lines)); open(os.path.dirname(__file__)+'/r269_out.txt','w').write('\n'.join(lines))
