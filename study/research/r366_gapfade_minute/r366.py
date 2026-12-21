"""r366 (21 Dec 2026) — INTRA_GAPFADE (paper me chalu, live 35 din = 0.00%/sauda) ASLI 1-minute bhaav par 2022-26 (HF/Upstox). Ab tak sabut: 4 mahine ke 5-min + 3 saal ka 1-ghante proxy.
Arthik karan: subah retail ka utsaah/market-order bheed upar kholti hai, din me bikwaali aati hai.
NIYAM PEHLE LIKHA (nateeja dekhne se pehle):
 Roz us samay ki liquidity (60 din median turnover >= Rs 1 cr = A/B), gap (open/pichhla close) >=2%, sabse bade 5. 9:20 (9:19 minute close) par short.
 A (engine): stop = pehle 5 min ka high x1.005. B (r196 ka 'kaam ka'): stop = entry+2%. Nikas 15:15 candle ka ant (15:19). Target nahi.
 Bharna: stop par max(stop, us minute ka open); minute upper-circuit me jam (high=low aur din ka high, baaki din wahin) -> stop bharta NAHI, 15:19 close par nikas. Kharch 0.12% + slippage 0.05%/taraf = 0.22%. Sensitivity 0.12 / 0.32.
 MUKHYA daur 2022-01..2024-06. t din-star par (5 saude ek din = 1 namoona). PASS (rakhna): ausat net >0 aur din-t >=3, jeet >=35% aur jeet/haar>=1.8 [Tosif ki shart], 2022/2023/2024H1 teeno +. Tabhi holdout 2024-07..2026-07 ek baar. FAIL: net <=0 ya t<1.5 -> paper se hatane ka prastaav.
 2 roop -> t ki shart jaan-boojh kar 3. Seema: band share nahi (Jan 2026 se pehle delisted), short karne ki broker-anumati nahi pata (T2T/ASM), 2023-11 se 1h-proxy pehle dekha gaya.
 Phir halaat (sirf dekhne ko): gap aakaar, liquidity, Nifty gap, F&O, pichhli 20 din chaal, OVN20, akela/bheed, hafte ka din — dono aadhe (22-23Q1 / 23Q2-24H1) me ek disha."""
import sys,numpy as np,pandas as pd
H='/home/claude/hf/';C=pd.read_parquet(H+'cand.parquet').sort_values(['d','rk']);M=pd.read_parquet(H+'gapmin.parquet').sort_values(['symbol','d','m'])
HOLD='--hold' in sys.argv;C=C[(C.d>='2024-07-01')&(C.d<'2026-08-01')] if HOLD else C[C.d<'2024-07-01']
G={k:(v.m.values,v.open.values,v.high.values,v.low.values,v.close.values) for k,v in M[M.d.isin(set(C.d))].groupby(['symbol','d'])}
rows=[]
for c in C.itertuples():
    q=G.get((c.symbol,c.d))
    if q is None: continue
    m,o,h,l,cl=q;f=m<5;k=(m>=5)&(m<365)
    if f.sum()<3 or k.sum()<60: continue
    e=float(cl[f][-1]);hi=float(h[f].max());O,Hh,L_,Cc=o[k],h[k],l[k],cl[k];x=float(Cc[-1]);dh=max(hi,Hh.max());r=dict(sym=c.symbol,d=c.d,rk=c.rk,gap=float(o[0]/c.pc-1),T60=c.T60,n=c.n,ovn=c.ovn20,r20=c.r20,ex=e/x-1 if 0 else (e-x)/e,mae=dh/e-1,lock0=bool(hi==l[f].min()))
    for nm,st in (('A',hi*1.005),('B',e*1.02)):
        j=np.flatnonzero(Hh>=st);ex=x;w='band'
        if len(j):
            j=j[0];jam=Hh[j]==L_[j] and Hh[j]>=dh*.9999 and L_[j:].min()>=dh*.9999
            if not jam: ex=max(st,float(O[j]));w='SL'
            else: w='JAM'
        r[nm]=(e-ex)/e*100;r['w'+nm]=w
    rows.append(r)
T=pd.DataFrame(rows);T.to_parquet(H+('t_hold.parquet' if HOLD else 't_dev.parquet'))
# engine jaisa: pehle 5-min data wale gap>=2% me sabse bade 5
T=T[T.gap>=.02].sort_values(['d','gap'],ascending=[True,False]);T['k']=T.groupby('d').cumcount();S=T[T.k<5].copy();R=T[T.k>=5]
def st(x,col,c):
    y=x[col]-c;dd=y.groupby(x.d).mean();w,l=y[y>0],y[y<=0]
    return f"n{len(y)} din{len(dd)} ausat {y.mean():+.3f}% din-t {dd.mean()/dd.std()*len(dd)**.5:+.1f} jeet {len(w)/len(y):.0%} anupaat {w.mean()/-l.mean():.2f} SL {(x['w'+col]=='SL').mean():.0%} JAM {(x['w'+col]=='JAM').sum()} sabse bura {y.min():.1f}"
if __name__=='__main__':
    print('daur',T.d.min().date(),T.d.max().date(),'candidate',len(C),'mile',len(T))
    for col in 'AB':
        for c in (.12,.22,.32): print(col,'kharch',c,st(S,col,c))
        for y,g in S.groupby(S.d.dt.year.astype(str)+np.where(S.d.dt.month<7,'H1','H2')): print('   ',y,st(g,col,.22))
        print('  6-15ve gap:',st(R,col,.22))
        dd=((S[col]-.22)/100).groupby(S.d).sum()/5;nv=(1+dd).cumprod();yr=(nv.index[-1]-nv.index[0]).days/365.25;print('  kitaab (5 jagah, 1x paisa, tax se pehle): %/saal',round((nv.iloc[-1]**(1/yr)-1)*100,1),'DD',round((nv/nv.cummax()-1).min()*100,1),'Sharpe',round(dd.mean()/dd.std()*250**.5,2))
    if not HOLD:
        nf=pd.read_csv('/home/claude/market-data/data/NIFTY.csv',parse_dates=['date']).drop_duplicates('date').set_index('date');S['ng']=S.d.map(nf.open/nf.close.shift()-1);S['half']=S.d<'2023-04-01'
        cut={'gap':[0,.03,.05,.08,1],'T60':[0,5,25,100,1e9],'ng':[-1,-.002,.002,.005,1],'r20':[-1,0,.1,.25,9],'ovn':[-1,0,.002,.005,1],'n':[0,5,15,40,999]}
        for k,b in cut.items():
            for iv,g in S.groupby(pd.cut(S[k],b),observed=True): print(f"  {k} {iv}: n{len(g)} B {[round(float((x.B-.22).mean()),2) for x in (g[g.half],g[~g.half])]} A {[round(float((x.A-.22).mean()),2) for x in (g[g.half],g[~g.half])]}")
        for w,g in S.groupby(S.d.dt.dayofweek): print('  din',w,len(g),[round(float((x.B-.22).mean()),2) for x in (g[g.half],g[~g.half])])
