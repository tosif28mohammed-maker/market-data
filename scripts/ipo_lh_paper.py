"""PAPER BOOK IPO-LH (r335, 19 Dec 2026): naya mainboard IPO, listing ke 120 satra me pehli baar listing-din ke CLOSE ke upar close -> agle din close par kharid, 120 satra rakho, 10 jagah, khaali paisa NIFTYBEES, kharch 0.25% har taraf. Virtual Rs 10 lakh.
Backtest (sab 308 IPO 2016-Jun24, band hue shamil): 35.8%/saal DD -41 vs NIFTYBEES 15.8%/-38 (mahina-t 3.2), random IPO usi umar 24.9 (95pct 31.3). PAR: 15+ roop me se, ghatna-star par 120 din median excess -1.8 (t 1.7), K30 par t 1.7, 2016-24 hi -> SIRF PAPER, asli paisa nahi. 2024-07 ke baad ka hissa khola nahi.
Faisla: 30 band saude ya 12 mahine par. Niyam bina d06 badlega nahi. Out: paper/ipo_lh_{state.json,history.csv,trades.csv,report.md}"""
import json,glob,os,sys,time,pandas as pd
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));P=R+'/paper/ipo_lh_';CAP=1_000_000;COST=.0025;K=10;H=120;START='2026-12-21'
L=pd.DataFrame(json.load(open(sorted(glob.glob(R+'/data/ipo/raw/*_past.json'))[-1])));L['ld']=pd.to_datetime(L.listingDate,format='%d-%b-%Y',errors='coerce');L=L[L.ld.notna()&(L.securityType=='Equity')].drop_duplicates('symbol').set_index('symbol').ld
st=json.load(open(P+'state.json')) if os.path.exists(P+'state.json') else dict(cash_units=None,cash=CAP,pos={},last='2026-12-18',seen=[],start=None,nb0=None)
now=pd.Timestamp.now();cand=[s for s in L.index if (now-L[s]).days<=200];syms=sorted(set(cand)|set(st['pos']))
import yfinance as yf
px,tv={},{}
for s in syms+['NIFTYBEES']:
    for a in range(3):
        try:
            d=yf.Ticker(s+'.NS').history(period='2y',auto_adjust=True)
            if len(d): d.index=d.index.tz_localize(None).normalize();d=d[~d.index.duplicated(keep='last')];px[s]=d.Close;tv[s]=d.Close*d.Volume/1e7
            break
        except Exception: time.sleep(4)
if 'NIFTYBEES' not in px: print('NIFTYBEES bhaav nahi');sys.exit(1)
nb=px.pop('NIFTYBEES').dropna();fill=''
try:   # 22 Dec 2026: Yahoo ne NIFTYBEES ke taaze din nahi diye -> chhoote din Nifty (^NSEI) ki chaal se jodo
    ni=yf.Ticker('^NSEI').history(period='3mo',auto_adjust=True).Close.dropna();ni.index=ni.index.tz_localize(None).normalize();ni=ni[~ni.index.duplicated(keep='last')]
    if len(ni) and ni.index[-1]>nb.index[-1] and len(ni.loc[:nb.index[-1]]):
        ext=ni.loc[ni.index>nb.index[-1]];nb=pd.concat([nb,nb.iloc[-1]*ext/ni.loc[:nb.index[-1]].iloc[-1]]);fill=f"; NIFTYBEES {len(ext)} din Nifty se joda ({ext.index[0].date()}..{ext.index[-1].date()})"
        print('NIFTYBEES purana tha'+fill)
except Exception as e: print('Nifty fallback nahi chala',e)
try:   # 23 Dec: Yahoo ^NSEI bhi peeche ho to repo ki data/NIFTY.csv (daily robot) se
    nf=pd.read_csv(R+'/data/NIFTY.csv',parse_dates=['date']).set_index('date').close.dropna();nf=nf[~nf.index.duplicated(keep='last')]
    if len(nf) and nf.index[-1]>nb.index[-1] and len(nf.loc[:nb.index[-1]]):
        ext=nf.loc[nf.index>nb.index[-1]];nb=pd.concat([nb,nb.iloc[-1]*ext/nf.loc[:nb.index[-1]].iloc[-1]]);fill+=f"; {len(ext)} din repo NIFTY.csv se ({ext.index[0].date()}..{ext.index[-1].date()})"
        print('NIFTY.csv se joda',len(ext))
