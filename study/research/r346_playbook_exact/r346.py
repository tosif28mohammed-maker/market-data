"""r346/r347 (20 Dec 2026) — PLAYBOOK paper kitaab jaisi likhi hai THEEK waisi (N15, buffer 30) kabhi jaanchi nahi gayi thi (r342 = N30). Wahi jaanch + rebalance-din ki kismat (timing luck) + Nifty/gold ke saath mishran.
NIYAM PEHLE LIKHA (nateeja dekhne se pehle):
 Sleeve: MID = CR rank 101-500 kharch 0.40%/taraf; SMALL = CR rank 501-1000 kam-delivery 20% bahar, 0.80%/taraf. N in 10,15,20,30 (buffer 2N). Signal din = mahine ka ant + 0/5/10/15 kaarobaari din. Tax lot-war, dividend 1.2%.
 DEV 2017-01..2024-06 (delivery data 2016+); MID/SMALL bina-delivery 2007-01..2024-06 alag. Holdout 2024-07+.
 A) N badlega (15 -> dusra) sirf agar Sharpe DONO sleeve me aur >=3/4 din-offset me behtar, aur DD bura na ho.
 B) Tranche (paisa 2 ya 4 hisse me, alag-alag hafte rebalance) apnao agar offset ka CAGR-phailav >3 pp/saal ho (aur tranche ka DD ausat offset se bura na ho).
 C) Holdout SIRF EK BAAR, sirf A/B se chuni ek hi kitaab ke liye, aur tabhi jab DEV me mili kitaab (50/50) ka Nifty se mahina-farq t>=2 aur Sharpe > Nifty. Holdout PASS = NIFTYBEES se net CAGR zyada aur DD 10 pp se zyada bura nahi.
 D) r347: CHAMPION-3 (1/3 Nifty,1/3 COMBO20 F&O,1/3 gold) ke COMBO ki jagah PLAYBOOK: badlo sirf agar mahina-farq t>=2 aur DD bura nahi.
 Saaf baat: factor-star holdout r337/r341 me dekha ja chuka -> poora saaf nahi. Delist hue share ka aakhri ghaata panel me 0 maana jata hai (thodi hawa)."""
