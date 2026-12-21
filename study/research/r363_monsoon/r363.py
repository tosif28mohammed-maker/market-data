"""r363 (21 Dec 2026) — monsoon aur bazaar (data-kami G-MONSOON band: IMD Pune 1x1 degree (NetCDF, scipy se padha; cos(lat) bhaar) roz ka gridded barish 1971-2025, imdpune.gov.in).
Pehle likha:
 Barish: har saal 1 Jun-31 Jul aur 1 Jun-30 Sep ka kul, sab zameeni grid ka seedha ausat (IMD area-weighted nahi -> andaza). LPA = 1971-2020 ausat.
 Signal 1 Aug ko pata: JJ% = Jun-Jul ka % LPA. Season% (JJAS) Oct ki shuruaat me pata.
 Bazaar (survfree 2003-2025): 'gaon' tokri = HINDUNILVR,DABUR,MARICO,M&M,ESCORTS,HEROMOTOCO,CHAMBLFERT,COROMANDEL,UPL,PIIND, EW.
  T1: 1 Aug -> 31 Dec tokri ka Nifty se farq vs JJ% (corr; kam <92% vs baaki ka ausat farq).
  T2: 1 Oct -> 31 Mar agle saal tokri farq vs Season%.
  T3: Nifty 1 Aug -> 31 Dec vs JJ%.
 n ~23 saal -> |t|>=2 aur dono aadhe (2003-14, 2015-25) ek disha ho tabhi 'kaam ka'. Warna jaankari."""
import sys,glob,numpy as np,pandas as pd
sys.path.insert(0,'/home/claude/market-data/study/champion');import surv_panel as sp
NX,NY=35,33
def year(y):
    from scipy.io import netcdf_file
    f=netcdf_file(f'/home/claude/newsrc/imd1/y{y}.bin','r',mmap=False)
    a=np.array(f.variables['RAINFALL'].data,dtype=float);a[a<-90]=np.nan;W[:]=np.cos(np.deg2rad(np.array(f.variables['LATITUDE'].data)))[:,None]
    return a,a.shape[0]
W=np.ones((NY,NX))
rows=[]
for y in range(1971,2026):
    try: a,nd=year(y)
    except FileNotFoundError: continue
    d=pd.date_range(f'{y}-01-01',periods=nd)
    land=~np.isnan(a).all(axis=0)
    jj=(d>=f'{y}-06-01')&(d<=f'{y}-07-31');js=(d>=f'{y}-06-01')&(d<=f'{y}-09-30')
    wl=np.broadcast_to(W,land.shape)[land];rows.append(dict(year=y,JJ=np.average(np.nansum(a[jj],axis=0)[land],weights=wl),JJAS=np.average(np.nansum(a[js],axis=0)[land],weights=wl)))
M=pd.DataFrame(rows).set_index('year')
L=M.loc[1971:2020].mean();M['JJp']=M.JJ/L.JJ*100;M['JJASp']=M.JJAS/L.JJAS*100
M.round(1).to_csv('r363_monsoon_pct_lpa.csv')
print(M[['JJp','JJASp']].loc[2003:].round(0).T.to_string())
known={2002:81,2009:78,2014:88,2015:86,2019:110,2020:109,2023:94,2024:108,2025:108}
print('IMD ghoshit se tulna (andaza):',{y:(round(M.JJASp.get(y,np.nan)),v) for y,v in known.items() if y in M.index})
R,TV,ON=sp.load()
B=['HINDUNILVR','DABUR','MARICO','M&M','ESCORTS','HEROMOTOCO','CHAMBLFERT','COROMANDEL','UPL','PIIND']
BR=R[[s for s in B if s in R]].mean(axis=1)
N=pd.read_csv('/home/claude/market-data/data/NIFTY.csv',parse_dates=[0]);N=N.set_index(N.columns[0]).iloc[:,3].sort_index();NR=N.pct_change().reindex(R.index)
NIF=NR.fillna(R.mean(axis=1)) if NR.isna().mean()>0.3 else NR
def win(s,a,b): z=s.loc[a:b];return (1+z.fillna(0)).prod()-1
out=[]
for y in range(2003,2026):
    if y not in M.index: continue
    t1=win(BR,f'{y}-08-01',f'{y}-12-31')-win(NIF,f'{y}-08-01',f'{y}-12-31')
    t2=win(BR,f'{y}-10-01',f'{y+1}-03-31')-win(NIF,f'{y}-10-01',f'{y+1}-03-31') if y<2025 else np.nan
    t3=win(NIF,f'{y}-08-01',f'{y}-12-31')
    out.append(dict(year=y,JJp=M.JJp[y],JJASp=M.JJASp[y],T1=t1*100,T2=t2*100,T3=t3*100))
O=pd.DataFrame(out).set_index('year');O.round(2).to_csv('r363_years.csv')
def rep(col,sig):
    z=O[[col,sig]].dropna();c=z.corr().iloc[0,1];n=len(z);t=c*np.sqrt((n-2)/(1-c*c))
    lo=z[z[sig]<92][col];hi=z[z[sig]>=92][col]
    h1=z.loc[:2014].corr().iloc[0,1];h2=z.loc[2015:].corr().iloc[0,1]
    print(f'{col} vs {sig}: n{n} corr {c:+.2f} t{t:+.2f} | aadhe: {h1:+.2f}/{h2:+.2f} | kam(<92) ausat {lo.mean():+.1f}% (n{len(lo)}) vs baaki {hi.mean():+.1f}%')
rep('T1','JJp');rep('T2','JJASp');rep('T3','JJp')
