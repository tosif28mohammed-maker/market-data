"""r539 (30 Dec 2026 raat deep) — HF vigneshvi NIFTY 1-min (WEEK + MONTH, ATM±10, 2021-2025) par 5 option niyam ek saath.
PEHLE LIKHA (sab me kharch 1.5pt/tang aana-jaana; DEV 2021..2024-06, HOLD 2024-07..2025-12; PASS: DEV ausat>0 t>=2, HOLD>0, kharch 2x par DEV>0):
 B1 AI-BD057F: roz 9:20 fresh ATM straddle; 5-min combined premium < uska VWAP (din ka, combined volume se) aur < pichhle din ka low (usi strike ka combined, pichhle din data ho to; warna sirf VWAP) -> becho; 5-min close > VWAP par ya 15:25 (data 15:15) band; din me ek hi baar.
 B2 AI-4A1C15: mahine ke 2re kaarobaari din 9:30 MONTH iron fly: ATM CE+PE becho, ±500 (2%) kharido; mahina-expiry 15:15 band. Kharch 4 tang.
 B3 AI-8FDB58: roz 9:20 ATM straddle (WEEK), har tang 45% SL; ek tang SL hone par doosri tang ka SL entry bhaav (cost-to-cost); 15:15 band.
 B4 AI-BA3B81 (sirf jaankari): hafte ke shuru (expiry ke agle din 9:20) ATM ± straddle premium = 'expiry range'; expiry close kitni baar range me?
 B5 AI-CE8177: r535 base HEDGE_IC saude: VIX<15 vs 15-22 (paper VIX 11-22). PASS: VIX<15 DEV aur HOLD dono me behtar.
 Mahina-expiry ke baad wala weekly chakra (WEEK data galti) B1/B3/B4 me hataya."""
import glob,numpy as np,pandas as pd
B='/home/claude/hf/opt/NIFTY/'
def load(kind):
    P=pd.concat([pd.read_parquet(f,columns=['datetime','close','volume','strike_price','spot','option_type','strike_type']) for f in sorted(glob.glob(B+kind+'/*.parquet'))])
    P['t']=P.datetime+pd.Timedelta(hours=5,minutes=30);P['d']=P.t.dt.normalize();P['hm']=P.t.dt.hour*100+P.t.dt.minute;P['ot']=P.option_type.str[0]
    return P[(P.hm>=915)&(P.hm<=1515)].drop_duplicates(['t','strike_price','ot']).sort_values('t')
Wk=load('WEEK');days=sorted(Wk.d.unique());dset=set(days)
def wexp(d):
    wd=1 if d>=pd.Timestamp('2025-09-01') else 3
    e=d+pd.Timedelta(days=(wd-d.weekday())%7)
    while e not in dset and e>d: e-=pd.Timedelta(days=1)
    return e
def last_wd(y,m,wd):
    e=pd.Timestamp(y,m,1)+pd.offsets.MonthEnd(0)
    while e.weekday()!=wd: e-=pd.Timedelta(days=1)
    while e not in dset and e>pd.Timestamp(y,m,1): e-=pd.Timedelta(days=1)
    return e
MEXP=sorted({last_wd(d.year,d.month,1 if d>=pd.Timestamp('2025-09-01') else 3) for d in days});MEXP=[e for e in MEXP if e in dset]
bad=set()
for me in MEXP:
    i=days.index(me)
    if i+1<len(days):
        we=wexp(days[i+1])
        for d in days[i+1:]:
            if d>we: break
            bad.add(d)
tt=lambda x:x.mean()/x.std()*np.sqrt(len(x)) if len(x)>2 else np.nan
def rep(nm,R,c2):
    R=pd.DataFrame(R)
    for a,b,lab in (('2020-12-01','2024-07-01','DEV'),('2024-07-01','2026-01-01','HOLD')):
        x=R[(R.d>=a)&(R.d<b)];y=x.pnl;y2=y-c2
        print(f"{nm} {lab}: n{len(y)} ausat {y.mean():+.2f}pt t {tt(y):+.2f} | kharch2x {y2.mean():+.2f} (t {tt(y2):+.2f}) | jeet {(y>0).mean():.0%} jeet/haar {y[y>0].mean():+.1f}/{y[y<=0].mean():+.1f} bura {y.min():+.0f}")
    return R
GP={};GV={}
for k,g in Wk.groupby('d'):
    GP[k]=g.pivot_table(index='t',columns=['ot','strike_price'],values='close').sort_index().ffill()
    GV[k]=g.pivot_table(index='t',columns=['ot','strike_price'],values='volume').sort_index().fillna(0)
