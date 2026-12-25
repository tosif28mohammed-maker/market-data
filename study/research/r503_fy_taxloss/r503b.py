"""r503b plateau/majbooti: deep 5/10/20%, T0 1/15/25 Mar, entry Mar-aakhri ya 3 din pehle; 2009 ke bina."""
import numpy as np,pandas as pd,sys
src=open('r503.py').read().split('rows=[]')[0];exec(src)
def t(s): s=s.dropna();return s.mean()/(s.std(ddof=1)/np.sqrt(len(s)))
out=[]
for deep in (.05,.1,.2):
  for d0 in (1,15,25):
    for shift in (0,3):
      rs=[]
      for y in range(2004,2027):
        t0=last_le(pd.Timestamp(f'{y}-03-{d0:02d}'));ea=last_le(pd.Timestamp(f'{y}-03-31'));ea=D[D.get_loc(ea)-shift];st=last_le(pd.Timestamp(f'{y-1}-03-31'))
        if ea<t0: ea=t0
        e=event(t0,st,ea,deep=deep);e['year']=y;rs.append(e)
      X=pd.DataFrame(rs);dv=X[X.year<=2024].B10;dx=X[(X.year<=2024)&(X.year!=2009)].B10;h=X[X.year>=2025].B10
      out.append(dict(deep=deep,t0=d0,shift=shift,dev=round(dv.mean()*100,2),t=round(t(dv),2),pos=round((dv>0).mean(),2),dev_ex09=round(dx.mean()*100,2),t_ex09=round(t(dx),2),h25=round(h.iloc[0]*100,2),h26=round(h.iloc[1]*100,2)))
      print(out[-1],flush=True)
pd.DataFrame(out).to_csv('r503b_plateau.csv',index=False)
