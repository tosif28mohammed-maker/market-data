# r146: using nse_hist fo/ (daily NIFTY/BANKNIFTY futures close + total CE/PE OI, 2010-2026):
# (A) ARX-01 / i88 re-test on REAL futures prices: next-day futures return after up vs down day (rollover days removed via basis jump)
# (B) i11 / OPT-03: Nifty PCR (total PE OI / CE OI) extremes (rolling 250d percentile) -> Nifty 5/20d forward, vs all days
import glob, pandas as pd, numpy as np
F = pd.concat([pd.read_csv(f) for f in sorted(glob.glob('/home/claude/nh/fo/*.csv.gz'))])
F['date'] = pd.to_datetime(F.date)
out = []
for sym, spotf in [('NIFTY', 'NIFTY'), ('BANKNIFTY', 'BANKNIFTY')]:
    x = F[F.symbol == sym].set_index('date').sort_index()
    sp = pd.read_csv(f'/home/claude/market-data/data/{spotf}.csv', parse_dates=['date']).set_index('date').close
    d = pd.DataFrame({'fut': x.fut_close, 'spot': sp.reindex(x.index), 'ce': x.ce_oi, 'pe': x.pe_oi}).dropna()
    d['basis'] = (d.fut / d.spot - 1) * 100
    d['rf'] = d.fut.pct_change() * 100; d['rs'] = d.spot.pct_change() * 100
    d['roll'] = (d.basis.diff().abs() > 0.25)
    d['rf_clean'] = np.where(d.roll, d.rs + 0, d.rf)  # on roll days use spot move (approx)
    d['next_f'] = d.rf.shift(-1); d['next_roll'] = d.roll.shift(-1).fillna(False).astype(bool)
    e = d[~d.next_roll].dropna(subset=['next_f'])
    e['era'] = np.select([e.index < '2015', e.index < '2021'], ['2010-14', '2015-20'], '2021-26')
    print(f'\n=== {sym} futures {d.index[0].date()}..{d.index[-1].date()} roll days removed {d.roll.sum()}')
    for era, g in [('ALL', e)] + list(e.groupby('era')):
        up = g[g.rf_clean > 0].next_f; dn = g[g.rf_clean <= 0].next_f
        bu = g[g.rf_clean > 0.5].next_f
        print(f'{era}: after UP n{len(up)} next {up.mean():+.3f} | after DOWN n{len(dn)} {dn.mean():+.3f} | diff {up.mean()-dn.mean():+.3f} | after >+0.5% {bu.mean():+.3f} (n{len(bu)}) | long-after-up net(0.03) {up.mean()-0.03:+.3f}')
    for lab, a in [('last12m', '2025-11-01'), ('last6m', '2026-05-01')]:
        g = e[e.index >= a]; up = g[g.rf_clean > 0].next_f; dn = g[g.rf_clean <= 0].next_f
        print(f'{lab}: up {up.mean():+.3f} (n{len(up)}) down {dn.mean():+.3f}')
    # spot-based same sample for comparison (stale-price check)
    e['next_s'] = d.rs.shift(-1).reindex(e.index)
    up = e[e.rs > 0].next_s; dn = e[e.rs <= 0].next_s
    print(f'SPOT same days: after up {up.mean():+.3f} after down {dn.mean():+.3f} diff {up.mean()-dn.mean():+.3f}')
    # (B) PCR
    d['pcr'] = d.pe / d.ce
    d['pct'] = d.pcr.rolling(250, min_periods=200).apply(lambda v: (v[:-1] < v[-1]).mean(), raw=True)
    for h in (5, 20): d[f'f{h}'] = (d.spot.shift(-h) / d.spot - 1) * 100
    base5, base20 = d.f5.mean(), d.f20.mean()
    print(f'PCR now {d.pcr.iloc[-1]:.2f} pct {d.pct.iloc[-1]:.2f}; base f5 {base5:+.2f} f20 {base20:+.2f}')
    for lo, hi in [(0, 0.1), (0.1, 0.3), (0.3, 0.7), (0.7, 0.9), (0.9, 1.01)]:
        g = d[(d.pct >= lo) & (d.pct < hi)].dropna(subset=['f20'])
        eras = ' '.join(f"{k}:{v:+.2f}" for k, v in g.groupby(np.select([g.index < '2015', g.index < '2021'], ['10-14', '15-20'], '21-26')).f20.mean().items())
        print(f'  PCR pct {lo:.1f}-{hi:.1f}: n{len(g)} f5 {g.f5.mean():+.2f} f20 {g.f20.mean():+.2f} (up {((g.f20>0).mean()*100):.0f}%) | {eras}')
    d.to_csv(f'/home/claude/market-data/study/research/r146_fut_autocorr_pcr/{sym}_fo_daily.csv')
