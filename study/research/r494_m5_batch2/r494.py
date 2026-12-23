"""r494 (24 Dec 2026 raat, Wed deep doosra session): test_queue ke 5 aur stock-intraday niyam, m5_all 92 din. Pehle se tay:
 RVOL (AI-448067): pehle 15 min (3 bar) volume >= 10% of pichhle 20 din ka ausat DAILY volume (50d ki jagah 20d: data chhota) -> 9:30 ke baad pehli 5-min candle (9:15) ke high ke upar close par kharid; SL 9:15 candle low; 2R; 15:15. Sirf mid/small = pichhle din TO 5-200cr.
 BEATEN (AI-2B24DD): pichhle 40 din me >=20% gira share, aaj gap-up >=1%, pehli 5 min volume >=10%/(20d avg daily) -> 9:15 high ke upar close par kharid; SL 9:15 low; 2R.
 VWAPL (AI-88BAC2): pehle 6 candle sab VWAP ke upar close (uptrend); uske baad bar ka low<=VWAP aur close>VWAP -> kharid; SL = us bar ka low; 2R.
 VWAPS (AI-B40EE6): ulta short.
 SQZ (AI-29AFFD): din khulte 20-din high ke 2% andar; pehli 15-min candle bhaari laal (body>=60% range, close neeche 20% me); baad me koi 5-min close 15-min high ke upar -> kharid; SL 15-min low ke beech (mid) ; 2R.
Sab: pichhle din TO>=5cr, entry 14:30 tak, ek share-din me ek sauda/niyam, SL+TG ek bar = SL, kharch 0.10%. PASS = >= +0.15%/sauda, t>=2, dono aadhe +."""
import glob,os,numpy as np,pandas as pd
out=[]
def run(i,side,e,sl,H,L,C,hm,b):
    R=abs(e-sl)
    if R<=0 or R/e<.001 or R/e>.06: return None
    tg=e+side*2*R
    for j in range(i+1,b):
        if (side==1 and L[j]<=sl) or (side==-1 and H[j]>=sl): return -R/e,'SL'
        if (side==1 and H[j]>=tg) or (side==-1 and L[j]<=tg): return 2*R/e,'TG'
        if hm[j]>=1515: return side*(C[j]/e-1),'EOD'
    return side*(C[b-1]/e-1),'EOD'
for f in sorted(glob.glob('/home/claude/intraday_hist/intra/m5_all/*.csv.gz')):
    s=os.path.basename(f)[:-7]
    try: m=pd.read_csv(f,parse_dates=['time'])
    except Exception: continue
    if len(m)<1000: continue
    m['hm']=m.time.dt.hour*100+m.time.dt.minute;m=m[m.hm.between(915,1525)].reset_index(drop=True);m['d']=m.time.dt.normalize()
    g=m.groupby('d');dl=pd.DataFrame({'O':g.open.first(),'H':g.high.max(),'C':g.close.last(),'V':g.volume.sum(),'TO':(m.close*m.volume).groupby(m.d).sum()/1e7})
    dl['pc']=dl.C.shift();dl['pto']=dl.TO.shift();dl['av']=dl.V.shift().rolling(20,min_periods=15).mean();dl['h20']=dl.H.shift().rolling(20,min_periods=15).max();dl['r40']=dl.C.shift()/dl.C.shift(41)-1
    O,H,L,C,V,hm,d=m.open.values,m.high.values,m.low.values,m.close.values,m.volume.values,m.hm.values,m.d.values
    st=np.r_[0,np.where(d[1:]!=d[:-1])[0]+1,len(C)]
    for a,b in zip(st[:-1],st[1:]):
        if b-a<70 or hm[a]!=915: continue
        rw=dl.loc[d[a]]
        if not rw.pto>=5 or not rw.pc>0: continue
        pv=np.cumsum(C[a:b]*V[a:b]);vv=np.cumsum(V[a:b]);vw=np.where(vv>0,pv/np.maximum(vv,1),C[a:b])
        h5,l5=H[a],L[a];h15,l15=H[a:a+3].max(),L[a:a+3].min();o15,c15=O[a],C[a+2]
        rv15=V[a:a+3].sum()/rw.av if rw.av>0 else 0;rv5=V[a]/rw.av if rw.av>0 else 0
        done=set()
        flags=dict(RVOL=(rv15>=.10 and rw.pto<=200),BEATEN=(rw.r40<=-.2 and O[a]>=rw.pc*1.01 and rv5>=.10),
                   SQZ=(rw.h20>0 and O[a]>=rw.h20*.98 and (o15-c15)>=.6*(h15-l15)>0 and (c15-l15)<=.2*(h15-l15)))
        up6=(C[a+1:a+6]>vw[1:6]).all();dn6=(C[a+1:a+6]<vw[1:6]).all()   # pehla bar = VWAP khud
        for i in range(a+3,b):
            if hm[i]>1430: break
            k=i-a
            for nm in ('RVOL','BEATEN'):
                if flags[nm] and nm not in done and C[i]>h5:
                    x=run(i,1,C[i],l5,H,L,C,hm,b)
                    if x: out.append((s,d[a],nm,*x))
                    done.add(nm)
            if flags['SQZ'] and 'SQZ' not in done and C[i]>h15:
                x=run(i,1,C[i],(h15+l15)/2,H,L,C,hm,b)
                if x: out.append((s,d[a],'SQZ',*x))
                done.add('SQZ')
            if k>=6:
                if up6 and 'VWAPL' not in done and L[i]<=vw[k] and C[i]>vw[k]:
                    x=run(i,1,C[i],L[i],H,L,C,hm,b)
                    if x: out.append((s,d[a],'VWAPL',*x))
                    done.add('VWAPL')
                if dn6 and 'VWAPS' not in done and H[i]>=vw[k] and C[i]<vw[k]:
                    x=run(i,-1,C[i],H[i],H,L,C,hm,b)
                    if x: out.append((s,d[a],'VWAPS',*x))
                    done.add('VWAPS')
T=pd.DataFrame(out,columns=['s','d','rule','r','k']);T.to_csv('/home/claude/market-data/study/research/r494_m5_batch2/r494_rows.csv.gz',index=False)
mid=pd.Timestamp('2026-10-01')
for nm,z0 in T.groupby('rule'):
    for lab,z in (('ALL',z0),('Aug-Sep',z0[z0.d<mid]),('Oct-Dec',z0[z0.d>=mid])):
        x=z.r*100-.10;dm=x.groupby(z.d).mean();t=dm.mean()/dm.std()*len(dm)**.5;w,l=x[x>0],x[x<=0]
        print(f"{nm:6s} {lab:7s} n{len(z):<6d} ausat {x.mean():+.3f}% t{t:+.1f} jeet {(x>0).mean()*100:.0f}% TG {(z.k=='TG').mean()*100:.0f}% SL {(z.k=='SL').mean()*100:.0f}% | W {w.mean():+.2f} L {l.mean():+.2f} | kharch0.05: {x.mean()+.05:+.3f}")
