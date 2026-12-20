# ROBOT (kaggle_surv.yml)
"""r353 (20 Dec 2026) — Tosif laptop / Edge Over Tips ke MAHINA-wale Nifty option dhaanche ASLI EOD bhaav par (pawanmali 2020-26).
KARAN: option bechne wale ko bima-premium (VRP), khaaskar put skew aur jaldi ghatne wala pehla mahina. Sawal: spread/kharch ke baad bachta hai?
NIYAM PEHLE LIKHA: mahine ke pehle 5 kaarobaari din ke close par entry (paancho ka ausat = us mahine ka ek nateeja), us mahine ki aakhri expiry. Strike S ke % me, sabse paas wali (0.4% ke andar), sab leg contracts>0.
 A BEARPUT (AI-CA8201): +1 PE -0.5%, -1 PE -0.9%.   A' ulta (bull put credit) = control.
 B RATIO132 (AI-7C5D54): +1 PE -1%, -3 PE -3%, +2 PE -5%; aas-paas -2/-4/-6.
 C CALLFLY (AI-80E86A): +1 CE 0, -2 CE +1.6%, +1 CE +3.2%; aas-paas 0/2/4.
 D TRICAL (AI-361AE6): (-cur +next) CE ATM, PE -3.5%, CE +3.5%. Adjust nahi (EOD) — claim ka seedha hissa hi.
 E control: short strangle +-3.5% (nanga).
 Nikaas: 'exp' = expiry (intrinsic; D me next ka us din ka close), 'tgt' = roz close par +3%/-3% margin ka (margin = 9% notional) warna expiry.
 Kharch: 1.5 point x S/24000 har leg-lot har baar + bech premium ka 0.1% STT; expiry par beche/khatam leg muft, D ka next leg bech.
 Nateeja % of margin (9% x S). PASS: dev (2020-01..2024-06) mahina-t>=3, har saal me >=4/5 saal +, aas-paas ka roop usi disha; tabhi holdout (2024-07..) ek baar. 7 dhaanche x 2 nikaas = 14 jaanch."""
import pandas as pd,numpy as np,os
o=pd.read_parquet(f"{os.environ['OPT']}/nifty_options_eod_2020_2026.parquet",columns=['date','expiry','strike','option_type','close','contracts','underlying_close'])
for c in ('date','expiry'):
    o[c]=pd.to_datetime(o[c]);o[c]=(o[c].dt.tz_localize(None) if o[c].dt.tz is not None else o[c]).dt.normalize()
u=o.groupby('date').underlying_close.first();o=o[o.contracts>0];D=u.index
print('din',len(D),D[0].date(),D[-1].date(),flush=True)
ex=pd.Series(sorted(o.expiry.unique()));ME=ex.groupby(ex.dt.to_period('M')).max();ME=ME[[p for p in ME.index]]   # mahine ki aakhri expiry
G={k:x.drop_duplicates(['date','strike','option_type']) for k,x in o[o.expiry.isin(ME.values)].groupby('expiry')}
PV={}
def pv(e,t):
    if (e,t) not in PV: x=G[e];PV[e,t]=x[x.option_type==t].pivot(index='date',columns='strike',values='close')
    return PV[e,t]
ST={'BEARPUT':[(1,'PE',-.5,0),(-1,'PE',-.9,0)],'bullput(ctrl)':[(-1,'PE',-.5,0),(1,'PE',-.9,0)],'RATIO132':[(1,'PE',-1,0),(-3,'PE',-3,0),(2,'PE',-5,0)],'RATIO132b':[(1,'PE',-2,0),(-3,'PE',-4,0),(2,'PE',-6,0)],
 'CALLFLY':[(1,'CE',0,0),(-2,'CE',1.6,0),(1,'CE',3.2,0)],'CALLFLYb':[(1,'CE',0,0),(-2,'CE',2,0),(1,'CE',4,0)],'TRICAL':[(-1,'CE',0,0),(1,'CE',0,1),(-1,'PE',-3.5,0),(1,'PE',-3.5,1),(-1,'CE',3.5,0),(1,'CE',3.5,1)],'strangle(ctrl)':[(-1,'PE',-3.5,0),(-1,'CE',3.5,0)]}
