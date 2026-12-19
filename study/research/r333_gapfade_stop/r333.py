"""r333 (19 Dec 2026) — loss review: GAPFADE live (35 din, 175 saude) kharch ke baad -0.02%/sauda, replay +0.54%. r196 ka prastaav (stop = entry+2%) NAYE dino par (9-18 Dec, r196 ke baad = asli OOS) aur RISK BARABAR rakhkar.
NIYAM PEHLE: engine jaisa chunaav (journal ke hi saude). A aaj ka stop (5m high x1.005); B entry x1.02; C = B par qty itni ki stop par rupaye-ghaata A jitna. Badlaav tabhi: OOS me B>A, live (29 Oct se) me B>A aur din-jodi t>=2, aur C (barabar risk) bhi A se behtar."""
import pandas as pd,numpy as np,os
R=os.path.dirname(os.path.abspath(__file__))+'/../../../'
j=pd.read_csv(R+'paper/journal.csv',names=['id','st','sym','side','qty','ed','ep','sl','tg','note','xd','xp','xr','pnl','mode','a','b','c','d','e'],skiprows=1,index_col=False);g=j[j.st=='INTRA_GAPFADE'];o=[];cache={};miss=0
def load(d):
    if d not in cache:
        f=f'{R}data/gapday/{d}.csv.gz';z=pd.read_csv(f) if os.path.exists(f) else None;cache[d]=z
    return cache[d]
for x in g.itertuples():
    z=load(x.ed)
    if z is None: miss+=1;continue
    z=z[z.symbol==x.sym] if 'symbol' in z else z;tc=[c for c in z if c in('time','datetime','ts','date')][-1];z=z.sort_values(tc)
    if len(z)<5: miss+=1;continue
    def ex(sl):
        for b in z.iloc[1:].itertuples():
            if str(getattr(b,tc))[-14:].find('15:15')>=0 or '15:15' in str(getattr(b,tc)): return b.open if hasattr(b,'open') else b.close
            if b.high>=sl: return max(sl,b.open) if hasattr(b,'open') else sl
        return z.close.iloc[-1]
    e=x.ep;sa=float(z.high.iloc[0])*1.005;sb=e*1.02;ra=(e-ex(sa))/e*100-.12;rb=(e-ex(sb))/e*100-.12;da=(sa/e-1)*100;o.append((x.ed,x.mode,ra,rb,rb*min(da/2,3),da))
T=pd.DataFrame(o,columns=['d','mode','A','B','C','riskA']);print('gayab',miss,'riskA ausat/median',T.riskA.mean().round(2),T.riskA.median().round(2))
def ln(n,q):
    if not len(q): return
    p=q.groupby('d')[['A','B','C']].mean();s=n+f' n{len(q)} din{len(p)} '
    for c in 'ABC': v=q[c];s+=f"| {c} {v.mean():+.2f} jeet {(v>0).mean()*100:.0f}% anupaat {v[v>0].mean()/-v[v<=0].mean():.2f} "
    for c in 'BC': k=p[c]-p.A;s+=f"| {c}-A {k.mean():+.2f} t{k.mean()/k.std()*len(k)**.5:.1f} "
    print(s)
ln('sab',T);ln('replay',T[T['mode']=='replay']);ln('live',T[T['mode']=='live']);ln('OOS 9-18 Dec',T[T.d>='2026-12-09']);ln('live Nov',T[(T.d>='2026-11-01')&(T.d<'2026-12-01')])
