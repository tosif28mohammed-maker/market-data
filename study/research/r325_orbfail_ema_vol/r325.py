"""r325 (18 Dec 2026 raat) — YouTube ke intraday index daave, 1-min Kaggle NIFTY/BANKNIFTY 2015-26 -> 5/15-min. NIYAM PEHLE:
 A) AI-F28516/D7815E: pehle ghante (9:15-10:15) ki range. 5-min close range ke bahar (neeche) -> baad me 5-min close wapas andar -> ulti taraf sauda us close par;
    SL = bahar jaane ka charam bhaav, target 2R, nahi to 15:15. Din ka pehla hi signal, 14:30 tak.
 B) AI-FF4936/7C15CC: 15-min 9EMA vs 21EMA + Supertrend(10,3) same disha; 2-3 (2+) ulte rang ki candle ke baad pichhli candle ka high (low) tootne par sauda;
    SL = pullback ka low (high), target 2R, nahi to 15:15; din me ek.
 Kharch: 0.03% (futures round trip + slippage) mukhya; 0.07% bhi dikhao. Karan: A = phanse breakout wale; B = trend me pullback.
 Placebo: usi din, usi samay, usi SL-doori, sikka-uchhal disha (200). PASS: dev (..2024-06) dono index net t>=3, jeet>=40%, teeno daur +; tabhi holdout."""
import pandas as pd,numpy as np,os,sys
R=os.path.dirname(os.path.abspath(__file__))+'/../../../data/intraday_long/';HO=pd.Timestamp('2024-07-01')
def bars(n,k):
    d=pd.read_csv(f'{R}{n}_1min_2015_2026.csv.gz',parse_dates=['date']).set_index('date').sort_index();d=d[~d.index.duplicated()].between_time('09:15','15:29')
    g=d.resample(f'{k}min').agg({'open':'first','high':'max','low':'min','close':'last'}).dropna();return g
def walk(H,L,C,i,side,e,sl,tg):
    for j in range(i,len(C)):
        if side>0:
            if L[j]<=sl: return sl
            if H[j]>=tg: return tg
        else:
            if H[j]>=sl: return sl
            if L[j]<=tg: return tg
    return C[-1]
rng=np.random.default_rng(0)
def rec(T,day,H,L,C,i,side,e,sl):
    k=abs(e-sl)
    if k<=0 or i>=len(C): return
    real=side*(walk(H,L,C,i,side,e,sl,e+side*2*k)-e)/e*100
    opp=-side*(walk(H,L,C,i,-side,e,e+side*k,e-side*2*k)-e)/e*100
    T.append((day,side,real,opp,k/e*100))
def A(n):
    g=bars(n,5);g=g[g.index.time<pd.Timestamp('15:15').time()];T=[]
    for day,d in g.groupby(g.index.date):
        if len(d)<60: continue
        O,H,L,C=d.open.values,d.high.values,d.low.values,d.close.values;hi,lo=H[:12].max(),L[:12].min();st=0
        for i in range(12,63):
            if st==0:
                if C[i]<lo: st=-1;xt=L[i]
                elif C[i]>hi: st=1;xt=H[i]
            else:
                xt=min(xt,L[i]) if st<0 else max(xt,H[i])
                if (st<0 and C[i]>lo) or (st>0 and C[i]<hi): rec(T,day,H,L,C,i+1,-st,C[i],xt);break
    return T
def B(n):
    g=bars(n,15);g=g[g.index.time<pd.Timestamp('15:15').time()].copy();c=g.close;g['e9']=c.ewm(span=9,adjust=False).mean();g['e21']=c.ewm(span=21,adjust=False).mean()
    tr=np.maximum(g.high-g.low,np.maximum((g.high-c.shift()).abs(),(g.low-c.shift()).abs()));atr=tr.ewm(alpha=.1,adjust=False).mean();m=(g.high+g.low)/2;u=(m+3*atr).to_numpy(copy=True);l=(m-3*atr).to_numpy(copy=True);cc=c.values;s=np.ones(len(cc))
    for i in range(1,len(cc)):
        u[i]=min(u[i],u[i-1]) if cc[i-1]<=u[i-1] else u[i];l[i]=max(l[i],l[i-1]) if cc[i-1]>=l[i-1] else l[i]
        s[i]=1 if cc[i]>u[i-1] else (-1 if cc[i]<l[i-1] else s[i-1])
    g['st']=s;T=[]
    for day,d in g.groupby(g.index.date):
        if len(d)<20: continue
        O,H,L,C=d.open.values,d.high.values,d.low.values,d.close.values;sd=np.where((d.e9>d.e21)&(d.st>0),1,np.where((d.e9<d.e21)&(d.st<0),-1,0))
        for i in range(2,21):
            q=sd[i-1]
            if q==0 or not(q*(C[i-1]-O[i-1])<0 and q*(C[i-2]-O[i-2])<0): continue
            lv=H[i-1] if q>0 else L[i-1]
            if (q>0 and H[i]>lv) or (q<0 and L[i]<lv):
                e=max(lv,O[i]) if q>0 else min(lv,O[i]);sl=min(L[i-1],L[i-2]) if q>0 else max(H[i-1],H[i-2])
                if (q>0 and L[i]<=sl) or (q<0 and H[i]>=sl): T.append((day,q,q*(sl-e)/e*100,0,abs(e-sl)/e*100));break   # usi bar me SL = ghaata maano
                rec(T,day,H,L,C,i+1,q,e,sl);break
    return T
def rep(x,c): z=x-c;return f"n{len(z)} avg {z.mean():+.3f}% t{z.mean()/z.std()*len(z)**.5:+.1f} jeet {100*(z>0).mean():.0f}% ratio {z[z>0].mean()/-z[z<0].mean():.2f}"
for nm,f in [('A pehla-ghanta jhootha breakout',A),('B 9/21EMA+ST pullback',B)]:
    for n in ['NIFTY50','BANKNIFTY']:
        T=pd.DataFrame(f(n),columns=['d','s','r','o','k']);T['d']=pd.to_datetime(T.d);V=T[T.d<HO]
        M=rng.random((len(V),500))<.5;pl=(np.where(M,V.r.values[:,None],V.o.values[:,None])).mean(0)
        print(nm,n,'| dev',rep(V.r,.03),'| 0.07:',rep(V.r,.07)[:26],'| daur',[rep(V.r[(V.d>=a)&(V.d<b)],.03)[:22] for a,b in [('2015','2018-03'),('2018-03','2021-05'),('2021-05','2024-07')]],'| L/S gross',[float(round(V.r[V.s==q].mean(),3)) for q in (1,-1)],'| sikka placebo pct',round((pl<V.r.mean()).mean(),2),'SL%',round(V.k.median(),2))