R1=[];R3=[];R4=[]
for i,d in enumerate(days):
    if d in bad: continue
    pv=GP[d];vv=GV[d];x=Wk[(Wk.d==d)&(Wk.hm<=920)]
    a=x[x.strike_type=='ATM']
    if not len(a): continue
    t0=a.t.max();K=float(a[a.t==t0].strike_price.iloc[0])
    if ('C',K) not in pv or ('P',K) not in pv: continue
    st=(pv[('C',K)]+pv[('P',K)]).ffill();vol=(vv[('C',K)]+vv[('P',K)]) if ('C',K) in vv else None
    # B3
    s=st.loc[t0:];c=pv[('C',K)].loc[t0:].ffill().values;p=pv[('P',K)].loc[t0:].ffill().values
    if len(c)>5 and not np.isnan(c[0]) and not np.isnan(p[0]):
        c0,p0=c[0],p[0];slc,slp=1.45*c0,1.45*p0;outc=outp=None
        for j in range(1,len(c)):
            if outc is None and c[j]>=slc: outc=c[j];slp=p0 if outp is None else slp
            if outp is None and p[j]>=slp: outp=p[j];slc=c0 if outc is None else slc
            if outc is not None and outp is not None: break
        outc=c[-1] if outc is None else outc;outp=p[-1] if outp is None else outp
        R3.append(dict(d=d,pnl=c0-outc+p0-outp-3))
    # B1 (5-min)
    s5=st.resample('5min',label='right',closed='right').last().dropna()
    v5=vol.resample('5min',label='right',closed='right').sum().reindex(s5.index).fillna(0)
    s5=s5[s5.index>=t0];v5=v5.reindex(s5.index).fillna(0)
    if len(s5)>10 and v5.sum()>0:
        vw=(s5*v5).cumsum()/v5.cumsum().replace(0,np.nan)
        pl=np.nan
        if i>0 and days[i-1] in GP and ('C',K) in GP[days[i-1]] and ('P',K) in GP[days[i-1]] and wexp(days[i-1])==wexp(d):
            pl=float((GP[days[i-1]][('C',K)]+GP[days[i-1]][('P',K)]).min())
        sig=(s5<vw)&((s5<pl) if not np.isnan(pl) else True)
        sig=sig[sig.index.hour*100+sig.index.minute<1500]
        if sig.any():
            te=sig[sig].index[0];en=float(s5[te]);after=s5[s5.index>te];ex_=after[after>vw.reindex(after.index)]
            ex=float(ex_.iloc[0]) if len(ex_) else float(st.iloc[-1])
            R1.append(dict(d=d,pnl=en-ex-3,pl=not np.isnan(pl)))
    # B4
    if i>0 and days[i-1]==wexp(days[i-1]) and days[i-1]<d:
        e=wexp(d)
        if e in GP and e!=d:
            cr=float(st.loc[t0]);sp_e=float(Wk[Wk.d==e].spot.iloc[-1]);sp0=float(a.spot.iloc[-1])
            R4.append(dict(d=d,inr=abs(sp_e-K)<=cr,inr_half=abs(sp_e-K)<=0.5*cr,cr_pct=cr/sp0))
rep('B1 straddle VWAP (AI-BD057F)',R1,3)
x=pd.DataFrame(R1);print('   prev-low shart mili',x.pl.mean().round(2))
rep('B3 9:20 straddle 45% SL + cost-to-cost (AI-8FDB58)',R3,3)
R4=pd.DataFrame(R4);print(f'B4 expiry range (ATM ± straddle): n{len(R4)} range me {R4.inr.mean():.0%}, aadhi range me {R4.inr_half.mean():.0%}, straddle ausat {R4.cr_pct.mean()*100:.2f}% spot')
# B2 monthly iron fly
M=load('MONTH');mdays=sorted(M.d.unique());GM={k:g for k,g in M.groupby('d')};R2=[]
for j in range(len(MEXP)):
    e1=MEXP[j];mm=[d for d in mdays if d.year==e1.year and d.month==e1.month]
    if len(mm)<3: continue
    d2=mm[1]
    if d2>=e1: continue
    x=GM[d2];x=x[x.hm<=930];a=x[x.strike_type=='ATM']
    if not len(a): continue
    t0=a.t.max();K=float(a[a.t==t0].strike_price.iloc[0])
    Y=pd.concat([GM[d] for d in mdays if d2<=d<=e1]);Y=Y[Y.t>=t0]
    pv=Y.pivot_table(index='t',columns=['ot','strike_price'],values='close').sort_index().ffill();spt=Y.groupby('t').spot.last().reindex(pv.index).ffill()
    legs={}
    for nm,ot,k in (('c','C',K),('p','P',K),('wc','C',K+500),('wp','P',K-500)):
        if (ot,k) in pv: v=pv[(ot,k)].ffill()
        else: v=pd.Series(np.nan,index=pv.index)
        intr=((spt-k).clip(lower=0) if ot=='C' else (k-spt).clip(lower=0))
        legs[nm]=v.fillna(intr)
    fly=legs['c']+legs['p']-legs['wc']-legs['wp'];c0=float(fly.iloc[0])
    endv=float(((spt-K).abs()).iloc[-1]);endv=min(endv,500)
    R2.append(dict(d=e1,pnl=c0-endv-6,cr=c0,mv=float(spt.iloc[-1])/float(spt.iloc[0])-1))
rep('B2 mahina iron fly ±500 (AI-4A1C15)',R2,6)
# B5
T=pd.read_csv('/home/claude/market-data/study/research/r535_hedgeic_noise/r535_base_trades.csv',parse_dates=['e'])
for lab,m in (('DEV',T.e<'2024-07-01'),('HOLD',T.e>='2024-07-01')):
    x=T[m];lo=x[x.vix<15].pnl;hi=x[x.vix>=15].pnl
    print(f'B5 HEDGE_IC {lab}: VIX<15 n{len(lo)} ausat {lo.mean():+.1f} (t {tt(lo):.2f}) | VIX 15-22 n{len(hi)} ausat {hi.mean():+.1f} (t {tt(hi):.2f})')
for n,R in (('b1',R1),('b2',R2),('b3',R3),('b4',R4)): pd.DataFrame(R).to_csv(f'r539_{n}.csv',index=False)
