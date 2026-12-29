"""Andaza ka hisaab (29 Dec 2026, Tosif: 'andaza kyun galat hota hai, khud jaancho').
Har andaza paper/forecasts.csv me MACHINE-check layak roop me likho; ye script samay poora hone par khud nateeja (0/1) aur Brier bharti hai.
Brier = (prob - nateeja)^2; kam = behtar. Base-rate ka Brier bhi ginti hai: hamara andaza base rate se behtar hai ya nahi (yahi 'andaza' ki asli jaanch).
metric: close_h (asset close t+h op threshold) | ret_h (% return t->t+h) | absret_h (|%|) | min_close_within (koi close <=thr h din me)
        | max_close_within | rel_ret_h (asset ret - asset2 ret, %). 'made' = jis din ka close aadhar hai; h = trading din.
Out: paper/forecasts_scored.csv, data/andaza_score.md. Run: python scripts/andaza_score.py"""
import os, pandas as pd, numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = f'{ROOT}/paper/forecasts.csv'

def series(name):
    for p in (f'{ROOT}/data/{name}.csv', f'{ROOT}/data/global/{name}.csv', f'{ROOT}/data/indices/{name}.csv'):
        if os.path.exists(p):
            d = pd.read_csv(p, parse_dates=['date']).dropna(subset=['close']).drop_duplicates('date', keep='last').set_index('date').sort_index()
            return d.close[d.close > 0]
    return None

def resolve(r):
    s = series(r.asset)
    if s is None: return np.nan, 'data nahi'
    made = pd.Timestamp(r.made); h = int(r.horizon_days)
    base = s[s.index <= made]
    if not len(base): return np.nan, 'base din nahi'
    b = base.iloc[-1]; fut = s[s.index > made]
    if len(fut) < h:
        if r.metric in ('min_close_within', 'max_close_within') and len(fut):
            hit = (fut.min() <= r.threshold) if r.metric.startswith('min') else (fut.max() >= r.threshold)
            if hit: return 1.0, f'{len(fut)} din me hi ho gaya'
        return np.nan, f'baaki ({len(fut)}/{h} din)'
    w = fut.iloc[:h]; e = w.iloc[-1]
    if r.metric == 'close_h': v = e
    elif r.metric == 'ret_h': v = (e / b - 1) * 100
    elif r.metric == 'absret_h': v = abs(e / b - 1) * 100
    elif r.metric == 'min_close_within': v = w.min()
    elif r.metric == 'max_close_within': v = w.max()
    elif r.metric == 'rel_ret_h':
        s2 = series(r.asset2); b2 = s2[s2.index <= made].iloc[-1]; e2 = s2[s2.index > made].iloc[:h].iloc[-1]
        v = ((e / b - 1) - (e2 / b2 - 1)) * 100
    else: return np.nan, 'metric?'
    ok = {'>': v > r.threshold, '>=': v >= r.threshold, '<': v < r.threshold, '<=': v <= r.threshold}[r.op]
    return float(ok), f'{v:.2f}'

def main():
    X = pd.read_csv(F)
    out = []
    for r in X.itertuples():
        o, val = resolve(r); out.append((o, val))
    X['outcome'] = [o for o, _ in out]; X['value'] = [v for _, v in out]
    X['brier'] = (X.prob - X.outcome) ** 2
    X['brier_base'] = (X.base_rate - X.outcome) ** 2
    X.to_csv(f'{ROOT}/paper/forecasts_scored.csv', index=False)
    R = X.dropna(subset=['outcome'])
    L = ['# Andaza ka hisaab (robot, ' + pd.Timestamp.now().strftime('%Y-%m-%d') + ')', '',
         f'Kul andaze {len(X)} | nateeja aa gaya {len(R)} | baaki {len(X) - len(R)}', '']
    if len(R):
        rb = R.dropna(subset=['brier_base'])
        L.append(f'- Hamara Brier {R.brier.mean():.3f} (0.25 = sikka uchhalna, kam = behtar)')
        if len(rb): L.append(f'- Jin {len(rb)} andazon ka base rate tha: hamara Brier {rb.brier.mean():.3f} vs sirf base rate {rb.brier_base.mean():.3f} -> hamari "jod-tod" ne {"MADAD ki" if rb.brier.mean() < rb.brier_base.mean() else "NUKSAAN kiya / koi fark nahi"}')
        bins = pd.cut(R.prob, [0, .3, .45, .55, .7, 1.0])
        cal = R.groupby(bins, observed=True).agg(n=('outcome', 'size'), kaha=('prob', 'mean'), hua=('outcome', 'mean'))
        L += ['', '## Kaha vs hua (calibration)', '```', cal.round(2).to_string(), '```', '']
        L += ['## Har andaza', '| id | sawaal | kaha | hua | value |', '|---|---|---|---|---|']
        for r in R.itertuples():
            L.append(f'| {r.id} | {r.asset} {r.metric} {r.op} {r.threshold} ({r.horizon_days}d) | {r.prob:.0%} | {"haan" if r.outcome else "nahi"} | {r.value} |')
    L += ['', 'Niyam: har hafte kam se kam 5 naye andaze (Nifty/BankNifty/VIX/gold/top share) forecasts.csv me; 30+ hone par calibration ka faisla.']
    open(f'{ROOT}/data/andaza_score.md', 'w').write('\n'.join(L) + '\n')
    print('\n'.join(L))

if __name__ == '__main__': main()
