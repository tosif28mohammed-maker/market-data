# ROBOT (kaggle_surv.yml)
"""r326b — r326 ka volatility model ASLI option bhaav par (NIFTY weekly, pawanmali EOD 2020-26). NIYAM PEHLE:
Har din close par agli expiry jiska 3<=kaarobaari din<=7 me sabse paas 5: short CE/PE = close +- 1 SD (VIX, dte), wings +2%; sabhi legs contracts>0. Expiry tak (intrinsic, expiry ke din ka index close).
Kharch: 4 leg x 0.75 point slippage + STT/brokerage ~ Rs160/65=2.5 point => 5.5 point/sauda. Nateeja = P&L / adhiktam risk.
Filter MODEL: log(VIX)-andaza > pichhle 250 din ka median (r326 wala walk-forward ridge). Dev 2020-01..2024-06.
PASS: MODEL 'haan' ka weekly-ausat t>=3, aur 'nahi' se farq t>=2; tabhi holdout (2024-07..2026)."""
import pandas as pd,numpy as np,os
from sklearn.linear_model import Ridge
RT=os.path.dirname(os.path.abspath(__file__))+'/../../../';rd=lambda p:pd.read_csv(RT+'data/'+p,parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index()
d=rd('NIFTY.csv');d=d[(d.low>0)&(d.index>='2009-01-01')];v=rd('INDIAVIX.csv').close.reindex(d.index).ffill();uv=rd('global/US_VIX.csv').close
pv=np.log(d.high/d.low)**2/(4*np.log(2))+np.log(d.open/d.close.shift())**2;ret=np.log(d.close).diff()**2
var=np.maximum(pv,ret*.5).clip(lower=1e-7);a=lambda n:np.log(np.sqrt(var.rolling(n).mean()*252)*100)
X=pd.DataFrame({'v1':a(1),'v5':a(5),'v22':a(22),'vix':np.log(v),'dvix':np.log(v/v.shift(5)),'uv':np.log(uv.reindex(d.index,method='ffill').shift(1)),'r5':d.close.pct_change(5)})
y=np.log(np.sqrt((ret.rolling(5).mean()*252).shift(-5).clip(lower=1e-6))*100);ok=X.notna().all(axis=1);P=pd.Series(np.nan,index=d.index)
for yr in range(2015,2027):
    tr=ok&y.notna()&(X.index<pd.Timestamp(f'{yr}-01-01')-pd.Timedelta(days=10));te=ok&(X.index.year==yr);mu,sd=X[tr].mean(),X[tr].std()
    if te.any(): P[te]=Ridge(alpha=10).fit((X[tr]-mu)/sd,y[tr]).predict((X[te]-mu)/sd)
E=np.log(v)-P;F=E>E.rolling(250,min_periods=120).median()
def run(nm):
    o=pd.read_parquet(f"{os.environ['OPT']}/{nm}_options_eod_2020_2026.parquet",columns=['date','expiry','strike','option_type','close','contracts','underlying_close'])
    for c in ('date','expiry'):
        o[c]=pd.to_datetime(o[c]);o[c]=(o[c].dt.tz_localize(None) if o[c].dt.tz is not None else o[c]).dt.normalize()
    u=o.groupby('date').underlying_close.first();D=u.index;o=o[o.contracts>0];G=dict(list(o.groupby(['date','expiry'])));ex=o.groupby('date').expiry.unique();rows=[]
    for i,t in enumerate(D):
        c=[(abs(n-5),n,e) for e in ex.get(t,[]) if e in u.index for n in [D.get_loc(e)-i] if 3<=n<=7]
        if not c or t not in F.index: continue
        _,n,e=min(c);g=G[t,e];S=u[t];sg=S*v[t]/100*np.sqrt(n/252);q={k:x.set_index('strike').close for k,x in g.groupby('option_type')}
        if 'CE' not in q or 'PE' not in q: continue
        nr=lambda s,K:s.index[np.abs(s.index-K).argmin()];kc,kp=nr(q['CE'],S+sg),nr(q['PE'],S-sg);wc,wp=nr(q['CE'],kc+.02*S),nr(q['PE'],kp-.02*S)
        if wc<=kc or wp>=kp: continue
        cr=q['CE'][kc]+q['PE'][kp]-q['CE'][wc]-q['PE'][wp];rk=max(wc-kc,kp-wp)-cr
        if cr<=0 or rk<=0: continue
        Z=u[e];pay=max(0,Z-kc)-max(0,Z-wc)+max(0,kp-Z)-max(0,wp-Z);rows.append((t,F[t],(cr-pay-5.5*S/24000)/rk*100,cr/rk*100,(cr-pay)/rk*100))
    return pd.DataFrame(rows,columns=['d','f','r','cr','g']).set_index('d')
def tt(x): z=x.groupby(x.index.to_period('W')).mean();return round(z.mean()/z.std()*len(z)**.5,2) if len(z)>5 else None
for nm in ['nifty','banknifty']:
    Z=run(nm);dev=Z[Z.index<'2024-07-01'];h,k=dev.r[dev.f],dev.r[~dev.f];A,B=[x.groupby(x.index.to_period('W')).mean() for x in (h,k)];td=(A.mean()-B.mean())/np.sqrt(A.var()/len(A)+B.var()/len(B))
    print(nm,'DEV sab n%d risk-par %.1f%% (bina kharch %.1f) t%s jeet %.0f%% premium/risk %.0f%%'%(len(dev),dev.r.mean(),dev.g.mean(),tt(dev.r),(dev.r>0).mean()*100,dev.cr.mean()),'| haan %.1f t%s n%d | nahi %.1f t%s | farq t%.2f'%(h.mean(),tt(h),len(h),k.mean(),tt(k),td),'| saal haan',h.groupby(h.index.year).mean().round(1).to_dict(),'sab',dev.r.groupby(dev.index.year).mean().round(1).to_dict())
    if tt(h) and tt(h)>=3 and td>=2: z=Z[Z.index>='2024-07-01'];print('   HOLDOUT sab %.1f t%s haan %.1f t%s nahi %.1f'%(z.r.mean(),tt(z.r),z.r[z.f].mean(),tt(z.r[z.f]),z.r[~z.f].mean()))
    else: print('   dev FAIL -> holdout nahi khola')
