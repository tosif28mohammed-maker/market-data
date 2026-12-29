"""r516 (29 Dec 2026) — CHAMPION v3 (F&O): r322 index open->close model me PARTICIPANT OI features jodna (todo: 'r322 me PCR/futures OI features').
NIYAM PEHLE (nateeja dekhne se pehle):
 Data: data/fii/participant_index_fut.csv (NSE participant-wise index futures OI, 2012-26). NSE ise shaam ko chhapta hai -> din t ke liye sirf t-1 tak ka OI.
 Naye features: FII long% (t-1), FII long% 5d badlaav, FII net (long-short)/(long+short) ka 1d badlaav, client long%, pro long%, client long% 5d badlaav.
 Model/sauda/kharch bilkul r322 jaisa (ridge alpha300 + chhota GBM, har saal pichhle saal par train, 2013+ test, tihai din sauda, 0.07% kharch).
 Imaandar tulna: WAHI din (OI wale) par r322 BASE vs BASE+OI. PASS: dev (2013..2024-06) BASE+OI net t>=3, Sharpe>0.8, BASE se Sharpe +0.2, shuffle-y 95 pct se upar,
 dono index -> tabhi holdout (2024-07..). Warna FAIL; holdout nahi kholte.  Tests: 2 index x 2 model = 4 (BH ke liye gin)."""
import sys,numpy as np,pandas as pd;sys.path.insert(0,'/home/claude/market-data/study/research/r322_v3_index_ml')
import r322 as M
P=pd.read_csv('/home/claude/market-data/data/fii/participant_index_fut.csv',parse_dates=['date']).set_index('date').sort_index()
O=pd.DataFrame(index=P.index);O['fiiL']=P.fii_long_pct;O['fiiL5']=P.fii_long_pct.diff(5)
nn=(P.fii_fl-P.fii_fs)/(P.fii_fl+P.fii_fs);O['fiin1']=nn.diff()
O['cliL']=P.client_fl/(P.client_fl+P.client_fs)*100;O['cliL5']=O.cliL.diff(5);O['proL']=P.pro_fl/(P.pro_fl+P.pro_fs)*100
base=M.feats
def feats_oi(nm):
    X,y,d=base(nm);p=O.index.searchsorted(X.index)-1   # sirf pichhle din tak
    for c in O: X[c]=np.where(p>=0,O[c].values[np.maximum(p,0)],np.nan)
    X.loc[X.index<O.index[0]+pd.Timedelta(days=10),list(O)]=np.nan
    return X,y,d
def feats_base_same(nm):
    X,y,d=feats_oi(nm);ok=X[list(O)].notna().all(axis=1);return X.drop(columns=list(O)).where(ok),y,d
if __name__=='__main__':
    for nm in ['NIFTY','BANKNIFTY']:
        for k in ['ridge','gbm']:
            res={}
            for lab,f in [('BASE',feats_base_same),('BASE+OI',feats_oi)]:
                M.feats=f;t=M.run(nm,k);r=M.rep(t);res[lab]=r
                print(nm,k,lab,r,'| daur',{e:M.rep(t[(t.index>=a)&(t.index<b)])['net'] for e,a,b in [('13-16','2013','2017'),('17-20','2017','2021'),('21-24H1','2021','2024-07')]})
            M.feats=feats_oi;rng=np.random.default_rng(5);S=[M.rep(M.run(nm,k,rng))['Sh'] for _ in range(40 if k=='ridge' else 10)]
            print('   shuffle Sharpe 95pct',round(np.percentile(S,95),2),'BASE+OI pctile',np.mean(np.array(S)<res['BASE+OI']['Sh']),'| Sharpe farq',round(res['BASE+OI']['Sh']-res['BASE']['Sh'],2))
