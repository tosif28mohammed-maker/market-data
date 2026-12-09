"""r225 test_queue daily batch 5 (u500 2003-26).
A AI-883B87 1 saal se 200DMA ke upar (250/250 din), 60d high se 15-20% correction, price 50DMA-100DMA ke beech (fresh) -> 20/60d excess; placebo: same uptrend stocks, correction <10%.
B AI-CEC693 chhote share (turnover rank >500): 10 din me 15-20% girawat kam volume par (drop-days vol < 50d avg) vs zyada volume par -> 20/60d.
C AI-B2CCD5 1% take-profit: 20d-high breakout entry (close), stop -5%, target +1% vs no target (20d time exit) -> avg, win, ratio.
D AI-EEE3A6 pyramid vs average down: breakout entry ke baad jo +5% gaye vs -5% gaye -> us din se agle 40d excess.
E AI-08728F post-crisis 2y: Nifty/u500 EW 30%+ drawdown ke trough ke baad 2 saal vs aam 2 saal."""
import sys,numpy as np,pandas as pd
sys.path.insert(0,'/home/claude/market-data/study'); import ni_common as N
P=N.load(); F,mkt=N.fwd(P,(20,40,60)); a=P['a']; c=P['c']; v=P['v']; h=P['h']; l=P['l']
liq=((c*v).rolling(20).mean()>2e7)
s50=a.rolling(50).mean(); s100=a.rolling(100).mean(); s200=a.rolling(200).mean()
above=(a>s200).astype(float).rolling(250).sum()>=245
dd60=a/a.rolling(60).max()-1
A=above.shift(1,fill_value=False)&(dd60<=-0.15)&(dd60>=-0.20)&(a<s50)&(a>s100)&liq; A=A&~A.shift(1,fill_value=False)
Ap=above&(dd60>-0.10)&liq
to=(c*v).rolling(60).mean(); rk=to.rank(axis=1,ascending=False)
small=(rk>500)&((c*v).rolling(20).mean()>5e6)
d10=a/a.shift(10)-1; vrel=v.rolling(10).mean()/v.rolling(50).mean().shift(10)
drop=small&(d10<=-0.15)&(d10>=-0.20)
Blo=drop&(vrel<1.0); Bhi=drop&(vrel>=1.5)
rows=[]
for nm,ev,pl in (('A uptrend 15-20% corr in 50-100DMA',A,Ap),('B small low-vol drop',Blo,Bhi)):
    rows+=N.evaluate(N.thin(ev.fillna(False),20),F,nm,hs=(20,60),placebo=N.thin(pl.fillna(False),20))
R=pd.DataFrame(rows); R=R[R.era.isin(['2003-12','2013-20','2021-26','ALL'])]
pd.set_option('display.width',250); print(R[['study','h','era','n','excess','placebo_excess','vs_placebo','win_vs_mkt','t_dates']].to_string(index=False)); R.to_csv('r225AB.csv',index=False)
# C, D
hi20=a.rolling(20).max().shift(1); bo=N.thin(((a>hi20)&liq).fillna(False),20)
Av=a.values; Hv=(h).values; Lv=(l).values; res1=[];res0=[];Dup=[];Ddn=[]
mk=mkt.fillna(0).values; cm=np.cumsum(np.log1p(mk))
for i,j in zip(*np.nonzero(bo.values)):
    if i+61>=len(Av): continue
    e=Av[i,j]; st=e*0.95
    r1=r0=None
    for k in range(i+1,i+21):
        if np.isnan(Lv[k,j]): break
        if Lv[k,j]<=st: r1=r1 if r1 is not None else -5.0; r0=r0 if r0 is not None else -5.0; break
        if r1 is None and Hv[k,j]>=e*1.01: r1=1.0
    if r0 is None and not np.isnan(Av[i+20,j]): r0=(Av[i+20,j]/e-1)*100
    if r1 is None and not np.isnan(Av[i+20,j]): r1=(Av[i+20,j]/e-1)*100
    if r1 is not None and r0 is not None: res1.append(r1-0.25); res0.append(r0-0.25)
    # D
    for k in range(i+1,i+21):
        x=Av[k,j]
        if np.isnan(x): break
        if x>=e*1.05 or x<=e*0.95:
            if k+40<len(Av) and not np.isnan(Av[k+40,j]):
                ex=(Av[k+40,j]/x-1)*100-(np.expm1(cm[k+40]-cm[k])*100)
                (Dup if x>=e*1.05 else Ddn).append(ex)
            break
def st(x,lab):
    x=np.array(x); w=x[x>0]; lo=x[x<=0]
    print(f"{lab:32s} n{len(x)} avg {x.mean():+.2f}% win {len(w)/len(x)*100:.0f}% avgwin {w.mean():.2f} avgloss {lo.mean():.2f} ratio {w.mean()/-lo.mean():.2f}")
st(res1,'C target +1%, stop -5%'); st(res0,'C no target 20d, stop -5%')
print(f"D after +5% (pyramid point) 40d excess {np.mean(Dup):+.2f} (n{len(Dup)}, pos {np.mean(np.array(Dup)>0)*100:.0f}%) | after -5% (avg-down point) {np.mean(Ddn):+.2f} (n{len(Ddn)}, pos {np.mean(np.array(Ddn)>0)*100:.0f}%)")
# E
n=pd.read_csv('/home/claude/market-data/data/NIFTY.csv',parse_dates=['date']).set_index('date').close
ew=(1+mkt.fillna(0)).cumprod()
for lab,s in (('Nifty',n),('u500 EW',ew)):
    dd=s/s.cummax()-1; troughs=[]
    inb=False
    for d,x in dd.items():
        if x<=-0.30 and not inb: inb=True; start=d
        if inb and x==0: 
            seg=dd[start:d]; troughs.append(seg.idxmin()); inb=False
    if inb: troughs.append(dd[start:].idxmin())
    r2=s.shift(-500)/s-1
    print(lab,'troughs',[str(t.date()) for t in troughs],'2y after:',[round(r2[t]*100,1) for t in troughs],'| avg any-day 2y',round(r2.mean()*100,1))
