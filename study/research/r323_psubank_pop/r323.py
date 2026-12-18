"""r323 (18 Dec 2026, PSU bank FDI 49% khabar, Nifty PSU Bank +3.13%). NIYAM PEHLE: Nifty PSU Bank ka din-excess (vs Nifty Bank) >= +2.5% -> agle 5/20/60 din ka excess vs Nifty Bank.
Wajah: policy-ummeed par bhaav pehle hi chadh jaata hai (r275 jaisa 'khabar par becho') YA dheere-dheere re-rating. Gair-overlap (20 din). Dev 2012..2024-06; holdout sirf dev t>=2 par. Haalat: 60d trend, kal gira tha (bounce) ya nahi."""
import pandas as pd,numpy as np
d=pd.read_csv('/home/claude/market-data/data/indices/index_valuation.csv',low_memory=False,parse_dates=['date']);Z=d.pivot_table(index='date',columns='index',values='close',aggfunc='last').apply(pd.to_numeric,errors='coerce')
p=Z['CNX PSU Bank'].combine_first(Z['Nifty PSU Bank']);b=Z['CNX Bank'].combine_first(Z['Nifty Bank']);X=pd.DataFrame({'p':p,'b':b}).dropna();print(X.index[0],X.index[-1],len(X),X.pct_change().abs().max())
e=X.p.pct_change()-X.b.pct_change();R=X.p/X.b;f={h:(X.p.shift(-h)/X.p-X.b.shift(-h)/X.b)*100 for h in (5,20,60)};tr=R/R.shift(60)-1
dev=X.index<'2024-07-01';rng=np.random.default_rng(0)
def ev(mask):
    o=[];l=-99
    for i in np.where(mask)[0]:
        if i-l>=20:o.append(i);l=i
    return np.array(o,int)
for nm,m in [('>=2.5',e>=.025),('>=2.0',e>=.02),('>=3.5',e>=.035),('>=2.5 & kal gira',(e>=.025)&(e.shift()<-.01)),('>=2.5 & 60d trend +',(e>=.025)&(tr>0)),('>=2.5 & 60d trend -',(e>=.025)&(tr<=0)),('<=-2.5 (ulta)',e<=-.025)]:
    i=ev((m&dev).values);s=[]
    for h in (5,20,60):
        v=f[h].values[i];v=v[~np.isnan(v)];base=f[h][dev].dropna().values;pl=[rng.choice(base,len(v)).mean() for _ in range(3000)];s.append(f'{h}d {v.mean():+.2f} (med {np.median(v):+.2f}, aam {base.mean():+.2f}, pct {np.mean(np.array(pl)<v.mean()):.2f}, t {(v.mean()-base.mean())/v.std(ddof=1)*len(v)**.5:+.1f})')
    print(nm,'n',len(i),' | '.join(s))
# mukhya niyam dev 5d t 2.5 -> pehle se likhi shart ke hisaab se holdout EK baar, sirf >=2.5
h=(X.index>='2024-07-01');i=ev(((e>=.025)&h).values);print('HOLDOUT >=2.5',[(str(X.index[k].date()),round(e.iloc[k]*100,1),*[round(f[q].iloc[k],2) for q in (5,20,60)]) for k in i]);print('ausat',[round(np.nanmean(f[q].values[i]),2) for q in (5,20,60)],'aam',[round(f[q][h].mean(),2) for q in (5,20,60)])
i=ev(((e>=.025)&dev).values);v=f[5].values[i];print('dev 5d sabse bade 3 hatakar',round(np.sort(v)[:-3].mean(),2),'jeet%',round((v>0).mean()*100))
