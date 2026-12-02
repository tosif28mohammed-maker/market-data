"""F&O breadth watch (r158/r159, 2 Dec 2026): from nse_hist branch fo/*.csv.gz (futures close of all F&O stocks incl. ones later removed).
Prints/writes data/fo_breadth.md: (1) thrust share = % F&O stocks +7% in 10 days (T95 ~44%, T90 ~33%: Nifty next 20d better, r158),
(2) thin-breadth share = % F&O stocks >=15% below own 250d high, with Nifty within 3% of its 52w high (>=50% -> next 60d weak, r159).
Usage: NH=/path/to/nse_hist_checkout python scripts/fo_breadth.py"""
import os, glob, numpy as np, pandas as pd
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NH = os.environ.get('NH', '/home/claude/nh')
F = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{NH}/fo/*.csv.gz'))[-3:]]); F['date'] = pd.to_datetime(F.date)
PX = F.pivot_table(index='date', columns='symbol', values='fut_close', aggfunc='last').sort_index()
PX = PX.drop(columns=[c for c in PX.columns if 'NIFTY' in c], errors='ignore')
r = PX.pct_change(fill_method=None); r = r.where((r.abs() <= 0.25) | r.isna(), 0.0)
I = (1 + r.fillna(0)).cumprod().where(PX.notna())
c10 = I / I.shift(10) - 1; thrust = (c10 >= 0.07).sum(axis=1) / c10.notna().sum(axis=1).replace(0, np.nan) * 100
h = I.rolling(250, min_periods=200).max(); b = ((I / h) <= 0.85).astype(float).where(h.notna())
thin = b.sum(axis=1) / b.notna().sum(axis=1).replace(0, np.nan) * 100
nf = pd.read_csv(f'{R}/data/NIFTY.csv', parse_dates=['date']).set_index('date').close
near = nf.iloc[-1] >= 0.97 * nf.iloc[-250:].max()
d = PX.index[-1]
L = [f'# F&O breadth watch — data {d.date()} (Nifty {nf.index[-1].date()})', '', (f'**ध्यान: F&O data पुराना ({(nf.index[-1]-d).days} दिन) — share उस दिन के, Nifty-पास आज का.**' if (nf.index[-1]-d).days > 3 else ''), '',
     f'- Thrust share (10 दिन में +7% वाले F&O शेयर): **{thrust.iloc[-1]:.1f}%** (T95 ≈44%, T90 ≈33%) — पिछले 10 दिन max {thrust.iloc[-10:].max():.1f}%. इतिहास (r158): T95 पार होने के बाद Nifty 20d +2.05 बनाम आम +0.84.',
     f'- Thin-breadth share (250d high से 15%+ नीचे): **{thin.dropna().iloc[-1]:.1f}%**; Nifty 52wH के 3% भीतर: **{"हाँ" if near else "नहीं"}**. इतिहास (r159): high-पास + ≥50% → Nifty 60d −2.0 (36% ऊपर) बनाम अच्छी breadth +2.75.',
     f'- चेतावनी flag: {"पतली तेज़ी — सावधान" if (near and thin.dropna().iloc[-1] >= 50) else "नहीं"}', '', 'research-only, सलाह नहीं.']
open(f'{R}/data/fo_breadth.md', 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
