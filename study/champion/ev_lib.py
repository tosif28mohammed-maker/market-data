"""CHETAVNI 23 Dec: ev() ka excess = (r - benchmark)*100 - cost; AVOID/bacho dawe ke liye cost=0 do (warna nuksaan 0.5 zyada dikhta, r406).
Ghatna-jaanch ka saanjha auzaar (19 Dec 2026) — survivorship-free panel (surv_panel) par. Ghatna -> agle din close par kharid.
ev(list[(symbol,date)]): h din ka return - usi din, usi turnover-tercile ke sab liquid share ka buy&hold ausat (kharch ghatane ke baad); t = mahina-cluster.
port(): calendar-time portfolio (K jagah, kharch), CAGR/DD. DEV = exit 2024-06-28 tak; holdout alag flag."""
import sys,os,numpy as np,pandas as pd,warnings;warnings.filterwarnings('ignore')
RT=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../..');sys.path.insert(0,RT+'/study/champion')
import surv_panel as SP
HOLD=pd.Timestamp('2024-07-01')
class P:
    def __init__(s,start='2003-01-01'):
        R,TV,ON=SP.load();R=R[R.index>=start];bad=[c for c in R if any(k in c for k in ('BEES','ETF','LIQUID','GOLD','NIFTY','SENSEX','SILVER','-RE','CASE','ADD')) and c not in ('GOLDIAM','SKYGOLD')]
        s.R=R.drop(columns=bad).clip(-.95,1).astype('float64');s.TV=TV.reindex(s.R.index)[s.R.columns].astype('float64');s.ON=ON.reindex(s.R.index)[s.R.columns];s.D=s.R.index
        s.I=(1+s.R.fillna(0)).cumprod();s.X=s.I.where(s.ON);s.T60=s.TV.rolling(60,min_periods=1).median();s.L=(s.T60>=1)&s.ON
        q=s.T60.where(s.L).rank(axis=1,pct=True);s.Q=np.ceil(q*3).fillna(0).astype(int);s.pos={c:i for i,c in enumerate(s.R.columns)};s.F={}
        nf=pd.read_csv(RT+'/data/NIFTY.csv',parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index().close;s.N=nf.reindex(s.D.union(nf.index)).ffill().reindex(s.D)
    def fwd(s,h):
        if h not in s.F:
            f=s.I.shift(-h)/s.I-1;v=f.where(s.L).values;q=s.Q.values;b=np.full((len(s.D),4),np.nan)
            for k in (1,2,3): b[:,k]=np.nanmean(np.where(q==k,v,np.nan),axis=1)
            s.F[h]=(f.values,b)
        return s.F[h]
    def ev(s,E,hs=(20,60,120,250),cost=.5,part='dev',minT=1.,lab='',show=True,per=None):
        out=[]
        for h in hs:
            f,b=s.fwd(h);r=[]
            for sy,d in E:
                i=s.D.searchsorted(d,side='right')      # ghatna ke agle din close
                if sy not in s.pos or i+h>=len(s.D): continue
                j=s.pos[sy];e=s.D[i+h]
                if part=='dev' and e>=HOLD or part=='hold' and s.D[i]<HOLD: continue
                if per and not (pd.Timestamp(per[0])<=s.D[i]<pd.Timestamp(per[1])): continue
                if not s.ON.iat[i,j] or not s.T60.iat[i,j]>=minT: continue
                k=max(1,s.Q.iat[i,j]);x=f[i,j]
                r.append((s.D[i],sy,x*100-cost,(x-b[i,k])*100-cost))
            z=pd.DataFrame(r,columns=['d','s','r','x'])
            if len(z)<3: continue
            m=z.groupby(z.d.dt.to_period('M')).x.mean();o=dict(lab=lab,part=part,h=h,n=len(z),ret=z.r.mean(),ret_med=z.r.median(),win=(z.r>0).mean()*100,ex=z.x.mean(),ex_med=z.x.median(),beat=(z.x>0).mean()*100,t=m.mean()/m.std()*len(m)**.5 if len(m)>2 else np.nan,mah=len(m))
            out.append(o)
            if show: print(f"  {lab:34s} {part:4s} h{h:<3d} n{o['n']:<5d} ret {o['ret']:+6.1f} med {o['ret_med']:+6.1f} jeet {o['win']:.0f}% | excess {o['ex']:+6.2f} med {o['ex_med']:+6.2f} aage {o['beat']:.0f}% t {o['t']:+.1f} ({o['mah']} mah)",flush=True)
        return out
    def trade(s,E,sl,tg,maxd,cost=.5,part='dev',minT=1.,lab=''):
        """close par stop/target (panel me close hi hai)."""
        r=[]
        for sy,d in E:
            i=s.D.searchsorted(d,side='right')
            if sy not in s.pos or i>=len(s.D)-2: continue
            j=s.pos[sy]
            if not s.ON.iat[i,j] or not s.T60.iat[i,j]>=minT or (part=='dev' and s.D[i]>=HOLD) or (part=='hold' and s.D[i]<HOLD): continue
            p=s.I.iloc[i:i+maxd+1,j].values/s.I.iat[i,j]-1;a=np.where(p<=-sl)[0];b=np.where(p>=tg)[0];k=min([a[0] if len(a) else 9999,b[0] if len(b) else 9999,len(p)-1]);r.append((p[k]*100-cost,len(b) and b[0]==k))
        z=pd.DataFrame(r,columns=['r','t'])
        if len(z)<5: return
        w,l=z.r[z.r>0],z.r[z.r<=0];print(f"  {lab:34s} {part} SL{sl*100:.0f}/T{tg*100:.0f}/{maxd}d n{len(z)} target {z.t.mean()*100:.0f}% jeet {len(w)/len(z)*100:.0f}% ausat {z.r.mean():+.2f} (W {w.mean():+.1f} L {l.mean():+.1f})",flush=True)
    def port(s,E,H,K=20,sl=None,cost=.5,minT=1.,a='2005-01-01',z='2024-06-28',lab='',quiet=False):
        """K barabar hisse, khaali hissa NIFTYBEES me; E = (symbol, date)"""
        ent={}
        for sy,d in E:
            i=s.D.searchsorted(d,side='right')
            if sy in s.pos and i<len(s.D) and s.ON.iat[i,s.pos[sy]] and s.T60.iat[i,s.pos[sy]]>=minT: ent.setdefault(i,[]).append(s.pos[sy])
        nb=(s.N.pct_change().fillna(0)+.013/250).values;rv=s.R.fillna(0).values;i0,i1=s.D.searchsorted(pd.Timestamp(a)),s.D.searchsorted(pd.Timestamp(z));pos={};eq=1.;o=[];u=0
        for i in range(i0,i1):
            pr=sum(rv[i,j] for j in pos)/K+(1-len(pos)/K)*nb[i]
            for j in list(pos):
                pos[j][1]*=1+rv[i,j]
                if i-pos[j][0]>=H or (sl and pos[j][1]<1-sl): pos.pop(j);pr-=cost/200/K
            for j in ent.get(i,[]):
                if j not in pos and len(pos)<K: pos[j]=[i,1.];pr-=cost/200/K
            eq*=1+pr;o.append(eq);u+=len(pos)/K
        q=pd.Series(o,s.D[i0:i1]);m=lambda q:(((q.iloc[-1]/q.iloc[0])**(365.25/(q.index[-1]-q.index[0]).days)-1)*100,(q/q.cummax()-1).min()*100,q.resample('YE').last().pct_change().min()*100)
        n=(1+s.N.pct_change().fillna(0)+.013/250).cumprod()[q.index];x=(q.resample('ME').last().pct_change()-n.resample('ME').last().pct_change()).dropna()
        if not quiet: A,B=m(q),m(n);print(f"  PORT {lab:29s} K{K} H{H} SL{sl}: {A[0]:.1f}%/DD{A[1]:.0f}/bura{A[2]:.0f} | NIFTYBEES {B[0]:.1f}%/DD{B[1]:.0f}/bura{B[2]:.0f} | t {x.mean()/x.std()*len(x)**.5:+.1f} | bhara {u/len(q)*100:.0f}%",flush=True)
        return q
