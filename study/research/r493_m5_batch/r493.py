"""r493 (24 Dec 2026 raat, Wed deep doosra session): test_queue ke 5 stock-intraday niyam ek saath, m5_all 92 din (Aug-Dec 2026). Niyam jahan adhoora tha wahan PEHLE se tay:
 FIBL (AI-E01C89): pichhle din TO>=50cr (bada share proxy); din me prev close se >=5% upar pahuncha; uske baad >=1 laal candle, phir pehli hari candle close par kharid agar close > 61.8% retrace (din low->high); SL = 61.8% level; target 2R; 15:15 bahar.
 FIBS (AI-54CD96): ulta — >=5% neeche (top loser), hari candle(s) ke baad pehli laal close par short, SL = 61.8% retrace (high->low), 2R.
 EMA3L (AI-CC73A3): EMA9>EMA15, pichhle 3 bar me low<=EMA9 (touch); 3 lagaatar hari candle, 2nd ki dono wick <=10% range, 3rd ka (high-close)<=5% range; 3rd close par kharid, SL = 3 candle ka low, 2R.
 EMA3S (AI-B34185): ulta short.
 EMAFS (AI-458E34): downtrend (EMA9<EMA15, close<din open, close<prev close); ek bar EMA15 ke upar close, agle bar EMA9 ke neeche close -> short; SL = breakout bar high; 2R.
Sab: entry 9:30-14:30, ek share-din me ek sauda/niyam, pichhle din TO>=5cr (FIBL/FIBS 50cr / 5cr), ek bar me SL+TG = SL. Kharch 0.10%.
PEHLE LIKHA: PASS = >= +0.15%/sauda, t(din) >= 2, dono aadhe (Aug-Sep/Oct-Dec) +."""
import glob,os,numpy as np,pandas as pd
out=[]
def run(i,side,e,sl,H,L,C,hm,d,dd):
    R=abs(e-sl)
    if R<=0 or R/e<.001 or R/e>.05: return None
    tg=e+side*2*R;j=i+1
    while j<len(C) and d[j]==dd:
        if (side==1 and L[j]<=sl) or (side==-1 and H[j]>=sl): return -R/e,'SL'
        if (side==1 and H[j]>=tg) or (side==-1 and L[j]<=tg): return 2*R/e,'TG'
        if hm[j]>=1515: return side*(C[j]/e-1),'EOD'
        j+=1
    return side*(C[j-1]/e-1),'EOD'
for f in sorted(glob.glob('/home/claude/intraday_hist/intra/m5_all/*.csv.gz')):
    s=os.path.basename(f)[:-7]
    try: m=pd.read_csv(f,parse_dates=['time'])
    except Exception: continue
    if len(m)<1000: continue
    m['hm']=m.time.dt.hour*100+m.time.dt.minute;m=m[m.hm.between(915,1525)].reset_index(drop=True);m['d']=m.time.dt.normalize()
    c=m.close;e9=c.ewm(span=9,adjust=False).mean().values;e15=c.ewm(span=15,adjust=False).mean().values
    dl=m.groupby('d').agg(C=('close','last'));dl['TO']=(m.close*m.volume).groupby(m.d).sum()/1e7;dl['pc']=dl.C.shift();dl['pto']=dl.TO.shift()
    O,H,L,C,hm,d=m.open.values,m.high.values,m.low.values,c.values,m.hm.values,m.d.values
    starts=np.r_[0,np.where(d[1:]!=d[:-1])[0]+1,len(C)]
    for a,b in zip(starts[:-1],starts[1:]):
        dd=d[a];row=dl.loc[dd]
        if not row.pto>=5 or not row.pc>0: continue
        pc=row.pc;dop=O[a];done=set();hi=-1e18;lo=1e18;up5=dn5=False;sawred=sawgreen=False
        for i in range(a,b):
            hi=max(hi,H[i]);lo=min(lo,L[i]);g=C[i]>O[i];r=C[i]<O[i];ok=930<=hm[i]<=1430
            # FIB
            if row.pto>=50:
                if not up5 and hi>=pc*1.05: up5=True;sawred=False
                elif up5 and 'FIBL' not in done:
                    if r: sawred=True
                    elif g and sawred and ok:
                        lv=hi-.618*(hi-lo)
                        if C[i]>lv:
                            x=run(i,1,C[i],lv,H,L,C,hm,d,dd)
                            if x: out.append((s,dd,'FIBL',*x));done.add('FIBL')
                if not dn5 and lo<=pc*.95: dn5=True;sawgreen=False
                elif dn5 and 'FIBS' not in done:
                    if g: sawgreen=True
                    elif r and sawgreen and ok:
                        lv=lo+.618*(hi-lo)
                        if C[i]<lv:
                            x=run(i,-1,C[i],lv,H,L,C,hm,d,dd)
                            if x: out.append((s,dd,'FIBS',*x));done.add('FIBS')
            if not ok or i-a<3: continue
            k=slice(i-2,i+1);rg=H[k]-L[k]
            if (rg<=0).any(): continue
            for side,nm in ((1,'EMA3L'),(-1,'EMA3S')):
                if nm in done: continue
                if side==1: cond=e9[i-3]>e15[i-3] and (L[i-5:i-2]<=e9[i-5:i-2]).any() and (C[k]>O[k]).all()
                else: cond=e9[i-3]<e15[i-3] and (H[i-5:i-2]>=e9[i-5:i-2]).any() and (C[k]<O[k]).all()
                if not cond: continue
                j=i-1;uw=H[j]-max(O[j],C[j]);lw=min(O[j],C[j])-L[j]
                if uw>.1*rg[1] or lw>.1*rg[1]: continue
                if (side==1 and H[i]-C[i]>.05*rg[2]) or (side==-1 and C[i]-L[i]>.05*rg[2]): continue
                sl=L[k].min() if side==1 else H[k].max();x=run(i,side,C[i],sl,H,L,C,hm,d,dd)
                if x: out.append((s,dd,nm,*x));done.add(nm)
            if 'EMAFS' not in done and e9[i]<e15[i] and C[i]<dop and C[i]<pc and C[i-1]>e15[i-1] and C[i]<e9[i]:
                x=run(i,-1,C[i],H[i-1],H,L,C,hm,d,dd)
                if x: out.append((s,dd,'EMAFS',*x));done.add('EMAFS')
T=pd.DataFrame(out,columns=['s','d','rule','r','k']);T.to_csv('/home/claude/market-data/study/research/r493_m5_batch/r493_rows.csv.gz',index=False)
mid=pd.Timestamp('2026-10-01')
for nm,z0 in T.groupby('rule'):
    for lab,z in (('ALL',z0),('Aug-Sep',z0[z0.d<mid]),('Oct-Dec',z0[z0.d>=mid])):
        x=z.r*100-.10;dm=x.groupby(z.d).mean();t=dm.mean()/dm.std()*len(dm)**.5;w,l=x[x>0],x[x<=0]
        print(f"{nm:6s} {lab:7s} n{len(z):<6d} ausat {x.mean():+.3f}% t{t:+.1f} jeet {(x>0).mean()*100:.0f}% TG {(z.k=='TG').mean()*100:.0f}% SL {(z.k=='SL').mean()*100:.0f}% | W {w.mean():+.2f} L {l.mean():+.2f} | kharch0.05: {x.mean()+.05:+.3f}")
