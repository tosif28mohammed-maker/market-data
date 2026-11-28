# r095: (A) P15-4 Nifty/BankNifty intraday momentum (prev close->first hour sign -> last ~15 min)
#       (B) ARX-01 aage: up-day ke baad next day hold, futures cost 0.03%, 200DMA regime
import pandas as pd, numpy as np, gzip
IH='/home/claude/ih/intra'
COST_F=0.03  # % round trip futures (brokerage+STT+slip approx)
def stats(x):
    x=pd.Series(x).dropna()
    if len(x)==0: return 'n0'
    return f"n{len(x)} avg{x.mean():+.3f}% med{x.median():+.3f} win{(x>0).mean()*100:.0f}% net{x.mean()-COST_F:+.3f}"
out=[]
def P(*a):
    s=' '.join(str(i) for i in a); print(s); out.append(s)
for sym in ['NIFTY','BANKNIFTY']:
    for tf in ['h1','m5_all']:
        d=pd.read_csv(f'{IH}/{tf}/{sym}.csv.gz',parse_dates=['time'])
        d['day']=d.time.dt.date
        g=d.groupby('day')
        rows=[]
        prev_close=None
        for day,x in g:
            x=x.sort_values('time')
            if len(x)<5: prev_close=x.close.iloc[-1]; continue
            dc=x.close.iloc[-1]
            if tf=='h1':
                sig_px=x.close.iloc[0]           # 10:15
                ent=x.open.iloc[-1]              # 15:15 bar open
                mid=x[x.time.dt.hour==14]        # alt: enter 14:15
                ent2=mid.open.iloc[0] if len(mid) else np.nan
            else:
                s=x[x.time.dt.strftime('%H:%M')<='09:40']
                sig_px=s.close.iloc[-1] if len(s) else np.nan  # 09:45
                e=x[x.time.dt.strftime('%H:%M')=='15:00']
                ent=e.open.iloc[0] if len(e) else np.nan
                e2=x[x.time.dt.strftime('%H:%M')=='14:30']
                ent2=e2.open.iloc[0] if len(e2) else np.nan
            if prev_close:
                r1=(sig_px/prev_close-1)*100
                rows.append(dict(day=day,r1=r1,last=(dc/ent-1)*100,last2=(dc/ent2-1)*100))
            prev_close=dc
        R=pd.DataFrame(rows)
        P(f'\n== {sym} {tf} {R.day.min()}..{R.day.max()} days {len(R)}')
        P(' all days last-seg:',stats(R['last']))
        for th in [0.25,0.5]:
            up=R[R.r1>th]; dn=R[R.r1<-th]; mid=R[R.r1.abs()<=th]
            P(f' r1>+{th}: long',stats(up['last']),'| r1<-{th}: short',stats(-dn['last']),'| flat days',stats(mid['last']))
            P(f'   (14:15/14:30 entry) up',stats(up['last2']),'dn short',stats(-dn['last2']))
        # sign strategy every day
        sgn=np.sign(R.r1)*R['last']
        P(' sign-follow every day:',stats(sgn))
        R['yr']=pd.to_datetime(R.day).dt.year
        for y,x in R.groupby('yr'):
            s=np.sign(x.r1)*x['last']; P(f'   {y}',stats(s))
        # placebo: shuffle r1
        rng=np.random.default_rng(1); pl=[ (np.sign(rng.permutation(R.r1.values))*R['last'].values).mean() for _ in range(500)]
        P(f' placebo sign-mean 95th pct {np.percentile(pl,95):+.3f} actual {sgn.mean():+.3f}')
# (B) ARX-01 futures
for sym in ['NIFTY','BANKNIFTY']:
    d=pd.read_csv(f'data/{sym}.csv',parse_dates=['date']).dropna(subset=['close']).sort_values('date')
    d['r']=d.close.pct_change()*100; d['nxt']=d.r.shift(-1)
    d['oc']=(d.close.shift(-1)/d.open.shift(-1)-1)*100   # next day open->close (gap removed)
    d['ma']=d.close.rolling(200).mean(); d['bull']=d.close>d.ma
    d=d.dropna(subset=['ma','nxt'])
    P(f'\n== ARX-01 {sym} {d.date.min().date()}..{d.date.max().date()}')
    P(' after up  close->close',stats(d[d.r>0].nxt),' open->close',stats(d[d.r>0].oc))
    P(' after down close->close',stats(d[d.r<0].nxt))
    P(' all-days', stats(d.nxt))
    for b,nm in [(True,'>200DMA'),(False,'<200DMA')]:
        x=d[d.bull==b]; P(f'  {nm}: after up',stats(x[x.r>0].nxt),'after down',stats(x[x.r<0].nxt))
    for a,bb,nm in [('2007','2012','2007-12'),('2013','2019','2013-19'),('2020','2026','2020-26')]:
        x=d[(d.date>=a)&(d.date<=bb+'-12-31')]; P(f'  {nm}: after up',stats(x[x.r>0].nxt),'after down',stats(x[x.r<0].nxt))
    for m in [2,4,6]:
        x=d[d.date>=d.date.max()-pd.DateOffset(months=m)]; P(f'  last {m}m: after up',stats(x[x.r>0].nxt),'after down',stats(x[x.r<0].nxt))
    # strategy: hold next day only after up day (futures) vs B&H
    st=np.where(d.r>0,d.nxt-COST_F,0); P(f'  strat sum {st.sum():.0f}% vs B&H sum {d.nxt.sum():.0f}% ; days in {int((d.r>0).sum())}')
open('study/research/r095_out.txt','w').write('\n'.join(out))
