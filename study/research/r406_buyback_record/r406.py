"""r406 (23 Dec 2026 deep, BB-01 buyback): buyback record date (corporate_actions KIND BUYBACK, EX_DATE) ke baad share 5/20/60 din (tender ka sahara khatam -> girawat?).
ev_lib: record date ke agle din close se, tercile benchmark, kharch 0.5, mahina-t. Ghoshna tareekh data me nahi -> pehle ka hissa sirf varnan (lookahead, sauda nahi).
PEHLE LIKHA: AVOID PASS = 20d excess <= -2, t<=-2, dono daur (2016-19, 2020-24H1) -. Ulta (kharid) PASS = 20d >= +2, t>=2."""
import sys,numpy as np,pandas as pd
sys.path.insert(0,'/home/claude/market-data/study/champion');import ev_lib as E
c=pd.read_csv('/home/claude/survfree/adj/corporate_actions.csv.gz',parse_dates=['EX_DATE']);b=c[c.KIND=='BUYBACK'].dropna(subset=['EX_DATE']).drop_duplicates(['SYMBOL','EX_DATE'])
P=E.P('2014-01-01');ev=list(zip(b.SYMBOL,b.EX_DATE));print('buyback',len(ev))
for part,per in (('dev',None),('dev',('2015-01-01','2020-01-01')),('dev',('2020-01-01','2024-07-01')),('hold',None)):
    P.ev(ev,hs=(5,20,60),part=part,per=per,cost=0,lab='[cost0] record ke baad '+(per[0][:4]+'-'+per[1][:4] if per else ''),minT=.5)
# varnan: record se 20 din pehle -> record (lookahead)
pre=[(s,P.D[max(0,P.D.searchsorted(d)-21)]) for s,d in ev if P.D.searchsorted(d)>21]
P.ev(pre,hs=(20,),lab='[VARNAN] record se 20 din pehle se',minT=.5)
