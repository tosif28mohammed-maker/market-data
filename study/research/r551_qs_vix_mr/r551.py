# ROBOT  r551: Quantified Strategies index claims on Nifty/BankNifty (AI-C50170, AI-4EEBD1, AI-7BB092, AI-456E20)
import pandas as pd, numpy as np
D='data/'
def load(n):
    d=pd.read_csv(D+n+'.csv',parse_dates=['date']).set_index('date')['close'].dropna(); return d[d>0]
vix=load('INDIAVIX'); COST=0.0005  # index/ETF-like round trip ~0.05% (futures); also show 0.25%
def rsi(s,n):
    d=s.diff(); u=d.clip(lower=0).ewm(alpha=1/n,adjust=False).mean(); l=(-d.clip(upper=0)).ewm(alpha=1/n,adjust=False).mean(); return 100-100/(1+u/l)
def run(px,hi,sig,cost):
    # enter at close on sig day, exit at close when close>prev high; max 20 days
    trades=[];inpos=False;pos=pd.Series(0.0,index=px.index)
    idx=px.index;i=0
    while i<len(idx)-1:
        if sig.iloc[i] and not inpos:
            e=i;j=i+1
            while j<len(idx)-1 and not (px.iloc[j]>hi.iloc[j-1]) and j-e<20: j+=1
            trades.append((idx[e],idx[j],px.iloc[j]/px.iloc[e]-1-cost)); pos.iloc[e+1:j+1]=1; i=j+1
        else: i+=1
    return pd.DataFrame(trades,columns=['in','out','r']),pos
def stats(t,lab):
    if len(t)==0: return f'{lab}: n0'
    r=t.r; tt=r.mean()/r.std()*np.sqrt(len(r)) if len(r)>1 else 0
    return f'{lab}: n{len(r)} avg {r.mean()*100:+.2f}% t{tt:.1f} win {(r>0).mean()*100:.0f}% avgW {r[r>0].mean()*100:+.2f} avgL {r[r<=0].mean()*100:+.2f}'
def port(px,pos,cost_per_day=0):
    dr=px.pct_change().fillna(0); s=(dr*pos).fillna(0)
    def cagr(x): 
        eq=(1+x).cumprod(); yrs=len(x)/248; return (eq.iloc[-1]**(1/yrs)-1)*100, ((eq/eq.cummax())-1).min()*100
    return cagr(s),cagr(dr),pos.mean()
rng=np.random.default_rng(7)
for name in ['NIFTY','BANKNIFTY']:
    df=pd.read_csv(D+name+'.csv',parse_dates=['date']).set_index('date'); df=df[df.close>0]
    px=df.close; hi=df.high.where(df.high>0,px)
    v=vix.reindex(px.index).ffill()
    sma200=px.rolling(200).mean(); r1=px.pct_change()
    bbv=v.rolling(10).mean()+2*v.rolling(10).std()
    S={'C50170 15dLow+10dWorstRet+>200':(px==px.rolling(15).min())&(r1==r1.rolling(10).min())&(px>sma200),
       'C50170 no200':(px==px.rolling(15).min())&(r1==r1.rolling(10).min()),
       '4EEBD1 VIX>BB10up':(v>bbv),
       '4EEBD1 VIX>BB10up +>200':(v>bbv)&(px>sma200),
       '7BB092 VIX20dHigh+RSI5>65':(v==v.rolling(20).max())&(rsi(v,5)>65),
       '7BB092 +>200':(v==v.rolling(20).max())&(rsi(v,5)>65)&(px>sma200)}
    print('=====',name, px.index[0].date(), px.index[-1].date())
    for k,sg in S.items():
        sg=sg.fillna(False)
        for cost in [COST,0.0025]:
            t,pos=run(px,hi,sg,cost)
            dev=t[t['in']<'2024-07-01']; hold=t[t['in']>='2024-07-01']
            l6=t[t['in']>=px.index[-1]-pd.Timedelta(days=183)]
            # placebo: same count of random entries in DEV, same exit rule
            pl=[]
            if cost==COST:
                devidx=np.where((px.index<'2024-07-01')&(px.index>px.index[200]))[0]
                for _ in range(300):
                    m=pd.Series(False,index=px.index); m.iloc[rng.choice(devidx,len(dev),replace=False)]=True
                    tp,_=run(px,hi,m,cost); tp=tp[tp['in']<'2024-07-01']; pl.append(tp.r.mean())
                pct=(np.array(pl)<dev.r.mean()).mean()
            print(f' [{k}] cost {cost*100:.2f}%'); print('   ',stats(dev,'DEV')); print('   ',stats(hold,'HOLD')); print('   ',stats(l6,'last6m'))
            if cost==COST:
                print(f'    placebo DEV avg {np.mean(pl)*100:+.2f}% -> asli pctile {pct*100:.0f}')
                posd=pos[pos.index<'2024-07-01']; (c,dd),(cb,ddb),ex=port(px[px.index<'2024-07-01'],posd)
                print(f'    PORT DEV CAGR {c:.1f}% DD {dd:.0f}% vs B&H {cb:.1f}% DD {ddb:.0f}% (bazaar me {ex*100:.0f}% din)')
                # per-era
                for a,b in [('2008','2012'),('2013','2017'),('2018','2020'),('2021','2024-06')]:
                    e=t[(t['in']>=a)&(t['in']<=b+'-12-31' if len(b)==4 else (t['in']>=a)&(t['in']<='2024-06-30'))]
                    print('      era',a,b,stats(e,''))
    # AI-456E20: next-day return by VIX vs its 20DMA
    nxt=r1.shift(-1); above=(v>v.rolling(20).mean())
    for lab,msk in [('DEV',px.index<'2024-07-01'),('HOLD',px.index>='2024-07-01')]:
        a=nxt[above&msk].dropna(); b=nxt[(~above)&msk].dropna()
        t=(a.mean()-b.mean())/np.sqrt(a.var()/len(a)+b.var()/len(b))
        print(f' 456E20 {lab}: VIX>20DMA next-day {a.mean()*100:+.3f}% (n{len(a)}) vs below {b.mean()*100:+.3f}% (n{len(b)}) t{t:.1f}')

# KYON FAIL: C50170 (+200) Nifty trades through fail_why_lib
import sys; sys.path.insert(0,'scripts')
from fail_why_lib import check
df=pd.read_csv(D+'NIFTY.csv',parse_dates=['date']).set_index('date'); df=df[df.close>0]
px=df.close; hi=df.high.where(df.high>0,px); r1=px.pct_change()
sg=((px==px.rolling(15).min())&(r1==r1.rolling(10).min())&(px>px.rolling(200).mean())).fillna(False)
t,_=run(px,hi,sg,COST)
print(t.sort_values('r').head(8).to_string())
tt=t.rename(columns={'in':'entry_date','out':'exit_date','r':'ret'})
try: print(check(tt,'AI-C50170'))
except Exception as e: print('check err',e)
