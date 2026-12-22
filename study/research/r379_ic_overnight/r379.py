"""r379 (22 Dec 2026) — CHAMPION v3: WEEKLY_IC ka nuksaan KAHAN se aata hai? (raat ka gap vs expiry din) + 0DTE roop.
Karan (economic): option bechne wale ko raat ke gap ka jokhim uthane ka inaam milta hai (overnight risk premium); agar haar
zyadatar raat me hai aur din me kam, to expiry subah bechna (0DTE) kam jokhim de sakta hai — par premium bhi kam.
PEHLE LIKHA:
 1) Paper niyam ke har sauda (r374 jaise strike) ka P&L do hisse: d0 15:15 -> expiry din 9:20 (RAAT), 9:20 -> 15:15 (DIN). Bina stop.
 2) 0DTE roop: expiry din 9:20, VIX(pichhla close) 14-22, short spot ± max(50, 1σ) jahan σ = spot*ATM IV*sqrt(1/365), 50 ke gunak;
    wing 2% aage (ATM±500 seema); stop nuksaan 2x credit (minute); warna 15:15 band; kharch 4 pt.
 PASS (0DTE): DEV 2021-23 ausat >0 aur t>=2 AUR HOLD 2024-25 ausat >0; aur ausat/risk paper niyam se behtar. Warna FAIL.
 Ginti: is run ki 2 jaanch (r378 ke 7 ke saath kul 9)."""
import glob,numpy as np,pandas as pd,os
H=os.path.dirname(os.path.abspath(__file__))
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
Q9=P[(P.hm>=915)&(P.hm<=920)];L9=Q9.groupby(['d','ot','strike_price']).close.last();IV9=Q9.groupby(['d','ot','strike_price']).iv.last();SP9=Q9.groupby('d').spot.last()
G={k:g for k,g in P[(P.hm>=921)&(P.hm<=1515)].groupby('d')}
V=pd.read_csv(os.path.abspath(H+'/../../../data/INDIAVIX.csv'),parse_dates=['date']).set_index('date').close
def g(s,k):
    try: return float(s.loc[k])
    except KeyError: return np.nan
def legs_for(sp,iv,T):
    atm=round(sp/50)*50;sig=sp*iv/100*np.sqrt(T/365);w0=max(50,round(sig/50)*50)
    kc,kp=atm+w0,atm-w0;w=round(0.02*sp/50)*50;bc=min(kc+w,atm+500);bp=max(kp-w,atm-500)
    return atm,[(kc,'C',-1),(kp,'P',-1),(bc,'C',1),(bp,'P',1)]
def val(Lk,d,legs):
    p=[g(Lk,(d,ot,k)) for k,ot,_ in legs];return p,(p[0]+p[1]-p[2]-p[3])
