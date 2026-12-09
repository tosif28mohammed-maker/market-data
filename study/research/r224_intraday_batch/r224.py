"""r224 test_queue intraday/index batch (Kaggle 1-min 2015-May 2026; cost Nifty 2 / BankNifty 4 pts).
A AI-6C682F 2:00-2:45 move 'naya trend nahi': sign(14:00->14:45, |m|>0.15%) * (14:45->15:25) vs same for 11:00->11:45 -> 11:45->12:25.
B AI-7E254B Monday pehle 30 min avoid: P(9:45->15:15 same sign as 9:15->9:45) and 30m-ORB breakout->15:15 pts, Monday vs other days.
C AI-55AD8C/3CDA18 BankNifty 2:20 candle break: with-trend (14:20 close vs day open) vs against; small 14:20 range (<=20 pts) vs bigger.
D AI-6C8322/9BF40E/707E65 BankNifty big day (|ret|>=1.5%) -> next 2.5 (or 5) days box; first hourly close outside -> 2 day follow-through; control: box after normal day.
E AI-44DC50 SIP timing: monthly buy at month low / high / first day close, Nifty 2007-26 -> final value ratio."""
import numpy as np,pandas as pd
R='/home/claude/market-data'
def ld(f):
    m=pd.read_csv(f'{R}/data/intraday_long/{f}',parse_dates=['date']).rename(columns={'date':'time'})
    m['d']=m.time.dt.normalize(); m['hm']=m.time.dt.hour*100+m.time.dt.minute; return m[(m.hm>=915)&(m.hm<1530)].reset_index(drop=True)
N=ld('NIFTY50_1min_2015_2026.csv.gz'); B=ld('BANKNIFTY_1min_2015_2026.csv.gz')
def px(z,hm):
    k=z.hm.values.searchsorted(hm); return z.close.values[min(k,len(z)-1)]
def tstat(x): x=pd.Series(x).dropna(); return f"n{len(x)} avg {x.mean():+.3f} pos {(x>0).mean()*100:.0f}% t {x.mean()/x.std()*np.sqrt(len(x)):.2f}"
A1=[];A2=[];Bm=[];Bo=[];Bmo=[];Boo=[]
for d,z in N.groupby('d'):
    if len(z)<300 or z.hm.iloc[0]!=915: continue
    p=lambda h:px(z,h)
    m1=p(1445)/p(1400)-1; nx=p(1525)/p(1445)-1
    if abs(m1)>0.0015: A1.append(np.sign(m1)*nx*100)
    m2=p(1145)/p(1100)-1; nx2=p(1225)/p(1145)-1
    if abs(m2)>0.0015: A2.append(np.sign(m2)*nx2*100)
    f=p(945)/z.open.iloc[0]-1; rest=p(1515)/p(945)-1
    (Bm if d.weekday()==0 else Bo).append(np.sign(f)*rest*100)
    H,L,C,HM=z.high.values,z.low.values,z.close.values,z.hm.values
    o=HM<945; h30,l30=H[o].max(),L[o].min(); r=np.nan
    for j in np.where((HM>=945)&(HM<=1300))[0]:
        if C[j]>h30: r=C[j:][HM[j:]>=1515][0]-C[j]-2 if (HM[j:]>=1515).any() else np.nan; break
        if C[j]<l30: r=C[j]-C[j:][HM[j:]>=1515][0]-2 if (HM[j:]>=1515).any() else np.nan; break
    (Bmo if d.weekday()==0 else Boo).append(r)
print('A 14:00-14:45 move -> 14:45-15:25 continuation %:',tstat(A1))
print('A 11:00-11:45 move -> 11:45-12:25 continuation %:',tstat(A2))
print('B Monday: 9:15-9:45 sign * 9:45-15:15 %:',tstat(Bm)); print('B other days:',tstat(Bo))
print('B Monday 30m ORB -> 15:15 pts:',tstat(Bmo)); print('B other days 30m ORB pts:',tstat(Boo))
# C
Cw=[];Ca=[];Cs=[];Cb=[]
for d,z in B.groupby('d'):
    if len(z)<300: continue
    H,L,C,HM=z.high.values,z.low.values,z.close.values,z.hm.values
    o=(HM>=1420)&(HM<1425)
    if o.sum()<4: continue
    hh,ll=H[o].max(),L[o].min(); tr=np.sign(C[o][-1]-z.open.iloc[0])
    for j in np.where(HM>=1425)[0]:
        s=1 if H[j]>hh else (-1 if L[j]<ll else 0)
        if s==0: continue
        e=hh if s==1 else ll; stop=ll if s==1 else hh; res=None
        for k in range(j+1,len(H)):
            if (s==1 and L[k]<=stop) or (s==-1 and H[k]>=stop): res=s*(stop-e)-4; break
            if HM[k]>=1525: res=s*(C[k]-e)-4; break
        if res is None: break
        (Cw if s==tr else Ca).append(res); (Cs if hh-ll<=20 else Cb).append(res); break
print('C 2:20 with trend pts:',tstat(Cw)); print('C 2:20 against trend:',tstat(Ca)); print('C 2:20 small range<=20:',tstat(Cs)); print('C 2:20 bigger range:',tstat(Cb))
# D BankNifty hourly
B['hr']=B.time.dt.floor('h'); Hh=B.groupby('hr').agg(o=('open','first'),h=('high','max'),l=('low','min'),c=('close','last'),d=('d','first')).reset_index()
Dd=B.groupby('d').agg(c=('close','last')); Dd['r']=Dd.c.pct_change()
days=list(Dd.index); hp={dd:g for dd,g in Hh.groupby('d')}
def box_test(big_mask,nd):
    out=[]
    for i,dd in enumerate(days[:-nd-4]):
        if not big_mask[i]: continue
        win=[days[i+k] for k in range(1,nd+1)]
        sub=pd.concat([hp[x] for x in win if x in hp])
        if nd==2:  # 2.5 days: add first half of day 3
            x=days[i+3]; 
            if x in hp: sub=pd.concat([sub,hp[x].iloc[:3]])
        bh,bl=sub.h.max(),sub.l.min()
        after=pd.concat([hp[days[i+k]] for k in range(nd+1,nd+5) if days[i+k] in hp])
        if nd==2: after=pd.concat([hp[days[i+3]].iloc[3:],after])
        after=after.reset_index(drop=True)
        for j in range(len(after)):
            c=after.c.iloc[j]
            if c>bh or c<bl:
                s=1 if c>bh else -1; k=min(j+12,len(after)-1)  # ~2 days of hourly bars (6-7/day)
                out.append(s*(after.c.iloc[k]/c-1)*100-0.01); break
    return out
big=(Dd.r.abs()>=0.015).values; norm=(Dd.r.abs()<0.005).values
for nd in (2,5):
    print(f'D big-day then {nd if nd==5 else 2.5}-day box breakout, 2d follow %:',tstat(box_test(big,nd)))
    print(f'D control (quiet day) {nd}-box:',tstat(box_test(norm,nd)))
# E SIP
n=pd.read_csv(f'{R}/data/NIFTY.csv',parse_dates=['date']).set_index('date').close
g=n.groupby(n.index.to_period('M')); last=n.iloc[-1]
for lab,f in (('low',g.min()),('high',g.max()),('first',g.first())):
    print(f'E SIP at month {lab}: final value per Rs1/month {(last/f).sum():.1f} (n{len(f)})')
