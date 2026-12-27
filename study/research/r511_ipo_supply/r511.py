"""r511 (27 Dec 2026) i423 jugaad: IPO supply garam -> aage bazaar / small-cap kamzor? NIYAM NATEEJE SE PEHLE LIKHA.
Aarthik kaaran: (1) market timing — promoter/PE mehnge bhaav par bechte (Baker-Wurgler 2000: new-issue share -> kam aage return);
(2) nayi supply paisa sokhti (Dec 2026: FPI ka 1/3 primary me).  Data: chittorgarh mainboard IPO 2005-26 (study/ai/ipo_kaggle, issue amount, listing date).
Signal (mahine ke ant, sirf tab tak listed IPO): HOT = pichhle 3 mahine ka issue amount / (pichhle 36 mahine ka mahina-avg x3) ; (min 24 mahine itihaas).
  HOT >= 2.0 ; COLD <= 0.5.  Agla 3 mahina (signal ke agle din se): Nifty return; Smallcap100 - Nifty (2012+ index close, price).
Tests (4): HOT vs baaki Nifty; HOT vs baaki small-Nifty; COLD vs baaki dono.  Non-overlapping: har 3ra mahina (3 offset ka average bhi).
PASS: dev (signal <= 2024-03, window 2024-06 tak khatam) me farq ka chance-pctile <=0.0125 (Bonferroni 4) ya t<=-3, dono daur (2007-15 / 2016-24) same disha;
holdout (2024-04..) same disha.  Fir champion me: HOT par small/COMBO hissa kam karna jaanchna. Caveat: 2012-14 IPO sookha (n kam), price index (dividend nahi)."""
import numpy as np,pandas as pd
d=pd.read_csv('/home/claude/market-data/study/ai/ipo_kaggle/cg_issue.csv.gz',low_memory=False)
d['ld']=pd.to_datetime(d.ListingDate.str[:10],errors='coerce');d['amt']=pd.to_numeric(d['Total Issue Amount (Incl.Firm reservations) (Rs.cr.)'],errors='coerce')
d=d.dropna(subset=['ld','amt']);d=d[d.ld<='2026-12-24']
m=d.groupby(d.ld.dt.to_period('M')).amt.sum();m=m.reindex(pd.period_range('2005-03','2026-12',freq='M'),fill_value=0)
s3=m.rolling(3).sum();base=m.shift(3).rolling(36,min_periods=24).mean()*3;ratio=(s3/base).replace(np.inf,np.nan)
nf=pd.read_csv('/home/claude/market-data/data/NIFTY.csv',parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index()
nf=nf['adj'].where(nf['adj']>0,nf['close']) if 'adj' in nf else nf.close
v=pd.read_csv('/home/claude/market-data/data/indices/index_valuation.csv',low_memory=False,usecols=['date','index','close']);v['date']=pd.to_datetime(v.date)
sc=v[v['index'].isin(['CNX Smallcap','NIFTY Smallcap 100','Nifty Smallcap 100'])].drop_duplicates('date').set_index('date').sort_index().close
def fwd3(s):
    me=s.resample('ME').last();return me.shift(-3)/me-1
F=pd.DataFrame({'N':fwd3(nf),'SC':fwd3(sc)});F.index=F.index.to_period('M');F['SR']=F.SC-F.N
X=pd.DataFrame({'ratio':ratio}).join(F,how='left').dropna(subset=['ratio','N'])
print('aaj ratio (Dec 2026):',round(ratio.iloc[-1],2),'| Nov',round(ratio.iloc[-2],2),'| pichhle 12 mahine:',ratio.iloc[-12:].round(2).tolist())
print('HOT mahine:',[str(p) for p in X.index[X.ratio>=2]])
rng=np.random.default_rng(1)
def test(Z,flag,col,lab):
    out=[]
    for off in range(3):
        z=Z.iloc[off::3].dropna(subset=[col]);f=flag.reindex(z.index).values
        if f.sum()<2 or (~f).sum()<2: continue
        out.append((z[col][f].mean(),z[col][~f].mean(),int(f.sum()),len(z)))
    if not out: return None
    a=np.mean([o[0] for o in out]);b=np.mean([o[1] for o in out]);d0=a-b
    z=Z.dropna(subset=[col]);f=flag.reindex(z.index).values;pl=[]
    for _ in range(3000):  # block shuffle: signal series ko circular shift
        k=rng.integers(6,len(z)-6);ff=np.roll(f,k);pl.append(z[col][ff].mean()-z[col][~ff].mean())
    dd=z[col][f].mean()-z[col][~f].mean();pc=(np.array(pl)<=dd).mean()
    print(f'  {lab} {col}: signal {a*100:+.2f}% baaki {b*100:+.2f}% farq {d0*100:+.2f} (n_sig/offset ~{out[0][2]} of {out[0][3]}) | sab-mahine farq {dd*100:+.2f} chance-pctile(niche) {pc:.3f}')
    return dd
for nm,msk in [('DEV',X.index<=pd.Period('2024-03','M')),('ERA1 2007-15',(X.index<=pd.Period('2015-12','M'))),('ERA2 2016-24',(X.index>=pd.Period('2016-01','M'))&(X.index<=pd.Period('2024-03','M'))),('HOLD',X.index>=pd.Period('2024-04','M'))]:
    Z=X[msk];print(nm,'mahine',len(Z),'HOT',int((Z.ratio>=2).sum()),'COLD',int((Z.ratio<=.5).sum()))
    for lab,fl in [('HOT',Z.ratio>=2),('COLD',Z.ratio<=.5)]:
        for col in ['N','SR']: test(Z,fl,col,lab)
# scenario: ratio tercile (dev)
Z=X[X.index<=pd.Period('2024-03','M')];t=pd.qcut(Z.ratio,3,labels=['thanda','beech','garam'])
print('DEV tercile agla 3m (overlap):',Z.groupby(t,observed=True)[['N','SR']].mean().mul(100).round(2).to_dict())
for th in [1.5,2.5,3.0]:
    f=Z.ratio>=th;print(f' sensitivity HOT>={th}: n{int(f.sum())} N {Z.N[f].mean()*100:+.2f} vs {Z.N[~f].mean()*100:+.2f} | SR {Z.SR[f].mean()*100:+.2f} vs {Z.SR[~f].mean()*100:+.2f}')
# Step 3 scenario (baad me jodi, post-hoc): HOT mahino ko Nifty ki 200DMA doori se baanto
dm=(nf/nf.rolling(200).mean()-1).resample('ME').last();dm.index=dm.index.to_period('M')
X['dma']=dm.reindex(X.index)
H=X[(X.ratio>=2)&(X.index<=pd.Period('2024-03','M'))]
for lab,f in [('dma>=+10%',H.dma>=.10),('dma 0..10%',(H.dma>=0)&(H.dma<.10)),('dma<0',H.dma<0)]:
    print('HOT dev',lab,'n',int(f.sum()),'N',round(H.N[f].mean()*100,2),'SR',round(H.SR[f].mean()*100,2))
B=X[(X.ratio<2)&(X.index<=pd.Period('2024-03','M'))]
for lab,f in [('dma>=+10%',B.dma>=.10),('dma 0..10%',(B.dma>=0)&(B.dma<.10)),('dma<0',B.dma<0)]:
    print('non-HOT dev',lab,'n',int(f.sum()),'N',round(B.N[f].mean()*100,2),'SR',round(B.SR[f].mean()*100,2))
print('aaj dma',round(X.dma.iloc[-1]*100,1) if X.dma.notna().any() else None, dm.iloc[-1])
