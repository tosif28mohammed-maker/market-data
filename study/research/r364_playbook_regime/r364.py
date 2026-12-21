"""r364 (21 Dec 2026) — PLAYBOOK ki sabse badi kamzori = 2008 jaisa -67%. Kya mahine me ek baar dekha 'mausam' (regime) isse bachata hai? Bahar ke daave: Momo India (NAV<200DMA -> cash), ValuePickr (Nifty trend toota -> GOLDBEES), Samasthiti (12-mahine dual momentum).
Arthik karan: lambi mandi me leverage/redemption se chhote share ek saath bikte hain; trend dheere badalta hai.
NIYAM PEHLE LIKHA (nateeja dekhne se pehle):
 Kitaab = PLAYBOOK theek roop (N15, MID+SMALL 50/50, mahine ka ant, agle din sauda, kharch 0.40/0.80%, tax lot-war), 2007-02..2024-06, delivery guard nahi (2016 se pehle data nahi). Holdout 2024-07+ memory me nahi.
 Signal (sirf mahine ke ant): S1 Nifty>200DMA | S2 kitaab ka apna shadow NAV>200DMA | S3 rank 101-1000 barabar tokri>200DMA | S4 Nifty 12-mahine badhat>0. OFF -> G: gold INR, C: cash 4.5%. = 8 roop (Bonferroni p<0.00625).
 Tulna: (a) 100% PLAYBOOK, (b) STHIR mishran PLAYBOOK+gold(ya cash) usi ausat hisse par, saal me ek baar barabar -> asli tarazu yahi hai.
 PASS: DD kam se kam 15 ank behtar, CAGR ghaata <=1 ank vs 100%, Sharpe > sthir mishran DONO daur (2007-15, 2016-24H1) me, aur signal ko gol-ghuma (circular shift) placebo x200 me Sharpe pct >=99.4. Analysis: placebo >=95 aur DD behtar. Warna FAIL.
 Uske baad hi holdout ek baar."""
import sys,os,re,inspect,pickle
H=os.path.dirname(os.path.abspath(__file__));ORIG=H+'/../r346_playbook_exact/r346.py';__file__=ORIG
exec(open(ORIG).read().split("if __name__=='__main__':")[0])
src=inspect.getsource(V.sim);a="if on else {}";assert a in src
V.DEST=None;exec(src.replace(a,"if on else ({'_G':1.0} if DEST=='G' else {})"),V.__dict__)
HS=str(HO.date());A='2007-02-01';B='2007-01-01';MID='2016-01-01'
P={nm:signals(0,lo,hi,False,'2006-12-01') for nm,(lo,hi,gu,c) in SL.items()}
for p in P.values(): p['g']=(1+GR).cumprod()
def book(f=None,dest=None):
    q={};V.DEST=dest
    for nm,(lo,hi,gu,c) in SL.items():
        V.COST=c;p=dict(P[nm]);p['f2']=f if f is not None else pd.Series(True,index=D);q[nm]=V.sim(p,'CR',15,f is not None,0)[0]
    return mix(q,(.5,.5))
BASE=book();z=lambda s,a=A,b=HS:s[(s.index>=a)&(s.index<b)]
rk=T125.shift(1).where(ON).rank(axis=1,ascending=False);ew=(1+RR.where((rk>100)&(rk<=1000)).mean(axis=1).fillna(0)).cumprod()
up=lambda s:(s>s.rolling(200).mean()).reindex(D).ffill().fillna(True).astype(bool)
shadow=BASE.reindex(D).ffill()
SG={'S1 Nifty200':up(nf),'S2 NAV200':up(shadow).where(shadow.rolling(200).mean().notna(),True).astype(bool),'S3 EW200':up(ew),'S4 Nifty12m':(nf>nf.shift(250)).astype(bool)}
GN=(1+GR).cumprod();CN=pd.Series((1+V.CASH)**np.arange(len(D)),index=D)
f=lambda m:{k:float(v) for k,v in m.items()}
if __name__=='__main__':
    print('BASE',f(met(BASE,A,HS)),'| daur',f(met(BASE,A,MID)),f(met(BASE,MID,HS)),'| NIFTY',f(met(NB,A,HS)))
    me=[i for i in P['MID']['me'] if D[i]>=pd.Timestamp('2007-01-01')];rng=np.random.default_rng(364)
    for n,s in SG.items():
        for dest,N2 in (('G',GN),('C',CN)):
            q=book(s,dest);w=s.iloc[me].mean();sw=int((s.iloc[me].astype(int).diff().abs()==1).sum());k=mix({'p':z(BASE),'x':z(N2)},(w,1-w))
            m,b,c=met(q,A,HS),met(BASE,A,HS),met(k,A,HS);h=[(met(q,x,y)['Sh'],met(k,x,y)['Sh']) for x,y in ((A,MID),(MID,HS))]
            pl=[]
            for _ in range(200 if '--pl' in sys.argv else 0):
                r=s.copy();v=s.iloc[me].values;v=np.roll(v,rng.integers(6,len(v)-6));r.iloc[me]=v;pl.append(met(book(r,dest),A,HS))
            pc=f"placebo Sh {np.mean([x['Sh']<m['Sh'] for x in pl]):.3f} DD {np.mean([x['DD']<m['DD'] for x in pl]):.3f}" if pl else ''
            print(f"{n}->{dest} ON {w:.0%} badle {sw} | {f(m)} | sthir {f(c)} | daur Sh {[(float(x),float(y)) for x,y in h]} | vs sthir {ex(q,k,A,HS)} vs BASE {ex(q,BASE,A,HS)} | {pc}",flush=True)
    print('ghatnayen (khidki me return): 2008, 2011, 2018-01..2019-08, 2020-02..04')
    for l,x in [('BASE',BASE)]+[(n+'->G',book(s,'G')) for n,s in SG.items()]:
        print(l,[round(float(x[:y].iloc[-1]/x[:a0].iloc[-1]-1)*100) for a0,y in (('2008-01-07','2009-03-09'),('2010-11-05','2011-12-30'),('2018-01-15','2019-08-30'),('2020-02-14','2020-04-07'),('2020-04-07','2020-12-31'),('2009-03-09','2009-12-31'))])
