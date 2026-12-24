"""r498 (24 Dec 2026, i415) — bada VIDESHI holder bulk/block deal me bade paise ka hissa beche -> share agle 20/60 din.
Aarthik kaaran: ek bade vikreta ki supply (overhang) daam ko discount par dhakelti hai; supply khatam hone par waapsi — ya ulta: andar ki jaankari wala nikal raha.
NIYAM PEHLE LIKHA (nateeja se pehle):
 Data survfree/adj/bulk_block_deals 2016-Oct 2026 (NSE+BSE). Videshi = naam me MAURITIUS|SINGAPORE|PTE|LLC| LP|L.P.|PLC|SICAV|FUND (FII-type)|CAYMAN|LUXEMBOURG|
   GQG|VANGUARD|FIDELITY|MORGAN STANLEY|GOLDMAN|SOCIETE GENERALE|BNP|CITIGROUP|JPMORGAN|NORGES|ABU DHABI|GOVERNMENT OF SINGAPORE|TEMASEK|BLACKROCK|NOMURA|HSBC|UBS|CLSA|MERRILL|BOFA|INTERNATIONAL|GLOBAL|EMERGING.
 Event: us din client ka SHUDDH bikri (sell-buy) value >= Rs 100 cr (roop A) / >= Rs 500 cr (roop B). Ek share me 20 din me ek hi event.
 Maap: ev_lib (survfree, usi turnover-tercile ke liquid share se excess), agle din close entry, h=20/60, cost=0 (bacho/disha dawa) aur 0.5 (kharid).
 PASS (kharid ke liye): DEV excess >0, t>=3, 2016-19 aur 2020-24H1 dono same disha. AVOID ke liye: excess <0, t<=-3. 2 roop x 2 khidki = 4 jaanch.
 Scenario: deal din share pehle 20 din ka return (gira/chadha); deal size / T60 turnover (>=10x vs kam); bulk vs block."""
import sys,re;sys.path.insert(0,'/home/claude/market-data/study/champion')
import numpy as np,pandas as pd,ev_lib as L
b=pd.read_csv('/home/claude/survfree/adj/bulk_block_deals.csv.gz',parse_dates=['DATE'])
pat=re.compile(r'MAURITIUS|SINGAPORE|\bPTE\b|\bLLC\b|\bLP\b|L\.P\.|\bPLC\b|SICAV|CAYMAN|LUXEMBOURG|GQG|VANGUARD|FIDELITY|MORGAN STANLEY|GOLDMAN|SOCIETE GENERALE|BNP|CITIGROUP|JPMORGAN|J P MORGAN|NORGES|ABU DHABI|GOVERNMENT OF SINGAPORE|TEMASEK|BLACKROCK|NOMURA|HSBC|\bUBS\b|CLSA|MERRILL|BOFA|INTERNATIONAL|GLOBAL|EMERGING|IRELAND|CANADA|PENSION',re.I)
b['CL']=b.CLIENT_NAME.astype(str).str.upper().str.strip();b=b[b.CL.str.contains(pat)]
b['v']=b.QUANTITY*b.PRICE/1e7*np.where(b.BUY_SELL.str.upper().str.startswith('S'),1,-1)
# NSE+BSE dono me ek hi deal dohri na ho: exchange-war alag, phir client-share-din par max(NSE,BSE) nahi -> jod; BSE/NSE ek hi deal kam hota hai
g=b.groupby(['SYMBOL','DATE','CL']).agg(v=('v','sum'),kind=('KIND','first')).reset_index()
g=g[g.v>0]
print('videshi shuddh bikri client-din',len(g),'>=100cr',(g.v>=100).sum(),'>=500cr',(g.v>=500).sum())
P=L.P('2015-01-01')
def evs(m):
    z=g[m].groupby(['SYMBOL','DATE']).agg(v=('v','sum'),kind=('kind','first')).reset_index().sort_values('DATE');out=[];last={}
    for s,d,v,k in z[['SYMBOL','DATE','v','kind']].itertuples(index=False):
        if s in last and (d-last[s]).days<30: continue
        last[s]=d;out.append((s,d,v,k))
    return out
for nm,m in [('A >=100cr',g.v>=100),('B >=500cr',g.v>=500)]:
    E=evs(m);EE=[(s,d) for s,d,v,k in E];print(f'\n== {nm}: events {len(E)}')
    for c in (0,.5): P.ev(EE,hs=(20,60),cost=c,lab=f'{nm} cost{c}')
    for per in (('2016-01-01','2020-01-01'),('2020-01-01','2024-07-01')): P.ev(EE,hs=(20,60),cost=0,lab=f'{nm} {per[0][:4]}-{per[1][:4]}',per=per)
    P.ev(EE,hs=(20,60),cost=0,part='hold',lab=f'{nm} HOLDOUT')
    # scenario: pichhle 20 din
    pre={};
    for s,d,v,k in E:
        if s in P.pos:
            i=P.D.searchsorted(d,side='right')-1
            if i>20: pre[(s,d)]=P.I.iat[i,P.pos[s]]/P.I.iat[i-20,P.pos[s]]-1
    up=[e for e in EE if pre.get(e,np.nan)>0.10];dn=[e for e in EE if pre.get(e,np.nan)<-0.0];fl=[e for e in EE if 0<=pre.get(e,np.nan)<=0.10]
    for lab,x in [('pehle 20d >+10%',up),('pehle 20d 0..10%',fl),('pehle 20d <0',dn),('block',[(s,d) for s,d,v,k in E if str(k).upper()=='BLOCK']),('bulk',[(s,d) for s,d,v,k in E if str(k).upper()=='BULK'])]:
        P.ev(x,hs=(20,60),cost=0,lab=f'{nm} {lab}')
