"""r360 (21 Dec 2026) — sector rotation (data-kami G9 band: HF daily me ~135 NSE index). Pehle likha:
 Universe: lambi history wale sector index (AUTO, BANK, IT, PHARMA, FMCG, METAL, ENERGY, MEDIA, REALTY, PSU BANK, INFRA, PSE, MNC, CPSE,
 FINNIFTY, PVT BANK, COMMODITIES, CONSUMPTION, SERV SECTOR). Mahine ke aakhri din L mahine ka return (L=3,6,12; 12-1 bhi), top K (2,3,4) sector
 EW, agle mahine rakho. Kharch 0.2% har badlav par (ETF jaisa). Tulna: sab sector EW, aur NIFTY. Ulta (bottom K) bhi dekho.
 DEV 2006..2018, HOLD 2019..2026. Mahine ke t-stat (top-K minus EW). Index = price index (dividend nahi) -> sab par same.
 Saath me G-GSEC: NIFTY GS 10YR index ka 3-mahine trend ON/OFF -> Nifty agle mahine (macro filter), sirf jaankari."""
import pandas as pd,numpy as np
d=pd.read_parquet('/home/claude/hf/day.parquet',columns=['symbol','date','close'])
d['date']=pd.to_datetime(d.date)
SEC=['NIFTY AUTO','BANKNIFTY','NIFTY IT','NIFTY PHARMA','NIFTY FMCG','NIFTY METAL','NIFTY ENERGY','NIFTY MEDIA','NIFTY REALTY','NIFTY PSU BANK',
 'NIFTY INFRA','NIFTY PSE','NIFTY MNC','NIFTY CPSE','FINNIFTY','NIFTY PVT BANK','NIFTY COMMODITIES','NIFTY CONSUMPTION','NIFTY SERV SECTOR']
W=d[d.symbol.isin(SEC+['NIFTY','NIFTY GS 10YR'])].pivot_table(index='date',columns='symbol',values='close').sort_index()
W=W[W.index>='2005-01-01']
# safai: din-ka >25% uchhal galat data maano
r=W.pct_change();W=W.mask(r.abs()>0.25)
M=W.resample('ME').last();R=M.pct_change()
print('sector mile:',[s for s in SEC if s in M],'\nsamay',M.index[0].date(),M.index[-1].date())
S=[s for s in SEC if s in M]
def run(L,K,skip=0,bottom=False):
    sig=M[S].shift(skip)/M[S].shift(L)-1
    out=[]
    prev=set()
    for i in range(len(M)-1):
        t=M.index[i];sg=sig.iloc[i].dropna()
        if len(sg)<6: continue
        pick=set((sg.nsmallest(K) if bottom else sg.nlargest(K)).index)
        nxt=R[S].iloc[i+1]
        ret=nxt[list(pick)].mean();ew=nxt[sg.index].mean()
        turn=len(pick-prev)/K if prev else 1;prev=pick
        out.append((M.index[i+1],ret-0.002*turn*2*0.5*2/2,ew,R['NIFTY'].iloc[i+1]))
    o=pd.DataFrame(out,columns=['m','p','ew','nifty']).set_index('m')
    return o
def stat(o):
    x=o.p-o.ew;n=len(x)
    return f"n{n:3d} pick {o.p.mean()*1200:+5.1f}%/s EW {o.ew.mean()*1200:+5.1f} Nifty {o.nifty.mean()*1200:+5.1f} | farq {x.mean()*1200:+5.1f} t{x.mean()/x.std()*np.sqrt(n):+.2f}"
rows=[]
for L,skip in [(3,0),(6,0),(12,0),(12,1)]:
    for K in (2,3,4):
        for b in (False,True):
            o=run(L,K,skip,b);dv=o[o.index<'2019-01-01'];ho=o[o.index>='2019-01-01']
            line=f"L{L:2d}{'-1' if skip else '  '} K{K} {'NEECHE' if b else 'UPAR  '} DEV {stat(dv)} || HOLD {stat(ho)}"
            print(line)
            rows.append(dict(L=L,skip=skip,K=K,bottom=b,dev_farq=(dv.p-dv.ew).mean()*1200,dev_t=(dv.p-dv.ew).mean()/(dv.p-dv.ew).std()*np.sqrt(len(dv)),
                             hold_farq=(ho.p-ho.ew).mean()*1200,hold_t=(ho.p-ho.ew).mean()/(ho.p-ho.ew).std()*np.sqrt(len(ho))))
pd.DataFrame(rows).round(2).to_csv('r360_grid.csv',index=False)
# G-GSEC filter
if 'NIFTY GS 10YR' in M:
    g=M['NIFTY GS 10YR'];tr=(g/g.shift(3)-1).shift(0)
    nx=R['NIFTY'].shift(-1);z=pd.DataFrame({'tr':tr,'nx':nx}).dropna()
    for nm,zz in [('DEV',z[z.index<'2019-01-01']),('HOLD',z[z.index>='2019-01-01'])]:
        up=zz[zz.tr>0].nx;dn=zz[zz.tr<=0].nx
        print(f"GS10 trend {nm}: bond index 3m upar -> Nifty agla mahina {up.mean()*100:+.2f}% (n{len(up)}) | neeche {dn.mean()*100:+.2f}% (n{len(dn)})")
