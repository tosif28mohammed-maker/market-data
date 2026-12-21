"""r361 (21 Dec 2026) — Nifty50 index badlav, bada sample (data-kami G7/G-INDEXCHG band: en.wikipedia.org NIFTY_50 'Index changes' talika,
70 badlav 2005-2026 = 140 ghatna; r178 me sirf 22 yaad wali thi). Wikipedia adhoori ho sakti hai (beech ke saal kam) -> jo hai us par.
Pehle likha (r178 jaisa): t0 = laagu hone ki tareekh (effective) ke pehle ka aakhri kaarobaari din. Nifty se farq (excess):
 PRE t-20->t0, POST t0->t+20, POST60 t0->t+60. Anumaan: ADD PRE me upar, POST me palat; DEL PRE me neeche, POST me waapsi.
 t-stat tareekh-cluster par. DEV <2019, HOLD 2019+. Kaam ka tab jab POST |t|>=2 aur dono daur ek disha. Paper/asli tab bhi nahi (ghoshna din nahi pata).
Daam: survfree panel (delisted sahit), naam badle symbol jode."""
import sys,numpy as np,pandas as pd
sys.path.insert(0,'/home/claude/market-data/study/champion');import surv_panel as sp
R,TV,ON=sp.load()
MAP={'ABB India':['ABB'],'ACC':['ACC'],'Adani Enterprises':['ADANIENT'],'Adani Ports & SEZ':['MUNDRAPORT','ADANIPORTS'],'Ambuja Cements':['GUJAMBCEM','AMBUJACEM'],
'Apollo Hospitals':['APOLLOHOSP'],'Asian Paints':['ASIANPAINT'],'Aurobindo Pharma':['AUROPHARMA'],'Axis Bank':['UTIBANK','AXISBANK'],'BHEL':['BHEL'],'BSE':['BSE'],
'Bajaj Auto':['BAJAJAUTO','BAJAJ-AUTO'],'Bajaj Finance':['BAJFINANCE'],'Bajaj Finserv':['BAJAJFINSV'],'Bank of Baroda':['BANKBARODA'],'Bharat Electronics':['BEL'],
'Bharat Petroleum':['BPCL'],'Bharti Infratel':['INFRATEL'],'Bosch India':['MICO','BOSCHLTD'],'Britannia Industries':['BRITANNIA'],'Cairn India':['CAIRN'],'Coal India':['COALINDIA'],
'Colgate-Palmolive India':['COLPAL'],'DLF':['DLF'],'Dabur':['DABUR'],"Divi's Laboratories":['DIVISLAB'],"Dr. Reddy's Laboratories":['DRREDDY'],'Eicher Motors':['EICHERMOT'],
'Eternal':['ZOMATO','ETERNAL'],'GAIL':['GAIL'],'GlaxoSmithKline Pharmaceuticals':['GLAXO'],'Grasim Industries':['GRASIM'],'HDFC':['HDFC'],'HDFC Life':['HDFCLIFE'],
'Hero MotoCorp':['HEROHONDA','HEROMOTOCO'],'Hindustan Petroleum':['HINDPETRO'],'IDFC':['IDFC'],'IPCL':['IPCL'],'Idea Cellular':['IDEA'],'IndiGo':['INDIGO'],
'Indiabulls Housing Finance':['IBULHSGFIN'],'Indian Hotels Company':['INDHOTEL'],'Indian Oil Corporation':['IOC'],'IndusInd Bank':['INDUSINDBK'],'JP Associates':['JPASSOCIAT'],
'Jaiprakash Associates':['JPASSOCIAT'],'JSW Steel':['JSWSTEEL'],'Jet Airways':['JETAIRWAYS'],'Jindal Steel & Power':['JINDALSTEL'],'Jio Financial Services':['JIOFIN'],
'Kotak Mahindra Bank':['KOTAKBANK'],'LTIMindtree':['MINDTREE','LTIM'],'Lupin':['LUPIN'],'MTNL':['MTNL'],'Max Healthcare':['MAXHEALTH'],'NALCO':['NATIONALUM'],'NMDC':['NMDC'],
'NTPC':['NTPC'],'Nestlé India':['NESTLEIND'],'Oriental Bank of Commerce':['ORIENTBANK'],'Power Grid':['POWERGRID'],'Punjab National Bank':['PNB'],'Ranbaxy Laboratories':['RANBAXY'],
'Reliance Capital':['RELCAPITAL'],'Reliance Communications':['RCOM'],'Reliance Infrastructure':['REL','RELINFRA'],'Reliance Petroleum':['RPL'],'Reliance Power':['RPOWER'],
'SBI Life Insurance Company':['SBILIFE'],'Satyam Computer Services':['SATYAMCOMP'],'Sesa Goa':['SESAGOA'],'Shipping Corporation of India':['SCI'],'Shree Cement':['SHREECEM'],
'Shriram Finance':['SRTRANSFIN','SHRIRAMFIN'],'Siemens India':['SIEMENS'],'Steel Authority of India':['SAIL'],'Sterlite Industries':['STER'],'Suzlon':['SUZLON'],
'Tata Chemicals':['TATACHEM'],'Tata Communications':['VSNL','TATACOMM'],'Tata Consultancy Services':['TCS'],'Tata Consumer Products':['TATAGLOBAL','TATACONSUM'],'Tata Power':['TATAPOWER'],
'Tata Tea':['TATATEA'],'Tech Mahindra':['TECHM'],'Titan Company':['TITAN'],'Trent':['TRENT'],'UPL':['UPL'],'UltraTech Cement':['ULTRACEMCO'],'Unitech':['UNITECH'],
'United Spirits':['MCDOWELL-N','UNITDSPR'],'Vedanta':['SESAGOA','SSLT','VEDL'],'Wipro':['WIPRO'],'Yes Bank':['YESBANK'],'Zee Entertainment Enterprises':['ZEEL']}
def ret(nm):
    c=[s for s in MAP.get(nm,[]) if s in R.columns]
    if not c: return None
    x=R[c[0]].copy()
    for s in c[1:]: x=x.combine_first(R[s])
    return x
