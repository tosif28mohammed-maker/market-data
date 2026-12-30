"""r535 (30 Dec 2026 Budhvaar raat deep, i437): HEDGE_IC (paper roop: 1σ short, wing +200, stop jab IC value >= 3x credit = nuksaan 2x) ki NOISE / majbooti jaanch.
Data HF vigneshvi NIFTY WEEK 1-min ATM±10 (Dec2020-Dec2025). Base = r402 (VIX 11-22, credit<=2.5x median filter, kharch 4pt, data-bahar wing +10pt/tang).
PEHLE LIKHA (nateeja dekhne se pehle):
 N1 entry samay: 9:20 / 9:45 / 10:30 / 12:00 (expiry ke agle din) -> PASS agar >=3/4 DEV t>=2 aur HOLD ausat>0 sab me.
 N2 strike jhatka: har tang ka short strike alag-alag random ±0/50/100 (seed 200) -> PASS agar DEV ausat ka 5th pct >0 aur >=80% seed t>=2.
 N3 kharch: 4 -> 8 -> 12 -> 16 pt/hafta; breakeven kharch ginna. PASS agar 8pt par DEV t>=2 (asli slippage ka dugna).
 N4 bhaav noise: har minute IC value par ±N(0, 3pt) noise (stop trigger hilta) seed 200 -> 5th pct >0.
 N5 random-entry-din placebo: hafte ke kisi bhi din (expiry se pehle) random entry, wahi niyam -> asli (agla din) placebo ke 50-95 pct me ho to 'din ka chunav' koi khaas nahi (theek), sirf jaankari.
 N6 week bootstrap (block 4 hafte) DEV+HOLD mila -> P(ausat<=0).
 Kul faisla: N1,N2,N3,N4 me >=3 PASS -> 'majboot' (paper jaari); warna nazuk.
"""
import glob,numpy as np,pandas as pd,sys
RT='/home/claude/market-data';W='/home/claude/hf/opt/NIFTY/WEEK/'
P=pd.concat([pd.read_parquet(f,columns=['datetime','close','strike_price','spot','option_type']) for f in sorted(glob.glob(W+'*.parquet'))])
P['t']=P.datetime+pd.Timedelta(hours=5,minutes=30);P['d']=P.t.dt.normalize();P['hm']=P.t.dt.hour*100+P.t.dt.minute;P['ot']=P.option_type.str[0]
P=P[(P.hm>=915)&(P.hm<=1515)].drop_duplicates(['t','strike_price','ot']).sort_values('t')
days=sorted(P.d.unique());dset=set(days)
def expiry_of(d):
    wd=1 if d>=pd.Timestamp('2025-09-01') else 3
    e=d+pd.Timedelta(days=(wd-d.weekday())%7)
    while e not in dset and e>d: e-=pd.Timedelta(days=1)
    return e
EXP=sorted({expiry_of(pd.Timestamp(d)) for d in days})
V=pd.read_csv(RT+'/data/INDIAVIX.csv',parse_dates=['date']).set_index('date').close
G={k:g for k,g in P.groupby('d')}
WK=[]
for j in range(len(EXP)-1):
    e0,e1=EXP[j],EXP[j+1];i=days.index(e0)
    if i+1>=len(days): continue
    d1=days[i+1]
    if d1>=e1: continue
    vix=V[V.index<e0].iloc[-1]
    wd=[d for d in days if d1<=d<=e1]
    Y=pd.concat([G[d] for d in wd])
    pv=Y.pivot_table(index='t',columns=['ot','strike_price'],values='close').sort_index().ffill()
    spt=Y.groupby('t').spot.last().reindex(pv.index).ffill()
    WK.append(dict(e=e1,d1=d1,vix=vix,wd=wd,pv=pv,spt=spt))
print('hafte',len(WK))
def run(w,entry_day=0,hm=920,sh=(0,0),cost=4,noise=0,rng=None,m=1.0,wing=200):
    pv,spt=w['pv'],w['spt'];wd=w['wd']
    if entry_day>=len(wd)-1 and entry_day>0: return None
    dd=wd[entry_day];idx=pv.index;ok=(idx.normalize()==dd)&((idx.hour*100+idx.minute)<=hm)
    if not ok.any(): return None
    t0=idx[ok][-1];sp=float(spt.loc[t0]);T=max(1,(w['e']-dd).days);sig=sp*w['vix']/100*np.sqrt(T/365)
    kc=int(np.ceil((sp+max(50,m*sig))/50)*50)+sh[0];kp=int(np.floor((sp-max(50,m*sig))/50)*50)-sh[1]
    if ('C',kc) not in pv or ('P',kp) not in pv: return None
    sub=pv.loc[t0:];s2=spt.loc[t0:]
    st=sub[('C',kc)]+sub[('P',kp)]
    if st.iloc[:5].isna().any(): return None
    wc,wp=kc+wing,kp-wing;inC=('C',wc) in pv;inP=('P',wp) in pv
    vc=sub[('C',wc)] if inC else (s2-wc).clip(lower=0);vp=sub[('P',wp)] if inP else (wp-s2).clip(lower=0)
    icv=(st-vc.ffill().fillna(0)-vp.ffill().fillna(0)).values;c2=icv[0]
    if c2<=0: return None
    icn=icv+(rng.normal(0,noise,len(icv)) if noise else 0);icn[0]=c2
    X=10*((not inC)+(not inP));h=np.where(icn>=3*c2)[0]
    ex=icv[h[0]] if len(h) else icv[-1]
    return dict(pnl=c2-ex-cost-X,cr=float(st.iloc[0]))
