# r545 i441 (chauda roop): YEN CARRY UNWIND jhatka -> Bharat. Niyam nateeje se pehle likha (31 Dec 2026).
# Aarthik kaaran: yen sasta udhaar lekar EM me lagaya paisa (carry) — yen tezi se mehenga ho to log EM bechkar udhaar chukate
#   (Aug 2024 jaisa). Dawa (i441): Fed+BoJ ek saath kasav -> agle mahine FPI bikri, India EEM se kamzor.
# Trigger: USDJPY 20 din badlav <= -4% (yen >=4% mazboot), pehla din; agla trigger kam se kam 60 kaarobari din baad.
# Nateeje (trigger din close se): Sensex 20d/60d (INR); EEM 20/60d (USD); India-USD (Sensex/USDINR) - EEM excess 20/60d;
#   FPI net agle kalendar mahine (tapetide 2014+) vs sab mahino ka median.
# Tulna: utne hi random din (shuffle 5000) — percentile. DEV = trigger < 2024-07-01, HOLD = baad (Aug 2024 isi me).
# PASS (pehle se): DEV me Sensex 20d ya India-EEM 20d ausat negative, shuffle percentile <=0.05, aur HOLD me disha same.
# Scenarios: trigger par Sensex 200DMA ke upar/neeche; US VIX >=20 / <20.
import pandas as pd, numpy as np
G='../../../data/global/'
def L(f):
    d=pd.read_csv(G+f,parse_dates=['date']).set_index('date'); s=d.adj.where(d.adj>0,d.close); return s[~s.index.duplicated()].sort_index()
jpy=L('FX_USDJPY.csv'); sx=L('IN_SENSEX.csv'); eem=L('ETF_EM_EEM.csv'); inr=L('FX_USDINR.csv'); vix=L('US_VIX.csv')
df=pd.concat(dict(jpy=jpy,sx=sx,eem=eem,inr=inr,vix=vix),axis=1).ffill().dropna()
df=df[df.index.isin(sx.index)]  # Bharat kaarobari din
df['j20']=df.jpy/df.jpy.shift(20)-1
df['sxusd']=df.sx/df.inr
for h in (20,60):
    df[f'sx{h}']=df.sx.shift(-h)/df.sx-1
    df[f'em{h}']=df.eem.shift(-h)/df.eem-1
    df[f'ex{h}']=(df.sxusd.shift(-h)/df.sxusd-1)-df[f'em{h}']
df['dma']=df.sx>df.sx.rolling(200).mean()
cand=df.index[df.j20<=-0.04]; trig=[]; last=None
pos={d:i for i,d in enumerate(df.index)}
for d in cand:
    if last is None or pos[d]-pos[last]>=60: trig.append(d); last=d
E=df.loc[trig].copy()
print('trigger:',len(E)); print(E[['j20','sx20','sx60','ex20','ex60','dma','vix']].round(3).to_string())
rng=np.random.default_rng(3)
def chk(lab,mask_all,ev):
    base=df[mask_all].dropna(subset=['sx60','ex60'])
    for c in ['sx20','sx60','em20','ex20','ex60']:
        e=ev[c].dropna(); 
        if len(e)==0: continue
        sims=[base[c].sample(len(e),random_state=int(rng.integers(1e9))).mean() for _ in range(3000)]
        print(f"{lab:5s} {c}: n{len(e)} ausat {e.mean()*100:+.2f}% (aam {base[c].mean()*100:+.2f}%) jeet {(e>0).mean():.0%} percentile {(np.array(sims)<e.mean()).mean():.3f}")
dev=df.index<'2024-07-01'
chk('DEV',dev,E[E.index<'2024-07-01']); chk('HOLD',~dev,E[E.index>='2024-07-01'])
D=E[E.index<'2024-07-01']
for nm,m in [('200DMA upar',D.dma),('200DMA neeche',~D.dma),('USVIX>=20',D.vix>=20),('USVIX<20',D.vix<20)]:
    x=D[m]; print(f"scenario {nm}: n{len(x)} sx20 {x.sx20.mean()*100:+.2f} sx60 {x.sx60.mean()*100:+.2f} ex20 {x.ex20.mean()*100:+.2f}")
# FPI agle mahine
f=pd.read_csv('../../../data/fii/fii_monthly_tapetide.csv'); f['m']=pd.PeriodIndex(f.month,freq='M')
med=f.fii_net_cr.median(); out=[]
for d in trig:
    nm=pd.Period(d,freq='M')+1; r=f[f.m==nm]
    if len(r): out.append((str(d.date()),float(r.fii_net_cr.iloc[0])))
print('FPI agle mahine (cr):',out,'| sab mahino ka median',round(med))
# 2026 ke haal: aaj ka j20
print('aaj USDJPY',round(df.jpy.iloc[-1],2),'20d badlav',round(df.j20.iloc[-1]*100,2),'%')
