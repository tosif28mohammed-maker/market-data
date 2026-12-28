# ROBOT  (r515, 28 Dec 2026 source run) - repo + universe500 data
# T1 AI-DBA651/97A645 Nifty P/B>=4 -> equity se bahar (cash), P/B<=2.5 -> poora andar
# T2 AI-D0D792 lagataar 6 hafte tezi (weekly close up) + all-time high (data me) -> long, 20/60d
# T3 AI-E42235 BankNifty 10DMA dip par kharid (close>10DMA trend, low<=10DMA, close ke paas) -> 5/10d
import sys, numpy as np, pandas as pd
sys.path.insert(0,'/home/claude/market-data/study'); import ni_common as nc
D='/home/claude/market-data/data/'; HO=pd.Timestamp('2024-07-01'); CASH=0.06; COST=0.0025
L=[]
def pstats(st,lab,idx,bh):
    for nm,m in [('DEV',idx<HO),('HOLD',idx>=HO)]:
        s=st[m]; b=bh[m]; y=len(s)/250
        eq=(1+s).cumprod(); be=(1+b).cumprod()
        yr=s.groupby(s.index.year).apply(lambda z:(1+z).prod()-1)
        L.append(f"{lab} {nm}: CAGR {(eq.iloc[-1]**(1/y)-1)*100:.1f}% DD {(eq/eq.cummax()-1).min()*100:.1f}% worst-yr {yr.min()*100:.1f}% | B&H {(be.iloc[-1]**(1/y)-1)*100:.1f}% DD {(be/be.cummax()-1).min()*100:.1f}%")
# ---- T1
v=pd.read_csv(D+'indices/index_valuation.csv',parse_dates=['date'],low_memory=False)
v=v[v['index'].isin(['CNX Nifty','Nifty 50'])].sort_values('date').drop_duplicates('date').set_index('date')
pb=pd.to_numeric(v.pb,errors='coerce').dropna()
N=pd.read_csv(D+'NIFTY.csv',parse_dates=['date']).drop_duplicates('date').set_index('date')['close']
r=N.pct_change().fillna(0).loc[pb.index[0]:]; pb=pb.reindex(r.index).ffill()
for hi,lo in [(4.0,2.5),(4.0,3.0),(4.5,3.0),(3.8,3.2)]:
    pos=[];inm=True
    for x in pb.values:
        if inm and x>=hi: inm=False
        elif (not inm) and x<=lo: inm=True
        pos.append(inm)
    pos=pd.Series(pos,index=r.index).shift(1).fillna(True).astype(bool)
    sw=pos.astype(int).diff().abs().fillna(0)
    st=pd.Series(np.where(pos,r,(1+CASH)**(1/250)-1),index=r.index)-sw*COST/2
    L.append(f"T1 PB exit>={hi} in<={lo}: switches {int(sw.sum())}, bahar {100-pos.mean()*100:.0f}% din, pehla exit {pos[~pos].index.min()}")
    pstats(st,f"T1 PB {hi}/{lo}",r.index,r)
# ---- T2
P=nc.load(); C=P['a']
W=C.resample('W-FRI').last()
up=(W.diff()>0).astype(int)
streak=up.rolling(6).sum()==6
ath=W>=W.cummax().shift(1)*1.0
age=C.notna().cumsum().resample('W-FRI').last()>=500   # kam se kam 2 saal data
wev=streak&ath&age
# event = us hafte ka aakhri din
ev=pd.DataFrame(False,index=C.index,columns=C.columns)
lastday=C.index.to_series().groupby(C.index.to_period('W-FRI')).max()
for wk,row in wev.iterrows():
    d=lastday.get(wk.to_period('W-FRI'))
    if d is not None and row.any(): ev.loc[d,row.index[row.values]]=True
ev=nc.thin(ev,20)
F,mkt=nc.fwd(P,(20,60))

