"""Claude's daily PAPER trading (no real money). Fixed rules decided in advance, filled only with data that came AFTER the decision.
Strategies (Hindi names in the report):
  EQ_DIP     equity swing: stock closes far below its 20-day EMA (its own 10% lowest distance since 2021, fresh) -> buy next open,
             SL 1.5 ATR, target = EMA20 of signal day, max 20 days. Rs 1,00,000 per trade, max 3 new/day, 6 open.
  FUT_DIP    Nifty futures (index as proxy) same dip rule, 1 lot (65).
  FUT_EXP    Nifty futures: buy at weekly expiry-day close (Tuesday), sell next day close (day-after-expiry effect).
             From 24 Dec 2026 (r383, d06): ONLY on the monthly expiry (last weekly expiry of the month).
  INTRA_ORB  Nifty intraday: 9:15-9:30 range; first 5-min close above/below -> long/short, SL other side, target 2x range, exit 15:15.
  OPT_SELL   naked short strangle at +-1 sigma (from VIX) for next weekly expiry, entered Tuesday close if 11 <= VIX <= 22, stop 2x credit
             (from 3 Nov 2026, user OK: stop checked at the 9:15 open and on every Nifty 5-min bar, not only at the close; also for HEDGE_IC).
             New entries STOPPED after 23 Dec 2026 (d06 24 Dec, r384 FAIL on real prices: DEV +5.2pt t0.8, HOLD -6.8pt). Open ones run to expiry with stop.
  HEDGE_IC   same but iron condor (wings 300 points further; 200 from 26 Dec 2026, d06 r400/r402): hedged option selling.
  WEEKLY_IC  (15 Nov 2026, f75) day before weekly expiry at close, VIX 14-22, +-1 sigma shorts, 2% wings, stop 2x credit.
  OPT_BUY_EXP buy ATM call at Tuesday close, sell Wednesday close. New entries STOPPED after 23 Dec 2026 (r383 FAIL on real prices).
  OPT_BUY_DIP buy ATM call (expiry >= 7 days) when FUT_DIP fires; exit Nifty >= EMA20, -50% premium, or 5 days.
EQ_FOCUS   23 Top-1000 focus stocks: each stock's own MA rule from 2021-Oct23 (buy when distance below its 10% level, fresh) -> next open,
             exit at the first close at/above that MA (or 60 days), stop 3 ATR; Rs 1 lakh, max 2 new/day, 6 open. Signals from 30 Oct 2026 close (entries from 2 Nov).
INTRA_GAPFADE (user OK 2 Nov 2026, study f47): stocks of liquidity A/B (paper/gap_universe.csv, never D) that open 2%+ above the previous
             close -> intraday SHORT at 9:20 (close of the first 5-min candle), stop 0.5% above that candle's high, exit 15:15; Rs 1 lakh each,
             max 5 per day (largest gaps first), cost 0.12%. Data: data/gapday/<date>.csv.gz (scripts/gapday.py). Replay 7 Aug-28 Oct 2026, live from 29 Oct.
IDX_USFADE (user OK 2 Nov 2026, study f51): after a big US night (S&P 500 move in its top/bottom 10% of 2013-20 days, ex-crisis) the
             Indian index gaps the same way and tends to reverse in the day -> BankNifty futures (index as proxy), 1 lot (30), opposite
             to the US move at the 9:15 open, exit 15:15 (close), stop 1% against; Nifty futures (65) same rule as a second line. Cost Rs 100.
             Replay from 1 Jan 2026, live from 29 Oct 2026.
MOM_MONTHLY (user OK 2 Nov 2026, study f55): separate script scripts/mom_paper.py (monthly top-10 momentum, Rs 1 lakh book,
             files paper/mom_*.csv/json), runs right after this engine in daily.yml.
Reports add a technical snapshot (RSI, MACD, Bollinger, 50/200 SMA, 52-week range, volume, 20-day support/resistance) as context.
Options: Black-Scholes, volatility = India VIX x skew (0.973 - 5.36 ln(K/S)), time in trading days/252, fitted to real Sensibull prices on 29 Oct 2026 (estimate).
Usage: python paper/engine.py [--start YYYY-MM-DD]   (state in paper/state.json; first run replays from --start)"""
import os, sys, json, math, datetime as dt
import numpy as np, pandas as pd
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P=os.path.join(ROOT,'paper'); DATA=os.path.join(ROOT,'data')
LIVE_FROM='2026-10-29'; WEEKLY_HOL={pd.Timestamp(x) for x in ('2026-11-24','2026-12-25')}; LOT=65; R=0.065; IST=dt.timezone(dt.timedelta(hours=5,minutes=30))
SYMS=[f[:-4] for f in os.listdir(DATA) if f.endswith('.csv') and f not in ('latest.csv','fii_dii.csv') and (lambda h: h.startswith('date') and ',close' in h and ',open' in h)(open(os.path.join(DATA,f)).readline())]   # sirf OHLC (andaza/halchal log jaisi 'date,...' files nahi)   # only OHLC price files (decision/tf_scan csv excluded, fix 9 Nov)
_EX=os.path.join(ROOT,'symbols_extra.txt'); EXTRA={l.split(',')[0].strip() for l in open(_EX) if ',' in l and not l.startswith('#')} if os.path.exists(_EX) else set()
STOCKS=[s for s in SYMS if s not in ('NIFTY','INDIAVIX') and s not in EXTRA]   # paper book = Nifty-50 only; extra symbols are for study
def load(s):
    d=pd.read_csv(os.path.join(DATA,f'{s}.csv'),parse_dates=['date']).dropna(subset=['close']).drop_duplicates('date').set_index('date').sort_index()
    return d[['open','high','low','close']]
DAY={s:load(s) for s in SYMS}
def intra(s):
    f=os.path.join(DATA,'intraday',f'{s}_5m.csv')
    if not os.path.exists(f): return {}
    x=pd.read_csv(f,parse_dates=['time']); x['d']=x.time.dt.normalize()
    return {k:g.sort_values('time') for k,g in x.groupby('d')}
