"""r252: Nifty 3-min test_queue batch (Kaggle 1-min 2015-May 2026, cost 2 pts/trade, exit 15:15).
A AI-FE9164: tight 5-candle range (<=0.12% of price), next candle closes outside -> breach of its extreme by following candle = entry; SL other extreme of breakout candle; target 1.5R. (max 3/day)
B AI-7A19D7: prev day last-hour (14:30-15:30) range; next day first 3m close outside (9:18-12:00) -> breach entry, SL breakout candle other extreme, 15:15 exit; control = opposite side.
C AI-DBC455/AI-F49174: price>EMA13>EMA21 & candle low<=VWAP proxy (cum mean of HLC/3, index has no volume) & close>VWAP -> buy stop candle high; SL candle low; half at 1R then BE; mirror short.
D AI-B16D46: FOMC (India session = date_us): 13:00-15:15 direction vs morning, and 2nd-half direction -> next India session open->close.
E AI-D2A665: RBI policy days: BankNifty 10:00-10:30 move -> Nifty 10:30-15:15 same direction?"""
import numpy as np,pandas as pd
R='/home/claude/market-data/data/'
def load(f):
    m=pd.read_csv(R+'intraday_long/'+f,parse_dates=['date']).rename(columns={'date':'time'})
    m['hm']=m.time.dt.hour*100+m.time.dt.minute; m=m[(m.hm>=915)&(m.hm<1530)]
    b=m.set_index('time')[['open','high','low','close']].resample('3min').agg({'open':'first','high':'max','low':'min','close':'last'}).dropna()
    b['d']=b.index.normalize(); b['hm']=b.index.hour*100+b.index.minute; return m,b
m,b=load('NIFTY50_1min_2015_2026.csv.gz')
def summ(x,lab):
    x=pd.DataFrame(x)
    if len(x)<20: print(lab,'n',len(x)); return
    p=x.pts; w=p[p>0]; lo=p[p<=0]; y=x.y
    print(f"{lab:46s} n{len(p):5d} avg {p.mean():+.2f} win {len(w)/len(p)*100:.0f}% ratio {w.mean()/-lo.mean():.2f} t {p.mean()/p.std()*np.sqrt(len(p)):+.2f} | "+' '.join(f"{a}-{c%100:02d}:{p[(y>=a)&(y<=c)].mean():+.1f}" for a,c in ((2015,2018),(2019,2021),(2022,2024),(2025,2026))))
A=[];B=[];Bc=[];C=[];prev=None
for d,z in b.groupby('d'):
    if len(z)<110 or z.hm.iloc[0]!=915: prev=z; continue
    y=d.year; O,H,L,Cl,hm=z.open.values,z.high.values,z.low.values,z.close.values,z.hm.values; n=len(Cl)
    def walk(s,e,stop,tp,k0,half=False):
        R1=abs(e-stop); be=False; booked=0.0
        for k in range(k0,n):
            if s==1:
                if L[k]<=stop: return (booked+(0.5 if half and be else 1)*(stop-e) if not be else booked+0.5*(stop-e))-2
                if half and not be and H[k]>=e+R1: booked=0.5*R1; be=True; stop=e
                if tp is not None and H[k]>=tp: return tp-e-2
            else:
                if H[k]>=stop: return (booked+(0.5 if half and be else 1)*(e-stop) if not be else booked+0.5*(e-stop))-2
                if half and not be and L[k]<=e-R1: booked=0.5*R1; be=True; stop=e
                if tp is not None and L[k]<=tp: return e-tp-2
            if hm[k]>=1515: return (booked+(0.5 if be else 1)*s*(Cl[k]-e))-2
        return (booked+(0.5 if be else 1)*s*(Cl[-1]-e))-2
    # A
    cnt=0; i=6
    while i<n-2 and cnt<3:
        if hm[i]>1430: break
        rh,rl=H[i-5:i].max(),L[i-5:i].min()
        if (rh-rl)<=0.0012*Cl[i]:
            s=1 if Cl[i]>rh else (-1 if Cl[i]<rl else 0)
            if s!=0:
                lev=H[i] if s==1 else L[i]; stop=L[i] if s==1 else H[i]
                if (s==1 and H[i+1]>lev) or (s==-1 and L[i+1]<lev):
                    e=lev; R1=abs(e-stop)
                    if R1>0: A.append(dict(y=y,pts=walk(s,e,stop,e+s*1.5*R1,i+2))); cnt+=1; i+=5; continue
        i+=1
    # B
    if prev is not None and prev.hm.iloc[-1]>=1500:
        ph=prev[prev.hm>=1430]; rh,rl=ph.high.max(),ph.low.min()
        for i in range(1,n-1):
            if hm[i]>1200: break
            s=1 if Cl[i]>rh else (-1 if Cl[i]<rl else 0)
            if s==0: continue
            lev=H[i] if s==1 else L[i]; stop=L[i] if s==1 else H[i]
            if (s==1 and H[i+1]>lev) or (s==-1 and L[i+1]<lev):
                B.append(dict(y=y,pts=walk(s,lev,stop,None,i+2)))
                Bc.append(dict(y=y,pts=walk(-s,lev,lev+s*abs(lev-stop),None,i+2)))
            break
    # C
    tp=(H+L+Cl)/3; vw=np.cumsum(tp)/np.arange(1,n+1)
    e13=pd.Series(Cl).ewm(span=13,adjust=False).mean().values; e21=pd.Series(Cl).ewm(span=21,adjust=False).mean().values
    cnt=0; i=10
    while i<n-2 and cnt<3:
        if hm[i]>1430: break
        if Cl[i]>e13[i]>e21[i] and L[i]<=vw[i]<Cl[i] and H[i+1]>H[i]:
            e=H[i]+0.03; C.append(dict(y=y,pts=walk(1,e,L[i],None,i+2,half=True))); cnt+=1; i+=10; continue
        if Cl[i]<e13[i]<e21[i] and H[i]>=vw[i]>Cl[i] and L[i+1]<L[i]:
            e=L[i]-0.03; C.append(dict(y=y,pts=walk(-1,e,H[i],None,i+2,half=True))); cnt+=1; i+=10; continue
        i+=1
    prev=z
