"""Survivorship-free F&O panel (nse_hist fo/, 2010-26, hate/delisted share shamil) — SAHI safai (18 Dec 2026, r320).
Purani jaanch (r150/r160/r278/r317...) |chaal|>25% ko 0 kar deti thi -> DHFL/JET/RCOM/YESBANK/AMTEK ke ASLI crash bhi mit jaate the,
aur CNXIT/CNXINFRA/NFTYMCAP50 jaise index 'share' gin liye jaate the. Ab:
 1) index symbol bahar. 2) F&O se bahar rehkar (>10 din) lauta -> us din ka return nahi. 3) |r|>18%: u1000/u2000 adj bhaav ho to wahi.
 4) adj bhaav nahi: OI ulte anupaat me badla (OIx(1+r)~1) aur r<-30% -> split/bonus -> 0. 5) demerger haath se soochi -> 0 (mulya share-holder ko mila).
 6) baaki sab = ASLI chaal, rakho."""
import pandas as pd,numpy as np,glob,os
IDX={'CNXIT','CNXINFRA','CNXPSE','NFTYMCAP50','MINIFTY','DJIA','S&P500','FTSE100','INDIAVIX','NIFTY','BANKNIFTY','CNXBAN','JUNIOR','CNX100'}
DEMERGER={('ABFRL','2025-05-22'),('VEDL','2026-04-30'),('ADANIENT','2015-06-03'),('IDFC','2015-10-01'),('ABIRLANUVO','2016-01-20'),('CENTURYTEX','2019-10-11'),
 ('CROMPGREAV','2010-03-08'),('CROMPGREAV','2016-03-15'),('SINTEX','2017-05-25'),('TATAMOTORS','2025-10-14'),('PEL','2022-08-30'),('KPIT','2019-01-24'),
 ('TRIVENI','2011-05-03'),('SREINFRA','2011-02-10'),('IDEA','2019-03-29')}
REAL={('RANBAXY','2013-09-16')}
def load(NH='/home/claude/nse_hist',U='/home/claude/universe500',old=False):
    F=pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{NH}/fo/*.csv.gz'))]);F['date']=pd.to_datetime(F.date)
    F=F[~F.symbol.str.contains('NIFTY')]
    if not old: F=F[~(F.symbol.isin(IDX)|F.symbol.str.startswith(('CNX','NFTY')))]
    PX=F.pivot_table(index='date',columns='symbol',values='fut_close',aggfunc='last').sort_index(); OI=F.pivot_table(index='date',columns='symbol',values='fut_oi',aggfunc='last').reindex(PX.index)
    if old:
        r=PX.pct_change(fill_method=None); return PX,r.where((r.abs()<=.25)|r.isna(),0.0),[]
    R=pd.DataFrame(np.nan,index=PX.index,columns=PX.columns);log=[]
    for s in PX:
        p=PX[s].dropna();q=p/p.shift()-1;g=p.index.to_series().diff().dt.days;o=OI[s].reindex(p.index);q[g>10]=np.nan;a=None
        for d in q[q.abs()>.18].index:
            k=(s,str(d.date()));old_=q[d]
            if a is None:
                f=[x for x in (f'{U}/u1000/daily/{s}.csv.gz',f'{U}/u2000/daily/{s}.csv.gz') if os.path.exists(x)]
                a=pd.read_csv(f[0],parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index().adj if f else False
            if k in DEMERGER: q[d]=0.0;w='demerger'
            elif k in REAL: w='real'
            elif a is not False and d in a.index and a.index.get_loc(d)>0: q[d]=a.iloc[a.index.get_loc(d)]/a.iloc[a.index.get_loc(d)-1]-1;w='adj'
            elif q[d]<-.3 and abs(o[d]/o.shift()[d]*(1+q[d])-1)<.15: q[d]=0.0;w='split(OI)'
            else: w='real'
            log.append((s,k[1],round(old_,3),round(q[d],3),w))
        R[s]=q.reindex(PX.index)
    return PX,R,log
