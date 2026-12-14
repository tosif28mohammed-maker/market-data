# r268 (14 Dec 2026) idea i313: after a silver crash night (COMEX silver <= -6% on US day t), Indian metal stocks on next India day:
# is the damage all in the 9:15 gap, or does it continue open->close / next 1-5 days? RULE written first:
# if open->close mean (after costs ~0.1% intraday) is not < -0.3% with hit >=60% in both eras -> nothing to do intraday (short-after-open FAIL).
import pandas as pd, numpy as np, os
U='/home/claude/u500/u1000/daily/'
S=pd.read_csv('/home/claude/market-data/data/global/CMD_SILVER.csv',parse_dates=['date']).set_index('date').close
sr=S.pct_change(); sr=sr[sr.abs()<0.4]
lines=[]
allrows=[]
for sym in ['HINDZINC','VEDL','HINDALCO','NATIONALUM','HINDCOPPER']:
    f=U+sym+'.csv.gz'
    if not os.path.exists(f): continue
    d=pd.read_csv(f,parse_dates=['date']).set_index('date')
    k=(d.adj/d.close).where(d.adj>0,1.0); o=d.open*k; c=d.close*k
    d2=pd.DataFrame({'gap':o/c.shift(1)-1,'oc':c/o-1,'n5':c.shift(-5)/c-1}).dropna()
    d2=d2[(d2.gap.abs()<0.3)&(d2.oc.abs()<0.3)]
    for t in sr[sr<=-0.06].index:
        nxt=d2.index[d2.index>t]
        if len(nxt)==0: continue
        tt=nxt[0]
        if (tt-t).days>4: continue
        allrows.append(dict(sym=sym,us=t,ind=tt,sret=sr[t],**d2.loc[tt].to_dict()))
    base=d2[d2.index>='2005-01-01']
    lines.append(f'{sym} all days: gap {base.gap.mean()*100:+.2f} oc {base.oc.mean()*100:+.2f}')
A=pd.DataFrame(allrows); A.to_csv(os.path.dirname(__file__)+'/r268_events.csv',index=False)
for sym,g in A.groupby('sym'):
    lines.append(f'{sym}: n{len(g)} gap {g.gap.mean()*100:+.2f}% | open->close {g.oc.mean()*100:+.2f}% (neg {(g.oc<0).mean():.0%}) | next5d after close {g.n5.mean()*100:+.2f}% (neg {(g.n5<0).mean():.0%})')
    for nm,m in [('<=2012',g.us.dt.year<=2012),('2013+',g.us.dt.year>=2013)]:
        h=g[m]; lines.append(f'   {nm}: n{len(h)} gap {h.gap.mean()*100:+.2f} oc {h.oc.mean()*100:+.2f} n5 {h.n5.mean()*100:+.2f}')
# scenarios on pooled: big gap (<=-3%) vs small gap
for nm,m in [('gap<=-3%',A.gap<=-0.03),('gap -3..0',(A.gap>-0.03)&(A.gap<=0)),('gap>0',A.gap>0)]:
    h=A[m]; lines.append(f'scen {nm}: n{len(h)} oc {h.oc.mean()*100:+.2f} (neg {(h.oc<0).mean():.0%}) n5 {h.n5.mean()*100:+.2f} (pos {(h.n5>0).mean():.0%})')
print('\n'.join(lines)); open(os.path.dirname(__file__)+'/r268_out.txt','w').write('\n'.join(lines))
