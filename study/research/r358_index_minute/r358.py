"""r358 (21 Dec 2026) — ASLI 1-minute Nifty/BankNifty (HF xxparthparekhxx, Upstox, 2022-01..2026-11) par intraday niyam. Pehle likha:
 A) IDX_USFADE (engine jaisa): S&P pichhla din apne pichhle-5-saal 10%/90% quantile ke bahar -> 9:15 open par ulta, 1% stop (minute-by-minute), 15:15 close par nikas. Short-only alag.
 B) Index ORB: pehle 15 / 30 min ka high-low; uske baad pehla 1-min close range ke bahar -> us disha me, stop = range ka doosra sira, nikas 15:15. Din me ek sauda.
 Kharch 0.03% notional/sauda (future). Saal-war, jeet%, ausat jeet/haar, jod. Index par future ki jagah spot (basis farq ignore = andaza).
 DEV 2022-2024, HOLDOUT 2025-2026. PASS: dono hisse me ausat - kharch > 0, jeet/haar anupaat >= 1.3, holdout t >= 1."""
import os,numpy as np,pandas as pd
H=os.path.dirname(os.path.abspath(__file__));RT=os.path.abspath(H+'/../../..')
M=pd.read_parquet('/home/claude/hf/idx_min.parquet');M['t']=pd.to_datetime(M.timestamp).dt.tz_convert('Asia/Kolkata').dt.tz_localize(None);M['d']=M.t.dt.normalize();M['hm']=M.t.dt.hour*100+M.t.dt.minute
us=pd.read_csv(f'{RT}/data/global/US_SP500.csv',parse_dates=['date']).dropna(subset=['close']).drop_duplicates('date').set_index('date').sort_index().close;mv=us.pct_change().dropna()
C=0.03;out=[]
def stats(x,lab):
    if not len(x): return f'{lab}: n0'
    w=x[x>0];l=x[x<=0];return f"{lab}: n{len(x)} jeet {len(w)/len(x):.0%} ausat {x.mean():+.3f}% (t {x.mean()/x.std()*len(x)**.5:.1f}) jeet/haar {abs(w.mean()/l.mean()) if len(l) and len(w) else float('nan'):.2f} jod {x.sum():+.1f}%"
for sym,g in M.groupby('symbol'):
    A=[];B={15:[],30:[]}
    for d,x in g.groupby('d'):
        x=x[(x.hm>=915)&(x.hm<=1515)].sort_values('t')
        if len(x)<300: continue
        o=x.open.iloc[0];ex_close=x[x.hm<=1515].close.iloc[-1]
        # A USFADE
        pu=mv[mv.index<d]
        if len(pu) and (d-pu.index[-1]).days<=4:
            hist=pu[(pu.index>=d-pd.Timedelta(days=1825))&(pu.index<pu.index[-1])]
            if len(hist)>=750:
                lo,hi=hist.quantile(.1),hist.quantile(.9);m=pu.iloc[-1];side=-1 if m>=hi else (1 if m<=lo else 0)
                if side:
                    st=o*(1-.01*side);hit=(x.low<=st).any() if side==1 else (x.high>=st).any();ex=st if hit else ex_close
                    A.append(dict(d=d,side=side,r=side*(ex/o-1)*100-C))
        # B ORB
        for n in (15,30):
            rg=x[x.hm<915+ (n if n<45 else 0)] if n==15 else x[x.hm<945];rest=x[x.t>rg.t.iloc[-1]]
            hi_,lo_=rg.high.max(),rg.low.min();br=rest[(rest.close>hi_)|(rest.close<lo_)]
            if not len(br) or br.hm.iloc[0]>1430: continue
            b=br.iloc[0];side=1 if b.close>hi_ else -1;e=b.close;st=lo_ if side==1 else hi_;after=rest[rest.t>b.t]
            hit=(after.low<=st).any() if side==1 else (after.high>=st).any();ex=st if hit else ex_close
            B[n].append(dict(d=d,side=side,r=side*(ex/e-1)*100-C))
    A=pd.DataFrame(A);print(f'\n== {sym} (minute 2022-26)')
    for part,(a,b) in (('DEV 22-24',('2022','2025')),('HOLD 25-26',('2025','2027'))):
        x=A[(A.d>=a)&(A.d<b)];print(' USFADE',stats(x.r,part),'|',stats(x[x.side==-1].r,'sirf SHORT'),'|',stats(x[x.side==1].r,'sirf LONG'))
    for n in (15,30):
        Bn=pd.DataFrame(B[n])
        for part,(a,b) in (('DEV 22-24',('2022','2025')),('HOLD 25-26',('2025','2027'))):
            x=Bn[(Bn.d>=a)&(Bn.d<b)];print(f' ORB{n}',stats(x.r,part))
    A.to_csv(H+f'/r358_usfade_{sym}.csv',index=False)
