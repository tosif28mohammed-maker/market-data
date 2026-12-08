"""r189 (8 Dec 2026) expert claim AI-87B2C5 (old speculation book via Groq test_queue): after a major break, a recovery
rally that fails below the prior peak = bear market confirmed -> exit longs.
RULE before results: Sensex (1997+) and Nifty (2007+). Break = close <= 0.85 x running peak P. Then low L.
Rally = close >= L x 1.08 (still < P). Failure = after rally top R (<P), close <= R x 0.94 before making a new high above P.
Signal on failure day (once per break). Measure fwd 60/120/250d vs baseline + shuffle; also 'what was missed':
max further fall vs further rise. Exit-and-wait cost: return if re-entry only after close > P vs holding."""
import pandas as pd, numpy as np
def L(p): return pd.read_csv(p,parse_dates=['date']).set_index('date')['close'].dropna()
rng=np.random.default_rng(5)
for name,s in [('SENSEX',L('data/global/IN_SENSEX.csv')),('NIFTY',L('data/NIFTY.csv')),('SP500',L('data/global/US_SP500.csv').loc['1990':])]:
    v=s.values; idx=s.index; sig=[]; P=v[0]; state=0
    for i in range(1,len(v)):
        x=v[i]
        if state==0:
            if x>P: P=x
            elif x<=0.85*P: state=1; Lo=x
        elif state==1:
            Lo=min(Lo,x)
            if x>=P: state=0; P=x
            elif x>=Lo*1.08: state=2; R=x
        elif state==2:
            if x>=P: state=0; P=x
            else:
                R=max(R,x)
                if x<=R*0.94: sig.append(i); state=3
        elif state==3:
            if x>=P: state=0; P=x
    f={h:(s.shift(-h)/s-1)*100 for h in (60,120,250)}
    rows=[dict(date=idx[i].date(),**{f'f{h}':round(f[h].iloc[i],1) for h in f},mdd=round((s.iloc[i:i+251].min()/v[i]-1)*100,1)) for i in sig]
    R_=pd.DataFrame(rows); print(name); print(R_.to_string())
    for h in (60,120,250):
        b=f[h].dropna(); o=R_[f'f{h}'].dropna()
        if len(o)<2: continue
        sims=np.array([rng.choice(b.values,len(o)).mean() for _ in range(5000)])
        print(f'  f{h}: signal {o.mean():.1f} down {int((o<0).sum())}/{len(o)} | base {b.mean():.1f} | p(lower) {(sims<=o.mean()).mean():.3f}')