INTRA={}
def bars(s,day):
    if s not in INTRA: INTRA[s]=intra(s)
    return INTRA[s].get(day)
# ---------- indicators (no look-ahead: value at date t uses data up to t) ----------
IND={}
def ind(s):
    if s in IND: return IND[s]
    d=DAY[s].copy(); c=d.close
    d['ema']=c.ewm(span=20,adjust=False).mean(); d['dist']=c/d.ema-1
    tr=pd.concat([d.high-d.low,(d.high-c.shift()).abs(),(d.low-c.shift()).abs()],axis=1).max(axis=1); d['atr']=tr.rolling(14).mean()
    e=d.dist.where(d.index>='2021-01-01'); d['thr']=e.expanding(min_periods=120).quantile(0.10)
    IND[s]=d; return d
def bs(S,K,T,vol,cp):
    if T<=0: return max(0.0,(S-K) if cp=='C' else (K-S))
    v=vol*math.sqrt(T); d1=(math.log(S/K)+(R+vol*vol/2)*T)/v; d2=d1-v; N=lambda x:0.5*(1+math.erf(x/math.sqrt(2)))
    return S*N(d1)-K*math.exp(-R*T)*N(d2) if cp=='C' else K*math.exp(-R*T)*N(-d2)-S*N(-d1)
def next_tuesday(day,min_days=1):
    t=day+pd.Timedelta(days=min_days)
    while t.dayofweek!=1: t+=pd.Timedelta(days=1)
    return t
SKEW_A,SKEW_B=0.973,-5.36   # IV = VIX x (A + B*ln(K/S)); fitted 29 Oct 2026 on real Sensibull prices (puts dearer, calls cheaper)
def tyears(day,exp): return max(int(np.busday_count(day.date(),exp.date())),0)/252   # trading days to expiry
def ivol(S,K,vix): return vix/100*min(1.6,max(0.6,SKEW_A+SKEW_B*math.log(K/S)))
def opt_val_t(legs,S,day,vix,frac):   # value during the day: frac = part of today's session still left (0 at close)
    return sum(q*bs(S,k,(max(int(np.busday_count(day.date(),exp.date())),0)+frac)/252,ivol(S,k,vix),cp) for (cp,k,q,exp) in legs)
def sell_stop_intraday(p,legs,day):
    """Option-sell stop (loss >= 2x credit) checked at the 9:15 open, then each Nifty 5-min bar (worst of bar high/low),
    VIX = that day's VIX open. Returns (value, reason) at the first breach, else None. Close check stays in the main loop."""
    n=DAY['NIFTY']; v=DAY['INDIAVIX']
    vo=float(v.open[day]) if day in v.index and v.open[day]==v.open[day] else float(v.close[:day].iloc[-1])
    lim=-2*abs(p['entry_val']); b=bars('NIFTY',day)
    def mins(t): return (dt.datetime.combine(dt.date.today(),dt.time(15,30))-dt.datetime.combine(dt.date.today(),t)).seconds/60
    pts=[(float(n.open[day]),1.0,'SL 2x (open)')]
    if b is not None and len(b):
        b=b[(b.time.dt.time>=dt.time(9,15))&(b.time.dt.time<dt.time(15,30))]
        for r in b.itertuples():
            f=max(mins(r.time.time())-5,0)/375
            pts+=[(float(r.high),f,'SL 2x (5-min)'),(float(r.low),f,'SL 2x (5-min)')]
    else: pts+=[(float(n.high[day]),0.5,'SL 2x (दिन का high/low)'),(float(n.low[day]),0.5,'SL 2x (दिन का high/low)')]
    for S_,f,why in pts:
        val=opt_val_t(legs,S_,day,vo,f)
        if val-p['entry_val']<=lim: return val,why
    return None
def opt_val(legs,S,day,vix):
    return sum(q*bs(S,k,tyears(day,exp),ivol(S,k,vix),cp) for (cp,k,q,exp) in legs)   # q>0 long, q<0 short (points)

# ---------- focus stocks (Top-1000 study, rule from latest era 2021-Oct23 -> Nov23-now) ----------
def _wma(p,n):
    w=np.arange(1,n+1,dtype=float); o=np.full(len(p),np.nan)
    if len(p)>=n: o[n-1:]=np.convolve(p,w[::-1],'valid')/w.sum()
    return o
