"""PAPER BOOK R318 — '52-hafte high breakout + apna sector bhi mazboot' (MID+SMALL), r318/r318b se (17 Dec 2026, Claude ka khud ka niyam).
Niyam (pehle se likha, badla nahi jayega bina d06 guardrail):
  - Universe: turnover rank 101..600 (list1000 rank; liquidity D nahi).
  - Signal (Shukravaar close): close > pichhle 52 hafte ka sabse uncha close (pehli baar), AUR share ki industry ka EW index 26-hafte high ke 5% andar.
  - Kharid: agle Shukravaar close par (1 hafta deri, backtest jaisa). Max 20 jagah, har ek 5% (virtual Rs 10 lakh -> Rs 50,000 / share). Zyada signal ho to zyada turnover wale pehle.
  - Bikri: 13 hafte baad Shukravaar close. Shadow book B: 26 hafte + 15% weekly-close stop.
  - Kharch 0.5% aana-jaana.
Backtest (survivorship-bias wala data): 2005-26 CAGR ~30% / maxDD -31% vs EW mid+small 24% / -71%; locked holdout 2024H2+ +8.5% vs EW 4.4% / Nifty 2.5%.
Data: Yahoo (yfinance) weekly from daily; fallback U500 u1000 files (env SRC=u1000, testing).
Out: paper/r318_book.csv (trades), paper/r318_state.json, paper/r318_report.md"""
import os, sys, json, glob, datetime as dt, numpy as np, pandas as pd
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P=f'{R}/paper'
U=os.environ.get('U500','/home/claude/u500'); SRC=os.environ.get('SRC','yahoo')
K=20; CAP=1_000_000; COST=0.5
BOOKS={'A_H13':dict(H=13,stop=None),'B_H26_SL15':dict(H=26,stop=15)}
L=pd.read_csv(f'{R}/universe/list1000.csv') if os.path.exists(f'{R}/universe/list1000.csv') else pd.read_csv(f'{U}/u1000/list1000.csv')
bad=set()
try:
    liq=pd.read_csv(f'{R}/study/results/liq_all.csv'); bad=set(liq.loc[liq.liquidity.astype(str).str.startswith('D'),'symbol'])