summ(A,'A tight 5x3m range breakout 1.5R (FE9164)')
summ(B,'B prev last-hour range breakout (7A19D7)'); summ(Bc,'  control: opposite direction')
summ(C,'C 13/21 EMA + VWAP retest, 1R half+BE (DBC455/F49174)')
# D FOMC
dm=m.copy(); dm['d']=dm.time.dt.normalize()
g=dm.groupby('d'); px=lambda t: g.apply(lambda z: z[z.hm<=t].close.iloc[-1] if (z.hm<=t).any() else np.nan)
p915=g.open.first(); p1300=px(1300); p1515=px(1515)
fo=pd.read_csv(R+'events_friend/fomc.csv',parse_dates=['date_us','next_india_session'])
rows=[]
days=p915.index
for _,r in fo.iterrows():
    t=r.date_us
    if t not in days: continue
    j=days.get_loc(t)
    if j+1>=len(days): continue
    am=p1300[t]-p915[t]; pm=p1515[t]-p1300[t]; nx=days[j+1]; nxt=p1515[nx]-p915[nx]
    rows.append(dict(y=t.year,am=am,pm=pm,nxt=nxt))
F=pd.DataFrame(rows)
summ(pd.DataFrame(dict(y=F.y,pts=np.sign(F.am)*F.pm-2)),'D FOMC day: follow morning into 13:00-15:15')
summ(pd.DataFrame(dict(y=F.y,pts=np.sign(F.pm)*F.nxt-2)),'D FOMC: 2nd-half dir -> next session o->c')
allp=pd.DataFrame(dict(y=p915.index.year,pts=(np.sign(p1300-p915)*(p1515-p1300)).values-2)).dropna()
summ(allp,'  all days: follow morning into afternoon')
# E RBI
mb,_=None,None
bk=pd.read_csv(R+'intraday_long/BANKNIFTY_1min_2015_2026.csv.gz',parse_dates=['date']).rename(columns={'date':'time'})
bk['hm']=bk.time.dt.hour*100+bk.time.dt.minute; bk['d']=bk.time.dt.normalize(); gb=bk.groupby('d')
b1000=gb.apply(lambda z: z[z.hm<=1000].close.iloc[-1]); b1030=gb.apply(lambda z: z[z.hm<=1030].close.iloc[-1])
n1030=px(1030)
rb=pd.read_csv(R+'events_friend/rbi_policy.csv',parse_dates=['date'])
rows=[]
for t in rb.date:
    if t in b1000.index and t in n1030.index:
        rows.append(dict(y=t.year,pts=np.sign(b1030[t]-b1000[t])*(p1515[t]-n1030[t])-2))
summ(rows,'E RBI day: BankNifty 10:00-10:30 dir -> Nifty 10:30-15:15')
alle=pd.DataFrame(dict(y=b1000.index.year,pts=(np.sign(b1030-b1000)*(p1515.reindex(b1000.index)-n1030.reindex(b1000.index))).values-2)).dropna()
summ(alle,'  all days same rule')
