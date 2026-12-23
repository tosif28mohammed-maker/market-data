"""r491 (23 Dec 2026 Wed deep, doosra session): AI-F0D533 + AI-3A015D (YouTube 7utduXDfIxA).
Niyam: 15-min pehli candle (9:15-9:29) me turnover >= Rs20cr. Long: pehli candle hari; uske baad pehli laal 5-min candle (pullback) -> jab koi 5-min candle us laal candle ke HIGH ke upar CLOSE kare, us close par kharid; SL = laal candle ka low; target = 1:4 R. 15:15 tak na ho to 15:15 close par bahar. Entry 14:30 tak, din me ek sauda.
Ulta (short) bhi: pehli candle laal, hari pullback, uske low ke neeche close.
Data: intraday_hist m5_all (Aug-Dec 2026, ~4.5 mahine, ~1777 share) -> chhota sample. Ek hi bar me SL+target = SL (kadak).
Kharch 0.10% round trip (+0.05% roop). Control: unhi din-share par 9:30 entry, 15:15 exit (disha same). AI-3A015D: turnover filter 20cr vs 5cr vs 2cr.
PEHLE LIKHA: PASS = kharch baad ausat >= +0.15%/sauda, t(din-cluster) >= 2, dono aadhe (Aug-Sep / Oct-Dec) +, control se behtar."""
import glob,os,numpy as np,pandas as pd
out=[]
for f in sorted(glob.glob('/home/claude/intraday_hist/intra/m5_all/*.csv.gz')):
    s=os.path.basename(f)[:-7]
    try: m=pd.read_csv(f,parse_dates=['time'])
    except Exception: continue
    if len(m)<500: continue
    m['d']=m.time.dt.normalize();m['hm']=m.time.dt.hour*100+m.time.dt.minute
    for d,g in m.groupby('d'):
        g=g[(g.hm>=915)&(g.hm<=1525)]
        if len(g)<70 or g.hm.iloc[0]!=915: continue
        o,h,l,c,v,hm=[g[k].values for k in ('open','high','low','close','volume','hm')]
        f3=hm<930
        if f3.sum()!=3: continue
        to=(c[f3]*v[f3]).sum()/1e7
        if to<2: continue
        O1,C1=o[0],c[2];side=1 if C1>O1 else (-1 if C1<O1 else 0)
        if side==0: continue
        i930=3;ex=np.where(hm==1515)[0];ex=ex[0] if len(ex) else len(c)-1
        ctl=side*(c[ex]/c[2]-1)
        # pullback candle
        res=None;pb=None
        for i in range(3,len(c)):
            if hm[i]>1430: break
            if pb is None:
                if (side==1 and c[i]<o[i]) or (side==-1 and c[i]>o[i]): pb=i
                continue
            if (side==1 and c[i]>h[pb]) or (side==-1 and c[i]<l[pb]):
                e=c[i];sl=l[pb] if side==1 else h[pb];R=abs(e-sl)
                if R<=0 or R/e<.001: pb=None;continue
                tg=e+side*4*R;r=None
                for j in range(i+1,ex+1):
                    if (side==1 and l[j]<=sl) or (side==-1 and h[j]>=sl): r=-R/e;k='SL';break
                    if (side==1 and h[j]>=tg) or (side==-1 and l[j]<=tg): r=4*R/e;k='TG';break
                if r is None: r=side*(c[ex]/e-1);k='EOD'
                res=(r,k,R/e,hm[i]);break
            # naya laal candle aaye to pullback badlo
            if (side==1 and c[i]<o[i]) or (side==-1 and c[i]>o[i]): pb=i
        out.append(dict(s=s,d=d,side=side,to=to,ctl=ctl,trade=res is not None,r=res[0] if res else np.nan,k=res[1] if res else '',risk=res[2] if res else np.nan,t_in=res[3] if res else np.nan))
A=pd.DataFrame(out);A.to_csv('/home/claude/market-data/study/research/r491_first15_turnover/r491_rows.csv.gz',index=False)
print('din-share',len(A),'din',A.d.nunique(),'pehla/aakhri',A.d.min().date(),A.d.max().date())
def st(z,col,cost):
    x=z[col]*100-cost;dm=x.groupby(z.d).mean();t=dm.mean()/dm.std()*len(dm)**.5 if len(dm)>2 else np.nan
    w,lo=x[x>0],x[x<=0];return len(z),x.mean(),t,(x>0).mean()*100,w.mean(),lo.mean()
mid=pd.Timestamp('2026-10-01')
for cost in (0.10,0.05):
    print(f'\n== kharch {cost}% ==')
    for thr in (20,5,2):
        for sd,nm in ((1,'LONG'),(-1,'SHORT'),(0,'DONO')):
            z=A[(A.to>=thr)&((A.side==sd) if sd else True)];T=z[z.trade]
            for lab,q in (('ALL',T),('Aug-Sep',T[T.d<mid]),('Oct-Dec',T[T.d>=mid])):
                n,mu,t,wr,w,lo=st(q,'r',cost)
                hit=(q.k=='TG').mean()*100;sl=(q.k=='SL').mean()*100
                cn,cmu,ct,_,_,_=st(z[(z.d<mid) if lab=='Aug-Sep' else (z.d>=mid) if lab=='Oct-Dec' else z.d.notna()],'ctl',cost)
                print(f"  TO>={thr:<2d} {nm:5s} {lab:7s} n{n:<5d} ausat {mu:+.3f}% t{t:+.1f} jeet {wr:.0f}% target {hit:.0f}% SL {sl:.0f}% W {w:+.2f} L {lo:+.2f} | control(9:30) n{cn} {cmu:+.3f}% t{ct:+.1f}")
