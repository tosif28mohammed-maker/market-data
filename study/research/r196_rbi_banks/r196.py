"""r196 (9 Dec 2026 night) RH-02b: RBI repo badlaav ke din bade vs chhote bank - 1/5/20 din. ROBOT
Data: data/macro/rbi_repo_changes.csv (BIS, RBI source; tareekh = lagu hone ka din, aam taur par ailan ka din), stock panel (ni_common).
Return din 0 = ailan ke din ka close-to-close (pichhle din close se). Big = 5 bade bank, small = chhote/mid bank (jo panel me hon).
Spread = small avg - big avg. Har group vs Nifty bhi. t = events par. Hike aur cut alag."""
import os, sys, numpy as np, pandas as pd, warnings
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, os.path.join(ROOT, 'study')); import ni_common as c
BIG = ['HDFCBANK', 'ICICIBANK', 'SBIN', 'KOTAKBANK', 'AXISBANK']
SMALL = ['FEDERALBNK', 'IDFCFIRSTB', 'BANDHANBNK', 'RBLBANK', 'KARURVYSYA', 'CUB', 'SOUTHBANK', 'J&KBANK', 'DCBBANK', 'CSBBANK',
         'EQUITASBNK', 'UJJIVANSFB', 'AUBANK', 'INDUSINDBK', 'YESBANK', 'BANKBARODA', 'PNB', 'CANBK', 'UNIONBANK', 'INDIANB', 'BANKINDIA',
         'MAHABANK', 'IOB', 'UCOBANK', 'CENTRALBK', 'PSB', 'TMB', 'KTKBANK', 'LAKSHVILAS', 'DHANBANK']
P = c.load(); A = P['a']
N = pd.read_csv(os.path.join(ROOT, 'data', 'NIFTY.csv'), parse_dates=['date']).drop_duplicates('date').set_index('date')['close'].reindex(A.index).ffill()
big = [s for s in BIG if s in A]; small = [s for s in SMALL if s in A]
ev = pd.read_csv(os.path.join(ROOT, 'data', 'macro', 'rbi_repo_changes.csv'), parse_dates=['date'])
ev = ev[ev.date >= '2003-01-01']
rows = []
for _, e in ev.iterrows():
    i = A.index.searchsorted(e.date)
    if i >= len(A.index) - 21 or i < 1: continue
    r = {'date': e.date.date(), 'chg': e.chg, 'n_big': 0, 'n_small': 0}
    for h, (a, b) in {'d0': (i - 1, i), 'd1_5': (i, i + 5), 'd1_20': (i, i + 20)}.items():
        rb = (A.iloc[b][big] / A.iloc[a][big] - 1).dropna(); rs = (A.iloc[b][small] / A.iloc[a][small] - 1).dropna()
        rn = N.iloc[b] / N.iloc[a] - 1
        r[f'big_{h}'] = rb.mean() * 100; r[f'small_{h}'] = rs.mean() * 100; r[f'nifty_{h}'] = rn * 100
        r[f'spread_{h}'] = r[f'small_{h}'] - r[f'big_{h}']; r['n_big'] = len(rb); r['n_small'] = len(rs)
    rows.append(r)
d = pd.DataFrame(rows); d.to_csv(os.path.join(HERE, 'r196_events.csv'), index=False)
out = []
for kind, g in (('hike', d[d.chg > 0]), ('cut', d[d.chg < 0]), ('all', d)):
    for h in ('d0', 'd1_5', 'd1_20'):
        for col in ('spread', 'big', 'small'):
            x = g[f'{col}_{h}'] - (0 if col == 'spread' else g[f'nifty_{h}'])
            t = x.mean() / (x.std(ddof=1) / np.sqrt(len(x))) if len(x) > 2 else np.nan
            out.append(dict(kind=kind, horizon=h, what=col if col == 'spread' else col + '_vs_nifty', n=len(x), mean=round(x.mean(), 2),
                            median=round(x.median(), 2), pos_pct=round((x > 0).mean() * 100), t=round(t, 2)))
o = pd.DataFrame(out); o.to_csv(os.path.join(HERE, 'r196_summary.csv'), index=False); print(o.to_string(index=False))
