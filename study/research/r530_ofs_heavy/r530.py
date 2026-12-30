"""r530 (30 Dec 2026 raat, Budhvaar deep) — i440: OFS-bhaari IPO mahine (pichhle 3 mahine ke issue me >=60% OFS = promoter/PE bech rahe) ke baad agle 3 mahine Nifty aur Smallcap−Nifty.
Aarthik kaaran: andar wale mehnge bhaav par bechte (market timing, Baker-Wurgler); fresh capital = company ko paisa chahiye (kam timing signal).
Data: chittorgarh cg_issue: OFS = Total − Fresh (Fresh 70-100% bhara; Fresh gayab -> mahina ginti se bahar). Issue >= Rs 300 cr (3 mahine jod) wale mahine hi.
NIYAM PEHLE LIKHA: OFSH = 3m OFS hissa >=60%; FRESH = <=30%. Tulna baaki mahino se, 3 offset non-overlap + circular-shift placebo 3000x (r511 test()).
 PASS: DEV (..2024-03) OFSH me SR (small−Nifty) baaki se <= −2 ank, chance-pctile <=0.05, dono era same disha, holdout same disha. Warna analysis/बेकार."""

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

d['fresh']=pd.to_numeric(d['Fresh Capital (Rs.cr.)'],errors='coerce');d['ofs']=(d.amt-d.fresh.clip(lower=0)).clip(lower=0)
g=d.dropna(subset=['fresh']).groupby(d.ld.dt.to_period('M'))[['amt','ofs']].sum().reindex(pd.period_range('2005-03','2026-12',freq='M'),fill_value=0)
a3=g.amt.rolling(3).sum();o3=g.ofs.rolling(3).sum();osh=(o3/a3).where(a3>=300)
X=pd.DataFrame({'osh':osh,'ratio':ratio}).join(F,how='left').dropna(subset=['osh','N'])
print('aaj OFS hissa (3m):',{str(k):round(float(v),2) for k,v in osh.iloc[-6:].items()})
print('OFSH mahine (>=60%):',len(X[X.osh>=.6]),'FRESH (<=30%):',len(X[X.osh<=.3]),'kul',len(X))
for nm,msk in [('DEV',X.index<=pd.Period('2024-03','M')),('ERA1 2007-15',(X.index<=pd.Period('2015-12','M'))),('ERA2 2016-24',(X.index>=pd.Period('2016-01','M'))&(X.index<=pd.Period('2024-03','M'))),('HOLD',X.index>=pd.Period('2024-04','M'))]:
    Z=X[msk];print(nm,'mahine',len(Z),'OFSH',int((Z.osh>=.6).sum()),'FRESH',int((Z.osh<=.3).sum()))
    for lab,fl in [('OFSH',Z.osh>=.6),('FRESH',Z.osh<=.3)]:
        for col in ['N','SR']: test(Z,fl,col,lab)
Z=X[X.index<=pd.Period('2024-03','M')]
print('DEV tercile OFS hissa -> agla 3m:',Z.groupby(pd.qcut(Z.osh,3,labels=['kam','beech','zyada']),observed=True)[['N','SR']].mean().mul(100).round(2).to_dict())
print('corr osh-ratio',round(Z.osh.corr(Z.ratio),2))