tt=lambda x:x.mean()/x.std()*np.sqrt(len(x))
def table(**kw):
    r=[]
    for w in WK:
        o=run(w,**kw)
        if o: r.append(dict(e=w['e'],vix=w['vix'],**o))
    R=pd.DataFrame(r)
    return R
base=table();med=base.cr.median()
def filt(R): return R[(R.vix>=11)&(R.vix<=22)&(R.cr<=2.5*med)]
def stat(R):
    R=filt(R);a=R[R.e<'2024-07-01'].pnl;b=R[R.e>='2024-07-01'].pnl
    return a.mean(),tt(a),len(a),b.mean(),tt(b),len(b)
f=lambda s:f"DEV {s[0]:+.1f} (t{s[1]:.2f}, n{s[2]}) | HOLD {s[3]:+.1f} (t{s[4]:.2f}, n{s[5]})"
print('BASE',f(stat(base)))
print('== N1 entry samay');n1=0
for hm in (920,945,1030,1200):
    s=stat(table(hm=hm));print(' ',hm,f(s));n1+= (s[1]>=2 and s[3]>0)
print(' N1 pass' if n1>=3 else ' N1 FAIL',n1)
print('== N3 kharch')
for c in (4,8,12,16):
    s=stat(table(cost=c));print(' ',c,f(s))
fb=filt(base);print('  breakeven kharch DEV ~',round(fb[fb.e<'2024-07-01'].pnl.mean()+4,1),'HOLD ~',round(fb[fb.e>='2024-07-01'].pnl.mean()+4,1))
rng=np.random.default_rng(7)
print('== N2 strike jhatka (200 seed)');M=[];Tt=[];H=[]
for k in range(200):
    rr=[]
    for w in WK:
        o=run(w,sh=(int(rng.choice([-100,-50,0,50,100])),int(rng.choice([-100,-50,0,50,100]))))
        if o: rr.append(dict(e=w['e'],vix=w['vix'],**o))
    s=stat(pd.DataFrame(rr));M.append(s[0]);Tt.append(s[1]);H.append(s[3])
M=np.array(M);print(f'  DEV ausat 5/50/95 pct {np.percentile(M,5):+.1f}/{np.median(M):+.1f}/{np.percentile(M,95):+.1f}; t>=2 {np.mean(np.array(Tt)>=2):.0%}; HOLD>0 {np.mean(np.array(H)>0):.0%}')
print('== N4 bhaav noise sd 3pt (200 seed)');M=[];H=[]
for k in range(200):
    s=stat(table(noise=3,rng=rng));M.append(s[0]);H.append(s[3])
M=np.array(M);print(f'  DEV 5/50/95 {np.percentile(M,5):+.1f}/{np.median(M):+.1f}/{np.percentile(M,95):+.1f}; HOLD 5pct {np.percentile(H,5):+.1f}')
print('== N5 random entry-din placebo (200 seed)');M=[]
for k in range(200):
    rr=[]
    for w in WK:
        ed=int(rng.integers(0,max(1,len(w['wd'])-1)))
        o=run(w,entry_day=ed)
        if o: rr.append(dict(e=w['e'],vix=w['vix'],**o))
    M.append(stat(pd.DataFrame(rr))[0])
M=np.array(M);print(f'  placebo DEV 5/50/95 {np.percentile(M,5):+.1f}/{np.median(M):+.1f}/{np.percentile(M,95):+.1f}; asli {stat(base)[0]:+.1f} pct {np.mean(M<stat(base)[0]):.0%}')
for ed in (1,2):
    print('  entry din +%d'%ed,f(stat(table(entry_day=ed))))
print('== N6 block bootstrap');x=filt(base).sort_values('e').pnl.values;bs=[]
for k in range(5000):
    st_=rng.integers(0,len(x)-4,len(x)//4+1);s=np.concatenate([x[i:i+4] for i in st_])[:len(x)];bs.append(s.mean())
print(f'  ausat {x.mean():+.1f}, P(<=0) {np.mean(np.array(bs)<=0):.4f}, 5pct {np.percentile(bs,5):+.1f}')
fb=filt(base);fb['yr']=fb.e.dt.year;print('saal-war',fb.groupby('yr').pnl.agg(['count','mean','sum']).round(1).to_dict('index'))
print('jeet',f"{(fb.pnl>0).mean():.0%}",'ausat jeet',round(fb[fb.pnl>0].pnl.mean(),1),'ausat haar',round(fb[fb.pnl<=0].pnl.mean(),1))
fb.to_csv('r535_base_trades.csv',index=False)