R=[];miss={}
for mth,ds in pd.Series(D,index=D).groupby(D.to_period('M')):
    if mth not in ME.index or mth+1 not in ME.index: continue
    e0,e1=ME[mth],ME[mth+1]
    if e0 not in u.index: continue
    for t in ds.iloc[:5]:
        if (e0-t).days<12: continue
        S=u[t];c1=1.5*S/24000;days=D[(D>t)&(D<=e0)]
        for nm,L in ST.items():
            leg=[];ok=True
            for q,ty,pc,nx in L:
                P=pv(e1 if nx else e0,ty);K=S*(1+pc/100)
                if t not in P.index: ok=False;break
                r=P.loc[t].dropna()
                if not len(r): ok=False;break
                if nx and leg: k=leg[-1][2]      # calendar: wahi strike
                else:
                    cand=r.index
                    if any(a[3] for a in L): z=pv(e1,ty);cand=cand.intersection(z.loc[t].dropna().index) if t in z.index else cand[:0]
                    if not len(cand): ok=False;break
                    k=cand[np.abs(cand-K).argmin()]
                if abs(k-K)>.004*S or k not in r.index: ok=False;break
                leg.append((q,ty,k,nx,r[k],P[k]))
            if ok and len({(a[1],a[2],a[3]) for a in leg})<len(leg): ok=False
            if not ok: miss[nm]=miss.get(nm,0)+1;continue
            mg=.09*S;cost=sum(abs(q)*c1+(max(-q,0)*p*.001) for q,_,_,_,p,_ in leg)
            path=sum(q*(x.reindex(days).ffill().fillna(p)-p) for q,_,_,_,p,x in leg)
            Z=u[e0];fin=sum(q*((max(0,Z-k) if ty=='CE' else max(0,k-Z)) if not nx else x.reindex(days).ffill().fillna(p).iloc[-1])-q*p for q,ty,k,nx,p,x in leg)
            exc=sum(abs(q)*c1 for q,_,_,nx,_,_ in leg if nx);pe=(fin-cost-exc)/mg*100
            a=((path-cost)/mg*100).iloc[:-1];h=a[(a>=3)|(a<=-3)];pt=pe if not len(h) else h.iloc[0]-sum(abs(q) for q,*_ in leg)*c1/mg*100
            R.append((t,mth,nm,pe,pt,(fin)/mg*100,(Z/S-1)*100))
Z=pd.DataFrame(R,columns=['d','m','n','exp','tgt','gross','nf']);M=Z.groupby(['n','m'])[['exp','tgt','gross','nf']].mean().reset_index();dv=M.m<pd.Period('2024-07')
t=lambda x:round(x.mean()/x.std()*len(x)**.5,2) if len(x)>3 else None
print('chhoote (bhaav nahi):',miss)
for nm in ST:
    q=M[dv&(M.n==nm)];win=False
    for c in ('exp','tgt'):
        x=q[c];y=x.groupby(q.m.dt.year).mean().round(1).to_dict();print(f"{nm:15s} {c}: n{len(x)} mahina-ausat {x.mean():+.2f}% margin (bina kharch {q.gross.mean():+.2f}) t {t(x)} jeet {(x>0).mean()*100:.0f}% sabse bura {x.min():.0f} | Nifty se corr {x.corr(q.nf):.2f} | saal {y}")
        if t(x) and t(x)>=3 and sum(v>0 for v in y.values())>=4 and 'ctrl' not in nm: h=M[(~dv)&(M.n==nm)][c];print(f'    DEV PASS -> HOLDOUT n{len(h)} {h.mean():+.2f} t {t(h)} jeet {(h>0).mean()*100:.0f}%')
