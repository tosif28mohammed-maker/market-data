# r143: AI-67CEA8 — IP-01 (impulse pullback, best variant TF .5 / SF .97 from r106c) only in bull regime (Nifty>200DMA / EW>200DMA / breadth)
import sys, os, numpy as np, pandas as pd
D = '/home/claude/market-data/study/research/r106_impulse_sst'
sys.path.insert(0, D); __file__ = os.path.join(D, 'r106c.py')
src = open(os.path.join(D, 'r106.py')).read().split('# MK-01')[0]
src = src.replace("L1 = l[best]; tgt = np.nanmax(h[best:i + 1]); limit = L1 * lim; stop = L1 * 0.995",
                  "L1 = l[best]; limit = L1 * lim; tgt = limit + TF * (np.nanmax(h[best:i + 1]) - limit); stop = L1 * SF")
src = src.replace("def ip01(thr=10.0, clean=True, lim=1.03, wait=30, maxd=60):", "def ip01(thr=10.0, clean=True, lim=1.03, wait=30, maxd=60, TF=1.0, SF=0.995):")
exec(src)
tr = pd.DataFrame(ip01(TF=0.5, SF=0.97))
print(tr.columns.tolist(), len(tr))
nf = pd.read_csv('/home/claude/market-data/data/NIFTY.csv', parse_dates=['date']).set_index('date').close
nup = nf > nf.rolling(200).mean()
AA = pd.DataFrame({s: C[s] for s in C.columns}) if not isinstance(C, pd.DataFrame) else C
ret = AA.pct_change(fill_method=None).where(lambda x: x.abs() < 0.5); ew = (1 + ret.mean(axis=1).fillna(0)).cumprod(); eup = ew > ew.rolling(200).mean()
br = (AA > AA.rolling(50).mean()).where(AA.notna()).mean(axis=1) * 100
tr['nup'] = tr.d0.map(lambda d: nup.asof(d) if d >= nup.index[199] else np.nan)
tr['eup'] = tr.d0.map(eup); tr['br'] = tr.d0.map(br)
tr['brb'] = pd.cut(tr.br, [0, 40, 60, 100], labels=['<40', '40-60', '>60'])
tr['win'] = tr.ret > 0
pd.set_option('display.width', 200)
for key in ['nup', 'eup', 'brb']:
    x = tr.dropna(subset=[key])
    t = x.groupby([key, 'era'], observed=True).agg(n=('ret', 'size'), win=('win', 'mean'), avg=('ret', 'mean'), exm=('exm', 'mean')).round(3)
    t['win'] = (t.win * 100).round(1); print('==', key); print(t.to_string())
for a0 in ['2023-11-01', '2025-06-01']:
    z = tr[tr.d0 >= a0]; print(a0, z.groupby('nup').agg(n=('ret', 'size'), win=('win', 'mean'), avg=('ret', 'mean')).round(3).to_string())
tr.to_csv(os.path.join('/home/claude/market-data/study/research/r143_ip01_regime', 'r143_trades.csv'), index=False)