except Exception: pass
L=L[~L.symbol.isin(bad)]
syms=L.symbol.tolist()
def load():
    if SRC=='u1000':
        cl,vo={},{}
        for s in syms:
            f=f'{U}/u1000/daily/{s}.csv.gz'
            if not os.path.exists(f): continue
            d=pd.read_csv(f,parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index()
            d=d[d.index>='2023-06-01']; cl[s]=d['adj'].where(d['adj']>0); vo[s]=d['volume']*d['close']
        return pd.DataFrame(cl).sort_index(), pd.DataFrame(vo).sort_index()
    import yfinance as yf, time
    cl,vo={},{}
    for i in range(0,len(syms),100):
        part=syms[i:i+100]
        for a in range(3):
            try:
                df=yf.download([f'{s}.NS' for s in part],period='3y',interval='1d',auto_adjust=True,progress=False,threads=True,group_by='ticker'); break
            except Exception: time.sleep(10); df=None
        if df is None: continue
        for s in part:
            try:
                d=df[f'{s}.NS'].dropna(how='all')
                if len(d): cl[s]=d['Close']; vo[s]=d['Volume']*d['Close']
            except Exception: pass
    return pd.DataFrame(cl).sort_index(), pd.DataFrame(vo).sort_index()
C,TV=load()
# 26 Dec fix: pehle yahan Cw=Cw[Cw.index<=C.index.max()] tha, jo chhutti-Shukravaar wala hafta hata deta
Cw=C.resample('W-FRI').last(); TVw=TV.resample('W-FRI').sum().reindex(Cw.index)
# adhoora hafta (aaj Shukravaar nahi) hatao
# 26 Dec fix: Shukravaar chhutti (25 Dec Christmas) wala hafta bhi poora maano; sirf tab hatao jab hafte ka Shukravaar abhi aaya hi nahi
_today=pd.Timestamp(os.environ.get('ASOF') or dt.date.today())
if C.index.max().weekday()!=4 and Cw.index[-1]>C.index.max() and Cw.index[-1]>=_today: Cw=Cw.iloc[:-1]; TVw=TVw.iloc[:-1]
r=Cw.pct_change(fill_method=None); r=r.where(r.abs()<0.5)
turn=TVw.rolling(26,min_periods=8).median(); rk=turn.rank(axis=1,ascending=False)
ok=Cw.notna()&turn.notna(); univ=ok&(rk>100)&(rk<=600)
hh=Cw.shift(1).rolling(52,min_periods=42).max(); b52=(Cw>hh)&(Cw.shift(1)<=hh.shift(1))
ind=L.set_index('symbol')['industry'].dropna()
sec=pd.DataFrame(False,index=Cw.index,columns=Cw.columns)
for i,grp in ind.groupby(ind):
    cols=[c for c in grp.index if c in Cw.columns]
    if len(cols)<8: continue
    idx=(r[cols].where(ok[cols]).mean(axis=1).fillna(0)+1).cumprod(); near=(idx>=0.95*idx.rolling(26).max()).values
    sec.loc[:,cols]=np.repeat(near[:,None],len(cols),axis=1)
SIG=b52&sec&univ
wk=Cw.index[-1]; wks=str(wk.date())
sf=f'{P}/r318_state.json'; bf=f'{P}/r318_book.csv'
st=json.load(open(sf)) if os.path.exists(sf) else {'last_week':None,'books':{b:{'cash':CAP,'pos':{}} for b in BOOKS},'pending':[]}
book=pd.read_csv(bf) if os.path.exists(bf) else pd.DataFrame(columns=['book','symbol','industry','signal_week','buy_week','buy','sell_week','sell','reason','ret_pct','pnl_rs'])
if st['last_week']==wks: print('is hafte ka kaam ho chuka',wks); sys.exit(0)
if st['last_week'] and wks<st['last_week']: print('data hafta',wks,'kitaab',st['last_week'],'se purana — kitaab nahi chhui (23 Dec guard)'); sys.exit(0)
px=Cw.loc[wk]
rows=[]
for b,cfg in BOOKS.items():
    S=st['books'][b]
    # 1) bikri
    for s,p in list(S['pos'].items()):
        held=(wk-pd.Timestamp(p['buy_week'])).days//7; c=px.get(s,np.nan)
        reason=None
        if held>=cfg['H']: reason=f'{cfg["H"]} hafte poore'
        elif cfg['stop'] and c==c and c<p['buy']*(1-cfg['stop']/100): reason=f'stop -{cfg["stop"]}%'
        if reason and c==c:
            val=p['qty']*c*(1-COST/200); S['cash']+=val; ret=(c/p['buy']-1)*100-COST
            rows.append(dict(book=b,symbol=s,industry=ind.get(s,''),signal_week=p['signal_week'],buy_week=p['buy_week'],buy=round(p['buy'],2),
                             sell_week=wks,sell=round(c,2),reason=reason,ret_pct=round(ret,2),pnl_rs=round(val-p['qty']*p['buy'],0)))
            S['pos'].pop(s)
    # 2) pichhle hafte ke signal par kharid (is Shukravaar close)
    pend=[s for s in st.get('pending',[]) if s not in S['pos'] and px.get(s,np.nan)==px.get(s,np.nan)]
    for s in pend:
        if len(S['pos'])>=K: break
        amt=min(CAP/K,S['cash']);
        if amt<CAP/K*0.5: break
        c=px[s]; qty=amt*(1-COST/200)/c; S['cash']-=amt
        S['pos'][s]=dict(buy=float(c),qty=float(qty),buy_week=wks,signal_week=st.get('pending_week'))
# 3) naye signal -> agle hafte kharid
new=SIG.loc[wk]; new=new[new].index.tolist(); new=sorted(new,key=lambda s:-(turn.at[wk,s] if turn.at[wk,s]==turn.at[wk,s] else 0))
st['pending']=new; st['pending_week']=wks; st['last_week']=wks
if rows: book=pd.concat([book,pd.DataFrame(rows)],ignore_index=True)
book.to_csv(bf,index=False); json.dump(st,open(sf,'w'),indent=1)
# report
lines=[f'# Paper R318 — 52w breakout + sector mazboot (MID+SMALL) — hafta {wks}','',
       'Virtual Rs 10 lakh har book, 20 jagah. A = 13 hafte; B = 26 hafte + 15% stop. Kharch 0.5%.','']
for b in BOOKS:
    S=st['books'][b]; mv=sum(p['qty']*(px.get(s,np.nan) if px.get(s,np.nan)==px.get(s,np.nan) else p['buy']) for s,p in S['pos'].items())
    tot=S['cash']+mv; done=book[book.book==b]
    lines.append(f'## {b}: kul Rs {tot:,.0f} ({(tot/CAP-1)*100:+.1f}%) | khule {len(S["pos"])} | band {len(done)} trade, jeet {(done.ret_pct>0).mean()*100 if len(done) else 0:.0f}%, '
                 f'avg {done.ret_pct.mean() if len(done) else 0:+.2f}%')
    for s,p in S['pos'].items():
        c=px.get(s,np.nan); lines.append(f'- {s} ({ind.get(s,"")}) kharid {p["buy_week"]} @ {p["buy"]:.1f}, ab {c:.1f} ({(c/p["buy"]-1)*100:+.1f}%)')
    lines.append('')
lines.append(f'Agle hafte kharid (signal {wks}): '+(', '.join(new) if new else 'koi nahi'))
open(f'{P}/r318_report.md','w').write('\n'.join(lines)+'\n')
hist=f'{P}/r318_history.csv'
h=pd.read_csv(hist) if os.path.exists(hist) else pd.DataFrame()
eqs={b:st['books'][b]['cash']+sum(p['qty']*(px.get(s,np.nan) if px.get(s,np.nan)==px.get(s,np.nan) else p['buy']) for s,p in st['books'][b]['pos'].items()) for b in BOOKS}
pd.concat([h,pd.DataFrame([dict(week=wks,**{b:round(v) for b,v in eqs.items()},signals=len(new))])]).to_csv(hist,index=False)
print('\n'.join(lines))
