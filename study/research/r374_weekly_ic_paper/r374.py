"""r374 (22 Dec 2026) — paper WEEKLY_IC (f75) ka APNA niyam asli option bhaav par (r359 me fix ±150/±300 tha).
Pehle likha (paper/engine.py jaisa): expiry se pehle din 15:15, India VIX close 14-22; short strike = spot ± 1 sigma tak expiry
(sigma = spot*ATM IV*sqrt(din/365), 50 ke gunak par), wing = short se 2% spot aage (data ATM±10 tak -> ±500 par seema, andaza);
stop = nuksaan 2x credit (expiry din ke har minute par 4 tang ka jod); warna expiry 15:15 band. Kharch 4 pt/sauda.
Roop: (a) paper niyam, (b) bina VIX filter, (c) bina stop. DEV 2021-23, HOLD 2024-25. Data HF vigneshvi (license nahi likha)."""
import glob,numpy as np,pandas as pd
P=pd.concat([pd.read_parquet(f,columns=['datetime','close','iv','strike_price','spot','option_type']) for f in sorted(glob.glob('/home/claude/hf/opt/NIFTY/WEEK/*.parquet'))])
P['t']=P.datetime+pd.Timedelta(hours=5,minutes=30);P['d']=P.t.dt.normalize();P['hm']=P.t.dt.hour*100+P.t.dt.minute;P['ot']=P.option_type.str[0]
P=P.drop_duplicates(['t','strike_price','ot']).sort_values('t')
days=sorted(P.d.unique());dset=set(days)
def expiry_of(d):
    wd=1 if d>=pd.Timestamp('2025-09-01') else 3
    e=d+pd.Timedelta(days=(wd-d.weekday())%7)
    while e not in dset and e>d: e-=pd.Timedelta(days=1)
    return e
EXP=sorted({expiry_of(pd.Timestamp(d)) for d in days})
Q=P[P.hm<=1515];L=Q.groupby(['d','ot','strike_price']).close.last();IV=Q.groupby(['d','ot','strike_price']).iv.last();SPOT=Q.groupby('d').spot.last()
G={k:g for k,g in P[(P.hm>=915)&(P.hm<=1515)].groupby('d')}
V=pd.read_csv('/home/claude/market-data/data/INDIAVIX.csv',parse_dates=['date']).set_index('date').close
def g(s,k):
    try: return float(s.loc[k])
    except KeyError: return np.nan
out=[]
for e in EXP:
    if e not in dset: continue
    i=days.index(e)
    if i==0: continue
    d0=days[i-1];sp=g(SPOT,d0);se=g(SPOT,e)
    if np.isnan(sp) or np.isnan(se): continue
    atm=round(sp/50)*50;iv=np.nanmean([g(IV,(d0,'C',atm)),g(IV,(d0,'P',atm))])
    if not iv==iv: continue
    T=max(1,(e-d0).days);sig=sp*iv/100*np.sqrt(T/365)
    kc=atm+max(50,round(sig/50)*50);kp=atm-max(50,round(sig/50)*50)
    w=round(0.02*sp/50)*50;bc=min(kc+w,atm+500);bp=max(kp-w,atm-500)
    legs=[(kc,'C',-1),(kp,'P',-1),(bc,'C',1),(bp,'P',1)]
    p0=[g(L,(d0,ot,k)) for k,ot,_ in legs]
    if np.isnan(p0).any(): continue
    credit=p0[0]+p0[1]-p0[2]-p0[3]
    if credit<=0: continue
    x=G.get(e);intr=lambda k,ot:max(0,(se-k) if ot=='C' else (k-se))
    pe=[g(L,(e,ot,k)) for k,ot,_ in legs];pe=[v if v==v else intr(k,ot) for v,(k,ot,_) in zip(pe,legs)]
    final=credit-(pe[0]+pe[1]-pe[2]-pe[3])
    stopped=final
    if x is not None:
        piv=x[x.strike_price.isin([kc,kp,bc,bp])].pivot_table(index='t',columns=['ot','strike_price'],values='close').ffill()
        cols=[(ot,k) for k,ot,_ in legs]
        if all(c in piv.columns for c in cols):
            val=piv[cols[0]]+piv[cols[1]]-piv[cols[2]]-piv[cols[3]]
            hit=val[val>=3*credit]
            if len(hit): stopped=credit-float(hit.iloc[0])
    out.append(dict(e=e,vix=g(V,d0),sigma=sig,wide=kc-atm,wing=bc-kc,credit=credit,risk=(bc-kc)-credit,nostop=final-4,paper=stopped-4))
R=pd.DataFrame(out);R.to_csv('r374_trades.csv',index=False)
def s(x):
    return f"n{len(x):3d} jeet {(x>0).mean():.0%} ausat {x.mean():+5.1f}pt median {x.median():+5.1f} bura {x.min():+6.1f}"
vf=(R.vix>=14)&(R.vix<=22)
print('ausat short duri',R.wide.mean().round(0),'wing',R.wing.mean().round(0),'credit',R.credit.mean().round(1),'risk',R.risk.mean().round(0))
for nm,a,b in (('DEV 21-23','2021','2024'),('HOLD 24-25','2024','2026')):
    m=(R.e>=a)&(R.e<b)
    print(nm,'| a) paper niyam:',s(R[m&vf].paper),f'risk {R[m&vf].risk.mean():.0f} -> {R[m&vf].paper.mean()/R[m&vf].risk.mean()*100:+.1f}%/hafta')
    print('   | b) bina VIX:',s(R[m].paper),' | c) bina stop (VIX ke saath):',s(R[m&vf].nostop))
for y,z in R[vf].groupby(R.e.dt.year): print(' saal',y,s(z.paper),'jod',round(z.paper.sum()))
