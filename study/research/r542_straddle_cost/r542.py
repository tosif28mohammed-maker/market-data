"""r542 (31 Dec 2026 raat deep): 'ATM straddle + tang SL' parivaar (r539 B3, r541 C2) ka asli-kharch breakeven.
Kharch model (andaza, Zerodha type 2025-26 dar — badal sakti hai): brokerage ₹20/order, GST 18% (brokerage+txn), STT 0.1% bechne ke premium par (Oct 2024 se; pehle 0.0625%),
NSE txn 0.03503% premium (dono taraf), SEBI ₹10/crore, stamp 0.003% kharid par. Slippage ANDAZA: 0.5pt/tang/taraf aam, SL exit par 1.5pt.
Lot 75 (2025 tak) aur 65 (ab). Saudon ki gross pnl r539_b3 nahi save hui -> r541_c2.csv (net 3pt) + r539 B3 ausat se gross = net+3."""
import numpy as np,pandas as pd
def cost_pts(prem_sell_pts,prem_buy_pts,lots,lot,n_sl,legs=2,orders_per_leg=2,stt=0.001):
    q=lots*lot;sell=prem_sell_pts*q;buy=prem_buy_pts*q
    brk=20*legs*orders_per_leg;txn=0.0003503*(sell+buy);gst=0.18*(brk+txn);sttv=stt*sell;sebi=1e-6*(sell+buy);stamp=0.00003*buy
    charges=(brk+txn+gst+sttv+sebi+stamp)/q
    slip=0.5*legs*2+1.0*n_sl
    return charges,slip
C2=pd.read_csv('/home/claude/market-data/study/research/r541_intraday_option_batch/r541_c2.csv',parse_dates=['d'])
tt=lambda x:x.mean()/x.std()*np.sqrt(len(x))
for prem,lab in ((180,'9:20 weekly straddle ~180pt (B3)'),(90,'expiry din 10:00 straddle ~90pt (C2)')):
    for lot in (75,65):
        for lots in (1,5):
            ch,sl=cost_pts(prem/2*2,prem/2*2*0.8,lots,lot,1)
            print(f'{lab} lot{lot} x{lots}: charges {ch:.2f}pt + slippage {sl:.1f}pt = {ch+sl:.2f}pt (model me 3pt tha)')
for nm,gross_dev,gross_hold in (('B3',3.06+3,4.42+3),):
    for c in (4.5,5.5):
        print(f'{nm}: gross DEV {gross_dev:.2f} HOLD {gross_hold:.2f} -> asli kharch {c} par DEV {gross_dev-c:+.2f}, HOLD {gross_hold-c:+.2f}')
g=C2.pnl+3
for c in (4.0,5.0,6.0):
    for lab,m in (('DEV',C2.d<'2024-07-01'),('HOLD',C2.d>='2024-07-01')):
        y=g[m]-c-(1.5 if c>0 else 0)*0  # re-entry tang alag nahi gini (andaza)
        print(f'C2 asli kharch {c}pt {lab}: ausat {y.mean():+.2f} t {tt(y):+.2f}')
