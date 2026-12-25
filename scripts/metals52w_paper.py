"""METALS 52W paper line (22 Dec 2026, Tosif 'Haan, badlo'; study r376). Sirf PAPER, asli paisa NAHI.
Niyam (r376 jaisa): Metals & Mining share (list1000 industry, khaali ho to data/fund/dead_sector_ai.csv sector), turnover top-1000.
 Signal din ke close par: close > pichhle 250 din ka sabse ooncha close, pichhle 20 din me pehli baar, circuit din nahi (close>=high*0.999 aur +4.5%).
 Kharid agle kaarobaari din ke OPEN par, Rs 1 lakh; din me max 2 nayi (zyada turnover pehle), ek saath max 10.
 Bech: 60 kaarobaari din baad close par. Kharch 0.5% round trip. Tulna: Metals EW usi samay.
Sabut r376: L250 H60 sector-EW se DEV +3.5% (t2.3), HOLD +4.7% (t1.25), 18/18 roop +. Live signal 22 Dec 2026 ke close se (Tosif: kuch kal par mat chhodo).
Out: paper/metals52w_{state.json,trades.csv,report.md}."""
import os,sys,json,time,numpy as np,pandas as pd
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));P=os.environ.get('OUTP',R+'/paper/metals52w_');LIVE=os.environ.get('LIVE','2026-12-22')
U=os.environ.get('U500','/home/claude/universe500')
L=pd.read_csv(f'{U}/u1000/list1000.csv')
ds=pd.read_csv(R+'/data/fund/dead_sector_ai.csv')[['symbol','sector']].dropna().drop_duplicates('symbol',keep='last').set_index('symbol').sector
ind=L.set_index('symbol').industry
syms=[s for s in L.symbol if (ind.get(s)=='Metals & Mining') or (pd.isna(ind.get(s)) and ds.get(s)=='Metals & Mining')]
O,H,C,TV={},{},{},{}
if os.environ.get('SRC')=='u1000':   # local jaanch (universe500 daily files)
    for s in syms:
        f=f'{U}/u1000/daily/{s}.csv.gz'
        if os.path.exists(f):
            d=pd.read_csv(f,parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index().iloc[-520:]
            if len(d)>260: O[s],H[s],C[s],TV[s]=d.open,d.high,d.close,d.close*d.volume
else:
    import yfinance as yf
    df=None
    for a in range(3):
        try: df=yf.download([f'{s}.NS' for s in syms],period='2y',auto_adjust=True,progress=False,group_by='ticker');break
        except Exception: time.sleep(10)
    for s in syms:
        try:
            d=df[f'{s}.NS'].dropna(how='all'); d.index=pd.DatetimeIndex([x.date() for x in d.index]); d=d[~d.index.duplicated(keep='last')]   # 24 Dec: Yahoo ka aakhri din kabhi time ke saath aata tha -> alag row -> 50% filter me gir jaata
            if len(d)>260: O[s],H[s],C[s],TV[s]=d.Open,d.High,d.Close,d.Close*d.Volume
        except Exception: pass
C=pd.DataFrame(C).sort_index()
_cut=(lambda n:pd.Timestamp(n.date())+pd.Timedelta(days=0 if n.hour*60+n.minute<945 else 1))(pd.Timestamp.now('UTC').tz_localize(None)+pd.Timedelta(hours=5,minutes=30))   # 25 Dec: bazaar ke dauraan (IST 15:45 se pehle) aaj ki adhoori row mat lo
C=C[C.index<_cut]
if C.shape[1]<10: print('bhaav adhoore',C.shape);sys.exit(1)
O,H,TV=(pd.DataFrame(x).reindex(C.index) for x in (O,H,TV));D=C.index
hi=C.shift(1).rolling(250,min_periods=225).max();brk=(C>hi)&~((C>=H*0.999)&(C.pct_change()>=0.045))
fresh=brk&~brk.shift(1).rolling(20,min_periods=1).max().fillna(0).astype(bool)
st=json.load(open(P+'state.json')) if os.path.exists(P+'state.json') else dict(open={},pending=[],last=None)
tr=pd.read_csv(P+'trades.csv').to_dict('records') if os.path.exists(P+'trades.csv') else []
last=st['last'] or str((pd.Timestamp(LIVE)-pd.Timedelta(days=1)).date())
for i,day in enumerate(D):
    ds_=str(day.date())
    if ds_<=last: continue
    # 1) kal ke signal -> aaj open par kharid
    keep=[]
    for p in st['pending']:
        s=p['symbol'];o=O.at[day,s] if s in O else np.nan
        if o==o and o>0 and len(st['open'])<10: st['open'][s]=dict(buy_date=ds_,buy=float(o),qty=int(100000//o),bi=i,signal=p['signal'])
    st['pending']=[]
    # 2) 60 din pure -> close par bech
    for s,p in list(st['open'].items()):
        if i-p['bi']>=60 and C.at[day,s]==C.at[day,s]:
            c=float(C.at[day,s]);gross=(c/p['buy']-1)*100
            j=D.get_loc(pd.Timestamp(p['buy_date']));ew=(C.iloc[i]/O.iloc[j]-1).mean()*100
            tr.append(dict(symbol=s,signal=p['signal'],buy_date=p['buy_date'],buy=round(p['buy'],2),sell_date=ds_,sell=round(c,2),ret_pct=round(gross-0.5,2),metals_ew_pct=round(ew,2),pnl_rs=round(p['qty']*(c-p['buy'])-0.005*p['qty']*p['buy'],0)))
            del st['open'][s]
    # 3) aaj ke close ka signal
    if ds_>=LIVE:
        sig=[s for s in C.columns if bool(fresh.at[day,s]) and s not in st['open']]
        sig=sorted(sig,key=lambda s:-(TV[s].iloc[max(0,i-124):i+1].median() if s in TV else 0))[:2]
        st['pending']=[dict(symbol=s,signal=ds_) for s in sig]
    st['last']=ds_
json.dump(st,open(P+'state.json','w'),indent=1)
pd.DataFrame(tr,columns=['symbol','signal','buy_date','buy','sell_date','sell','ret_pct','metals_ew_pct','pnl_rs']).to_csv(P+'trades.csv',index=False)
lc=C.iloc[-1];lines=[f'# Metals 52w paper (sirf paper) — {D[-1].date()}','',f'Universe: {C.shape[1]} Metals & Mining share. Niyam: r376 (250 din nayi oonchai, 60 din rakho).','',
 f"Khule: {len(st['open'])} | kal open par kharid: {', '.join(p['symbol'] for p in st['pending']) or 'koi nahi'} | band sauda: {len(tr)}",'']
if st['open']:
    lines+=['| share | kharid din | kharid | aaj | % |','|---|---|---|---|---|']+[f"| {s} | {p['buy_date']} | {p['buy']:.1f} | {lc.get(s,np.nan):.1f} | {(lc.get(s,np.nan)/p['buy']-1)*100:+.1f} |" for s,p in st['open'].items()]
if tr:
    t=pd.DataFrame(tr);lines+=['',f"Band sauda ausat {t.ret_pct.mean():+.2f}% vs Metals EW {t.metals_ew_pct.mean():+.2f}% | jod Rs {t.pnl_rs.sum():,.0f}"]
near=(C.iloc[-1]/hi.iloc[-1]).dropna().sort_values(ascending=False)
lines+=['',"Nazar (250-din oonchai se kitna door, 3% ke andar): "+(', '.join(f"{s} {(1-v)*100:.1f}%" for s,v in near[(near>=0.97)&(near<=1.0)].items()) or 'koi nahi')]
open(P+'report.md','w').write('\n'.join(lines)+'\n');print('\n'.join(lines))
