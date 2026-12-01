# ROBOT  r120 RUP-01: rupee ki badi mahina-majbooti (USDINR mahina <= -2%) ke baad Nifty/BankNifty 1/3/6 mahine
import pandas as pd, numpy as np
fx=pd.read_csv('data/macro/usdinr_daily.csv',na_values='.').dropna(); fx['d']=pd.to_datetime(fx.iloc[:,0]); fx=fx.set_index('d').iloc[:,1].astype(float)
fxm=fx.resample('ME').last().pct_change()*100
for idx in ['NIFTY','BANKNIFTY']:
    px=pd.read_csv(f'data/{idx}.csv',parse_dates=['date']).set_index('date')['close']
    m=px.resample('ME').last()
    df=pd.DataFrame({'fx':fxm,'px':m}).dropna()
    for h in (1,3,6): df[f'f{h}']=(df.px.shift(-h)/df.px-1)*100
    print(f'== {idx} {df.index[0].date()}..{df.index[-1].date()} months={len(df)}')
    for name,mask in [('rupee strong <=-2%',df.fx<=-2),('rupee strong <=-1.5%',df.fx<=-1.5),('rupee weak >=+2%',df.fx>=2),('all',df.fx==df.fx)]:
        s=df[mask]
        row=[f'{name:22s} n={len(s):3d}']
        for h in (1,3,6):
            x=s[f'f{h}'].dropna(); row.append(f'f{h}: avg {x.mean():+.2f} med {x.median():+.2f} up% {100*(x>0).mean():.0f} (n{len(x)})')
        print(' | '.join(row))
    # eras
    for a,b in [('2007','2013'),('2014','2019'),('2020','2026')]:
        s=df.loc[a:b]; st=s[s.fx<=-1.5]; 
        print(f'  era {a}-{b}: strong n={len(st)} f3 {st.f3.mean():+.2f} vs all {s.f3.mean():+.2f}; f6 {st.f6.mean():+.2f} vs all {s.f6.mean():+.2f}')
    print('  strong months list:', ', '.join(f"{d:%Y-%m}({v:+.1f})" for d,v in df[df.fx<=-2].fx.items()))
# placebo: shuffle fx labels 2000 times, chance of f3 diff >= observed
px=pd.read_csv('data/NIFTY.csv',parse_dates=['date']).set_index('date')['close'].resample('ME').last()
df=pd.DataFrame({'fx':fxm,'px':px}).dropna(); df['f3']=(df.px.shift(-3)/df.px-1)*100; df=df.dropna()
obs=df[df.fx<=-1.5].f3.mean()-df.f3.mean(); k=(df.fx<=-1.5).sum(); rng=np.random.default_rng(1)
pl=[df.f3.values[rng.choice(len(df),k,replace=False)].mean()-df.f3.mean() for _ in range(2000)]
print(f'placebo NIFTY f3 (<=-1.5%): obs diff {obs:+.2f}, p(random>=obs)={np.mean(np.array(pl)>=obs):.3f}  [overlapping 3m windows - p optimistic]')