A=[];B=[]
for e in EXP:
    if e not in dset: continue
    i=days.index(e)
    if i==0: continue
    d0=days[i-1];sp=g(SPOT,d0);vix=g(V,d0)
    if np.isnan(sp) or not (14<=vix<=22): continue
    atm=round(sp/50)*50;iv=np.nanmean([g(IV,(d0,'C',atm)),g(IV,(d0,'P',atm))])
    if iv==iv:
        _,legs=legs_for(sp,iv,max(1,(e-d0).days))
        p0,c0=val(L,d0,legs);p9,_=val(L9,e,legs);pe,_=val(L,e,legs)
        s9_=g(SP9,e);se_=g(SPOT,e)
        if not np.isnan(p0).any() and c0>0 and s9_==s9_ and se_==se_:
            # jo tang data ki ATM±10 seema se bahar gaya: intrinsic + 1pt (9:20) / intrinsic (15:15) — andaza, 'fb' me gina
            intr=lambda k,ot,S:max(0,(S-k) if ot=='C' else (k-S))
            fb=int(np.isnan(p9).any() or np.isnan(pe).any())
            p9=[v if v==v else intr(k,ot,s9_)+1 for v,(k,ot,_) in zip(p9,legs)];pe=[v if v==v else intr(k,ot,se_) for v,(k,ot,_) in zip(pe,legs)]
            c9=p9[0]+p9[1]-p9[2]-p9[3];ce=pe[0]+pe[1]-pe[2]-pe[3]
            A.append(dict(e=e,credit=c0,raat=c0-c9,din=c9-ce,kul=c0-ce,fb=fb,gap=abs(s9_/sp-1)*100))
    # 0DTE
    s9=g(SP9,e)
    if np.isnan(s9): continue
    a9=round(s9/50)*50;iv9=np.nanmean([g(IV9,(e,'C',a9)),g(IV9,(e,'P',a9))])
    if not iv9==iv9: continue
    _,legs=legs_for(s9,iv9,1)
    p9,c9=val(L9,e,legs);pe,ce=val(L,e,legs)
    if np.isnan(p9).any() or c9<=0: continue
    if np.isnan(pe).any(): continue
    fin=c9-ce;st=fin;x=G.get(e)
    if x is not None:
        pv=x[x.strike_price.isin([k for k,_,_ in legs])].pivot_table(index='t',columns=['ot','strike_price'],values='close').ffill()
        cols=[(ot,k) for k,ot,_ in legs]
        if all(c in pv.columns for c in cols):
            vv=pv[cols[0]]+pv[cols[1]]-pv[cols[2]]-pv[cols[3]];h=vv[vv>=3*c9]
            if len(h): st=c9-float(h.iloc[0])
    B.append(dict(e=e,credit=c9,risk=(legs[2][0]-legs[0][0])-c9,wide=legs[0][0]-a9,pnl=st-4))
A=pd.DataFrame(A);B=pd.DataFrame(B);out=[]
def Pr(*a):
    s=' '.join(str(x) for x in a);print(s);out.append(s)
def s(x):
    t=x.mean()/(x.std()/np.sqrt(len(x))) if len(x)>2 else np.nan
    return f"n{len(x):3d} jeet {(x>0).mean():.0%} ausat {x.mean():+6.1f} t {t:+.2f} median {x.median():+6.1f} bura {x.min():+7.1f}"
for nm,a,b in (('DEV 21-23','2020-12-01','2024-01-01'),('HOLD 24-25','2024-01-01','2026-01-01')):
    m=(A.e>=a)&(A.e<b);x=A[m]
    Pr(f'== {nm} paper-strike, bina stop/kharch: kul {s(x.kul)}')
    Pr(f'   RAAT (15:15->9:20): {s(x.raat)}')
    Pr(f'   DIN  (9:20->15:15): {s(x.din)}')
    Pr(f'   RAAT kharch 4pt ke baad (andaze wale tang sahit): {s(x.raat-4)} | andaza-tang wale {int(x.fb.sum())}: raat {x[x.fb==1].raat.mean():+.1f}, baaki {x[x.fb==0].raat.mean():+.1f}')
    big=x[x.gap>=0.5];Pr(f'   gap>=0.5% wale {len(big)}: raat ausat {big.raat.mean():+.1f} bura {big.raat.min():+.1f}')
    los=x[x.kul<0];Pr(f'   haar ke {len(los)} hafte: raat ka jod {los.raat.sum():+.0f}, din ka jod {los.din.sum():+.0f}')
    m=(B.e>=a)&(B.e<b);y=B[m]
    if len(y): Pr(f'   0DTE (9:20 bech, 2x stop, 4pt kharch): {s(y.pnl)} | ausat credit {y.credit.mean():.1f} risk {y.risk.mean():.0f} duri {y.wide.mean():.0f} -> {y.pnl.mean()/y.risk.mean()*100:+.1f}% risk/sauda')
A.to_csv(H+'/r379_split.csv',index=False);B.to_csv(H+'/r379_0dte.csv',index=False);open(H+'/out.txt','w').write('\n'.join(out))
