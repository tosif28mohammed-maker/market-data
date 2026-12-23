"""r394 (23 Dec 2026 deep, i415): bada holder block/bulk deal me >=1% (aur >=2%) hissa bechta hai -> share agle 5/20/60/120 din (supply dabav, baad me waapsi?).
Data: survfree bulk_block_deals 2016-26 (NSE+BSE), shares = results_financials SHARES (deal se pehle ki aakhri timahi). Same din same client BUY+SELL (intraday churn) bahar.
Seller varg: FPI (videshi naam-sanket), MF (mutual fund / AMC), BAAKI (promoter/PE/vyakti...). Ek share-ek mahina me pehla event.
ev_lib: agle din close kharid, benchmark = usi din usi turnover-tercile ke liquid share, kharch 0.5%, t = mahina-cluster. DEV deal < 2024-07 (exit bhi), HOLD alag.
PEHLE LIKHA: 'kharido' PASS = 60d excess >= +2, t>=2, 2016-19 aur 2020-24 dono +; 'bacho' (AVOID) = 60d <= -2, t<=-2, dono daur -. Warna analysis/बेकार."""
import sys,re,numpy as np,pandas as pd
sys.path.insert(0,'/home/claude/market-data/study/champion');import ev_lib as E
b=pd.read_csv('/home/claude/survfree/adj/bulk_block_deals.csv.gz',low_memory=False,parse_dates=['DATE']);b['CLIENT_NAME']=b.CLIENT_NAME.astype(str).str.upper().str.strip()
both=b.groupby(['DATE','SYMBOL','CLIENT_NAME']).BUY_SELL.nunique();both=both[both>1].index
s=b[(b.BUY_SELL.str.upper()=='SELL')].set_index(['DATE','SYMBOL','CLIENT_NAME']);s=s[~s.index.isin(both)].reset_index()
s=s.groupby(['DATE','SYMBOL','CLIENT_NAME'],as_index=False).agg(Q=('QUANTITY','sum'),P=('PRICE','mean'),KIND=('KIND','first'))
f=pd.read_csv('/home/claude/survfree/adj/results_financials.csv.gz',low_memory=False,parse_dates=['BROADCAST_DT'],usecols=['SYMBOL','BROADCAST_DT','SHARES']).dropna().sort_values('BROADCAST_DT')
s=s.sort_values('DATE');s=pd.merge_asof(s,f.rename(columns={'BROADCAST_DT':'DATE'}),on='DATE',by='SYMBOL',direction='backward')
s['pct']=s.Q/s.SHARES*100;s=s[(s.pct>0)&(s.pct<60)]
FPI=r"MAURITIUS|SINGAPORE|\bPTE\b|\bPLC\b|\bLLC\b|\bL\.?P\.?\b|SICAV|CAYMAN|GQG|GOLDMAN|MORGAN STANLEY|CITIGROUP|BNP|SOCIETE GENERALE|MERRILL|NOMURA|JPMORGAN|J P MORGAN|UBS|CLSA|VANGUARD|BLACKROCK|ABU DHABI|NORGES|GOVERNMENT OF|MACQUARIE|ABERDEEN|FIDELITY|SMALLCAP WORLD|NEW WORLD FUND|WARBURG|CARLYLE|KKR|BAIN CAPITAL|TEMASEK|GIC|CDPQ|CPP|PLATINUM|EMERGING MARKETS|INVESTCORP|BOFA|BARCLAYS|HSBC|DEUTSCHE|CREDIT SUISSE|COPTHALL|ELARA|VIRTUS|SOCIETE"
MF=r"MUTUAL FUND|\bMF\b|ASSET MANAGEMENT|AMC\b"
s['cls']=np.where(s.CLIENT_NAME.str.contains(FPI,regex=True),'FPI',np.where(s.CLIENT_NAME.str.contains(MF,regex=True),'MF','BAAKI'))
P=E.P('2015-06-01')
def evs(q):
    q=q.sort_values('DATE');q['m']=q.DATE.dt.to_period('M');q=q.drop_duplicates(['SYMBOL','m']);return list(zip(q.SYMBOL,q.DATE))
print('events:',s.groupby('cls').size().to_dict(),'| >=1%:',s[s.pct>=1].groupby('cls').size().to_dict(),flush=True)
for th in (1,2):
    for c in ('FPI','MF','BAAKI','ALL'):
        q=s[(s.pct>=th)&((s.cls==c) if c!='ALL' else True)];ev=evs(q)
        for part,per in (('dev',None),('dev',('2016-01-01','2020-01-01')),('dev',('2020-01-01','2024-07-01')),('hold',None)):
            P.ev(ev,hs=(5,20,60,120),part=part,per=per,lab=f"{c} >={th}% {per[0][:4]+'-'+per[1][:4] if per else ''}")
# chhota: 0.5-1% FPI
P.ev(evs(s[(s.pct>=.5)&(s.pct<1)&(s.cls=='FPI')]),hs=(20,60),lab='FPI 0.5-1%')
s.to_csv('r394_events.csv.gz',index=False)
