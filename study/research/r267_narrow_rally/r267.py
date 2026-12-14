# r267 (14 Dec 2026) idea i315: Nifty up big but breadth weak & small stocks red -> next 5/20d small vs Nifty
# RULE (written before results): signal day D = Nifty ret >= +0.7%, u1000 adv/dec < 0.85, EW mean ret of rank>250 stocks < 0.
# Outcome: EW small (rank>250) fwd 5/20d minus Nifty fwd 5/20d, from close D. Controls: Nifty>=+0.7% days with A/D>=1.2.
# Non-overlap: events >= H days apart per horizon. Chance: 2000 random samples of same size from all Nifty>=+0.7% days.
# Survivorship: ranks are today's turnover ranks -> small basket biased to survivors (affects level, less the difference vs control).
import pandas as pd, numpy as np, glob, os
U='/home/claude/u500/u1000'; R=pd.read_csv(U+'/all_ranked.csv')
rk=dict(zip(R.symbol,R['rank']))
px={}
for f in glob.glob(U+'/daily/*.csv.gz'):
    s=os.path.basename(f)[:-7]
    d=pd.read_csv(f,parse_dates=['date']).set_index('date')
    p=d.adj.where(d.adj>0, d.close)
    px[s]=p
P=pd.DataFrame(px).sort_index(); P=P[P.index>='2005-01-01']
r=P.pct_change(fill_method=None); r=r.where(r.abs()<0.4)
N=pd.read_csv('/home/claude/market-data/data/NIFTY.csv',parse_dates=['date']).set_index('date').close
N=N.reindex(P.index).ffill(); nr=N.pct_change()
small=[s for s in P.columns if rk.get(s,0)>250]
adv=(r>0).sum(1); dec=(r<0).sum(1); ad=adv/dec.replace(0,np.nan)
sm=r[small].mean(1)
smi=(1+sm.fillna(0)).cumprod()
out=[]
def fwd(ser,h): return ser.shift(-h)/ser-1
V=pd.read_csv('/home/claude/market-data/data/INDIAVIX.csv',parse_dates=['date']).set_index('date').close.reindex(P.index).ffill()
dma=N.rolling(200).mean()
df=pd.DataFrame({'nr':nr,'ad':ad,'sm':sm,'cnt':r.notna().sum(1)})
for h in (5,20):
    df[f'ex{h}']=fwd(smi,h)-fwd(N,h)
df['above200']=N>dma; df['vix']=V; df['prior20']=smi/smi.shift(20)-1-(N/N.shift(20)-1)
df=df[df.cnt>=300].dropna(subset=['ex20'])
up=df[df.nr>=0.007]
sig=up[(up.ad<0.85)&(up.sm<0)]; ctl=up[up.ad>=1.2]
def nonover(x,h):
    keep=[];last=None
    for t in x.index:
        if last is None or (df.index.get_loc(t)-df.index.get_loc(last))>=h: keep.append(t);last=t
    return x.loc[keep]
rng=np.random.default_rng(0)
lines=[]
lines.append(f'days: all={len(df)} up>=0.7%={len(up)} signal={len(sig)} control(A/D>=1.2)={len(ctl)}')
for h in (5,20):
    s=nonover(sig,h); c=nonover(ctl,h); a=nonover(up,h)
    col=f'ex{h}'
    sims=[rng.choice(a[col].values,len(s)).mean() for _ in range(2000)]
    p=(np.array(sims)<=s[col].mean()).mean()
    lines.append(f'H{h}: signal n{len(s)} mean small-minus-Nifty {s[col].mean()*100:+.2f}% med {s[col].median()*100:+.2f} hit(<0) {(s[col]<0).mean():.0%} | control n{len(c)} {c[col].mean()*100:+.2f}% | all-up n{len(a)} {a[col].mean()*100:+.2f}% | chance pctile {p:.2f}')
    for nm,msk in [('2005-14',s.index.year<=2014),('2015-26',s.index.year>=2015)]:
        ss=s[msk]; lines.append(f'   era {nm}: n{len(ss)} {ss[col].mean()*100:+.2f}% hit(<0) {(ss[col]<0).mean():.0%}')
    # scenarios
    for nm,msk in [('above200',s.above200),('below200',~s.above200),('vix>=18',s.vix>=18),('vix<18',s.vix<18),('small already lagged 20d(<-3%)',s.prior20<-0.03),('small not lagged',s.prior20>=-0.03)]:
        ss=s[msk.fillna(False)]
        if len(ss): lines.append(f'   scen {nm}: n{len(ss)} {ss[col].mean()*100:+.2f}% hit(<0) {(ss[col]<0).mean():.0%}')
# also absolute small basket 20d after signal (for long-small or avoid decision)
s=nonover(sig,20); smf=fwd(smi,20).reindex(s.index); nf=fwd(N,20).reindex(s.index)
lines.append(f'abs 20d after signal: small {smf.mean()*100:+.2f}% (pos {(smf>0).mean():.0%}), Nifty {nf.mean()*100:+.2f}% (pos {(nf>0).mean():.0%})')
lines.append('recent signals: '+', '.join(str(d.date()) for d in sig.index[-8:]))
print('\n'.join(lines))
open(os.path.dirname(__file__)+'/r267_out.txt','w').write('\n'.join(lines))
# --- add-on: VIX<18 sub-scenario vs chance (all up days with vix<18)
for h in (5,20):
    col=f'ex{h}'; s=nonover(sig[sig.vix<18],h); a=nonover(up[up.vix<18],h)
    sims=[rng.choice(a[col].values,len(s)).mean() for _ in range(2000)]
    msg=f'VIX<18 H{h}: signal n{len(s)} {s[col].mean()*100:+.2f}% vs up&vix<18 n{len(a)} {a[col].mean()*100:+.2f}% chance pctile {(np.array(sims)<=s[col].mean()).mean():.2f}; eras '+' '.join(f"{nm}:n{m.sum()} {s[col][m].mean()*100:+.2f}" for nm,m in [('05-14',s.index.year<=2014),('15-26',s.index.year>=2015)])
    print(msg); open(os.path.dirname(__file__)+'/r267_out.txt','a').write('\n'+msg)
