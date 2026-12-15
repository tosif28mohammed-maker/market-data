# r271 (15 Dec 2026) NEW idea from today's market: KOSPI -3.48% (AI-spending fear) while Sensex only -0.17% ("AI rotation to India").
# RULE (written before results):
#  Event D = Indian trading day where Asia AI-heavy index fell hard the same calendar day:
#    KOSPI <= -3% OR TAIEX <= -3%  (Korea/Taiwan close before India closes).
#  Split by India's own reaction that day (Sensex close-to-close):
#    RESILIENT: Sensex >= -0.3%;  MID: -1%..-0.3%;  FELL: Sensex <= -1%.
#  Outcome: Sensex close D -> D+1, D+5, D+20 (and u1000 equal-weight for breadth). Non-overlapping per horizon.
#  Chance: 3000 random same-size samples from ALL days (and from all Asia<=-3% days) -> percentile.
#  Eras 1998-2012 / 2013-2026. Scenarios: Sensex above/below 200DMA; INR that day (weak/strong); India VIX >=/<18 (2008+);
#  US S&P prior night down >=1% or not; Sensex prior 20d trend.
#  Trade idea to judge with Tosif's bar: long Sensex/Nifty at close D, exit D+5 (cost 0.1%); target hit +2% before -1% stop within 5d.
import pandas as pd, numpy as np, os
G='/home/claude/market-data/data/global/'
def L(f):
    d=pd.read_csv(f,parse_dates=['date']).set_index('date'); p=d.adj.where(d.adj>0,d.close); return p[~p.index.duplicated()]
S=L(G+'IN_SENSEX.csv'); K=L(G+'KR_KOSPI.csv'); T=L(G+'TW_TAIEX.csv'); SP=L(G+'US_SP500.csv'); FX=L(G+'FX_USDINR.csv')
V=L('/home/claude/market-data/data/INDIAVIX.csv')
S=S[S.index>='1998-01-01']
sr=S.pct_change(); sr=sr.where(sr.abs()<0.2)
kr=K.pct_change().reindex(S.index); tr=T.pct_change().reindex(S.index)   # same-date only (no ffill: holiday->NaN)
spr=SP.pct_change(); spprev=spr.reindex(S.index - pd.Timedelta(days=1), method='ffill'); spprev.index=S.index  # last US close before India day
fxr=FX.pct_change().reindex(S.index)
df=pd.DataFrame({'sr':sr,'kr':kr,'tr':tr,'sp':spprev.values,'fx':fxr,'vix':V.reindex(S.index).ffill(),
                 'a200':S>S.rolling(200).mean(),'p20':S/S.shift(20)-1})
for h in (1,5,20): df[f'f{h}']=S.shift(-h)/S-1
# hit test: +2% target before -1% stop within 5 days using closes (approx)
def hit(i):
    base=S.iloc[i]; 
    for j in range(1,6):
        if i+j>=len(S): return np.nan
        r=S.iloc[i+j]/base-1
        if r<=-0.01: return 0
        if r>=0.02: return 1
    return 0.5
df['pos']=np.arange(len(df))
asia=df[(df.kr<=-0.03)|(df.tr<=-0.03)].copy()
asia['grp']=np.where(asia.sr>=-0.003,'RESILIENT',np.where(asia.sr<=-0.01,'FELL','MID'))
def nonover(x,h):
    keep=[];last=-999
    for t,p in zip(x.index,x.pos):
        if p-last>=h: keep.append(t); last=p
    return x.loc[keep]
