"""r404 PLATEAU (23 Dec 2026 deep): r374 ek-din WEEKLY_IC (paper PASS) ko short m x sigma (0.75/1/1.25) x wing (1/2/3% spot) par; mahina-expiry hafte (data galti, r400) bahar; VIX 14-22.
PEHLE LIKHA: plateau = 9 me >=7 DEV ausat>0 aur t>=1.5, HOLD zyadatar >0. --- r374: — paper WEEKLY_IC (f75) ka APNA niyam asli option bhaav par (r359 me fix ±150/±300 tha).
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
    o=dict(e=e,vix=g(V,d0))
    for m in (0.75,1.0,1.25):
      for wp_ in (0.01,0.02,0.03):
        kc=atm+max(50,round(m*sig/50)*50);kp=atm-max(50,round(m*sig/50)*50)
        w=max(50,round(wp_*sp/50)*50);bc=min(kc+w,atm+500);bp=max(kp-w,atm-500)
        if bc<=kc or bp>=kp: continue
        legs=[(kc,'C',-1),(kp,'P',-1),(bc,'C',1),(bp,'P',1)]
        p0=[g(L,(d0,ot,k)) for k,ot,_ in legs]
        if np.isnan(p0).any(): continue
        credit=p0[0]+p0[1]-p0[2]-p0[3]
        if credit<=0: continue
        x=G.get(e);intr=lambda k,ot:max(0,(se-k) if ot=='C' else (k-se))
        pe=[g(L,(e,ot,k)) for k,ot,_ in legs];pe=[v if v==v else intr(k,ot) for v,(k,ot,_) in zip(pe,legs)]
        final=credit-(pe[0]+pe[1]-pe[2]-pe[3]);stopped=final
        if x is not None:
            piv=x[x.strike_price.isin([kc,kp,bc,bp])].pivot_table(index='t',columns=['ot','strike_price'],values='close').ffill()
            cols=[(ot,k) for k,ot,_ in legs]
            if all(c in piv.columns for c in cols):
                val=piv[cols[0]]+piv[cols[1]]-piv[cols[2]]-piv[cols[3]];hit=val[val>=3*credit]
                if len(hit): stopped=credit-float(hit.iloc[0])
        o[f'{m}_{wp_}']=stopped-4
    out.append(o)
R=pd.DataFrame(out);R['mon']=R.e.apply(lambda e:(e+pd.Timedelta(days=7)).month!=e.month);R=R[~R.mon&(R.vix>=14)&(R.vix<=22)];R.to_csv('r404_trades.csv',index=False)
tt=lambda x:x.mean()/x.std()*np.sqrt(len(x))
for m in (0.75,1.0,1.25):
    line=[]
    for wp_ in (0.01,0.02,0.03):
        c=f'{m}_{wp_}'
        if c not in R: continue
        a=R[R.e<'2024-01-01'][c].dropna();b=R[R.e>='2024-01-01'][c].dropna()
        line.append(f"wing{int(wp_*100)}%: D {a.mean():+.1f}(t{tt(a):.1f},n{len(a)}) H {b.mean():+.1f}(t{tt(b):.1f})")
    print(f'm {m}: '+' | '.join(line))
