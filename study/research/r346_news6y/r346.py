"""r346 (21 Dec 2026) — 'achhi khabar ke baad kharid' ka PAKKA test: HF mveen3 Six_Year dataset (Nifty50, 2020-2026, FinBERT sentiment, roz x share),
MIT license, kisi aur ka upload. Pehle likha:
 Ghatna: share ki DIRECT khabar (direct_news_count>=1) aur net = pos - neg. ACHHI: net>=+0.5; BURI: net<=-0.5; 'SHOR': count >= apne 60 din ausat ka 3 guna.
 Bhaav: HF xxparthparekhxx day (split/bonus adj, dividend nahi) — Nifty50 share; benchmark = usi din sab 50 share ka EW.
 Kharid: (a) khabar-din ka close (agar khabar bazaar ke baad aayi to galat-fayda; isliye) (b) AGLE din ka close = asli test. Aage 1/5/20 din excess, kharch 0.2% round-trip (5/20 din ke liye).
 DEV 2020-2023, HOLDOUT 2024-2026. Mahina-cluster t. PASS (khabar se kharid kaam ka): (b) me 5d ya 20d excess - kharch > 0, t>=2 dev aur holdout +."""
import os,numpy as np,pandas as pd
H=os.path.dirname(os.path.abspath(__file__))
N=pd.read_csv('/home/claude/hf/nw/dataset/news_sentiment.csv',parse_dates=['Date'])
d=pd.read_parquet('/home/claude/hf/day.parquet');d['date']=pd.to_datetime(d.date).dt.tz_localize(None)
syms=sorted(set(N.Symbol));C=d[d.symbol.isin(syms)].pivot_table(index='date',columns='symbol',values='close',aggfunc='last').sort_index();C=C[C.index>='2019-06-01']
r=C.pct_change(fill_method=None);ew=r.mean(axis=1);D=C.index
print('news rows',len(N),N.Date.min().date(),N.Date.max().date(),'| bhaav share',C.shape[1],'/',len(syms))
N=N[N.Symbol.isin(C.columns)].copy();N['net']=N.direct_news_pos-N.direct_news_neg
N=N.sort_values(['Symbol','Date']);N['avgc']=N.groupby('Symbol').direct_news_count.transform(lambda x:x.rolling(60,min_periods=20).mean().shift())
ev={'ACHHI':N[(N.direct_news_count>=1)&(N.net>=.5)],'BURI':N[(N.direct_news_count>=1)&(N.net<=-.5)],'SHOR+':N[(N.direct_news_count>=3*N.avgc.clip(lower=.34))&(N.direct_news_count>=2)&(N.net>0)],'SHOR-':N[(N.direct_news_count>=3*N.avgc.clip(lower=.34))&(N.direct_news_count>=2)&(N.net<0)]}
cum=(1+ew.fillna(0)).cumprod();rows=[]
for k,E in ev.items():
    for _,e in E.iterrows():
        i=D.searchsorted(e.Date)
        if i>=len(D)-21: continue
        s=e.Symbol;rec=dict(kind=k,sym=s,date=D[i],day0=(r[s].iloc[i]-ew.iloc[i])*100 if D[i]==e.Date else np.nan)
        for lag in (0,1):
            b=i+lag
            for h in (1,5,20):
                j=b+h;x=(C[s].iloc[j]/C[s].iloc[b]-1)-(cum.iloc[j]/cum.iloc[b]-1)
                rec[f'L{lag}_{h}']=x*100-(0.2 if h>1 else 0)
        rows.append(rec)
X=pd.DataFrame(rows);X.to_csv(H+'/r346_events.csv',index=False);X['m']=X.date.dt.to_period('M')
def t(x,c):
    g=x.groupby('m')[c].mean().dropna();return f"{x[c].mean():+.2f}% (t {g.mean()/g.std()*len(g)**.5:.1f})"
L=[]
for k in ev:
    for part,(a,b) in (('DEV 20-23',('2020','2024')),('HOLD 24-26',('2024','2027'))):
        x=X[(X.kind==k)&(X.date>=a)&(X.date<b)]
        if len(x)<20: continue
        L.append(f"{k:6s} {part}: n{len(x):5d} | khabar-din {x.day0.mean():+.2f}% | usi din kharid: 1d {t(x,'L0_1')} 5d {t(x,'L0_5')} 20d {t(x,'L0_20')} | AGLE din kharid: 1d {t(x,'L1_1')} 5d {t(x,'L1_5')} 20d {t(x,'L1_20')}")
open(H+'/out.txt','w').write('\n'.join(L)+'\n');print('\n'.join(L))