rng=np.random.default_rng(1); out=[]
allc=df.dropna(subset=['f20'])
out.append(f'Asia<=-3% days: {len(asia)}  groups: '+str(asia.grp.value_counts().to_dict()))
for h in (1,5,20):
    c=f'f{h}'; base_all=allc[c].values; base_as=asia[c].dropna().values
    out.append(f'--- H{h}: all-days mean {np.nanmean(base_all)*100:+.2f}%  all-Asia-fall {np.nanmean(base_as)*100:+.2f}%')
    for g in ('RESILIENT','MID','FELL'):
        x=nonover(asia[asia.grp==g].dropna(subset=[c]),h); n=len(x)
        if n<3: continue
        m=x[c].mean(); sims=np.array([rng.choice(base_all,n).mean() for _ in range(3000)]); p=(sims>=m).mean()
        sims2=np.array([rng.choice(base_as,n).mean() for _ in range(3000)]); p2=(sims2>=m).mean()
        e1=x[x.index.year<=2012][c]; e2=x[x.index.year>=2013][c]
        out.append(f' {g:9s} n{n} mean {m*100:+.2f}% med {x[c].median()*100:+.2f} up {(x[c]>0).mean():.0%} | p(all) {p:.3f} p(asia) {p2:.3f} | 98-12 n{len(e1)} {e1.mean()*100:+.2f} | 13-26 n{len(e2)} {e2.mean()*100:+.2f}')
        if g=='RESILIENT' and h in (5,20):
            for nm,msk in [('above200',x.a200),('below200',~x.a200),('INR weak(>+0.3%)',x.fx>0.003),('INR not weak',x.fx<=0.003),
                           ('US prior night<=-1%',x.sp<=-0.01),('US prior ok',x.sp>-0.01),('VIX>=18',x.vix>=18),('VIX<18',x.vix<18),
                           ('Sensex 20d up',x.p20>0),('Sensex 20d down',x.p20<=0)]:
                xx=x[msk.fillna(False)]
                if len(xx)>=3: out.append(f'     scen {nm}: n{len(xx)} {xx[c].mean()*100:+.2f}% up {(xx[c]>0).mean():.0%}')
# trade stats for RESILIENT long D->D+5
x=nonover(asia[asia.grp=='RESILIENT'].dropna(subset=['f5']),5)
x['hit']=[hit(int(p)) for p in x.pos]; net=x.f5-0.001
w=net[net>0]; l=net[net<=0]
out.append(f'TRADE long close D->D+5 (RESILIENT): n{len(x)} net {net.mean()*100:+.2f}% win {len(w)/len(x):.0%} avgW {w.mean()*100:.2f} avgL {l.mean()*100:.2f}; +2%/-1% target-first {(x.hit==1).mean():.0%} stop-first {(x.hit==0).mean():.0%}')
out.append('recent RESILIENT: '+', '.join(f'{d.date()}({r*100:+.1f}/{s*100:+.1f})' for d,r,s in zip(asia[asia.grp=="RESILIENT"].index[-8:],asia[asia.grp=="RESILIENT"].kr[-8:],asia[asia.grp=="RESILIENT"].sr[-8:])))
txt='\n'.join(out); print(txt); open(os.path.dirname(os.path.abspath(__file__))+'/r271_out.txt','w').write(txt)
# add-on: chance check for the two best-looking sub-scenarios (5d, 20d) + 2026 live events
for h in (5,20):
    c=f'f{h}'; x=nonover(asia[asia.grp=='RESILIENT'].dropna(subset=[c]),h)
    for nm,msk in [('INR not weak',x.fx<=0.003),('US prior ok',x.sp>-0.01)]:
        xx=x[msk.fillna(False)]; m=xx[c].mean()
        sims=np.array([rng.choice(allc[c].values,len(xx)).mean() for _ in range(3000)])
        e1=xx[xx.index.year<=2012][c]; e2=xx[xx.index.year>=2013][c]
        print(f'H{h} {nm}: n{len(xx)} {m*100:+.2f} p {(sims>=m).mean():.3f} | 98-12 n{len(e1)} {e1.mean()*100:+.2f} | 13-26 n{len(e2)} {e2.mean()*100:+.2f}')
y=asia[asia.index.year==2026]; print('2026 Asia<=-3% days', len(y), y.grp.value_counts().to_dict(), 'f5 mean', round(y.f5.mean()*100,2), 'f5 RESILIENT', round(y[y.grp=="RESILIENT"].f5.mean()*100,2))
