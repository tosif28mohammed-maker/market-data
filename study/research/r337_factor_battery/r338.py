"""r338 (20 Dec 2026) — robot (group_retest) ka sabse dohraya SUCCESS parivar: 'RSI2 dip + 200SMA ke upar' (AI-7C920F, 2CAB56, 14EC85, 5A0296, 63804A, 6AD283, 29782A, 695C4B),
 jo Healthcare / Metals me holdout me bhi + dikha (survivor panel). r317 me F&O par बेकार tha. Ab SAB-NSE survivorship-free par sandeh-jaanch (pehle likha):
 Niyam: close>SMA(L) aur RSI2<th -> kharid; nikas: pehla din close>SMA5, warna 10 din. Grid th {5,10,15,20} x L {150,200,250}; kharid usi din close (2:15-3:25 PM jaisa) YA agle din close.
 Edge = sauda return - usi daur ka group EW (liquid) - kharch (round-trip G1 0.3%, G2-3 0.5%, G4-5 0.8%). Group = turnover rank (r337 jaise) + sector (info.csv + dead_sector_ai).
 t = mahina-cluster. DEV 2005-2024H1 (daur 05-12/13-19/20-24H1), HOLDOUT 2024-07..2026-10. PASS: dev net edge>0 t>=2, >=2/3 daur +, holdout net >0.
 Plateau: grid ke >=2/3 roop + hon tabhi bharosa. Overlap: share par chalte saude me naya signal gina nahi jata."""
import sys,os,numpy as np,pandas as pd,warnings;warnings.filterwarnings('ignore')
H=os.path.dirname(os.path.abspath(__file__));RT=os.path.abspath(H+'/../../..');sys.path.insert(0,RT+'/study/champion')
import surv_panel as SP
R,TV,ON=SP.load();bad=[c for c in R if any(k in c for k in ('BEES','ETF','LIQUID','GOLD','NIFTY','SENSEX','SILVER','CASE')) and c not in ('GOLDIAM','SKYGOLD')]
R=R.drop(columns=bad).clip(-.95,1).astype('float64');TV=TV[R.columns].astype('float64');ON=ON[R.columns];D=R.index;C=R.columns
I=(1+R.fillna(0)).cumprod();Iv=I.values;ONv=ON.values
T125=TV.rolling(125,min_periods=80).median();RK=T125.where(ON).rank(axis=1,ascending=False).values
GRP=np.select([RK<=100,RK<=250,RK<=500,RK<=1000,RK<=2000],[1,2,3,4,5],0)
sec=pd.concat([pd.read_csv(RT+'/data/fund/dead_sector_ai.csv')[['symbol','sector']],pd.read_csv(RT+'/data/fund/info.csv')[['symbol','sector']]]).dropna().drop_duplicates('symbol',keep='last').set_index('symbol').sector
SEC=np.array([sec.get(c,'?') for c in C]);print('sector pata:',(SEC!='?').mean().round(2),pd.Series(SEC).value_counts().head(12).to_dict())
d=np.diff(np.log(Iv),axis=0,prepend=np.nan);up=np.where(d>0,d,0);dn=np.where(d<0,-d,0)
def rsi(n):
    a=pd.DataFrame(up).ewm(alpha=1/n,adjust=False).mean().values;b=pd.DataFrame(dn).ewm(alpha=1/n,adjust=False).mean().values;return 100-100/(1+a/np.where(b==0,1e-12,b))
R2=rsi(2);S5=pd.DataFrame(Iv).rolling(5).mean().values;SM={L:pd.DataFrame(Iv).rolling(L).mean().values for L in (150,200,250)}
cnt=pd.DataFrame(ONv.astype(float)).rolling(260).sum().values
# group EW roz return (liquid) -> cumulative per group
RRv=R.fillna(0).values;EWc={}
for g in range(1,6):
    m=(GRP==g)&ONv;ew=np.where(m,RRv,np.nan);e=np.nanmean(ew,axis=1);EWc[g]=np.cumprod(1+np.nan_to_num(e))
COST={1:.003,2:.005,3:.005,4:.008,5:.008};HO=pd.Timestamp('2024-07-01')
def trades(th,L,lag):
    sig=(R2<th)&(Iv>SM[L])&ONv&(cnt>=250)&(GRP>0);out=[];T=len(D)
    for j in range(len(C)):
        t_=np.where(sig[:,j])[0];busy=-1
        for t in t_:
            e=t+lag
            if e<=busy or e>=T-11 or not ONv[e,j]: continue
            x=e+10
            for k in range(1,11):
                if Iv[e+k,j]>S5[e+k,j]: x=e+k;break
            g=GRP[t,j];r=Iv[x,j]/Iv[e,j]-1;b=EWc[g][x]/EWc[g][e]-1;out.append((t,j,g,r-b-COST[g],r));busy=x
    return pd.DataFrame(out,columns=['t','j','g','net','raw'])
tt=lambda x:(lambda g:(x.mean()*100,g.mean()/g.std()*len(g)**.5 if len(g)>2 else np.nan))(x.groupby(level=0).mean())
ER=[('2005','2013'),('2013','2020'),('2020','2024-07-01')];rows=[]
for th in (5,10,15,20):
    for L in (150,200,250):
        for lag in (0,1):
            tr=trades(th,L,lag);tr['d']=D[tr.t];tr=tr[tr.d>='2005-01-01'];tr['m']=tr.d.dt.to_period('M');tr['sec']=SEC[tr.j]
            for kind,col in (('grp','g'),('sec','sec')):
                for key,x in tr.groupby(col):
                    if kind=='sec' and (key=='?' or len(x)<200): continue
                    s=x.set_index('m').net;dv=x.d.values<np.datetime64(HO)
                    a,ta=tt(s[dv]);h,th_=tt(s[~dv]);er=[tt(s[(x.d.values>=np.datetime64(p))&(x.d.values<np.datetime64(q))])[0] for p,q in ER]
                    rows.append(dict(th=th,L=L,lag=lag,kind=kind,key=f'G{key}' if kind=='grp' else key,n=int(dv.sum()),dev=round(a,2),t=round(ta,1),E1=round(er[0],2),E2=round(er[1],2),E3=round(er[2],2),hold_n=int((~dv).sum()),hold=round(h,2),hold_t=round(th_,1),win=round((x.raw>0).mean(),2),PASS=int(ta>=2 and a>0 and sum(e>0 for e in er)>=2 and h>0)))
            print(th,L,lag,len(tr),flush=True)
T=pd.DataFrame(rows);T.to_csv(H+'/r338_grid.csv',index=False)
P=T.groupby(['kind','key']).agg(roop=('PASS','size'),pass_roop=('PASS','sum'),dev_med=('dev','median'),hold_med=('hold','median'),n_med=('n','median')).reset_index();P['plateau']=P.pass_roop/P.roop
pd.set_option('display.width',220);print(P.sort_values('plateau',ascending=False).to_string(index=False))
print('\nsabse achhe roop (th10 L200 lag0):');print(T[(T.th==10)&(T.L==200)&(T.lag==0)].to_string(index=False))
