"""PAPER BOOK COMBO-MID (r327, 18 Dec 2026) — mahine me ek baar: turnover rank 101-500, (12-1 momentum rank + kam-vol rank) ke top 30, buffer 60 tak; agle kaarobaari din ke close par; kharch 0.40% har taraf. Virtual Rs 10 lakh.
Backtest (delisted sahit, tax ke baad): 2005-Jun24 22.5%/saal, DD -59% vs NIFTYBEES 10.3%/-59% (t 3.1); par apne hi universe ke EW se farq t 0.9; holdout (Jul24-Oct26) 7.7% vs -1.5%. 12 config me se ek -> ISLIYE PAPER, asli paisa nahi.
Niyam bina d06 guardrail badla nahi jayega. Out: paper/combo_mid_{state.json,history.csv,report.md,trades.csv}"""
import os,sys,json,glob,numpy as np,pandas as pd
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));P=R+'/paper/combo_mid_';CAP=1_000_000;COST=.004;N=30
U=os.environ.get('U500','/home/claude/universe500');SRC=os.environ.get('SRC','yahoo')
syms=pd.read_csv(f'{U}/u1000/list1000.csv').symbol.tolist();cl,vo={},{}
if SRC=='u1000':
    for s in syms:
        f=f'{U}/u1000/daily/{s}.csv.gz'
        if os.path.exists(f): d=pd.read_csv(f,parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index().iloc[-420:];cl[s]=d.adj.where(d.adj>0);vo[s]=d.volume*d.close
else:
    import yfinance as yf,time
    for i in range(0,len(syms),100):
        df=None
        for a in range(3):
            try: df=yf.download([f'{s}.NS' for s in syms[i:i+100]]+(['NIFTYBEES.NS'] if i==0 else []),period='20mo',auto_adjust=True,progress=False,group_by='ticker');break
            except Exception: time.sleep(10)
        for s in syms[i:i+100]+(['NIFTYBEES'] if i==0 else []):
            try:
                d=df[f'{s}.NS'].dropna(how='all')
                if len(d): cl[s]=d.Close;vo[s]=d.Volume*d.Close
            except Exception: pass
C=pd.DataFrame(cl).sort_index();TV=pd.DataFrame(vo).reindex(C.index);C=C[C.notna().sum(axis=1)>len(C.columns)*.5];TV=TV.reindex(C.index);nb=C.pop('NIFTYBEES') if 'NIFTYBEES' in C else None
if nb is not None: TV=TV.drop(columns='NIFTYBEES',errors='ignore')
if len(C.columns)<600: print('bhaav adhoore',C.shape);sys.exit(1)
D=C.index;px=C.ffill(limit=5);st=json.load(open(P+'state.json')) if os.path.exists(P+'state.json') else dict(cash=CAP,pos={},last_signal=None,start=None)
if os.path.exists(P+'history.csv') and len(pd.read_csv(P+'history.csv')) and str(pd.read_csv(P+'history.csv').date.max())>str(D[-1].date()): print('data',D[-1].date(),'kitaab ki aakhri tareekh se purana — kitaab nahi chhui (23 Dec guard)');sys.exit(0)
me=[i for i in range(len(D)-1) if D[i].month!=D[i+1].month];i=me[-1];sig=str(D[i].date());tr=[]
for s,p in st['pos'].items():   # bonus/split/dividend: aaj ki adj series me kharid-din ka bhaav -> qty dobara
    d=pd.Timestamp(p['date'])
    if s in px and d in px.index and px.at[d,s]==px.at[d,s]: p['buy']=float(px.at[d,s]);p['qty']=p['amt']/p['buy']
# shuru: sirf 2026-12-31 ke signal se (peeche ka sauda nahi)
if sig>='2026-12-31' and st['last_signal']!=sig and len(D)-1-i<=6:   # der se chala to bhi i+1 ke close ka bhaav
    ok=C.iloc[i].notna()&(C.iloc[i-250:i+1].notna().sum()>=235);k=TV.iloc[i-124:i+1].median()[ok].rank(ascending=False);c=k.index[(k>100)&(k<=500)]
    F=C.ffill();m=F.iloc[i-21][c]/F.iloc[i-250][c]-1;v=F[c].pct_change(fill_method=None).iloc[i-249:i+1].std();rk=(m.rank(pct=True)+(-v).rank(pct=True)).dropna().sort_values(ascending=False);pos={s:n for n,s in enumerate(rk.index)}
    keep=[s for s in st['pos'] if pos.get(s,9999)<2*N][:N];new=[s for s in rk.index if s not in keep][:N-len(keep)];e=px.iloc[i+1]
    tot=st['cash']+sum(p['qty']*(e.get(s) if e.get(s)==e.get(s) else p['last']) for s,p in st['pos'].items())
    for s in [s for s in st['pos'] if s not in keep]:
        p=st['pos'].pop(s);x=e.get(s);x=x if x==x and x is not None else p['last'];st['cash']+=p['qty']*x*(1-COST);tr.append(dict(date=str(D[i+1].date()),symbol=s,side='BECHA',price=round(float(x),2),ret_pct=round((x/p['buy']-1)*100-COST*200,2)))
    for s in new:
        x=e.get(s);amt=min(tot/N,st['cash'])
        if x!=x or amt<tot/N*.5: continue
        st['cash']-=amt;st['pos'][s]=dict(amt=float(amt*(1-COST)),qty=float(amt*(1-COST)/x),buy=float(x),last=float(x),date=str(D[i+1].date()));tr.append(dict(date=str(D[i+1].date()),symbol=s,side='KHARIDA',price=round(float(x),2),ret_pct=None))
    st['last_signal']=sig
    if st['start'] is None: st['start']=str(D[i+1].date())
for s,p in st['pos'].items():
    x=px.iloc[-1].get(s)
    if x is not None and x==x: p['last']=float(x)
eq=st['cash']+sum(p['qty']*p['last'] for p in st['pos'].values());b=float(nb.dropna().iloc[-1]/nb.dropna().loc[st['start']:].iloc[0]*CAP) if nb is not None and st['start'] and len(nb.dropna().loc[st['start']:]) else CAP
json.dump(st,open(P+'state.json','w'),indent=1);h=pd.read_csv(P+'history.csv') if os.path.exists(P+'history.csv') else pd.DataFrame(columns=['date','combo_mid','niftybees']);h=h[h.date!=str(D[-1].date())];h.loc[len(h)+1000]=[str(D[-1].date()),round(eq),round(b)];h.to_csv(P+'history.csv',index=False)
if tr: q=P+'trades.csv';pd.DataFrame(tr).to_csv(q,mode='a',header=not os.path.exists(q),index=False)
open(P+'report.md','w').write(f"# COMBO-MID paper — {D[-1].date()} (asli paisa nahi)\n- Kitaab Rs {eq:,.0f} | NIFTYBEES Rs {b:,.0f} | shuru {st['start'] or '31 Dec 2026 ke signal ka intezaar'}\n- Share {len(st['pos'])}: {', '.join(st['pos'])}\n- Aakhri signal {st['last_signal']}; aaj ke saude {len(tr)}\n");print(open(P+'report.md').read())
