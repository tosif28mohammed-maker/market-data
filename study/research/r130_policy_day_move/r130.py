# r130: RBI policy / Budget / FOMC(next India session) day: Nifty & BankNifty |move| vs VIX-implied 1-day move and vs normal days
# question: straddle-buy (or sell) before event pays? (realized |move| > implied?) + direction drift d0, d+1..+5, d+20
import pandas as pd, numpy as np, os
R = '/home/claude/market-data/data'
def ld(s):
    d = pd.read_csv(f'{R}/{s}.csv', parse_dates=['date']).set_index('date'); return d
N, B, VX = ld('NIFTY'), ld('BANKNIFTY'), ld('INDIAVIX')
rbi = pd.read_csv(f'{R}/events_friend/rbi_policy.csv'); rbi = rbi[~rbi.repo_change_bp.isin(['pending_scheduled', 'no_rate_decision'])]
rbi['date'] = pd.to_datetime(rbi.date); rbi['bp'] = rbi.repo_change_bp.astype(str).str.replace('+', '').astype(float)
rbi['kind'] = np.where(rbi.bp > 0, 'hike', np.where(rbi.bp < 0, 'cut', 'hold')); rbi['offc'] = rbi.surprise.astype(str).str.contains('offcycle')
bud = pd.read_csv(f'{R}/events_friend/budget.csv', parse_dates=['date'])
fomc = pd.read_csv(f'{R}/events_friend/fomc.csv'); fomc['next_india_session'] = pd.to_datetime(fomc.next_india_session.astype(str).str[:10], errors='coerce'); fomc = fomc.dropna(subset=['next_india_session'])
fomc = fomc[fomc.unscheduled.astype(str).str.startswith('no')]
fomc['bp'] = pd.to_numeric(fomc.change_bp, errors='coerce')
out = []
def evstats(px, name, dates, tag):
    c = px.close; o = px.open
    r = c.pct_change() * 100
    vix = VX.close.reindex(c.index).ffill()
    imp = vix.shift(1) / np.sqrt(252)   # implied 1d sd (%), for BankNifty scale by ratio of realized vol
    if name == 'BANKNIFTY':
        rvB = r.rolling(60).std(); rvN = (N.close.pct_change()*100).reindex(c.index).rolling(60).std()
        imp = imp * (rvB / rvN).shift(1)
    absr = r.abs()
    norm_ratio = (absr / imp)  # >0.8 means bigger than implied expectation (E|x| = 0.8 sd)
    idx = c.index
    rows = []
    for d in dates:
        if d < idx[0] or d > idx[-1]: continue
        i = idx.searchsorted(d)
        if i >= len(idx) or i < 21: continue
        dd = idx[i]
        if (dd - d).days > 3: continue
        g = lambda k: c.iloc[min(i+k, len(c)-1)] / c.iloc[i] * 100 - 100 if i + k < len(c) else np.nan
        rows.append(dict(date=dd, d0=r.iloc[i], abs0=absr.iloc[i], imp=imp.iloc[i], ratio=norm_ratio.iloc[i],
                         pre5=c.iloc[i-1]/c.iloc[i-6]*100-100, f1=g(1), f5=g(5), f20=g(20),
                         oc=(c.iloc[i]/o.iloc[i]-1)*100 if o.iloc[i] > 0 else np.nan))
    ev = pd.DataFrame(rows)
    # control: all days ratio
    base_ratio = norm_ratio.dropna(); base_abs = absr.dropna()
    base_f5 = (c.shift(-5)/c*100-100).dropna(); base_f20 = (c.shift(-20)/c*100-100).dropna()
    return ev, dict(base_ratio_med=base_ratio.median(), base_ratio_mean=base_ratio.mean(), base_abs=base_abs.mean(), base_f5=base_f5.mean(), base_f20=base_f20.mean())
def summ(ev, base, label, name):
    if len(ev) == 0: return
    e = ev.dropna(subset=['ratio'])
    rng = np.random.default_rng(1)
    out.append(dict(event=label, index=name, n=len(ev), n_vix=len(e), abs_d0=round(ev.abs0.mean(), 2), base_abs=round(base['base_abs'], 2),
                    ratio_mean=round(e.ratio.mean(), 2), ratio_med=round(e.ratio.median(), 2), base_ratio_mean=round(base['base_ratio_mean'], 2), base_ratio_med=round(base['base_ratio_med'], 2),
                    pct_big=round((e.ratio > 0.8).mean()*100), d0=round(ev.d0.mean(), 2), d0_up=round((ev.d0 > 0).mean()*100), oc=round(ev.oc.mean(), 2),
                    pre5=round(ev.pre5.mean(), 2), f5=round(ev.f5.mean(), 2), f20=round(ev.f20.mean(), 2), base_f5=round(base['base_f5'], 2), base_f20=round(base['base_f20'], 2),
                    since2016_ratio=round(e[e.date >= '2016'].ratio.mean(), 2) if (e.date >= '2016').any() else np.nan,
                    since2016_n=int((e.date >= '2016').sum())))
for name, px in [('NIFTY', N), ('BANKNIFTY', B)]:
    sets = {'RBI all': rbi.date, 'RBI hike': rbi[rbi.kind == 'hike'].date, 'RBI cut': rbi[rbi.kind == 'cut'].date, 'RBI hold': rbi[rbi.kind == 'hold'].date,
            'RBI scheduled': rbi[~rbi.offc].date, 'RBI offcycle': rbi[rbi.offc].date,
            'Budget full': bud[bud.type == 'full'].date, 'Budget interim': bud[bud.type == 'interim'].date,
            'FOMC next India': fomc.next_india_session, 'FOMC change next India': fomc[fomc.bp.fillna(0) != 0].next_india_session}
    for k, ds in sets.items():
        ev, base = evstats(px, name, pd.to_datetime(ds), k)
        summ(ev, base, k, name)
        if k in ('RBI all', 'Budget full'): ev.to_csv(os.path.join(os.path.dirname(__file__), f'{name}_{k.replace(" ", "_")}.csv'), index=False)
res = pd.DataFrame(out)
pd.set_option('display.width', 250); pd.set_option('display.max_columns', 30)
print(res.to_string())
res.to_csv(os.path.join(os.path.dirname(__file__), 'r130_results.csv'), index=False)
# straddle P&L proxy: buy ATM straddle at prev close priced at VIX-implied (0.8*sd), hold 1 day: payoff |r| - 0.8*imp - cost(0.1% of spot ~ spreads)
for name, px in [('NIFTY', N), ('BANKNIFTY', B)]:
    for k in ['RBI all', 'Budget full', 'FOMC next India']:
        f = os.path.join(os.path.dirname(__file__), f'{name}_{k.replace(" ", "_")}.csv')
        if not os.path.exists(f):
            ev, _ = evstats(px, name, pd.to_datetime({'FOMC next India': fomc.next_india_session}.get(k, rbi.date)), k)
        else: ev = pd.read_csv(f, parse_dates=['date'])
        e = ev.dropna(subset=['imp'])
        pnl = e.abs0 - 0.8 * e.imp
        print(name, k, 'straddle-proxy (|r|-0.8*impl) mean %.3f%% med %.3f hit %.0f%% n%d | 2016+ mean %.3f n%d' % (pnl.mean(), pnl.median(), (pnl > 0).mean()*100, len(e), pnl[e.date >= '2016'].mean(), (e.date >= '2016').sum()))
