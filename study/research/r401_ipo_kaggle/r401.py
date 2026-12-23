"""r401 (23 Dec 2026 deep, todo r164 IPO-01 + nayi IPO data: rohandeogaonkar CC BY 4.0, chittorgarh-based). Survfree panel se bhaav (delisted sahit).
Ghatna = listing din; ev_lib agle din close par kharid (din-2), benchmark usi turnover-tercile ke liquid share, kharch 0.5, t mahina-cluster.
PEHLE LIKHA (nateeje se pehle):
 H1 OFS (promoter/PE nikasi) >=75% issue ka -> 250d excess <= -5, t<=-2 => AVOID.  Tulna: fresh-capital >=75%.
 H2 QIB >=100x -> 250d >= +5, t>=2 => kharid-umeedwar; QIB <5x -> <= -5, t<=-2 => AVOID.
 H3 listing-din close issue se >=+50% (hype) -> 250d <= -5, t<=-2 => AVOID.
 H4 IPO-01 (r164 issue-price roop): pehle 252 satra me issue price se 30%+ neeche jaane wale bade IPO (issue >= 1000cr) kitne % (sirf varnan).
 DEV listing < 2023-07 (250d exit < 2024-07); HOLD baad ka."""
import sys,numpy as np,pandas as pd
sys.path.insert(0,'/home/claude/market-data/study/champion');import ev_lib as E
K='/home/claude/market-data/study/ai/ipo_kaggle/'
iss=pd.read_csv(K+'cg_issue.csv.gz',low_memory=False);sub=pd.read_csv(K+'cg_subs.csv.gz',low_memory=False);lst=pd.read_csv(K+'cg_listing.csv.gz',low_memory=False)
num=lambda s:pd.to_numeric(s.astype(str).str.replace(',','').str.replace('%','').str.extract(r'(-?[\d.]+)')[0],errors='coerce')
x=iss[['cg_ipo_id','nse_symbol','ListingDate','Issue Price (Rs.)','Issue Amount (Rs.cr.)','Offer for sale as % of Issue Amount','Fresh Capital as % of Issue Amount']].copy()
x.columns=['id','sym','ld','ip','amt','ofs','fresh'];x['ld']=pd.to_datetime(x.ld,errors='coerce',utc=True).dt.tz_localize(None).dt.normalize();x['ip']=x.ip.astype(str).str.replace(',','').str.findall(r'[\d.]+').str[-1];
for c in ('ip','amt','ofs','fresh'): x[c]=num(x[c])
s=sub[['cg_ipo_id','QIB (x)','Retail (x)','Total (x)']].copy();s.columns=['id','qib','ret','tot'];s[['qib','ret','tot']]=s[['qib','ret','tot']].apply(num)
l=lst[['cg_ipo_id','% Gain/Loss (Issue price v/s close price on Listing)']].copy();l.columns=['id','lg'];l['lg']=num(l.lg)
x=x.merge(s,on='id',how='left').merge(l,on='id',how='left');x=x.dropna(subset=['sym','ld']);x['sym']=x.sym.astype(str).str.strip().str.upper()
P=E.P('2006-01-01');x['inpanel']=x.sym.isin(P.pos);print('IPO',len(x),'panel me',int(x.inpanel.sum()),'| saal',x.ld.dt.year.min(),'-',x.ld.dt.year.max(),'| ofs/qib/lg bhare',x.ofs.notna().sum(),x.qib.notna().sum(),x.lg.notna().sum(),flush=True)
x=x[x.inpanel];ev=lambda q:list(zip(q.sym,q.ld))
G={'SAB':x,'OFS>=75':x[x.ofs>=75],'FRESH>=75':x[x.fresh>=75],'QIB>=100x':x[x.qib>=100],'QIB<5x':x[x.qib<5],'QIB 5-100x':x[(x.qib>=5)&(x.qib<100)],'LISTGAIN>=50':x[x.lg>=50],'LISTGAIN<0':x[x.lg<0]}
for k,q in G.items():
    for part in ('dev','hold'): P.ev(ev(q),hs=(60,250),part=part,lab=f'{k} (n{len(q)})',minT=.5)
# H4
b=x[x.amt>=1000];r=[]
for _,z in b.iterrows():
    j=P.pos[z.sym];i=P.D.searchsorted(z.ld)
    if i+252>=len(P.D) or not (z.ip>0): continue
    s_=P.I.iloc[i:i+253,j];c0=None
    # issue-price star: listing-din close / (1+lg) = issue
    if z.lg==z.lg: lvl=s_/s_.iloc[0]*(1+z.lg/100);r.append((z.sym,z.ld.year,(lvl.min()-1)*100,(lvl.iloc[-1]-1)*100))
r=pd.DataFrame(r,columns=['s','y','min','end']);print(f"\nH4 bade IPO (>=1000cr) n{len(r)}: pehle saal issue se 30%+ neeche gaye {(r['min']<=-30).mean()*100:.0f}%, 50%+ {(r['min']<=-50).mean()*100:.0f}%; 1 saal baad issue se upar {(r.end>0).mean()*100:.0f}% (median {r.end.median():+.1f}%)")
print(r.groupby(pd.cut(r.y,[2005,2012,2020,2026])).agg(n=('s','size'),neeche30=('min',lambda v:(v<=-30).mean()*100),end_med=('end','median')).round(1))
x.to_csv('r401_ipos.csv.gz',index=False)