def ma_any(T,p,n):
    if T=='SMA': return pd.Series(p).rolling(n).mean().to_numpy()
    if T=='EMA': e=pd.Series(p).ewm(span=n,adjust=False).mean().to_numpy(copy=True); e[:n]=np.nan; return e
    if T=='WMA': return _wma(p,n)
    h=_wma(2*np.nan_to_num(_wma(p,max(n//2,1)),nan=p[0])-np.nan_to_num(_wma(p,n),nan=p[0]),max(int(round(np.sqrt(n))),1)); h[:n]=np.nan; return h
AV=os.path.join(P,'avoid_liquidity_D.txt'); AVOID={l.strip() for l in open(AV) if l.strip() and not l.startswith('#')} if os.path.exists(AV) else set()   # user rule: never trade liquidity class D
FR=os.path.join(P,'focus_rules.csv'); FOCUS=pd.read_csv(FR).set_index('symbol').to_dict('index') if os.path.exists(FR) else {}
FIND={}
def find(s):
    if s in FIND: return FIND[s]
    d=DAY[s].copy(); r=FOCUS[s]; d['fma']=ma_any(r['type'],d.close.values,int(r['L'])); d['fdist']=d.close/d.fma-1
    c=d.close; tr=pd.concat([d.high-d.low,(d.high-c.shift()).abs(),(d.low-c.shift()).abs()],axis=1).max(axis=1); d['atr']=tr.rolling(14).mean()
    FIND[s]=d; return d
def tech(s,day):
    """Technical snapshot (context only, not a tested rule): RSI14, MACD, Bollinger %B, 50/200 SMA, 52-week range, volume, 20-day support/resistance."""
    d=DAY[s][:day]
    if len(d)<60: return ''
    c=d.close; dl=c.diff(); up=dl.clip(lower=0).ewm(alpha=1/14,adjust=False).mean(); dn=(-dl.clip(upper=0)).ewm(alpha=1/14,adjust=False).mean(); rsi=100-100/(1+up.iloc[-1]/max(dn.iloc[-1],1e-9))
    macd=c.ewm(span=12,adjust=False).mean()-c.ewm(span=26,adjust=False).mean(); sig=macd.ewm(span=9,adjust=False).mean(); h=macd-sig
    m20=c.rolling(20).mean(); sd=c.rolling(20).std(); pb=(c.iloc[-1]-(m20.iloc[-1]-2*sd.iloc[-1]))/(4*sd.iloc[-1]) if sd.iloc[-1]>0 else np.nan
    s50=c.rolling(50).mean().iloc[-1]; s200=c.rolling(200).mean().iloc[-1] if len(c)>=200 else np.nan
    hi52=d.high[-252:].max(); lo52=d.low[-252:].min(); sup=d.low[-20:].min(); res=d.high[-20:].max()
    vol=''
    v=DAYV.get(s)
    if v is not None:
        vv=v[:day]
        if len(vv)>=21 and vv.iloc[-21:-1].mean()>0: vol=f", volume {vv.iloc[-1]/vv.iloc[-21:-1].mean():.1f}x"
    t=[f"RSI {rsi:.0f}"+(' (oversold)' if rsi<30 else ' (overbought)' if rsi>70 else ''),
       'MACD '+('ऊपर' if h.iloc[-1]>0 else 'नीचे')+(' (मुड़ रहा)' if np.sign(h.iloc[-1])!=np.sign(h.iloc[-2]) else ''),
       f"BB %B {pb:.2f}", ('50 SMA ऊपर' if c.iloc[-1]>s50 else '50 SMA नीचे')+(', 200 SMA ऊपर' if c.iloc[-1]>s200 else ', 200 SMA नीचे' if s200==s200 else ''),
       f"52w high से {(c.iloc[-1]/hi52-1)*100:.0f}%", f"support {sup:.1f} / resistance {res:.1f}"]
    return '; '.join(t)+vol
def _vol(s):
    f=os.path.join(DATA,f'{s}.csv')
    try:
        x=pd.read_csv(f,parse_dates=['date'],usecols=['date','volume']).drop_duplicates('date').set_index('date').volume.sort_index(); return x
    except Exception: return None
DAYV={s:_vol(s) for s in SYMS}
# ---------- state ----------
SF=os.path.join(P,'state.json'); JF=os.path.join(P,'journal.csv')
state=json.load(open(SF)) if os.path.exists(SF) else {'last':None,'open':[],'pending':[],'seq':0}
journal=pd.read_csv(JF).to_dict('records') if os.path.exists(JF) else []
EXP_STOP='2026-12-23'   # r383 (23 Dec 2026): iske baad OPT_BUY_EXP band, FUT_EXP sirf mahina-expiry
def nid(): state['seq']+=1; return f"T{state['seq']:05d}"
def close_pos(p,day,price,reason,pnl_rs):
    j=dict(p); j.update(exit_date=str(day.date()),exit_price=round(price,2),exit_reason=reason,pnl_rs=round(pnl_rs,0)); j.pop('legs',None)
    j['mode']='live' if j['entry_date']>=LIVE_FROM else 'replay'; journal.append(j); TODAY_CLOSED.append(j)
# ---------- dates ----------
nifty=DAY['NIFTY']; vixd=DAY['INDIAVIX'].close
dates=list(nifty.index); now=dt.datetime.now(IST)
if dates and dates[-1].date()==now.date() and (now.hour*60+now.minute)<16*60+30: dates=dates[:-1]   # today's row not final yet
start=pd.Timestamp(sys.argv[sys.argv.index('--start')+1]) if '--start' in sys.argv else pd.Timestamp(LIVE_FROM)
todo=[d for d in dates if (state['last'] is None and d>=start) or (state['last'] and d>pd.Timestamp(state['last']))]
REPORTS=[]
for day in todo:
    TODAY_CLOSED=[]; ix=dates.index(day); prev=dates[ix-1]
    S=float(nifty.close[day]); vix=float(vixd.get(day,vixd[:day].iloc[-1]))
    # 1) fill pending next-open orders
    for o in state['pending']:
        d=DAY[o['symbol']]
        if day not in d.index: continue
        px=float(d.open[day]); p=dict(o); p.update(entry_date=str(day.date()),entry_price=round(px,2),days=0)
        if o['strategy'] in ('EQ_DIP','EQ_FOCUS'): p['qty']=int(100000//px)
        state['open'].append(p)
    state['pending']=[o for o in state['pending'] if o['symbol'] in DAY and day not in DAY[o['symbol']].index]
    # 2) manage swing positions (equity, FUT_DIP) with 5-min bars when available
    keep=[]
    for p in state['open']:
        st=p['strategy']
        if st=='EQ_FOCUS':
            d=DAY[p['symbol']]
            if day not in d.index: keep.append(p); continue
            p['days']+=1; fd=find(p['symbol']); i=fd.index.get_loc(day); tgt=float(fd.fma.iloc[i]); done=None
            b=bars(p['symbol'],day)
            path=[(r.high,r.low) for r in b.itertuples()] if b is not None and len(b) else [(float(d.high[day]),float(d.low[day]))]
            if min(lo for hi,lo in path)<=p['sl']: done=(min(p['sl'],float(d.open[day])),'SL 3 ATR')
            elif float(d.close[day])>=float(fd.fma.iloc[i]): done=(float(d.close[day]),'Close MA के ऊपर')   # same exit as the study: first close at/above the MA
            elif p['days']>=60: done=(float(d.close[day]),'60 दिन')
            if done: close_pos(p,day,done[0],done[1],(done[0]-p['entry_price'])*p['qty']-0.0025*p['qty']*p['entry_price'])
            else: p['target']=round(tgt,2); p['mark']=round((float(d.close[day])-p['entry_price'])*p['qty'],0); keep.append(p)
            continue
        if st in ('EQ_DIP','FUT_DIP'):
            d=DAY[p['symbol']]
            if day not in d.index: keep.append(p); continue
            p['days']+=1; done=None
            b=bars(p['symbol'],day)
            path=[(r.high,r.low) for r in b.itertuples()] if b is not None and len(b) else [(float(d.high[day]),float(d.low[day]))]
            for hi,lo in path:
                if lo<=p['sl']: done=(p['sl'],'SL'); break      # if both in one bar, SL first (conservative)
                if hi>=p['target']: done=(p['target'],'Target'); break
            if not done and p['days']>=20: done=(float(d.close[day]),'20 दिन')
            if done:
                q=p['qty']; cost=0.0025*q*p['entry_price'] if st=='EQ_DIP' else 100
                close_pos(p,day,done[0],done[1],(done[0]-p['entry_price'])*q-cost)
            else: keep.append(p)
        elif st=='FUT_EXP':
            close_pos(p,day,S,'अगले दिन close',(S-p['entry_price'])*LOT-100)
        elif st in ('OPT_SELL','HEDGE_IC','WEEKLY_IC','WEEKLY_IC_NS','OPT_BUY_EXP','OPT_BUY_DIP'):
            legs=[tuple(l[:2])+(l[2],pd.Timestamp(l[3])) for l in p['legs']]; val=opt_val(legs,S,day,vix)   # current value (points, + = we own)
            pnl_pts=val-p['entry_val']; p['days']+=1; exp=pd.Timestamp(p['expiry']); reason=None
            if st in ('OPT_SELL','HEDGE_IC','WEEKLY_IC'):   # user OK 3 Nov 2026: 2x-credit stop also checked at the open and on every 5-min bar
                hit=sell_stop_intraday(p,legs,day)
                if hit: val,reason=hit; pnl_pts=val-p['entry_val']
            if reason: pass
            elif day>=exp: reason='Expiry'
            elif st in ('OPT_SELL','HEDGE_IC','WEEKLY_IC') and pnl_pts<=-2*abs(p['entry_val']): reason='SL 2x'
            elif st=='OPT_BUY_EXP': reason='अगले दिन close'
            elif st=='OPT_BUY_DIP':
                if pnl_pts<=-0.5*p['entry_val']: reason='SL -50%'
                elif S>=float(ind('NIFTY').ema[day]): reason='Nifty EMA20 छुआ'
                elif p['days']>=5: reason='5 दिन'
            if reason: close_pos(p,day,val,reason,pnl_pts*LOT-60*len(legs))
            else: p['mark']=round(pnl_pts*LOT,0); keep.append(p)
        else: keep.append(p)
    state['open']=keep
    # 3) intraday ORB on Nifty (rule fixed in advance, evaluated on today's 5-min bars)
    b=bars('NIFTY',day)
    if b is not None and len(b)>=20:
        b=b[(b.time.dt.time>=dt.time(9,15))&(b.time.dt.time<dt.time(15,30))]
        orb=b[b.time.dt.time<dt.time(9,30)]; rest=b[b.time.dt.time>=dt.time(9,30)]
        if len(orb)>=3 and len(rest):
            H,Lw=orb.high.max(),orb.low.min(); rng=H-Lw; pos=None
            for r in rest.itertuples():
                t=r.time.time()
                if pos is None and t<dt.time(14,30):
                    if r.close>H: pos=dict(side=1,entry=r.close,sl=Lw,tg=r.close+2*rng,time=t)
                    elif r.close<Lw: pos=dict(side=-1,entry=r.close,sl=H,tg=r.close-2*rng,time=t)
                    continue
                if pos:
                    if (pos['side']==1 and r.low<=pos['sl']) or (pos['side']==-1 and r.high>=pos['sl']): ex,why=pos['sl'],'SL'
                    elif (pos['side']==1 and r.high>=pos['tg']) or (pos['side']==-1 and r.low<=pos['tg']): ex,why=pos['tg'],'Target'
                    elif t>=dt.time(15,15): ex,why=r.close,'15:15 बंद'
                    else: continue
                    p=dict(id=nid(),strategy='INTRA_ORB',symbol='NIFTY',side='Long' if pos['side']==1 else 'Short',qty=LOT,entry_date=str(day.date()),
                           entry_price=round(pos['entry'],2),sl=round(pos['sl'],2),target=round(pos['tg'],2),note=f"entry {pos['time']}, range {rng:.0f}")
                    close_pos(p,day,ex,why,pos['side']*(ex-pos['entry'])*LOT-100); break
    # 4) new positions at today's close
    is_exp=day.dayofweek==1
    if is_exp:
        nexp=next_tuesday(day); T=tyears(day,nexp)
        # 23 Dec 2026 (d06, r383 asli bhaav): weekly expiry ke agle din kuch nahi (DEV n216 +0.02%, HOLD -0.02%) -> FUT_EXP sirf MAHINE ki
        # expiry par (agli Tuesday agle mahine me); OPT_BUY_EXP nayi entry band (monthly CE proxy DEV -9.6pt/sauda t -1.4). Purana journal waisa hi.
        month_exp = nexp.month!=day.month
        if str(day.date())<=EXP_STOP or month_exp:
            state['open'].append(dict(id=nid(),strategy='FUT_EXP',symbol='NIFTY',side='Long',qty=LOT,entry_date=str(day.date()),entry_price=round(S,2),sl=None,target=None,days=0,note='expiry-day close'+(' (mahina)' if month_exp else '')))
        atm=round(S/50)*50; prem=bs(S,atm,T,ivol(S,atm,vix),'C')
        if str(day.date())<=EXP_STOP: state['open'].append(dict(id=nid(),strategy='OPT_BUY_EXP',symbol=f'NIFTY {atm} CE',side='Buy',qty=LOT,entry_date=str(day.date()),entry_price=round(prem,2),entry_val=prem,
            legs=[('C',atm,1,str(nexp.date()))],expiry=str(nexp.date()),days=0,sl=None,target=None,note=f'VIX {vix:.1f}'))
        if 11<=vix<=22:
            sig=S*vix/100*math.sqrt(7/365); ck=math.ceil((S+sig)/50)*50; pk=math.floor((S-sig)/50)*50
            # 25 Dec 2026 (d06, r400/r402 asli bhaav): HEDGE_IC wing 300 -> 200 (DEV +16.1pt t3.9, HOLD +15.4 t1.5 vs wing300 +9.3/+4.8; plateau 8/9). Stop 2x waisa hi.
            HW = 200 if str(day.date())>'2026-12-25' else 300
            # 24 Dec 2026 (d06, r384): OPT_SELL naked strangle nayi entry band (asli bhaav DEV +5.2pt t0.8, HOLD -6.8pt). HEDGE_IC jaari.
            for st,legs in ((('OPT_SELL',[('C',ck,-1,nexp),('P',pk,-1,nexp)]),) if str(day.date())<=EXP_STOP else ())+(('HEDGE_IC',[('C',ck,-1,nexp),('P',pk,-1,nexp),('C',ck+HW,1,nexp),('P',pk-HW,1,nexp)]),):
                v=opt_val(legs,S,day,vix)
                state['open'].append(dict(id=nid(),strategy=st,symbol=f'NIFTY {pk}PE/{ck}CE'+(' +wings' if st=='HEDGE_IC' else ''),side='Sell',qty=LOT,entry_date=str(day.date()),
                    entry_price=round(-v,2),entry_val=v,legs=[(a,k,q,str(e.date())) for a,k,q,e in legs],expiry=str(nexp.date()),days=0,sl=None,target=None,note=f'credit {-v:.1f} pts, VIX {vix:.1f}'))
    # WEEKLY_IC (f75; user 15 Nov: paper mein jo sahi lage daalo): day before weekly expiry, close (~3:15-3:25 proxy), VIX 14-22,
    # short strikes +-1 sigma to expiry, wings 2% further, 1 lot, stop 2x credit (open + every 5-min bar), else hold to expiry.
    _e=next_tuesday(day)
    if _e in WEEKLY_HOL: _e-=pd.Timedelta(days=1)
    _n=day+pd.offsets.BDay(1)
    while _n in WEEKLY_HOL: _n+=pd.offsets.BDay(1)
    if _n==_e and 14<=vix<=22:
        sig=S*vix/100*math.sqrt(max((_e-day).days,1)/365); w=max(50,round(S*0.02/50)*50)
        ck=math.ceil((S+sig)/50)*50; pk=math.floor((S-sig)/50)*50
        legs=[('C',ck,-1,_e),('P',pk,-1,_e),('C',ck+w,1,_e),('P',pk-w,1,_e)]; v=opt_val(legs,S,day,vix)
        for _st in ('WEEKLY_IC','WEEKLY_IC_NS'):   # _NS = no stop, wings = max risk, hold to expiry (tulna: stop madad karta hai ya nahi)
            state['open'].append(dict(id=nid(),strategy=_st,symbol=f'NIFTY {pk}PE/{ck}CE +-{w} wings',side='Sell',qty=LOT,entry_date=str(day.date()),
                entry_price=round(-v,2),entry_val=v,legs=[(a,k,q,str(e.date())) for a,k,q,e in legs],expiry=str(_e.date()),days=0,sl=None,target=None,
                note=f'credit {-v:.1f} pts, VIX {vix:.1f}, f75 weekly'+(' (no stop)' if _st.endswith('NS') else ' (stop 2x)')))
    # dip signals (equity + Nifty) -> pending for next open
    held={p['symbol'] for p in state['open']}|{o['symbol'] for o in state['pending']}
    cands=[]
    for s in STOCKS+['NIFTY']:
        d=ind(s)
        if day not in d.index: continue
        i=d.index.get_loc(day)
        if i<1: continue
        x=d.iloc[i]; y=d.iloc[i-1]
        if pd.notna(x.thr) and x.dist<=x.thr and y.dist>x.thr and pd.notna(x.atr): cands.append((x.dist/x.thr,s,x))
    cands.sort(key=lambda c:-c[0]); n_eq=sum(1 for p in state['open'] if p['strategy']=='EQ_DIP'); new=0
    for _,s,x in cands:
        if s in held or s in AVOID: continue
        if s=='NIFTY':
            state['pending'].append(dict(id=nid(),strategy='FUT_DIP',symbol='NIFTY',side='Long',qty=LOT,signal_date=str(day.date()),sl=round(x.close-1.5*x.atr,2),target=round(x.ema,2),note=f'dist {x.dist*100:.1f}%'))
            nexp=next_tuesday(day,7); atm=round(S/50)*50; prem=bs(S,atm,tyears(day,nexp),ivol(S,atm,vix),'C')
            state['open'].append(dict(id=nid(),strategy='OPT_BUY_DIP',symbol=f'NIFTY {atm} CE',side='Buy',qty=LOT,entry_date=str(day.date()),entry_price=round(prem,2),entry_val=prem,
                legs=[('C',atm,1,str(nexp.date()))],expiry=str(nexp.date()),days=0,sl=None,target=None,note=f'VIX {vix:.1f}'))
        elif n_eq+new<6 and new<3:
            state['pending'].append(dict(id=nid(),strategy='EQ_DIP',symbol=s,side='Buy',qty=0,signal_date=str(day.date()),sl=round(x.close-1.5*x.atr,2),target=round(x.ema,2),note=f'dist {x.dist*100:.1f}% (limit {x.thr*100:.1f}%)'))
            new+=1
    if str(day.date())>='2026-10-30':
        held={p['symbol'] for p in state['open']}|{o['symbol'] for o in state['pending']}
        nf=sum(1 for p in state['open'] if p['strategy']=='EQ_FOCUS'); new=0
        for s_,rule in FOCUS.items():
            if s_ not in DAY or s_ in held or s_ in AVOID or nf+new>=6 or new>=2: continue
            fd=find(s_)
            if day not in fd.index: continue
            i=fd.index.get_loc(day)
            if i<1: continue
            x=fd.iloc[i]; y=fd.iloc[i-1]
            if pd.notna(x.fdist) and x.fdist<=rule['thr'] and y.fdist>rule['thr'] and pd.notna(x.atr):
                state['pending'].append(dict(id=nid(),strategy='EQ_FOCUS',symbol=s_,side='Buy',qty=0,signal_date=str(day.date()),sl=round(x.close-3*x.atr,2),target=round(x.fma,2),
                    note=f"{rule['type']} {rule['L']}: दूरी {x.fdist*100:.1f}% (सीमा {rule['thr']*100:.1f}%); 2021-26 जीत {rule['r1r2_win']:.0%}; {tech(s_,day)}")); new+=1
    state['last']=str(day.date()); REPORTS.append((day,TODAY_CLOSED,S,vix))
# ---------- INTRA_GAPFADE: gap-up 2%+ short at 9:20 (independent of the daily loop; one file per day) ----------
GD=os.path.join(DATA,'gapday'); GU=pd.read_csv(os.path.join(P,'gap_universe.csv')).set_index('symbol') if os.path.exists(os.path.join(P,'gap_universe.csv')) else pd.DataFrame()
GAP_TODAY={}
if os.path.isdir(GD) and len(GU):
    for fn in sorted(f for f in os.listdir(GD) if f.endswith('.csv.gz')):
        gday=fn[:10]
        if state.get('gap_last') and gday<=state['gap_last']: continue
        X=pd.read_csv(os.path.join(GD,fn),parse_dates=['time']); cands=[]
        for sym,z in X.groupby('symbol'):
            if sym in AVOID or sym not in GU.index: continue
            z=z.sort_values('time').reset_index(drop=True)
            if len(z)<60 or z.time.iloc[0].strftime('%H:%M')!='09:15': continue
            gap=z.open.iloc[0]/z.prev_close.iloc[0]-1
            if gap>=0.02 and z.high.iloc[0]>z.low.iloc[0]: cands.append((gap,sym,z))   # r366 (21 Dec 2026): pehli candle high==low = upper circuit me jam -> short mat karo (cover nahi hota)
        cands.sort(key=lambda c:-c[0]); done_today=[]
        for gap,sym,z in cands[:5]:
            entry=float(z.close.iloc[0]); stop=entry*1.02;   # 28 Dec 2026 Tosif HAA (A11-1, r196-209): stop entry+2% (pehle 5m-high+0.5%), target nahi
            qty=int(100000//entry); ex=None
            for r in z.iloc[1:].itertuples():
                if r.time.strftime('%H:%M')>'15:15': break
                if r.high>=stop: ex=(stop,'SL (entry+2%)'); break
                if r.time.strftime('%H:%M')=='15:15': ex=(float(r.close),'15:15 बंद'); break
            if ex is None: ex=(float(z[z.time.dt.strftime('%H:%M')<='15:15'].close.iloc[-1]),'15:15 बंद')
            zz=z[z.time.dt.strftime('%H:%M')<='15:15']
            if ex[1]=='15:15 बंद' and (zz.high.iloc[-2:]==zz.low.iloc[-2:]).all() and zz.high.iloc[-1]>=zz.high.max()*0.9995: ex=(ex[0]*1.03,'UC में फँसा (+3% auction, अंदाज़ा)')   # r366: circuit me band = cover namumkin
            pnl=(entry-ex[0])*qty-0.0012*qty*entry
            p=dict(id=nid(),strategy='INTRA_GAPFADE',symbol=sym,side='Short',qty=qty,entry_date=gday,entry_price=round(entry,2),sl=round(stop,2),target=None,
                   note=f"gap {gap*100:.1f}%, liquidity {GU.loc[sym,'liq']}{', F&O' if GU.loc[sym,'fo'] else ''}")
            j=dict(p); j.update(exit_date=gday,exit_price=round(ex[0],2),exit_reason=ex[1],pnl_rs=round(pnl,0),mode='live' if gday>=LIVE_FROM else 'replay'); journal.append(j); done_today.append(j)
        GAP_TODAY[gday]=done_today; state['gap_last']=gday
# ---------- IDX_USFADE: fade the index after a big US night ----------
USF=os.path.join(DATA,'global','US_SP500.csv'); USFADE_TODAY={}
if os.path.exists(USF) and 'BANKNIFTY' in DAY:
    us=pd.read_csv(USF,parse_dates=['date']).dropna(subset=['close']).drop_duplicates('date').set_index('date').sort_index().close
    mv=us.pct_change(); base=mv[(mv.index>='2013-01-01')&(mv.index<='2020-12-31')&~((mv.index>='2020-02-15')&(mv.index<='2020-06-30'))].dropna()
    lo_t,hi_t=base.quantile(0.1),base.quantile(0.9)
    us_ab50=(us>us.rolling(50).mean()).to_dict()   # r314 (17 Dec): sirf tag/forward ginti ke liye, niyam nahi badla
    for sym,lot in (('BANKNIFTY',30),('NIFTY',65)):
        d=DAY[sym]; key=f'usfade_last_{sym}'; start=state.get(key) or '2025-12-31'
        for day in [x for x in d.index if str(x.date())>start]:
            if dates and day>dates[-1]: break
            prev_us=mv[mv.index<day]
            if not len(prev_us) or (day-prev_us.index[-1]).days>4: state[key]=str(day.date()); continue
            m=float(prev_us.iloc[-1]); side=-1 if m>=hi_t else (1 if m<=lo_t else 0)
            if side:
                o,h,l,c=(float(d.loc[day,k]) for k in ('open','high','low','close')); stop=o*(1-0.01*side)
                hit=(side==1 and l<=stop) or (side==-1 and h>=stop); ex=stop if hit else c
                pnl=side*(ex-o)*lot-100
                j=dict(id=nid(),strategy='IDX_USFADE',symbol=f'{sym} FUT',side='Long' if side==1 else 'Short',qty=lot,entry_date=str(day.date()),entry_price=round(o,2),sl=round(stop,2),target=None,
                       note=f"S&P {m*100:+.2f}% (सीमा {lo_t*100:.2f}/{hi_t*100:.2f}%), S&P 50DMA {'ऊपर' if us_ab50.get(prev_us.index[-1],True) else 'नीचे'}",exit_date=str(day.date()),exit_price=round(ex,2),exit_reason='SL 1%' if hit else '15:15 बंद',pnl_rs=round(pnl,0),
                       mode='live' if str(day.date())>=LIVE_FROM else 'replay')
                journal.append(j); USFADE_TODAY.setdefault(str(day.date()),[]).append(j)
            state[key]=str(day.date())
# ---------- IDX_USFADE_SHORT (20 Dec 2026, r344 walk-forward: edge sirf 'US chadha -> short' hisse me, BankNifty 2011+ +0.19%/sauda) ----------
# Wahi signal/quantile/stop/nikas jaisa IDX_USFADE, par sirf SHORT (S&P >= 90% quantile) aur sirf BANKNIFTY, 1 lot (30). Alag line taaki asli niyam se tulna ho.
if os.path.exists(USF) and 'BANKNIFTY' in DAY:
    d=DAY['BANKNIFTY']; key='usfadeS_last_BANKNIFTY'; start=state.get(key) or '2025-12-31'
    for day in [x for x in d.index if str(x.date())>start]:
        if dates and day>dates[-1]: break
        prev_us=mv[mv.index<day]
        if not len(prev_us) or (day-prev_us.index[-1]).days>4: state[key]=str(day.date()); continue
        m=float(prev_us.iloc[-1])
        if m>=hi_t:
            o,h,l,c=(float(d.loc[day,k]) for k in ('open','high','low','close')); stop=o*1.01
            hit=h>=stop; ex=stop if hit else c; pnl=-(ex-o)*30-100
            journal.append(dict(id=nid(),strategy='IDX_USFADE_SHORT',symbol='BANKNIFTY FUT',side='Short',qty=30,entry_date=str(day.date()),entry_price=round(o,2),sl=round(stop,2),target=None,
                note=f"S&P {m*100:+.2f}% (seema {hi_t*100:.2f}%), r344 short-only",exit_date=str(day.date()),exit_price=round(ex,2),exit_reason='SL 1%' if hit else '15:15 बंद',pnl_rs=round(pnl,0),
                mode='live' if str(day.date())>='2026-12-21' else 'replay'))
        state[key]=str(day.date())
# ---------- IDX_USFADE_OPT (27 Nov 2026, Tosif: 'jackpot' option chhoti rakam, stop ke saath) ----------
# Same US-fade signal, but Nifty ATM weekly option (CE if long, PE if short) bought at 9:15 open, budget Rs 50k,
# stop = premium 50% down (intraday extreme se jaancha), warna 15:15 close. Expiry kam se kam ~4 din door.
# SAHI walk-forward (study/jackpot_walkforward.py, theta poora gina): 2010-26 avg -3.5%/sauda (FAIL), sirf pichhle 3 saal +5.8%.
# Pehle wala '+1%/+11%' model ki galti thi (intraday theta kam gina). Ye paper sirf SEEKHNE ke liye; asli paisa nahi.
OPT_LIVE='2026-11-28'; OPT_STOP='2026-12-22'   # 22 Dec 2026 Tosif 'Haan, badlo': r359 asli bhaav par FAIL -> nayi entry band, purana journal waisa hi
if os.path.exists(USF) and 'NIFTY' in DAY and 'INDIAVIX' in DAY:
    d=DAY['NIFTY']; vx=DAY['INDIAVIX'].close; key='usfadeopt_last'; start=state.get(key) or '2025-12-31'
    for day in [x for x in d.index if str(x.date())>start]:
        if dates and day>dates[-1]: break
        if str(day.date())>OPT_STOP: state[key]=str(day.date()); continue
        prev_us=mv[mv.index<day]; pv=vx[vx.index<day]
        if not len(prev_us) or not len(pv) or (day-prev_us.index[-1]).days>4: state[key]=str(day.date()); continue
        m=float(prev_us.iloc[-1]); side=-1 if m>=hi_t else (1 if m<=lo_t else 0)
        if side:
            o,h,l,c=(float(d.loc[day,k]) for k in ('open','high','low','close'))
            v0=float(pv.iloc[-1]); v1=float(vx.loc[day]) if day in vx.index else v0
            cp='C' if side==1 else 'P'; K=round(o/50)*50; exp=next_tuesday(day,4)   # 1-din expiry wala theta bahut khaata hai (27 Nov test)
            nb=max(int(np.busday_count(day.date(),exp.date())),1); T0=nb/252; T1=max(nb-1,0)/252+0.25/252
            p0=bs(o,K,T0,ivol(o,K,v0),cp)
            if p0>=1:
                bad=l if cp=='C' else h; worst=bs(bad,K,(T0+T1)/2,ivol(bad,K,v0),cp)
                qty=max(1,int(50000//(p0*LOT)))*LOT
                if worst<=0.5*p0: ex,why=0.5*p0,'SL 50% premium'
                else: ex,why=bs(c,K,T1,ivol(c,K,v1),cp),'15:15 बंद'
                pnl=(ex-p0)*qty-80-0.02*p0*qty
                j=dict(id=nid(),strategy='IDX_USFADE_OPT',symbol=f'NIFTY {K} {"CE" if cp=="C" else "PE"} {exp.date()}',side='Buy',qty=qty,entry_date=str(day.date()),
                       entry_price=round(p0,2),sl=round(0.5*p0,2),target=None,note=f"S&P {m*100:+.2f}%, VIX {v0:.1f}, model bhaav (BS+skew)",
                       exit_date=str(day.date()),exit_price=round(ex,2),exit_reason=why,pnl_rs=round(pnl,0),mode='live' if str(day.date())>=OPT_LIVE else 'replay')
                journal.append(j); USFADE_TODAY.setdefault(str(day.date()),[]).append(j)
        state[key]=str(day.date())
# ---------- save ----------
# 30 Dec 2026 (Tosif, halal shart): is din se sirf cash share; naye F&O / intraday-short paper saude band, purane record rahenge
CASH_FROM='2026-12-31'; CASH_OK={'EQ_DIP','EQ_FOCUS'}
_new=lambda o: str(o.get('entry_date') or o.get('signal_date') or '')[:10]>=CASH_FROM
journal=[j for j in journal if j.get('strategy') in CASH_OK or not _new(j)]
for _k in ('open','pending'): state[_k]=[o for o in state.get(_k,[]) if o.get('strategy') in CASH_OK or not _new(o)]
J=pd.DataFrame(journal); J.to_csv(JF,index=False)
json.dump(state,open(SF,'w'),ensure_ascii=False,indent=1,default=str)
NAME={'EQ_DIP':'Equity swing (dip)','EQ_FOCUS':'Focus शेयर (Top-1000 नियम)','FUT_DIP':'Nifty future (dip)','FUT_EXP':'Nifty future (expiry के बाद)','INTRA_ORB':'Intraday Nifty ORB',
      'OPT_SELL':'Option sell (naked strangle)','HEDGE_IC':'Hedge: Iron condor','WEEKLY_IC':'Weekly iron condor (expiry se pehle din, f75)','WEEKLY_IC_NS':'Weekly iron condor bina stop (wings tak risk)','OPT_BUY_EXP':'Option buy (expiry के बाद CE)','OPT_BUY_DIP':'Option buy (dip CE)','INTRA_GAPFADE':'Intraday gap-up 2%+ short (9:20)','IDX_USFADE':'Index: America के बड़े दिन के बाद उल्टा','IDX_USFADE_SHORT':'BankNifty: America चढ़ा तो सिर्फ़ short (r344)','IDX_USFADE_OPT':'US-fade दिशा में Nifty ATM option ख़रीद (₹50k, stop 50%) — 22 Dec 2026 से बंद (r359 FAIL)'}
def summary(J):
    rows=[]
    for st in NAME:
        x=J[J.strategy==st] if len(J) else J
        if not len(x): rows.append(dict(strategy=NAME[st],trades=0)); continue
        eq=x.pnl_rs.cumsum(); dd=(eq-eq.cummax()).min()
        rows.append(dict(strategy=NAME[st],trades=len(x),win_pct=round((x.pnl_rs>0).mean()*100),pnl_rs=int(x.pnl_rs.sum()),avg_rs=int(x.pnl_rs.mean()),
                         best=int(x.pnl_rs.max()),worst=int(x.pnl_rs.min()),max_dd=int(dd)))
    return pd.DataFrame(rows)
if len(J):
    for mode in ('replay','live'):
        summary(J[J['mode']==mode]).to_csv(os.path.join(P,f'summary_{mode}.csv'),index=False)
os.makedirs(os.path.join(P,'reports'),exist_ok=True)
for day,closed,S,vix in REPORTS[-5:]:
    L=[f'# Paper trading रिपोर्ट {day.date()} (कोई असली पैसा नहीं)',f'Nifty {S:.0f}, VIX {vix:.2f}','','## आज बंद हुए trade']
    L+=[f"- {NAME[c['strategy']]}: {c['symbol']} {c['side']} {c['entry_price']} -> {c['exit_price']} ({c['exit_reason']}) = Rs {c['pnl_rs']:+,.0f}" for c in closed] or ['- कोई नहीं']
    g_=GAP_TODAY.get(str(day.date()),[])
    L+=['','## Gap-up 2%+ short (9:20 पर, intraday)']+([f"- {c['symbol']} {c['note']}: {c['entry_price']} -> {c['exit_price']} ({c['exit_reason']}) = Rs {c['pnl_rs']:+,.0f}" for c in g_] or ['- कोई नहीं / डेटा नहीं'])
    u_=USFADE_TODAY.get(str(day.date()),[])
    L+=['','## America के बड़े दिन के बाद index उल्टा (BankNifty/Nifty future)']+([f"- {c['symbol']} {c['side']} {c['note']}: {c['entry_price']} -> {c['exit_price']} ({c['exit_reason']}) = Rs {c['pnl_rs']:+,.0f}" for c in u_] or ['- आज signal नहीं'])
    L+=['','## खुले trade']+([f"- {NAME[p['strategy']]}: {p['symbol']} {p['side']} @ {p['entry_price']} (SL {p.get('sl')}, target {p.get('target')}, अभी Rs {p.get('mark','-')})" for p in state['open']] or ['- कोई नहीं'])
    L+=['','## कल open पर (pending)']+([f"- {NAME[o['strategy']]}: {o['symbol']} खरीद, SL {o['sl']}, target {o['target']} ({o['note']})" for o in state['pending']] or ['- कोई नहीं'])
    near=[]
    for s_,rule in FOCUS.items():
        if s_ in DAY and day in DAY[s_].index:
            fd=find(s_); x=fd.loc[day]
            if pd.notna(x.fdist) and x.fdist<=rule['thr']*0.6+0.0 and x.fdist>rule['thr']: near.append(f"- {s_} ({rule['type']} {rule['L']}): दूरी {x.fdist*100:.1f}%, zone {rule['thr']*100:.1f}% पर ({x.fma*(1+rule['thr']):.1f}); {tech(s_,day)}")
    L+=['','## Focus शेयर zone के पास (अभी entry नहीं)']+(near or ['- कोई नहीं'])
    L+=['','## खुले/pending equity का technical हाल']+[f"- {o['symbol']}: {tech(o['symbol'],day)}" for o in state['open']+state['pending'] if o['strategy'] in ('EQ_DIP','EQ_FOCUS') and o['symbol'] in DAY]
    open(os.path.join(P,'reports',f'{day.date()}.md'),'w').write('\n'.join(L)+'\n')
print('processed',len(todo),'days; last',state['last'],'; journal',len(J),'; open',len(state['open']),'; pending',len(state['pending']))
if len(J): print(summary(J[J['mode']=='replay']).to_string(index=False)); print(summary(J[J['mode']=='live']).to_string(index=False))
