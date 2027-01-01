# r549 i459 (1 Jan 2027): HEDGE_IC asli per-lot kharch, 1 Apr 2026 STT badhotri ke saath. NIYAM nateeje se pehle likha.
# Aadhar: r535 base saude (HF WEEK 1-min, +-1 sigma short, wing 200, stop 2x, kharch 4pt flat ghata hua). 'cr' = net credit.
# Asli kharch model (1 lot Nifty = 65, Jan 2026 se; pehle 75/25/50 - per-point nateeja lot se alag nahi, brokerage lot se baanta):
#  - brokerage Rs20/order, 4 order entry; exit: agar saude ka pnl <= -cr (stop/bada nuksan maana) ya shorts ITM -> 4 aur order, warna expiry par 0 order
#    (hum rudhivaadi: har saude ke 8 order maante hain = bura haal; aur 4-order roop alag)
#  - GST 18% brokerage+txn par; NSE txn 0.03503% premium (dono taraf); SEBI Rs10/cr; stamp 0.003% kharid premium
#  - STT bechne wale premium par: purana 0.10% (Oct 2024-Mar 2026), naya 0.15% (1 Apr 2026 se). Beche premium ~ shorts = cr + wing (wing ~0.35*cr maana; upar seema 2*cr bhi)
#  - slippage: 0.5pt/leg/taraf (mukhya) aur 1.0pt (kathor) -> 4 leg entry + 4 leg exit(agar) 
# PASS/nateeja shart: agar asli kharch (0.5 slip) <= 4pt ho to r535/r544 faisle nahi badalte; warna dobara DEV/HOLD t nikaalo.
import pandas as pd, numpy as np
T=pd.read_csv('../r535_hedgeic_noise/r535_base_trades.csv',parse_dates=['e'])
LOT=65; raw=T.pnl+4  # kharch se pehle
def cost(cr,pnl,stt,slip,orders8=True):
    sold=cr*1.35*(2 if False else 1); bought=cr*0.35
    closed = orders8 or (pnl<=-cr)
    n_ord=8 if closed else 4
    prem_turn=(sold+bought)*(2 if closed else 1)
    brk=20*n_ord/LOT; txn=0.0003503*prem_turn; gst=0.18*(brk+txn)
    s=stt*sold + (stt*bought if closed else 0)   # exit par wing bechna bhi STT
    stamp=0.00003*(bought + (sold if closed else 0)); sebi=1e-6*prem_turn
    sl=slip*4*(2 if closed else 1)
    return brk+txn+gst+s+stamp+sebi+sl
def st(p):
    p=np.asarray(p,float); return f"n{len(p)} ausat {p.mean():+.2f} t{p.mean()/p.std(ddof=1)*np.sqrt(len(p)):.2f} kul {p.sum():+.0f}"
dev=T.e<'2024-07-01'; hold=~dev
print('ausat credit',round(T.cr.mean(),1),'median',T.cr.median())
for nm,stt,slip,o8 in [('purana 4pt flat',None,None,None),('STT0.10 slip0.5 8ord',0.001,0.5,True),('STT0.15 slip0.5 8ord',0.0015,0.5,True),
                       ('STT0.15 slip0.5 asli-ord',0.0015,0.5,False),('STT0.15 slip1.0 8ord',0.0015,1.0,True),('STT0.15 slip0.25 asli-ord',0.0015,0.25,False)]:
    c=np.full(len(T),4.0) if stt is None else np.array([cost(a,b,stt,slip,o8) for a,b in zip(T.cr,raw)])
    net=raw-c
    print(f"{nm:26s} kharch/hafta {c.mean():.2f}pt (STT hissa {0 if stt is None else (stt*T.cr*1.35).mean():.3f}) | DEV {st(net[dev])} | HOLD {st(net[hold])}")
d=np.array([cost(a,b,0.0015,0.5,True)-cost(a,b,0.001,0.5,True) for a,b in zip(T.cr,raw)])
print('STT 0.10->0.15 se extra kharch/hafta: ausat',round(d.mean(),3),'pt; max',round(d.max(),3),'pt; Rs/lot/hafta ~',round(d.mean()*LOT,1))
be=raw[dev].mean(); print('breakeven kharch DEV',round(be,1),'HOLD',round(raw[hold].mean(),1))
