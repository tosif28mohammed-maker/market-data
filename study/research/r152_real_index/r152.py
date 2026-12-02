# r152: using real NSE index closes in data/indices/index_valuation.csv (2016-2026, price indices, no dividends):
# (A) ARX-02: Midcap 150 / Smallcap 250 / Nifty 500 — hold next month only if last month > 0, else cash @6% p.a.; vs buy&hold (cost 0.1%/switch)
# (B) factor indices vs parent: Nifty500 Momentum 50, Midcap150 Momentum 50, Nifty500 Low Vol 50, Quality 50, Value 50, Equal Weight vs Nifty 500 (CAGR, DD, by year)
import pandas as pd, numpy as np
d = pd.read_csv('/home/claude/market-data/data/indices/index_valuation.csv', low_memory=False)
d['date'] = pd.to_datetime(d.date, format='mixed'); d['close'] = pd.to_numeric(d.close, errors='coerce')
P = d.pivot_table(index='date', columns='index', values='close', aggfunc='last').sort_index()
def ser(name, start='2016-07-07'):
    s = P[name].dropna(); s = s[s.index >= start]
    return s
def stats(eq):
    yrs = (eq.index[-1] - eq.index[0]).days / 365.25
    return f"CAGR {((eq.iloc[-1]/eq.iloc[0])**(1/yrs)-1)*100:5.1f} maxDD {((eq/eq.cummax())-1).min()*100:6.1f}"
print('== (A) ARX-02 last-month filter (monthly, cash 6%)')
for nm in ['Nifty Midcap 150', 'Nifty Smallcap 250', 'Nifty 500', 'Nifty Microcap 250']:
    s = ser(nm, '2016-04-01'); m = s.resample('ME').last().dropna()
    if len(m) < 36: print(nm, 'short', len(m)); continue
    r = m.pct_change().dropna(); sig = (m.pct_change().shift(1) > 0).reindex(r.index)
    strat = np.where(sig, r, 0.06 / 12); sw = sig.astype(int).diff().abs().fillna(0); strat = strat - sw * 0.001
    eqS = (1 + pd.Series(strat, index=r.index)).cumprod(); eqB = (1 + r).cumprod()
    last24 = slice(r.index[-24], None)
    print(f"{nm:22s} {m.index[0].date()}..{m.index[-1].date()} filter {stats(eqS)} | buy&hold {stats(eqB)} | in-market {sig.mean()*100:.0f}% | last24m filter {((1+pd.Series(strat,index=r.index)[last24]).prod()-1)*100:+.1f}% B&H {((1+r[last24]).prod()-1)*100:+.1f}%")
print('\n== (B) factor indices vs Nifty 500 (price, same dates)')
base = ser('Nifty 500')
for nm in ['Nifty500 Momentum 50', 'Nifty Midcap150 Momentum 50', 'Nifty500 Low Volatility 50', 'Nifty500 Quality 50', 'NIFTY500 Value 50', 'Nifty500 Equal Weight', 'Nifty500 Multicap Momentum Quality 50']:
    if nm not in P.columns: print(nm, 'missing'); continue
    s = ser(nm); j = s.index.intersection(base.index)
    if len(j) < 300: print(nm, 'few', len(j)); continue
    s2, b2 = s.loc[j], base.loc[j]
    gaps = (pd.Series(j[1:]) - pd.Series(j[:-1])).dt.days.max()
    yr = pd.DataFrame({'f': s2, 'b': b2}).resample('YE').last().pct_change().dropna() * 100
    print(f"{nm:40s} {j[0].date()}..{j[-1].date()} n{len(j)} maxgap {gaps}d | {stats(s2)} vs N500 {stats(b2)} | yrs ahead {(yr.f > yr.b).sum()}/{len(yr)} | last yr diff {yr.f.iloc[-1]-yr.b.iloc[-1]:+.1f}")