def split(ev,F,name):
    out=[]
    for tag,m in [('DEV',ev.index<HO),('HOLD',ev.index>=HO)]:
        e2=ev.copy(); e2[~m]=False
        for h in (20,60):
            raw,ex=F[h]; vals=ex.where(e2).stack().dropna(); rw=raw.where(e2).stack().dropna()
            bd=ex.where(e2).mean(axis=1).dropna()
            t=bd.mean()/(bd.std()/np.sqrt(len(bd))) if len(bd)>2 else np.nan
            out.append(f"{name} {tag} h{h}: n{len(vals)} excess {vals.mean():+.2f}% med {vals.median():+.2f} t {t:.2f} raw_net {rw.mean()-0.25:+.2f}% win(raw>cost) {(rw>0.25).mean()*100:.0f}%")
    return out
L+=split(ev,F,'T2 6wk-up+ATH')
# control: ATH weekly (bina streak) - kya streak kuch jodta hai?
ev2=pd.DataFrame(False,index=C.index,columns=C.columns)
w2=ath&age&~streak
for wk,row in w2.iterrows():
    d=lastday.get(wk.to_period('W-FRI'))
    if d is not None and row.any(): ev2.loc[d,row.index[row.values]]=True
ev2=nc.thin(ev2,20); L+=split(ev2,F,'T2ctl ATH-no-streak')
for row in nc.evaluate(ev,F,'T2',(60,)): L.append('   era '+str({k:row.get(k) for k in ['era','n','excess','t_dates']}))
# portfolio: max 10 slot, 60d hold, baaki cash 6%
ret=C.pct_change()
idx=C.index[C.index>='2005-01-01']; hold={}; st=[]
evd={d:list(ev.columns[ev.loc[d].values]) for d in ev.index[ev.any(axis=1)]}
for i,d in enumerate(idx):
    rs=[ret.at[d,s] for s in hold]; rs=[x if np.isfinite(x) else 0 for x in rs]
    day=(sum(rs)+(10-len(hold))*((1+CASH)**(1/250)-1))/10
    out=[s for s in hold if i-hold[s]>=60]
    day-=len(out)*COST/2/10
    for s in out: del hold[s]
    for s in evd.get(d,[]):
        if len(hold)<10 and s not in hold: hold[s]=i; day-=COST/2/10
    st.append(day)
st=pd.Series(st,index=idx); nb=N.pct_change().reindex(idx).fillna(0)
pstats(st,'T2 portfolio10x60d',idx,nb)
# ---- T3
B=pd.read_csv(D+'BANKNIFTY.csv',parse_dates=['date']).drop_duplicates('date').set_index('date')
c=B.close; m10=c.rolling(10).mean(); m50=c.rolling(50).mean()
sig=(c.shift(1)>m10.shift(1))&(B.low<=m10*1.003)&(c>=m10*0.995)&(m10>m50)
br=c.pct_change().fillna(0)
for h in (5,10):
    tr=[]; i=0; ix=c.index; pos=pd.Series(False,index=ix)
    while i<len(ix)-h:
        if sig.iloc[i]: tr.append((ix[i],c.iloc[i+h]/c.iloc[i]-1-COST)); pos.iloc[i+1:i+h+1]=True; i+=h
        i+=1
    t=pd.DataFrame(tr,columns=['d','r'])
    for nm,mm in [('DEV',t.d<HO),('HOLD',t.d>=HO)]:
        x=t[mm].r; L.append(f"T3 BN 10DMA dip h{h} {nm}: n{len(x)} avg {x.mean()*100:+.2f}% t {x.mean()/x.std()*np.sqrt(len(x)):.2f} win {(x>0).mean()*100:.0f}%")
    # placebo: BN uptrend (m10>m50) ke sab din h-din fwd
    fw=(c.shift(-h)/c-1-COST)[(m10>m50)]
    L.append(f"   placebo uptrend-day h{h}: DEV {fw[fw.index<HO].mean()*100:+.2f}% HOLD {fw[fw.index>=HO].mean()*100:+.2f}%")
    sw=pos.astype(int).diff().abs().fillna(0)
    st=pd.Series(np.where(pos,br,(1+CASH)**(1/250)-1),index=ix)-sw*COST/2
    st=st.loc['2005':]; pstats(st,f"T3 portfolio h{h}",st.index,br.loc['2005':])
open('r515_out.txt','w').write('\n'.join(L)); print('\n'.join(L))
