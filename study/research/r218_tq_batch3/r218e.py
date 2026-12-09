"""r218e: AI-12FF95 bruised blue chips (P/B part data nahi -- sirf price): F&O panel survivorship-free (nse_hist fo 2010-26 futures close, delisted incl.).
Event: close <= 50% of 5y (1250d) high (fresh cross), entry same close, hold 250d (exit at last price if series ends). Excess vs EW F&O panel. Control: same stocks 30-40% below 5y high; 3y-high version too."""
import glob,numpy as np,pandas as pd
F=pd.concat([pd.read_csv(f) for f in sorted(glob.glob('/home/claude/nh/fo/*.csv.gz'))]); F['date']=pd.to_datetime(F.date)
PX=F.pivot_table(index='date',columns='symbol',values='fut_close',aggfunc='last').sort_index()
PX=PX.drop(columns=[c for c in PX.columns if 'NIFTY' in c],errors='ignore')
r=PX.pct_change(fill_method=None); r=r.where((r.abs()<=0.25)|r.isna(),0.0)
alive=PX.notna()
I=(1+r.fillna(0)).cumprod().where(alive)
mk=r.where(alive).mean(axis=1).fillna(0); M=(1+mk).cumprod()
H=250
def fwd(I):
    out=pd.DataFrame(np.nan,index=I.index,columns=I.columns)
    vals=I.values; n=len(vals)
    for j in range(vals.shape[1]):
        col=vals[:,j]; last=pd.Series(col).ffill().values
        lv=np.where(~np.isnan(col))[0]
        if len(lv)==0: continue
        end=lv[-1]
        for i in lv:
            k=min(i+H,n-1); kk=min(k,end)   # dead -> last price
            out.iat[i,j]=last[kk]/col[i]-1 - (M.iat[k]/M.iat[i]-1)
    return out*100-0.25
EX=fwd(I)
rows=[]
for yrs in (5,3):
    hi=I.rolling(250*yrs,min_periods=int(250*yrs*0.9)).max()
    dd=I/hi-1
    ev=(dd<=-0.5)&(dd.shift(1)>-0.5)
    ctl=(dd<=-0.3)&(dd>-0.4)&(dd.shift(1)>-0.3)
    for lab,e in (('<=-50%',ev),('ctl -30..-40%',ctl)):
        x=EX.where(e).stack().dropna(); y=x.index.get_level_values(0).year
        rows.append(dict(hi=f'{yrs}y high',grp=lab,n=len(x),mean=round(x.mean(),2),median=round(x.median(),2),beat=round((x>0).mean()*100,1),
          y_to18=round(x[y<=2018].mean(),2),y19_21=round(x[(y>=2019)&(y<=2021)].mean(),2),y22_26=round(x[y>=2022].mean(),2),
          died=int(sum(1 for (d,s) in x.index if PX[s].last_valid_index()<d+pd.Timedelta(days=360)))))
R=pd.DataFrame(rows); print(R.to_string(index=False)); R.to_csv('r218E_bruised.csv',index=False)
