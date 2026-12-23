"""r492 (24 Dec 2026 raat, Wed deep doosra session): AI-F503FE — 5-min chart: 50 EMA 100 EMA ke upar cross kare AUR 50-period VWAP 50 EMA ke upar cross kare -> kharid; SL 2%, target 4%, ya 50EMA<100EMA / VWAP50<EMA50 par bahar. Intraday: 15:15 par bahar.
EMA/VWAP din-paar lagaatar (5-min series). Signal = dono shart sach, aur is bar me inme se koi ek abhi bani (pichhle bar dono sach nahi). Entry 9:45-14:30 bar close, din me ek sauda/share. Liquidity: pichhle din turnover >= Rs5cr (class D bahar).
Data m5_all 92 din (Aug-Dec 2026). Kharch 0.10% (0.05 roop). Control: unhi share ke sab din 'random' - same entry samay par bina signal (har share-din ka 11:00 entry, 15:15 exit).
PEHLE LIKHA: PASS = >= +0.15%/sauda, t(din) >= 2, dono aadhe +, control se behtar; target-hit bar ~40% nazar me."""
import glob,os,numpy as np,pandas as pd
out=[];ctl=[]
for f in sorted(glob.glob('/home/claude/intraday_hist/intra/m5_all/*.csv.gz')):
    s=os.path.basename(f)[:-7]
    try: m=pd.read_csv(f,parse_dates=['time'])
    except Exception: continue
    if len(m)<1000: continue
    m=m[(m.time.dt.hour*100+m.time.dt.minute).between(915,1525)].reset_index(drop=True)
    c=m.close;e50=c.ewm(span=50,adjust=False).mean();e100=c.ewm(span=100,adjust=False).mean()
    pv=(c*m.volume).rolling(50).sum();vv=m.volume.rolling(50).sum();vw=pv/vv.replace(0,np.nan)
    A=(e50>e100);B=(vw>e50);S=A&B;sig=S&~S.shift(1,fill_value=True)
    m['d']=m.time.dt.normalize();m['hm']=m.time.dt.hour*100+m.time.dt.minute
    to=(c*m.volume).groupby(m.d).sum()/1e7;pto=to.shift(1)
    H,L,C,hm,d=m.high.values,m.low.values,c.values,m.hm.values,m.d.values;Av,Bv=A.values,B.values
    sg=np.where(sig.values&(hm>=945)&(hm<=1430))[0];done=set()
    for i in sg:
        dd=d[i]
        if dd in done or not pto.get(dd,0)>=5: continue
        done.add(dd);e=C[i];r=None
        j=i+1
        while j<len(C) and d[j]==dd and hm[j]<=1515:
            if L[j]<=e*.98: r=-.02;k='SL';break
            if H[j]>=e*1.04: r=.04;k='TG';break
            if not (Av[j] and Bv[j]): r=C[j]/e-1;k='X';break
            if hm[j]==1515: r=C[j]/e-1;k='EOD';break
            j+=1
        if r is None: continue
        out.append((s,pd.Timestamp(dd),r,k,hm[i]))
    for dd,g in m.groupby('d'):
        if not pto.get(dd,0)>=5: continue
        a=g[g.hm==1100];b=g[g.hm==1515]
        if len(a) and len(b): ctl.append((s,dd,b.close.iloc[0]/a.close.iloc[0]-1))
T=pd.DataFrame(out,columns=['s','d','r','k','t']);K=pd.DataFrame(ctl,columns=['s','d','r'])
T.to_csv('/home/claude/market-data/study/research/r492_ema_vwap_cross/r492_rows.csv.gz',index=False)
mid=pd.Timestamp('2026-10-01')
def st(z,cost):
    x=z.r*100-cost;dm=x.groupby(z.d).mean();t=dm.mean()/dm.std()*len(dm)**.5;w,l=x[x>0],x[x<=0];return len(z),x.mean(),t,(x>0).mean()*100,w.mean(),l.mean()
for cost in (.10,.05):
    for lab,f in (('ALL',lambda z:z),('Aug-Sep',lambda z:z[z.d<mid]),('Oct-Dec',lambda z:z[z.d>=mid])):
        z=f(T);n,mu,t,wr,w,l=st(z,cost);cn,cmu,ct,*_=st(f(K),cost)
        print(f"kharch {cost:.2f} {lab:7s} n{n:<6d} ausat {mu:+.3f}% t{t:+.1f} jeet {wr:.0f}% | TG {(z.k=='TG').mean()*100:.1f}% SL {(z.k=='SL').mean()*100:.1f}% X {(z.k=='X').mean()*100:.0f}% EOD {(z.k=='EOD').mean()*100:.0f}% | W {w:+.2f} L {l:+.2f} | control 11:00 n{cn} {cmu:+.3f}% t{ct:+.1f}")
