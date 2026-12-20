"""r340 (20 Dec 2026) — RSI2 parivar par do jaanch alag boli: r338 (group EW buy&hold se tulna: FAIL) vs saaf robot group_retest (wahi nikas-niyam random share par se tulna: PASS).
Faisla asli portfolio se (pehle likha): saaf survfree OHLC, niyam AI-7C920F (close>SMA200 & RSI2<5, nikas close>SMA5 ya 10 din), kharid usi din close.
 K=10 jagah, har ek 10% (shuru me NAV ka); signal zyada hon to sabse kam RSI2 pehle. Kharch round-trip G1 0.30%, MID 0.50%. Tax: STCG har saal ant (15%/20%), ghaata aage.
 Khaali paisa: (A) cash 4.5%/saal (B) group EW me (asli vikalp: market me rehna). Universe: turnover rank 1-100 (LARGE), 101-250 (MID), aur th RSI2<5 / <10.
 Tulna: NIFTYBEES (div sahit) aur group EW buy&hold. DEV 2005..2024-06, HOLDOUT 2024-07..2026-10.
 PASS: (B) roop dev me group EW se CAGR +2pp aur Sharpe zyada, holdout me EW se kam nahi."""
import os,sys,numpy as np,pandas as pd,warnings;warnings.filterwarnings('ignore')
H=os.path.dirname(os.path.abspath(__file__));RT=os.path.abspath(H+'/../../..');sys.path.insert(0,RT+'/study/champion')
import surv_ohlc
P=surv_ohlc.load();C=P['c'].astype('float64');ON=P['on'];V=P['v'].astype('float64');D=C.index;Cv=C.values;ONv=ON.values
d=np.diff(np.log(Cv),axis=0,prepend=np.nan);up=pd.DataFrame(np.where(d>0,d,0)).ewm(alpha=.5,adjust=False).mean().values;dn=pd.DataFrame(np.where(d<0,-d,0)).ewm(alpha=.5,adjust=False).mean().values
R2=100-100/(1+up/np.where(dn==0,1e-12,dn));S200=pd.DataFrame(Cv).rolling(200).mean().values;S5=pd.DataFrame(Cv).rolling(5).mean().values
rk=(C*V).rolling(120,min_periods=60).median().where(ON).rank(axis=1,ascending=False).values
r1=np.nan_to_num(np.diff(Cv,axis=0,prepend=np.nan)/np.vstack([Cv[:1],Cv[:-1]]),nan=0.)
nf=pd.read_csv(RT+'/data/NIFTY.csv',parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index().close.reindex(D).ffill()
NB=(1+nf.pct_change().fillna(0)+.012/250).cumprod()
def rate(t): return .20 if t>=pd.Timestamp('2024-07-23') else .15
def run(lo,hi,th,cost,idle):
    g=(rk>lo)&(rk<=hi);ew=np.nanmean(np.where(g&ONv,r1,np.nan),axis=1);ew=np.nan_to_num(ew)+.012/250
    sig=g&ONv&(R2<th)&(Cv>S200);K=10;nav=1.;pos={};navs=[];yr=D[0].year;gain=0.;carry=0.;ntr=0;inv=[]
    for t in range(1,len(D)):
        # din ka return
        val=sum(p['v'] for p in pos.values());cash=nav-val
        for j,p in pos.items(): p['v']*=1+r1[t,j]
        cash*=1+(ew[t] if idle=='EW' else .045/250)
        nav=cash+sum(p['v'] for p in pos.values())
        # nikas (aaj ke close par)
        for j in list(pos):
            p=pos[j];p['k']+=1
            if Cv[t,j]>S5[t,j] or p['k']>=10 or not ONv[t,j]:
                v=p['v']*(1-cost/2);nav-=p['v']*cost/2;gain+=v-p['c'];del pos[j]
        # kharid
        free=K-len(pos)
        if free>0:
            c=np.where(sig[t])[0];c=[j for j in c if j not in pos]
            if c:
                c=sorted(c,key=lambda j:R2[t,j])[:free]
                for j in c:
                    amt=nav/K;pos[j]=dict(v=amt*(1-cost/2),c=amt,k=0);nav-=amt*cost/2;ntr+=1
        inv.append(len(pos)/K)
        if D[t].year!=yr or t==len(D)-1:
            x=gain+carry
            if x>0: nav-=x*rate(D[t]);carry=0.
            else: carry=x
            gain=0.;yr=D[t].year
        navs.append(nav)
    n=pd.Series(navs,index=D[1:]);E=pd.Series(np.cumprod(1+ew),index=D)[1:];return n,E,ntr,np.mean(inv)
def met(n,a,z):
    n=n[(n.index>=a)&(n.index<z)];y=(n.index[-1]-n.index[0]).days/365.25;r=n.pct_change().dropna()
    return f"{((n.iloc[-1]/n.iloc[0])**(1/y)-1)*100:5.1f}%/DD{(n/n.cummax()-1).min()*100:4.0f}/Sh{(r.mean()*250-.06)/(r.std()*250**.5):.2f}"
A0,HS='2005-01-01','2024-07-01'
print('NIFTYBEES dev',met(NB,A0,HS),'| hold',met(NB,HS,'2027'))
for lab,lo,hi,cost in (('LARGE 1-100',0,100,.003),('MID 101-250',100,250,.005)):
    for th in (5,10):
        for idle in ('CASH','EW'):
            n,E,ntr,iv=run(lo,hi,th,cost,idle)
            print(f"{lab} RSI2<{th} khaali={idle:4s} | dev {met(n,A0,HS)} vs groupEW {met(E,A0,HS)} | hold {met(n,HS,'2027')} vs EW {met(E,HS,'2027')} | saude/saal {ntr/22:.0f} paisa laga {iv:.0%}",flush=True)