import sys,os,pickle,numpy as np,pandas as pd,warnings,glob;warnings.filterwarnings('ignore')
H=os.path.dirname(os.path.abspath(__file__));RT=os.path.abspath(H+'/../../..');sys.path.insert(0,RT+'/study/champion')
import champion_v2_survfree as V,surv_panel as SP
HO=V.HO;HOLD='--hold' in sys.argv;R,TV,ON=SP.load()
bad=[c for c in R if any(k in c for k in ('BEES','ETF','LIQUID','GOLD','NIFTY','SENSEX','SILVER','CASE')) and c not in ('GOLDIAM','SKYGOLD')]
R=R.drop(columns=bad);TV=TV[R.columns];ON=ON[R.columns]
if not HOLD: k=R.index<HO;R=R[k];TV=TV[k];ON=ON[k]     # holdout ka data memory me bhi nahi
D=R.index;cols=R.columns;RR=R.clip(-.95,1).fillna(0).astype('float64');I=(1+RR).cumprod();If=I.where(ON).ffill();X=I.where(ON).ffill(limit=5)
T125=TV.rolling(125,min_periods=80).median();vol=RR.where(ON).rolling(250,min_periods=230).std();cnt=ON.rolling(251).sum()
b=pd.concat([pd.read_parquet(f,columns=['DATE','SYMBOL','SERIES','DELIV_PER']) for f in sorted(glob.glob(SP.S+'/adj/prices_*.parquet'))]);b['DATE']=pd.to_datetime(b.DATE)
b=b[b.SERIES.isin(['EQ','BE','BZ'])].sort_values('SERIES').drop_duplicates(['DATE','SYMBOL'],keep='last');DL=b.pivot(index='DATE',columns='SYMBOL',values='DELIV_PER').reindex(index=D,columns=cols).astype('float64');DL=DL.where(ON&(DL>0)&(DL<=100));D63=DL.rolling(63,min_periods=40).mean()
nf=pd.read_csv(RT+'/data/NIFTY.csv',parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index().close;nf=nf.reindex(D.union(nf.index)).ffill().reindex(D);NB=(1+nf.pct_change().fillna(0)+V.DIV).cumprod()
g=(V.rd('data/global/CMD_GOLD.csv')*V.rd('data/global/FX_USDINR.csv').reindex(V.rd('data/global/CMD_GOLD.csv').index).ffill());g=g.reindex(D.union(g.index)).ffill().reindex(D);GR=g.pct_change().fillna(0)
def met(n,a,z):
    n=n[(n.index>=a)&(n.index<z)].dropna();y=(n.index[-1]-n.index[0]).days/365.25;x=n.resample('W').last().pct_change().dropna();yy=n.resample('YE').last().pct_change().dropna()
    return dict(C=round(((n.iloc[-1]/n.iloc[0])**(1/y)-1)*100,1),DD=round((n/n.cummax()-1).min()*100),Sh=round((x.mean()*52-.06)/(x.std()*52**.5),2),bura=round(yy.min()*100))
mo=lambda n:n.resample('ME').last().pct_change().dropna()
def ex(n,b,a,z): x=(mo(n)-mo(b)).dropna();x=x[(x.index>=a)&(x.index<z)];return f"{x.mean()*1200:+.1f} t{x.mean()/x.std()*len(x)**.5:.1f}"
pr=lambda z:z.rank(pct=True);me0=[i for i in range(len(D)-1) if D[i].month!=D[i+1].month]
def signals(off,lo,hi,guard,start):
    me=[i+off for i in me0 if i+off<len(D)-1];CMv=(X.iloc[me]/X.iloc[me].shift()-1).values;S={};mm=[]
    for k,i in enumerate(me):
        if D[i]<pd.Timestamp(start) or k<36: continue
        ok=ON.iloc[i]&(cnt.iloc[i]>=235);rk=T125.iloc[i][ok].rank(ascending=False);c=rk.index[(rk>lo)&(rk<=hi)];ci=cols.get_indexer(c)
        m=If.iloc[i-21][c]/If.iloc[i-250][c]-1;v=vol.iloc[i][c];Y=CMv[k-35:k+1][:,ci];mk=np.nanmean(CMv[k-35:k+1],axis=1)
        F=np.isfinite(Y)&np.isfinite(mk)[:,None];n=F.sum(0);Y0=np.where(F,Y,0);M=np.where(F,mk[:,None],0);mx=M.sum(0)/np.maximum(n,1);my=Y0.sum(0)/np.maximum(n,1)
        be=((M-mx)*(Y0-my)*F).sum(0)/np.maximum(((M-mx)**2*F).sum(0),1e-12);E=np.where(F,Y0-(my+be*(M-mx)),np.nan)[-12:-1];nz=np.isfinite(E).sum(0)
        with np.errstate(all='ignore'): res=np.where((n>=24)&(nz>=8),np.nansum(E,axis=0)/np.nanstd(E,axis=0),np.nan)
        sc=pr(m)+pr(-v)+pr(pd.Series(res,index=c))
        if guard: lv=D63.iloc[i][c];low=pr(lv.fillna(lv.median()))<=.2;sc=sc[~low.reindex(sc.index).fillna(False)]
        S[i]={'CR':sc.dropna().sort_values(ascending=False)};mm.append(i)
    return dict(R=RR,D=D,me=mm,S=S,g=pd.Series(1.,index=D),f2=pd.Series(True,index=D))
SL={'MID':(100,500,False,.004),'SMALL':(500,1000,True,.008)}
OFF=(0,5,10,15)
def mix(parts,w):  # har parts NAV; saal me ek baar barabar (Jan), tax chhoda (chhota)
    Q=pd.DataFrame(parts).dropna();r=Q.pct_change().fillna(0);v=np.array(w,float);out=[];y=Q.index[0].year
    for d,x in zip(r.index,r.values):
        if d.year!=y: v=v.sum()*np.array(w,float);y=d.year
        v=v*(1+x);out.append(v.sum())
    return pd.Series(out,index=Q.index)
if __name__=='__main__':
    HS=str(HO.date())
    if not HOLD:
        NV={};
        for start,A,gd in (('2016-12-01','2017-01-01',True),('2006-12-01','2007-01-01',False)):
            print(f"\n### DEV {A}..2024-06 delivery-guard={'haan (SMALL)' if gd else 'nahi'} | NIFTYBEES {met(NB,A,HS)}",flush=True)
            for nm,(lo,hi,gu,c) in SL.items():
                V.COST=c
                for o in OFF:
                    P=signals(o,lo,hi,gu and gd,start)
                    for n in (10,15,20,30):
                        q,t=V.sim(P,'CR',n,0,0);NV[(A,nm,n,o)]=q
                        print(f"{nm:5s} off{o:2d} N{n} {met(q,A,HS)} turn {t:.1f} vs Nifty {ex(q,NB,A,HS)}",flush=True)
            for n in (10,15,20,30):
                q={o:mix({'m':NV[(A,'MID',n,o)],'s':NV[(A,'SMALL',n,o)]},(.5,.5)) for o in OFF};t2=mix({o:q[o] for o in (0,10)},(.5,.5));t4=mix(q,(.25,)*4)
                NV[(A,'MIX',n)]=q;NV[(A,'T4',n)]=t4;NV[(A,'T2',n)]=t2
                print(f"MILI 50/50 N{n}: "+' | '.join(f"off{o} {met(q[o],A,HS)}" for o in OFF)+f"\n    T2 {met(t2,A,HS)} vs Nifty {ex(t2,NB,A,HS)} | T4 {met(t4,A,HS)} vs Nifty {ex(t4,NB,A,HS)} | off0 vs Nifty {ex(q[0],NB,A,HS)}",flush=True)
        pickle.dump(NV,open('/tmp/r346.pkl','wb'))
        # r347
        P=V.prep();cb,_=(setattr(V,'COST',.0015),V.sim(P,'COMBO',20,0,0))[1]
        GN=(1+GR).cumprod();A='2017-01-01'
        for A in ('2017-01-01','2012-01-01'):
            B='2017-01-01' if A=='2017-01-01' else '2007-01-01'
            for n in (15,30):
                pb=NV[(B,'T2',n)];z=lambda s:s[(s.index>=A)&(s.index<HS)]
                c3=mix({'n':z(NB),'c':z(cb),'g':z(GN)},(1/3,)*3);p3=mix({'n':z(NB),'p':z(pb),'g':z(GN)},(1/3,)*3);p5=mix({'p':z(pb),'g':z(GN)},(2/3,1/3));p7=mix({'p':z(pb),'n':z(NB),'g':z(GN)},(.5,.2,.3))
                print(f"r347 {A} N{n} (2007- wale me guard nahi): CHAMPION-3 {met(c3,A,HS)} | Nifty+PLAYBOOK+gold {met(p3,A,HS)} vs C3 {ex(p3,c3,A,HS)} | 2/3PB+1/3gold {met(p5,A,HS)} vs C3 {ex(p5,c3,A,HS)} | 50/20/30 {met(p7,A,HS)} | COMBO20 {met(cb,A,HS)} gold {met(GN,A,HS)} corr PB-Nifty {mo(z(pb)).corr(mo(z(NB))):.2f} PB-gold {mo(z(pb)).corr(mo(z(GN))):.2f}",flush=True)
    else:
        n=int(sys.argv[sys.argv.index('--hold')+1]);offs=eval(sys.argv[sys.argv.index('--hold')+2]);E='2027';q={}
        for nm,(lo,hi,gu,c) in SL.items():
            V.COST=c
            for o in offs: q[nm,o]=V.sim(signals(o,lo,hi,gu,'2016-12-01'),'CR',n,0,0)[0]
        z=lambda s:s[s.index>=HS];B=mix({f'{k}':z(v) for k,v in q.items()},(1/len(q),)*len(q));print('HOLDOUT',HS,D[-1].date(),'PLAYBOOK',met(B,HS,E),'| NIFTYBEES',met(NB,HS,E),'| farq',ex(B,NB,HS,E))
        for k,v in q.items(): print('  ',k,met(v,HS,E))
