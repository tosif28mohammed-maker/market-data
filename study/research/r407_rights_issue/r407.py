"""r407 (23 Dec 2026 deep): RIGHTS issue ka ex/record date (survfree corporate_actions KIND RIGHTS, 283) ke baad share 20/60/120 din.
Karan-andaza: rights = company ko paisa chahiye (aksar kamzor balance sheet) + naya supply -> kamzori? ya promoter bharosa -> tezi?
PEHLE LIKHA: AVOID = 60d excess (kharch 0) <= -3, t<=-2, dono daur -; kharid = 60d (kharch 0.5) >= +3, t>=2, dono daur +."""
import sys,numpy as np,pandas as pd
sys.path.insert(0,'/home/claude/market-data/study/champion');import ev_lib as E
c=pd.read_csv('/home/claude/survfree/adj/corporate_actions.csv.gz',parse_dates=['EX_DATE']);b=c[c.KIND=='RIGHTS'].dropna(subset=['EX_DATE']).drop_duplicates(['SYMBOL','EX_DATE'])
P=E.P('2014-01-01');ev=list(zip(b.SYMBOL,b.EX_DATE));print('rights',len(ev),b.EX_DATE.dt.year.value_counts().sort_index().to_dict())
for part,per in (('dev',None),('dev',('2015-01-01','2020-01-01')),('dev',('2020-01-01','2024-07-01')),('hold',None)):
    P.ev(ev,hs=(20,60,120),part=part,per=per,cost=0,lab='[cost0] rights ex '+(per[0][:4]+'-'+per[1][:4] if per else ''),minT=.5)
