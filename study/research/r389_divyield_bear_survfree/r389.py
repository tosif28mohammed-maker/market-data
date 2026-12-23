"""r389 (23 Dec 2026 Wed deep, todo HISSA 2): r070 'div yield>3% blue chip sirf bear regime me' — delisted-sahit (survfree adj 2016+) aur DIVIDEND SAHIT total return (RET_1D) par.
NOTE: surv_panel ka R = CLOSE_ADJ (sirf bhaav, dividend nahi) — isliye yahan RET_1D (dividend sahit) liya.
Niyam (r070 jaisa): har mahine ka pehla satra; top-100 (126d median turnover); trailing 252d dividend / bhaav > 3%; regime = Nifty pichhle close < 200DMA.
Agle din close se 60/250 satra total return: hi-yield EW minus baaki top-100 EW.
PEHLE LIKHA PASS: bear 250d farq >= +3 ank, alag bear-daur (lagataar mahine = ek daur) me >=2/3 +, daur-star t>=2. DEV entry 2017-01..2023-06 (exit Jul24 se pehle), HOLD entry 2023-07..2025-10."""
import pandas as pd,numpy as np,glob
RT='/home/claude/market-data'
b=pd.concat([pd.read_parquet(f,columns=['DATE','SYMBOL','SERIES','CLOSE_ADJ','CLOSE_RAW','DIV_AMOUNT','RET_1D','TURNOVER_CR','EVENT_MASK']) for f in sorted(glob.glob('/home/claude/survfree/adj/prices_*.parquet'))])
b['DATE']=pd.to_datetime(b.DATE);b=b[b.SERIES.isin(['EQ','BE','BZ'])].sort_values('SERIES').drop_duplicates(['DATE','SYMBOL'],keep='last')
bad=b.SYMBOL.str.contains('BEES|ETF|LIQUID|NIFTY|SENSEX|SILVER|GOLD')&~b.SYMBOL.isin(['GOLDIAM','SKYGOLD']);b=b[~bad]
P=lambda c:b.pivot(index='DATE',columns='SYMBOL',values=c)
C=P('CLOSE_ADJ').astype(float);CR=P('CLOSE_RAW').astype(float);DV=P('DIV_AMOUNT').astype(float).fillna(0);R=P('RET_1D').astype(float);TV=P('TURNOVER_CR').astype(float);EM=P('EVENT_MASK')
ON=C.notna();R=R.where(~(EM.fillna(False).astype(bool)),0).clip(-.6,1).fillna(0)
I=(1+R).cumprod()
yld=(DV*C/CR).fillna(0).rolling(252,min_periods=200).sum()/C
tov=TV.where(ON).rolling(126,min_periods=100).median()
nf=pd.read_csv(RT+'/data/NIFTY.csv',parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index().close
N=nf.reindex(C.index.union(nf.index)).ffill().reindex(C.index);bear=N<N.rolling(200).mean()
D=C.index;ms=[i for i in range(1,len(D)) if D[i].month!=D[i-1].month and D[i]>=pd.Timestamp('2017-01-01')]
rows=[]
for i in ms:
    t=tov.iloc[i-1][ON.iloc[i-1]].dropna();u=t.nlargest(100).index;y=yld.iloc[i-1][u]
    hi=y[y>.03].index;lo=y[y<=.03].dropna().index
    for h in (60,250):
        if i+h>=len(D): continue
        f=I.iloc[i+h][u]/I.iloc[i][u]-1
        rows.append(dict(d=D[i],h=h,bear=bool(bear.iloc[i-1]),n_hi=len(hi),hi=f[hi].mean()*100,ctl=f[lo].mean()*100,nifty=(N.iloc[i+h]/N.iloc[i]-1)*100))
z=pd.DataFrame(rows);z['x']=z.hi-z.ctl;z=z[z.n_hi>=3]
z['part']=np.where(z.d<'2023-07-01','DEV','HOLD')
# daur: lagataar bear mahine
m=z[z.h==250].sort_values('d');ep=(m.bear!=m.bear.shift()).cumsum();z=z.merge(pd.DataFrame({'d':m.d,'ep':ep.values}),on='d',how='left')
for part in ('DEV','HOLD'):
  for h in (60,250):
    for bb in (True,False):
        q=z[(z.part==part)&(z.h==h)&(z.bear==bb)]
        if len(q)<2: print(part,h,'bear' if bb else 'bull','n',len(q));continue
        e=q.groupby('ep').x.mean();t=e.mean()/e.std()*len(e)**.5 if len(e)>2 else np.nan
        print(f"{part} h{h} {'BEAR' if bb else 'bull'} mah {len(q)} daur {len(e)} | hi {q.hi.mean():+.1f} ctl {q.ctl.mean():+.1f} farq {q.x.mean():+.2f} med {q.x.median():+.2f} aage {(q.x>0).mean()*100:.0f}% | daur + {(e>0).mean()*100:.0f}% daur-t {t:+.1f} | n_hi ausat {q.n_hi.mean():.0f}")
        if bb and h==250: print('   daur-war farq:',{str(q[q.ep==k].d.min().date())+'..'+str(q[q.ep==k].d.max().date()):round(v,1) for k,v in e.items()})
z.to_csv('r389_months.csv',index=False)
