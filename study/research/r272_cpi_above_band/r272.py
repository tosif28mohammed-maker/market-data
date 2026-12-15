# r272 (15 Dec 2026) NEW idea from today's news: India CPI Nov 2026 = 6.17% (2-yr high, 2nd month above RBI 6% band), RBI hiked in Dec.
# RULE (written before results): monthly CPI y/y (FRED INDCPIALLMINMEI, 1998-Mar 2025). Info lag: month m known from 1st trading day of m+2.
#  States: HOT2 = y/y >=6% for latest 2 months; HOT2_RISING = HOT2 and y/y > value 3 months earlier; HOT2_FALLING = HOT2 and not rising;
#          MID = 4-6%; LOW = <4%.
#  Outcome: Sensex (and BankNifty from 2007) forward 60 and 120 trading days from that day. Non-overlap: sample every 3rd month (60d) / 6th (120d),
#  run for all 3 (or 6) phase offsets and average. Chance: 3000 random same-size samples from all months. Eras 1998-2012 / 2013-2025.
#  Also: first month a HOT2 episode starts (after >=6 months not HOT) -> episodes list.
import pandas as pd, numpy as np, os
M='/home/claude/market-data/data/'
c=pd.read_csv(M+'macro/india_cpi_index.csv',parse_dates=['observation_date']).set_index('observation_date').iloc[:,0]
yy=c.pct_change(12)
def L(f):
    d=pd.read_csv(f,parse_dates=['date']).set_index('date'); p=d.adj.where(d.adj>0,d.close); return p[~p.index.duplicated()]
S=L(M+'global/IN_SENSEX.csv'); B=L(M+'BANKNIFTY.csv')
rows=[]
for m,v in yy.dropna().items():
    if m<pd.Timestamp('1997-11-01'): continue
    avail=m+pd.DateOffset(months=2)
    idx=S.index.searchsorted(avail)
    if idx>=len(S): continue
    t=S.index[idx]; prev=yy.get(m-pd.DateOffset(months=1)); p3=yy.get(m-pd.DateOffset(months=3))
    r={'m':m,'t':t,'yy':v,'prev':prev,'p3':p3,'i':idx}
    for h in (60,120):
        r[f's{h}']=S.iloc[idx+h]/S.iloc[idx]-1 if idx+h<len(S) else np.nan
        bi=B.index.searchsorted(t)
        r[f'b{h}']=B.iloc[bi+h]/B.iloc[bi]-1 if (B.index[0]<=t and bi+h<len(B)) else np.nan
    rows.append(r)
D=pd.DataFrame(rows)
hot2=(D.yy>=0.06)&(D.prev>=0.06)
D['st']=np.select([hot2&(D.yy>D.p3),hot2,D.yy>=0.04],['HOT2_RISING','HOT2_FALLING','MID'],'LOW')
D.loc[(D.yy>=0.06)&~hot2,'st']='HOT1'
rng=np.random.default_rng(2); out=[f'months {len(D)}; states '+str(D.st.value_counts().to_dict())]
for col,step in [('s60',3),('s120',6),('b60',3),('b120',6)]:
    A=D.dropna(subset=[col]); out.append(f'--- {col}: all-month mean {A[col].mean()*100:+.2f}% (n{len(A)})')
    for st in ['HOT2_RISING','HOT2_FALLING','HOT1','MID','LOW']:
        res=[];ps=[];ns=[]
        for off in range(step):
            x=A[(A.st==st)&(np.arange(len(A))%step==off)]
            if len(x)<3: continue
            sims=np.array([rng.choice(A[col].values,len(x)).mean() for _ in range(2000)])
            res.append(x[col].mean()); ps.append((sims>=x[col].mean()).mean()); ns.append(len(x))
        x=A[A.st==st]
        if not res: continue
        e1=x[x.t.dt.year<=2012][col]; e2=x[x.t.dt.year>=2013][col]
        out.append(f' {st:12s} n~{np.mean(ns):.0f}/phase mean {np.mean(res)*100:+.2f}% up {(x[col]>0).mean():.0%} p(high) {np.mean(ps):.2f} | 98-12 {e1.mean()*100:+.2f} (months {len(e1)}) | 13-25 {e2.mean()*100:+.2f} (months {len(e2)})')
# episodes
ep=[];last=-99
for k,(m,h) in enumerate(zip(D.m,hot2)):
    if h and (k-last)>6: ep.append(k)
    if h: last=k
out.append('HOT2 episode starts: '+'; '.join(f"{D.m[k].strftime('%Y-%m')} yy{D.yy[k]*100:.1f} s60 {D.s60[k]*100:+.1f} s120 {D.s120[k]*100:+.1f}" for k in ep))
txt='\n'.join(out); print(txt); open(os.path.dirname(os.path.abspath(__file__))+'/r272_out.txt','w').write(txt)
