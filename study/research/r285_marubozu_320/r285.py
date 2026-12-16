"""r285 (16 Dec raat): ET-02c — White Marubozu seen at 3:20 PM (bars 9:15..15:15 known), enter at 15:20 price vs official close entry.
Data: intraday_hist m5_all (all ~1777 NSE stocks, 5-min, Aug-Dec 2026 only ~4 months) -> small sample, written before results.
Candle at 15:20: O=9:15 open, H/L of bars to 15:15, P=15:15-bar close; marubozu: (P-O) >= 0.9*(H-L), P/prevclose-1 >= 3%, (H-L) >= 1.5 x 20d avg daily range.
Liquidity: day turnover (sum close*vol) >= Rs 5 cr. Returns: from 15:20 price (P) and from official close (last bar close) to close after 5 and 15 days; excess vs EW all stocks (close->close).
Also: how often a 3:20-marubozu stays marubozu at close; 15:20->close drift on those days (does the close-auction last 10 min add?). Placebo: up >=3% non-marubozu days (same liquidity)."""
import glob, os, numpy as np, pandas as pd
rows = []
for f in glob.glob('/home/claude/intraday_hist/intra/m5_all/*.csv.gz'):
    s = os.path.basename(f)[:-7]
    try: m = pd.read_csv(f, parse_dates=['time'])
    except Exception: continue
    if len(m) < 500: continue
    m['d'] = m.time.dt.normalize(); m['hm'] = m.time.dt.hour*100 + m.time.dt.minute
    g = m.groupby('d')
    pre = m[m.hm <= 1515].groupby('d')
    D = pd.DataFrame({'O': g.open.first(), 'H': g.high.max(), 'L': g.low.min(), 'C': g.close.last(), 'H3': pre.high.max(), 'L3': pre.low.min(), 'P': pre.close.last(),
                      'TO': (m.close*m.volume).groupby(m.d).sum()/1e7, 'last': g.hm.max()})
    D = D[D['last'] >= 1525]
    D['sym'] = s; rows.append(D.reset_index())
A = pd.concat(rows); A = A.sort_values(['sym', 'd'])
A['pc'] = A.groupby('sym').C.shift(1); A['rng'] = A.H - A.L; A['avgr'] = A.groupby('sym').rng.transform(lambda x: x.shift(1).rolling(20, min_periods=15).mean())
for h in (5, 15): A[f'C{h}'] = A.groupby('sym').C.shift(-h)
A = A.dropna(subset=['pc', 'avgr'])
mk = A.groupby('d').apply(lambda x: (x.C/x.pc-1).clip(-0.25, 0.25).mean())
mkc = (1+mk).cumprod()
for h in (5, 15): A[f'm{h}'] = A.d.map(lambda d, h=h: mkc.shift(-h).get(d, np.nan)/mkc.get(d))
liq = A.TO >= 5
r3 = A.P/A.pc-1; mar3 = ((A.P-A.O) >= 0.9*(A.H3-A.L3)) & (r3 >= 0.03) & ((A.H3-A.L3) >= 1.5*A.avgr)
rc = A.C/A.pc-1; marc = ((A.C-A.O) >= 0.9*A.rng) & (rc >= 0.03) & (A.rng >= 1.5*A.avgr)
pl = liq & (r3 >= 0.03) & ~mar3
print('days', A.d.nunique(), A.d.min().date(), A.d.max().date(), 'stocks', A.sym.nunique())
def show(mask, name):
    x = A[mask]
    out = [f'{name}: n {len(x)}']
    for h in (5, 15):
        y = x.dropna(subset=[f'C{h}', f'm{h}'])
        e320 = (y[f'C{h}']/y.P - y[f'm{h}'])*100 - 0.25; ec = (y[f'C{h}']/y.C - y[f'm{h}'])*100 - 0.25
        out.append(f'h{h} n{len(y)} from3:20 {e320.mean():.2f} (win {100*(e320>0).mean():.0f}%) fromClose {ec.mean():.2f}')
    out.append(f'3:20->close {((x.C/x.P-1)*100).mean():.2f}%')
    print(' | '.join(out))
show(liq & mar3, 'marubozu@3:20'); show(liq & marc, 'marubozu@close'); show(pl, 'placebo up3% non-maru@3:20')
print('3:20 marubozu still marubozu at close:', round(100*(marc[liq & mar3]).mean(), 1), '%')
cas = A.d >= '2026-12-07'
print('all liquid days 3:20->close drift (bp): before CAS', round(((A.C/A.P-1)*1e4)[liq & ~cas].mean(), 1), 'after CAS 7 Dec', round(((A.C/A.P-1)*1e4)[liq & cas].mean(), 1),
      '| abs drift before', round(((A.C/A.P-1).abs()*1e4)[liq & ~cas].mean(), 1), 'after', round(((A.C/A.P-1).abs()*1e4)[liq & cas].mean(), 1), 'n after', int((liq & cas).sum()))
