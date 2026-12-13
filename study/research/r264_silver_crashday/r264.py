"""r264: Silver crash day (US close-to-close <= -6%, like 10 Dec 2026 -8.2%) -> silver next 1/5/20/60 days; HINDZINC next India day+20d.
RULE WRITTEN BEFORE RESULTS: event silver ret<=-6%, cooldown 10 trading days, 2000+. Forward from event close.
Chance: 3000 random sets of silver days (same n), two-sided p. Eras <=2012 / >=2013. Scenarios: prior 60d silver
run-up >= +20% (froth) vs not; gold same day <=-3% vs not; DXY up that day vs not. Also threshold -5% and -7%.
Trade check (paper idea only): buy silver at event close, exit 20d; and 'wait 5 days then buy'. Cost ignored for ETF (~0.1%)."""
import pandas as pd,numpy as np
G='data/global/'
def g(f): d=pd.read_csv(G+f+'.csv',parse_dates=['date']).set_index('date'); return d['adj'].where(d['adj']>0,d['close'])
s=g('CMD_SILVER').dropna(); s=s[s.index>='2000-01-01']; gold=g('CMD_GOLD').reindex(s.index).ffill(); dxy=g('FX_DOLLAR_INDEX').reindex(s.index).ffill()
r=s.pct_change(); rg=gold.pct_change(); rd=dxy.pct_change()
fwd={h:(s.shift(-h)/s-1)*100 for h in [1,5,20,60]}
pre60=(s/s.shift(60)-1)*100
rng=np.random.default_rng(264)
def ev(th):
    out=[];last=-99
    for i,(d,v) in enumerate(r.items()):
        if v<=th and i-last>=10 and i+60<len(s): out.append(d); last=i
    return out
for th in [-0.05,-0.06,-0.07]:
    E=ev(th); print(f'\n=== silver <= {th*100:.0f}%: n{len(E)}')
    for h in [1,5,20,60]:
        x=fwd[h].loc[E]; base=fwd[h].dropna()
        sims=np.array([base.sample(len(E),random_state=int(rng.integers(1e9))).mean() for _ in range(3000)])
        p=(np.abs(sims-sims.mean())>=abs(x.mean()-sims.mean())).mean()
        print(f'  {h:>2}d: mean {x.mean():+.2f} med {x.median():+.2f} up {(x>0).mean()*100:.0f}% | chance {base.mean():+.2f} up {(base>0).mean()*100:.0f}% p {p:.3f}')
    D=pd.DataFrame({'f1':fwd[1].loc[E],'f5':fwd[5].loc[E],'f20':fwd[20].loc[E],'f60':fwd[60].loc[E],'pre60':pre60.loc[E],'gold':rg.loc[E]*100,'dxy':rd.loc[E]*100})
    D['era']=np.where(D.index.year<=2012,'<=2012','>=2013')
    print(D.groupby('era')[['f5','f20','f60']].agg(['mean','count']).round(2).to_string())
    D['froth']=D.pre60>=20; D['goldcrash']=D.gold<=-3; D['dxyup']=D.dxy>0
    for c in ['froth','goldcrash','dxyup']:
        print(f' scenario {c}:'); print(D.groupby(c)[['f5','f20','f60']].agg(['mean','count']).round(2).to_string())
    # wait-5 then buy
    w=(s.shift(-25)/s.shift(-5)-1).loc[E]*100; print(f'  wait5→hold20: {w.mean():+.2f} up {(w>0).mean()*100:.0f}% (chance 20d {fwd[20].mean():+.2f})')
    if th==-0.06: D.round(2).to_csv('study/research/r264_silver_crashday/events_6pct.csv'); print(D.round(1).tail(12).to_string())
# India: HINDZINC & SILVERBEES on next India day after silver<=-6% (US date d)
import gzip
hz=pd.read_csv('/home/claude/u500/u1000/daily/HINDZINC.csv.gz',parse_dates=['date']).set_index('date'); hz=hz['adj'].where(hz['adj']>0,hz['close'])
sx=g('IN_SENSEX'); ix=hz.index.intersection(sx.index); hz=hz.loc[ix]; sx=sx.loc[ix]
E=ev(-0.06); rows=[]
for d in E:
    i0=ix.searchsorted(d,side='right')-1; r1=i0+1
    if r1+20>=len(ix) or ix[i0]<pd.Timestamp('2003-01-01'): continue
    re=(hz.iloc[r1]/hz.iloc[i0]-sx.iloc[r1]/sx.iloc[i0])*100; d20=(hz.iloc[r1+20]/hz.iloc[r1]-sx.iloc[r1+20]/sx.iloc[r1])*100
    rows.append((d,re,d20))
H=pd.DataFrame(rows,columns=['us','react','d20'])
allr=(hz.pct_change()-sx.pct_change()).dropna()*100; all20=(hz.shift(-20)/hz-sx.shift(-20)/sx).dropna()*100
print(f'\nHINDZINC vs Sensex after silver<=-6% (n{len(H)}): next India day {H.react.mean():+.2f} (down {(H.react<0).mean()*100:.0f}%; any day {allr.mean():+.2f}), then 20d {H.d20.mean():+.2f} (any {all20.mean():+.2f}); era>=2013 react {H[H.us.dt.year>=2013].react.mean():+.2f} n{(H.us.dt.year>=2013).sum()}')
