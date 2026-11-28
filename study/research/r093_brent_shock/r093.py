# r093 (28 Nov 21:11): CR-01 news claim (28 Nov: Brent $96+ पर Sensex -990). Test: Brent 1-day jump / Brent>52w-high / Brent>$90
# → Nifty next 1/5/20/60 din, vs all-days control and vs random same-count placebo. Rules fixed before results.
import pandas as pd, numpy as np
D='/home/claude/market-data/data/'
b=pd.read_csv(D+'global/CMD_BRENT.csv',parse_dates=['date']).set_index('date')['close'].rename('b')
n=pd.read_csv(D+'NIFTY.csv',parse_dates=['date']).set_index('date')['close'].rename('n')
df=pd.concat([n,b.shift(0)],axis=1).sort_index()
df['b']=df['b'].ffill(); df=df.dropna(subset=['n'])
# Brent US close known after India close → signal on day t, Nifty measured from t+1 close (conservative: start next day's close)
df['br1']=df['b'].pct_change()*100
df['b52']=df['b']>=df['b'].rolling(250).max()
df['b90']=df['b']>90
for h in [1,5,20,60]:
    df[f'f{h}']=(df['n'].shift(-1-h)/df['n'].shift(-1)-1)*100
df['f0']=(df['n'].shift(-1)/df['n']-1)*100  # next-day reaction
sigs={'brent+3%':df.br1>=3,'brent+5%':df.br1>=5,'brent 52wH':df.b52&~df.b52.shift(1).fillna(False).astype(bool),'brent>90 (all days)':df.b90,'brent-3%':df.br1<=-3}
eras={'2008-12':('2008','2012'),'2013-20':('2013','2020'),'2021-26':('2021','2026'),'all':('2007','2026')}
rng=np.random.default_rng(7)
for k,s in sigs.items():
    print('===',k)
    for e,(a,z) in eras.items():
        sub=df.loc[a:z]; m=s.loc[a:z]
        x=sub[m]; 
        if len(x)<5: print(' ',e,'N',len(x)); continue
        line=f'  {e:8s} N{len(x):4d} next-day {x.f0.mean():+.2f}(all {sub.f0.mean():+.2f}) '
        for h in [5,20,60]:
            pl=[sub[f'f{h}'].dropna().sample(len(x),random_state=int(rng.integers(1e9))).mean() for _ in range(200)]
            line+=f'| f{h} {x[f"f{h}"].mean():+.2f} all {sub[f"f{h}"].mean():+.2f} up% {100*(x[f"f{h}"]>0).mean():.0f} pctl {100*(np.array(pl)<x[f"f{h}"].mean()).mean():.0f} '
        print(line)
print('last date',df.index[-1].date(),'brent',round(df.b.iloc[-1],1),'1d',round(df.br1.iloc[-1],2))
