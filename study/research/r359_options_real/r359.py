"""r359 (21 Dec 2026) — PEHLI BAAR ASLI option bhaav (data-kami G2 band): HF vigneshvi/nifty-options-data (NIFTY weekly, ATM-10..ATM+10 CE/PE,
1-min, Dec2020..Dec2025, IV+spot sahit; license nahi likha -> sirf apni jaanch, repo me kachcha data nahi). Paper ke niyam pehle Black-Scholes andaze par the.
Pehle likha:
 A) IDX_USFADE_OPT: S&P pichhla din apne 5-saal 10/90% quantile ke bahar -> 9:15 (pehla minute open) par fade disha me weekly ATM option KHARID
    (US gira -> CE, US chadha -> PE), stop premium -50% (minute low se), warna 15:15 close. Kharch: 1 tick + Rs40/lot ~ premium ka 1% round-trip maana.
 B) WEEKLY_IC (expiry se pehle din, f75 jaisa): 15:15 par ATM+-3 (150 pt) bech, ATM+-6 (300 pt) wing kharid; expiry din 15:15 par sab band.
    Mapa: points (lot 75 ka asar alag), jeet%, ausat, sabse bura, risk = wing chaudai - credit. Kharch 4 tang x ~0.5 pt.
 C) Short straddle ATM usi samay (tulna).
 Expiry din: Thursday (Sep-2025 se Tuesday), chhutti ho to pichhla kaarobaari din. DEV 2021-2023, HOLD 2024-2025."""
import os,glob,numpy as np,pandas as pd
H=os.path.dirname(os.path.abspath(__file__));RT=os.path.abspath(H+'/../../..')
P=pd.concat([pd.read_parquet(f,columns=['datetime','open','high','low','close','iv','strike_price','spot','option_type']) for f in sorted(glob.glob('/home/claude/hf/opt/NIFTY/WEEK/*.parquet'))])
P['t']=P.datetime+pd.Timedelta(hours=5,minutes=30);P['d']=P.t.dt.normalize();P['hm']=P.t.dt.hour*100+P.t.dt.minute;P['ot']=P.option_type.str[0]
P=P.drop_duplicates(['t','strike_price','ot']);print('rows',len(P),P.d.min().date(),P.d.max().date(),'din',P.d.nunique())
days=sorted(P.d.unique());dset=set(days)
def expiry_of(d):
    wd=1 if d>=pd.Timestamp('2025-09-01') else 3
    e=d+pd.Timedelta(days=(wd-d.weekday())%7)
    while e not in dset and e>d: e-=pd.Timedelta(days=1)
    return e
EXP=sorted({expiry_of(pd.Timestamp(d)) for d in days})
P=P.sort_values('t');P1515=P[P.hm<=1515].groupby(['d','ot','strike_price']).close.last()   # 15:15 tak ka aakhri bhaav (tez lookup)
G={k:g for k,g in P[(P.hm>=915)&(P.hm<=1515)].groupby('d')}
SPOT=P[P.hm<=1515].groupby('d').spot.last();SPOT0=P[P.hm>=915].groupby('d').spot.first()
def px(d,hm,ot,k,col='close'):
    try: return float(P1515.loc[(d,ot,k)])
    except KeyError: return np.nan
# --- B/C condor + straddle
R=[]
for e in EXP:
    i=days.index(e) if e in days else None
    if i is None or i==0: continue
    d0=days[i-1]
    if d0 not in SPOT.index: continue
    sp=float(SPOT[d0]);atm=round(sp/50)*50
    sc,sp_,bc,bp=px(d0,1515,'C',atm+150),px(d0,1515,'P',atm-150),px(d0,1515,'C',atm+300),px(d0,1515,'P',atm-300);ac,ap=px(d0,1515,'C',atm),px(d0,1515,'P',atm)
    if e not in SPOT.index or np.isnan([sc,sp_,bc,bp,ac,ap]).any(): continue
    se=float(SPOT[e]);iv=lambda k,ot:max(0,(se-k) if ot=='C' else (k-se))
    def ex(k,ot):
        v=px(e,1515,ot,k);return v if v==v else iv(k,ot)
    credit=sc+sp_-bc-bp;close=ex(atm+150,'C')+ex(atm-150,'P')-ex(atm+300,'C')-ex(atm-300,'P');ic=credit-close-2.0
    st=(ac+ap)-(ex(atm,'C')+ex(atm,'P'))-1.0
    R.append(dict(e=e,credit=credit,ic=ic,risk=150-credit,straddle=st,move=(se/sp-1)*100))
R=pd.DataFrame(R);R.to_csv(H+'/r359_condor.csv',index=False)
def s(x,lab,unit='pt'):
    return f"{lab}: n{len(x)} jeet {(x>0).mean():.0%} ausat {x.mean():+.1f}{unit} median {x.median():+.1f} sabse bura {x.min():+.1f} jod {x.sum():+.0f}"
print('\nB) WEEKLY IC (bech +-150, wing +-300), points prati lot-ikai:')
for part,(a,b) in (('DEV 21-23',('2021','2024')),('HOLD 24-25',('2024','2026'))):
    x=R[(R.e>=a)&(R.e<b)];print(' ',s(x.ic,part),f"| ausat credit {x.credit.mean():.1f} risk {x.risk.mean():.0f} -> return/risk {x.ic.mean()/x.risk.mean()*100:+.1f}%/hafta")
    print('  ',s(x.straddle,'C) short straddle'))
# --- A USFADE_OPT
us=pd.read_csv(f'{RT}/data/global/US_SP500.csv',parse_dates=['date']).dropna(subset=['close']).drop_duplicates('date').set_index('date').sort_index().close;mv=us.pct_change().dropna()
A=[]
for d in days:
    d=pd.Timestamp(d);pu=mv[mv.index<d]
    if not len(pu) or (d-pu.index[-1]).days>4: continue
    hist=pu[(pu.index>=d-pd.Timedelta(days=1825))&(pu.index<pu.index[-1])]
    if len(hist)<750: continue
    m=pu.iloc[-1];side=-1 if m>=hist.quantile(.9) else (1 if m<=hist.quantile(.1) else 0)
    if not side: continue
    x=G.get(d)
    if x is None or not len(x): continue
    sp=float(x.spot.iloc[0]);atm=round(sp/50)*50;ot='C' if side==1 else 'P';o=x[(x.ot==ot)&(x.strike_price==atm)]
    if len(o)<100: continue
    e=float(o.open.iloc[0]);hit=(o.low<=e*.5).any();ex=e*.5 if hit else float(o.close.iloc[-1]);A.append(dict(d=d,side=side,r=(ex/e-1)*100-1.0,hit=hit))
A=pd.DataFrame(A);A.to_csv(H+'/r359_usfade_opt.csv',index=False)
print('\nA) IDX_USFADE_OPT asli premium (% premium par):')
for part,(a,b) in (('DEV 21-23',('2021','2024')),('HOLD 24-25',('2024','2026'))):
    x=A[(A.d>=a)&(A.d<b)];print(' ',s(x.r,part,'%'),'| sirf PE(short disha):',s(x[x.side==-1].r,'','%'),'| sirf CE:',s(x[x.side==1].r,'','%'))