N=pd.read_csv('/home/claude/market-data/data/NIFTY.csv',parse_dates=[0]);N=N.set_index(N.columns[0]).iloc[:,3].sort_index()
NR=N.pct_change().reindex(R.index)
E=pd.read_csv('nifty50_changes_wiki.csv',parse_dates=['eff'])
rows=[];miss=[]
for _,e in E.iterrows():
    i0=R.index.searchsorted(e.eff)-1
    for nm,typ in ((e['out'],'DEL'),(e['in'],'ADD')):
        x=ret(nm)
        if x is None: miss.append(nm);continue
        def ex(a,b):
            if i0+a<1 or i0+b>=len(R): return np.nan
            s=x.iloc[i0+a+1:i0+b+1];n=NR.iloc[i0+a+1:i0+b+1]
            if s.notna().sum()<(b-a)*0.6: return np.nan
            return ((1+s.fillna(0)).prod()-(1+n.fillna(0)).prod())*100
        rows.append(dict(eff=e.eff,name=nm,type=typ,PRE=ex(-20,0),POST=ex(0,20),POST60=ex(0,60)))
D=pd.DataFrame(rows);D.round(2).to_csv('r361_events.csv',index=False)
print('ghatna',len(D),'naam nahi mila:',sorted(set(miss)))
def st(z,col):
    z=z.dropna(subset=[col]);g=z.groupby('eff')[col].mean();n=len(z)
    if len(g)<3: return f"{col} n{n}"
    return f"{col} n{n:3d} ausat {z[col].mean():+6.2f} median {z[col].median():+6.2f} upar% {100*(z[col]>0).mean():3.0f} t{g.mean()/g.std()*np.sqrt(len(g)):+.2f}"
for typ in ('ADD','DEL'):
    for nm,z in (('SAB ',D),('DEV ',D[D.eff<'2019-01-01']),('HOLD',D[D.eff>='2019-01-01'])):
        z=z[z.type==typ];print(typ,nm,' | '.join(st(z,c) for c in ('PRE','POST','POST60')))
