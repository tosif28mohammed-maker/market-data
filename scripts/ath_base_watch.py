"""ATH base watch (r137, 2 Dec 2026): stocks whose month close is first close above all-time high after a >=60-month base.
Paper rule (r137 B): buy month-end close, SL -10%, target +20%, only when Nifty > 200DMA. Survivorship + small sample -> paper only.
Usage: U500=/path/to/universe500 python scripts/ath_base_watch.py  -> data/ath_base_watch.md"""
import os, sys, numpy as np, pandas as pd
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO, 'study'))
from ni_common import load
P = load(); a, h = P['a'], P['h']
mh = h.resample('ME').max(); mc = a.resample('ME').last()
last_day = a.index[-1]
rows = []
for s in a.columns:
    H = mh[s]; C = mc[s]
    ok = C.notna()
    if ok.sum() < 72: continue
    hv = H.values; best = -np.inf; bi = -1; setat = np.full(len(hv), -1)
    for k in range(len(hv)):
        setat[k] = bi
        if not np.isnan(hv[k]) and hv[k] > best: best, bi = hv[k], k
    pmax = H.shift(1).cummax().values; cv = C.values
    for k in range(len(hv) - 3, len(hv)):  # last 3 months (incl. current partial)
        if k < 1 or np.isnan(cv[k]) or np.isnan(pmax[k]) or setat[k] < 0: continue
        if cv[k] > pmax[k] and (np.isnan(cv[k-1]) or cv[k-1] <= pmax[k-1]) and k - setat[k] >= 36:
            rows.append(dict(symbol=s, month=str(H.index[k].date())[:7], base_months=int(k - setat[k]), close=round(float(cv[k]), 2),
                             old_ath=round(float(pmax[k]), 2), sl=round(float(cv[k]) * 0.9, 2), target=round(float(cv[k]) * 1.2, 2)))
nf = pd.read_csv(os.path.join(REPO, 'data/NIFTY.csv'), parse_dates=['date']).set_index('date').close
reg = 'ऊपर' if nf.iloc[-1] > nf.iloc[-200:].mean() else 'नीचे'
L = [f'# ATH base watch (r137) — {last_day.date()} तक का data', '',
     f'नियम (paper, research-only): 3+ साल (36m; 60m+ सबसे मज़बूत) के base के बाद पहला monthly close पुराने ATH के ऊपर → month-end close पर ख़रीद, SL −10%, target +20%; सिर्फ़ Nifty 200DMA के ऊपर. आज Nifty 200DMA के **{reg}**. इतिहास (r137): hit ~50%, पर Jun 2025 से 11 में 3. चालू महीने वाली row अधूरी (month-end close से पक्का होगा).', '',
     '| symbol | month | base (months) | close | old ATH | SL | target |', '|---|---|---|---|---|---|---|']
for r in sorted(rows, key=lambda x: x['month'], reverse=True):
    L.append(f"| {r['symbol']} | {r['month']} | {r['base_months']} | {r['close']} | {r['old_ath']} | {r['sl']} | {r['target']} |")
if not rows: L.append('| — | कोई नहीं | | | | | |')
open(os.path.join(REPO, 'data/ath_base_watch.md'), 'w').write('\n'.join(L) + '\n')
print('\n'.join(L))