except Exception as e: print('NIFTY.csv fallback nahi chala',e)
D=nb.index;miss=[s for s in cand if s not in px]
if len(px)<.5*len(syms): print('bhaav adhoore',len(px),len(syms));sys.exit(1)
sig={}
for s in cand:
    if s not in px: continue
    x=px[s].dropna()
    if not len(x) or abs((x.index[0]-L[s]).days)>7: continue
    k=[d for d,v in x.iloc[1:121].items() if v>x.iloc[0]]
    if k and tv[s].loc[:k[0]].tail(60).median()>=1: sig.setdefault(str(k[0].date()),[]).append(s)
at=lambda s,d:float(px[s].loc[:d].dropna().iloc[-1]) if s in px and len(px[s].loc[:d].dropna()) else None
for s,p in st['pos'].items():   # split/bonus/dividend ke baad adj series badalti hai
    b=at(s,pd.Timestamp(p['date']))
    if b: p['buy']=b;p['qty']=p['amt']/b
tr=[];H_=[];done=pd.Timestamp(st['last'])
for i,d in enumerate(D):
    if d<=done or str(d.date())<START: continue
    if i and st['start'] and st['cash']>0: st['cash']*=nb.iloc[i]/nb.iloc[i-1]      # khaali paisa NIFTYBEES me
    if st['start'] is None: st['start']=str(d.date())
    for s in list(st['pos']):
        p=st['pos'][s];p['last']=at(s,d) or p['last']
        if i-D.searchsorted(pd.Timestamp(p['date']))>=H: st['pos'].pop(s);st['cash']+=p['qty']*p['last']*(1-COST);tr.append(dict(date=str(d.date()),symbol=s,side='BECHA',price=round(p['last'],2),ret_pct=round((p['last']/p['buy']-1)*100-COST*200,2)))
    eq=st['cash']+sum(p['qty']*p['last'] for p in st['pos'].values())
    y=str(D[i-1].date()) if i else ''
    for s in sig.get(y,[]):   # kal ka signal -> aaj close; pehla signal-din 21 Dec
        if y<START or s in st['pos'] or s in st['seen']: continue
        st['seen'].append(s);b=at(s,d);amt=min(eq/K,st['cash'])
        if not b or len(st['pos'])>=K or amt<eq/K*.5: tr.append(dict(date=str(d.date()),symbol=s,side='CHHODA (jagah nahi)',price=b,ret_pct=None));continue
        st['cash']-=amt;n=amt*(1-COST);st['pos'][s]=dict(amt=n,qty=n/b,buy=b,last=b,date=str(d.date()));tr.append(dict(date=str(d.date()),symbol=s,side='KHARIDA',price=round(b,2),ret_pct=None))
    eq=st['cash']+sum(p['qty']*p['last'] for p in st['pos'].values());H_.append((str(d.date()),round(eq),round(CAP*nb.iloc[i]/nb.loc[st['start']])));st['last']=str(d.date())
json.dump(st,open(P+'state.json','w'),indent=1)
if H_: q=P+'history.csv';pd.DataFrame(H_,columns=['date','ipo_lh','niftybees']).to_csv(q,mode='a',header=not os.path.exists(q),index=False)
if tr: q=P+'trades.csv';pd.DataFrame(tr).to_csv(q,mode='a',header=not os.path.exists(q),index=False)
rec=[(k,v) for k,v in sorted(sig.items()) if k>=str((now-pd.Timedelta(days=15)).date())]
open(P+'report.md','w').write(f"# IPO-LH paper — {D[-1].date()} (asli paisa nahi)\n- Kitaab Rs {(H_[-1][1] if H_ else st['cash']+sum(p['qty']*p['last'] for p in st['pos'].values())):,.0f} | NIFTYBEES Rs {(H_[-1][2] if H_ else CAP):,.0f} | shuru {st['start'] or START+' ka intezaar'}{fill}\n- Pakde hue {len(st['pos'])}: {', '.join(st['pos'])}\n- Nazar me IPO {len(cand)} (bhaav mila {len(cand)-len(miss)}); bina bhaav: {', '.join(miss[:15])}\n- Pichhle 15 din ke signal: {rec}\n");print(open(P+'report.md').read())
