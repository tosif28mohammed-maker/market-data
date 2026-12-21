"""r362 (21 Dec 2026) — Hormuz tanker aavajahi (IMF PortWatch daily chokepoint, AIS se gini; data-kami G_HORMUZ band). Pehle likha:
 A) 2019-01..2026-02 (band hone se pehle): x = 7-din ausat tanker / pichhle 90-din ausat. Ghatna: x<0.75 (pehli baar 30 din me) = aavajahi -25%.
    Asar 5/20 din: Nifty; OMC tokri (BPCL,HINDPETRO,IOC) aur upstream (ONGC,OIL) aur paint (ASIANPAINT,BERGEPAINT) Nifty se farq.
    Saath me hafte ka % badlav (tanker) vs agle hafte Nifty/OMC ka corr.
 B) Mar-2026 se Hormuz lagbhag band (AIS me ~0-5 tanker/din, pehle ~45-55): 2 Mar 2026 se aaj tak (panel Oct-13 tak) in tokriyon ka farq — sirf varnan, n=1.
 Seema: AIS band karke chalne wale jahaz nahi gine jaate -> 'band' asal se zyada dikh sakta hai."""
import sys,numpy as np,pandas as pd
sys.path.insert(0,'/home/claude/market-data/study/champion');import surv_panel as sp
R,TV,ON=sp.load()
d=pd.read_csv('/tmp/choke_portwatch.csv',encoding='utf-8-sig');d['date']=pd.to_datetime(d.date)
h=d[d.portname=='Strait of Hormuz'].set_index('date').sort_index().n_tanker.asfreq('D')
N=pd.read_csv('/home/claude/market-data/data/NIFTY.csv',parse_dates=[0]);N=N.set_index(N.columns[0]).iloc[:,3].sort_index();NR=N.pct_change()
B={'OMC':['BPCL','HINDPETRO','IOC'],'UPSTREAM':['ONGC','OIL'],'PAINT':['ASIANPAINT','BERGEPAINT']}
BR={k:R[[s for s in v if s in R]].mean(axis=1) for k,v in B.items()}
idx=R.index
def fwd(series,t,k):
    i=idx.searchsorted(t);s=series.reindex(idx).iloc[i+1:i+1+k]
    return (1+s.fillna(0)).prod()-1
x=(h.rolling(7).mean()/h.rolling(90).mean().shift(7)).loc['2019-04-01':'2026-02-28']
ev=[];last=None
for t,v in x.items():
    if v<0.75 and (last is None or (t-last).days>30): ev.append(t);last=t
print('A) ghatna (tanker 7d -25%):',len(ev),[e.date() for e in ev])
for k in (5,20):
    rows=[]
    for t in ev:
        nr=fwd(NR,t,k);row={'t':t.date(),'NIFTY':nr*100}
        for b in BR: row[b]=(fwd(BR[b],t,k)-nr)*100
        rows.append(row)
    D=pd.DataFrame(rows);base={}
    print(f' {k} din: Nifty ausat {D.NIFTY.mean():+.2f}% | '+' | '.join(f"{b} farq {D[b].mean():+.2f} (upar {100*(D[b]>0).mean():.0f}%)" for b in BR))
w=h.resample('W-FRI').mean().loc['2019-01':'2026-02'].pct_change()
nw=(1+NR).resample('W-FRI').prod()-1
print(' hafta corr (tanker %badlav -> agla hafta): Nifty',round(w.corr(nw.shift(-1).reindex(w.index)),3),
      '| OMC-Nifty',round(w.corr(((1+BR['OMC']).resample('W-FRI').prod()-1-nw).shift(-1).reindex(w.index)),3))
t0=pd.Timestamp('2026-02-27');i0=idx.searchsorted(t0)
print('B) 27 Feb 2026 -> panel ant',idx[-1].date())
for nm,s in [('NIFTY',NR)]+list(BR.items()):
    ss=s.reindex(idx).iloc[i0+1:];print(f'  {nm:9s} {((1+ss.fillna(0)).prod()-1)*100:+6.1f}%')
