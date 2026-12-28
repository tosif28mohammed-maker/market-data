"""PLAYBOOK paper book (20 Dec 2026, Tosif: 'kaunsa share, kab lena, kab bechna' — sirf saabit niyam). Virtual Rs 10 lakh, asli paisa NAHI.
Do hisse (sleeve), mahine me ek baar (mahine ka aakhri din signal, agle kaarobaari din close par sauda):
 MID   (turnover rank 101-500, Rs 5 lakh): CR = rank(12-1 momentum) + rank(kam volatility 250d) + rank(residual momentum 36m) -> top 15, buffer 30 tak.
 SMALL (turnover rank 501-1000, Rs 5 lakh): wahi CR, par apne group ke neeche 20% delivery% (63 din) wale bahar (r341/r342) -> top 15, buffer 30.
 Bechna: sirf mahine ke rebalance par jab share buffer (rank 30) se bahar. Har share barabar paisa. Kharch 0.40% (MID) / 0.80% (SMALL) har taraf.
Sabut (survfree, delisted sahit, kharch+tax): r339 101-500 CR 2007-24H1 20.9%/DD-65 vs Nifty 11.4%; r342 2017-24H1 MID CR 27.5%/DD-33, SMALL CR_G 27.6%/DD-47 vs NIFTYBEES 16.9%/DD-38.
 Seema: COMBO se farq t<2 (umeedwar, pakka nahi); N15 theek-waisa roop r346 me jaancha: 50/50 kitaab 2017-24H1 28.3%/DD-35, Nifty se t1.9; 2007-24H1 DD-67. ISLIYE PAPER. Niyam d06 guardrail ke bina nahi badlega.
Out: paper/playbook_{state.json,history.csv,trades.csv,report.md}. Shuru: 31 Dec 2026 ka signal."""
import os,sys,json,numpy as np,pandas as pd
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));MODE=os.environ.get('MODE','PB');N=15
P=R+('/paper/m52_' if MODE=='M52' else '/paper/playbook_')   # 28 Dec 2026 Tosif HAA: M52 shadow (r392/r393: MOM12-1 + 52w-high, N15+15) - same machine, alag kitaab
SLEEVES={'MID':dict(lo=100,hi=500,cost=.004,cap=500_000,guard=False),'SMALL':dict(lo=500,hi=1000,cost=.008,cap=500_000,guard=True)}
U=os.environ.get('U500','/home/claude/universe500');syms=pd.read_csv(f'{U}/u1000/list1000.csv').symbol.tolist();cl,vo={},{}
SRC=os.environ.get('SRC','yahoo')
if SRC=='u1000':   # local jaanch ke liye (universe500 branch ki daily files)
    for s in syms:
        f=f'{U}/u1000/daily/{s}.csv.gz'
        if os.path.exists(f): d=pd.read_csv(f,parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index().iloc[-1000:];cl[s]=d.adj.where(d.adj>0);vo[s]=d.volume*d.close
    syms_y=[]
else: syms_y=syms
import time
if syms_y: import yfinance as yf
for i in range(0,len(syms_y),100):
    df=None
    for a in range(3):
        try: df=yf.download([f'{s}.NS' for s in syms[i:i+100]]+(['NIFTYBEES.NS'] if i==0 else []),period='4y',auto_adjust=True,progress=False,group_by='ticker');break
        except Exception: time.sleep(10)
    for s in syms[i:i+100]+(['NIFTYBEES'] if i==0 else []):
        try:
            d=df[f'{s}.NS'].dropna(how='all'); d.index=pd.DatetimeIndex([x.date() for x in d.index]); d=d[~d.index.duplicated(keep='last')]   # 24 Dec: Yahoo ka aakhri din kabhi time ke saath aata tha -> alag row -> 50% filter me gir jaata
            if len(d): cl[s]=d.Close;vo[s]=d.Volume*d.Close
        except Exception: pass
C=pd.DataFrame(cl).sort_index();TV=pd.DataFrame(vo).reindex(C.index);print('aakhri din bhaav ginti:',{str(k.date()):int(v) for k,v in C.notna().sum(axis=1).iloc[-3:].items()},'/',C.shape[1]);C=C[C.notna().sum(axis=1)>len(C.columns)*.5];TV=TV.reindex(C.index);nb=C.pop('NIFTYBEES') if 'NIFTYBEES' in C else None
_cut=(lambda n:pd.Timestamp(n.date())+pd.Timedelta(days=0 if n.hour*60+n.minute<945 else 1))(pd.Timestamp.now('UTC').tz_localize(None)+pd.Timedelta(hours=5,minutes=30))   # 25 Dec: bazaar ke dauraan (IST 15:45 se pehle) aaj ki adhoori row mat lo
C=C[C.index<_cut];TV=TV.reindex(C.index)
TV=TV.drop(columns='NIFTYBEES',errors='ignore')
if len(C.columns)<600: print('bhaav adhoore',C.shape);sys.exit(1)
D=C.index;px=C.ffill(limit=5);F=C.ffill()
DL=None
try:
    _d=pd.read_csv(R+'/data/deliv_recent.csv.gz',parse_dates=['date']).pivot_table(index='date',columns='symbol',values='deliv_pct');DL=_d.iloc[-63:].mean().where(_d.iloc[-63:].notna().sum()>=40)
except Exception as e: print('delivery file',e)
def ranks(i):
    ok=C.iloc[i].notna()&(C.iloc[i-250:i+1].notna().sum()>=235);k=TV.iloc[i-124:i+1].median()[ok].rank(ascending=False)
    mi=[j for j in range(len(D)-1) if D[j].month!=D[j+1].month and j<=i][-37:];M=F.iloc[mi].pct_change(fill_method=None).iloc[1:];mk=M.mean(axis=1)
    out={}
    for nm,sv in SLEEVES.items():
        c=k.index[(k>sv['lo'])&(k<=sv['hi'])];m=F.iloc[i-21][c]/F.iloc[i-250][c]-1;v=F[c].pct_change(fill_method=None).iloc[i-249:i+1].std();res={}
        for s in c:
            y=M[s];f=y.notna()
            if f.sum()<24: continue
            b=np.polyfit(mk[f],y[f],1);e=(y-(b[0]*mk+b[1]));z=e.iloc[-12:-1].dropna()
            if len(z)>=8 and z.std()>0: res[s]=z.sum()/z.std()
        res=pd.Series(res,dtype=float);sc=(m.rank(pct=True)+(-v).rank(pct=True)+res.reindex(c).rank(pct=True)).dropna()
        if MODE=='M52': sc=(m.rank(pct=True)+(F.iloc[i][c]/F.iloc[i-250:i+1][c].max()).rank(pct=True)).dropna()
        if sv['guard'] and DL is not None:
            g=DL.reindex(c);low=g.rank(pct=True)<=.2;sc=sc[~low.reindex(sc.index).fillna(False)]
        out[nm]=sc.sort_values(ascending=False)
    return out
if os.path.exists(P+'history.csv') and len(pd.read_csv(P+'history.csv')) and str(pd.read_csv(P+'history.csv').date.max())>str(D[-1].date()): print('data',D[-1].date(),'kitaab ki aakhri tareekh se purana — kitaab nahi chhui (23 Dec guard)');sys.exit(0)
st=json.load(open(P+'state.json')) if os.path.exists(P+'state.json') else {nm:dict(cash=sv['cap'],pos={}) for nm,sv in SLEEVES.items()}|dict(last_signal=None,start=None)
me=[i for i in range(len(D)-1) if D[i].month!=D[i+1].month];i=me[-1];sig=str(D[i].date());tr=[]
for nm in SLEEVES:
    for s,p in st[nm]['pos'].items():
        d=pd.Timestamp(p['date'])
        if s in px and d in px.index and px.at[d,s]==px.at[d,s]: p['buy']=float(px.at[d,s]);p['qty']=p['amt']/p['buy']
if sig>='2026-12-31' and st['last_signal']!=sig and len(D)-1-i<=6:
    RK=ranks(i);e=px.iloc[i+1]
    for nm,sv in SLEEVES.items():
        S=st[nm];rk=RK[nm];pos={s:n for n,s in enumerate(rk.index)};keep=[s for s in S['pos'] if pos.get(s,9999)<2*N][:N];new=[s for s in rk.index if s not in keep][:N-len(keep)]
        tot=S['cash']+sum(p['qty']*(e.get(s) if e.get(s)==e.get(s) else p['last']) for s,p in S['pos'].items())
        for s in [s for s in S['pos'] if s not in keep]:
            p=S['pos'].pop(s);x=e.get(s);x=x if x==x and x is not None else p['last'];S['cash']+=p['qty']*x*(1-sv['cost']);tr.append(dict(date=str(D[i+1].date()),sleeve=nm,symbol=s,side='BECHA',price=round(float(x),2),ret_pct=round((x/p['buy']-1)*100-sv['cost']*200,2)))
        for s in new:
            x=e.get(s);amt=min(tot/N,S['cash'])
            if x!=x or amt<tot/N*.5: continue
            S['cash']-=amt;S['pos'][s]=dict(amt=float(amt*(1-sv['cost'])),qty=float(amt*(1-sv['cost'])/x),buy=float(x),last=float(x),date=str(D[i+1].date()));tr.append(dict(date=str(D[i+1].date()),sleeve=nm,symbol=s,side='KHARIDA',price=round(float(x),2),ret_pct=None))
    st['last_signal']=sig;st['start']=st['start'] or str(D[i+1].date())
for nm in SLEEVES:
    for s,p in st[nm]['pos'].items():
        x=px.iloc[-1].get(s)
        if x is not None and x==x: p['last']=float(x)
eq={nm:st[nm]['cash']+sum(p['qty']*p['last'] for p in st[nm]['pos'].values()) for nm in SLEEVES};tot=sum(eq.values());cap=sum(sv['cap'] for sv in SLEEVES.values())
b=float(nb.dropna().iloc[-1]/nb.dropna().loc[st['start']:].iloc[0]*cap) if nb is not None and st['start'] and len(nb.dropna().loc[st['start']:]) else cap
json.dump(st,open(P+'state.json','w'),indent=1);h=pd.read_csv(P+'history.csv') if os.path.exists(P+'history.csv') else pd.DataFrame(columns=['date','playbook','mid','small','niftybees'])
h=h[h.date!=str(D[-1].date())];h.loc[len(h)+1000]=[str(D[-1].date()),round(tot),round(eq['MID']),round(eq['SMALL']),round(b)];h.to_csv(P+'history.csv',index=False)
if tr: q=P+'trades.csv';pd.DataFrame(tr).to_csv(q,mode='a',header=not os.path.exists(q),index=False)
# aaj ka preview: abhi rebalance hota to kya chunte (sirf jaankari; asli badlav mahine ke ant par)
PV=ranks(len(D)-1)
L=[f"# {'M52 shadow' if MODE=='M52' else 'PLAYBOOK'} paper — {D[-1].date()} (asli paisa nahi)",f"- Kitaab Rs {tot:,.0f} (MID {eq['MID']:,.0f}, SMALL {eq['SMALL']:,.0f}) | NIFTYBEES Rs {b:,.0f} | shuru {st['start'] or '31 Dec 2026 ke signal ke agle din'}",
   f"- Niyam: har mahine ke aakhri din signal, agle din close par sauda; har hisse me top {N}, rank {2*N} se bahar hone par hi becho; SMALL me kam-delivery share bahar.",
   f"- Aaj ke saude: {len(tr)}"+(': '+', '.join(f"{t['side']} {t['symbol']} @{t['price']}" for t in tr) if tr else '')]
for nm in SLEEVES:
    L.append(f"- {nm} ke share ({len(st[nm]['pos'])}): "+(', '.join(f"{s} ({(p['last']/p['buy']-1)*100:+.1f}%)" for s,p in st[nm]['pos'].items()) or 'abhi koi nahi'))
    L.append(f"- {nm} abhi ke top {N} (agar aaj rebalance hota): "+', '.join(PV[nm].index[:N]))
open(P+'report.md','w').write('\n'.join(L)+'\n');print(open(P+'report.md').read())
