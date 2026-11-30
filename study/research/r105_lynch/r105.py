# r105: Peter Lynch (One Up On Wall Street, laptop-robot transcripts 30 Nov) claims
# LY-01: Stalwarts (big, steady) -> sell after 30-50% gain (gain is mostly done).
#        Proxy stalwart = top-200 by 60d turnover AND bottom-third 1y vol among them (monthly).
#        Test: stalwarts with trailing 12m +30..50% / >50% vs other stalwarts, fwd 6/12m excess.
#        Plus: random stalwart buy -> hit +30% target within 24m (no stop) rate & time.
# LY-02: Cyclicals: "the worse the slump, the better the recovery" -> cyclical stock <=50% of 3y high
#        -> fwd 12/24m excess, vs non-cyclical deep slump and placebo. Survivorship: universe = today's
#        listed stocks -> delisted losers missing (bias UP for slump buys).
import sys, os, numpy as np, pandas as pd
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')
sys.path.insert(0, os.path.join(R, 'study'))
from ni_common import load, COST
P = load(); a, v = P['a'], P['v']
r1 = a.pct_change(fill_method=None); r1 = r1.where(r1.abs() < 0.5)
mkt = r1.mean(axis=1); cm = np.log1p(mkt.fillna(0)).cumsum()
info = pd.read_csv(os.path.join(R, 'data', 'fund', 'info.csv')).set_index('symbol')
cyc_ind = info.industry.fillna('').str.contains('Auto|Steel|Chemical|Airline|Tire|Metal|Aluminum|Copper|Building Materials|Paper|Textile|Engineering|Farm & Heavy|Oil & Gas Refining|Specialty Industrial', regex=True)
cyc = set(info.index[(info.sector == 'Basic Materials') | cyc_ind])
me = a.groupby(a.index.to_period('M')).head(1).index  # first day of each month
def fx(h):
    f = (a.shift(-h) / a - 1) * 100
    m = np.expm1(cm.shift(-h) - cm) * 100
    return f.where(a.shift(-h).notna()).sub(m, axis=0), f.where(a.shift(-h).notna())
X6, R6 = fx(126); X12, R12 = fx(252); X24, R24 = fx(504)
vol = r1.rolling(250, min_periods=200).std() * np.sqrt(250) * 100
to = (a * v).rolling(60, min_periods=40).median()
t12 = (a / a.shift(252) - 1) * 100
hi3 = a.rolling(756, min_periods=500).max()
dd = a / hi3
def era(d):
    return '2003-12' if d.year <= 2012 else ('2013-20' if d.year <= 2020 else '2021-26')
def summ(name, rows):
    df = pd.DataFrame(rows, columns=['d', 's', 'x6', 'x12', 'x24', 'r12'])
    if len(df) < 20: print(f'{name}: n={len(df)}'); return
    df['era'] = df.d.map(era)
    out = f'{name:38s} n={len(df):5d} x6={df.x6.mean():+6.2f} x12={df.x12.mean():+6.2f} x24={df.x24.mean():+6.2f} hit12net={(df.r12 - COST > 0).mean()*100:4.0f}% '
    out += ' | ' + ' '.join(f"{e}:{g.x12.mean():+.1f}(n{len(g)})" for e, g in df.groupby('era'))
    print(out); return df
# ---- LY-01
G = {'stal 12m +30..50': [], 'stal 12m >50': [], 'stal 12m 0..30': [], 'stal 12m <0': [], 'PLACEBO all stalwarts': [],
     'nonstal-big 12m +30..50': []}
tgt = []
for d in me:
    if d.year < 2004: continue
    t = to.loc[d].dropna()
    big = t.nlargest(200).index
    vb = vol.loc[d, big].dropna()
    if len(vb) < 60: continue
    stal = vb[vb <= vb.quantile(1/3)].index
    nst = vb[vb > vb.quantile(2/3)].index
    for s in stal:
        x6, x12, x24, rr, tr = X6.at[d, s], X12.at[d, s], X24.at[d, s], R12.at[d, s], t12.at[d, s]
        if np.isnan(x12) or np.isnan(tr): continue
        row = (d, s, x6, x12, x24, rr)
        G['PLACEBO all stalwarts'].append(row)
        k = 'stal 12m +30..50' if 30 <= tr < 50 else ('stal 12m >50' if tr >= 50 else ('stal 12m 0..30' if tr >= 0 else 'stal 12m <0'))
        G[k].append(row)
        # target +30% within 24m
        if d <= a.index[-505]:
            i = a.index.get_loc(d); p = a[s].iloc[i:i + 505]
            hit = np.where(p.values >= p.values[0] * 1.30)[0]
            tgt.append((d, s, len(hit) > 0, hit[0] if len(hit) else np.nan, (p.values[-1] / p.values[0] - 1) * 100))
    for s in nst:
        tr = t12.at[d, s]
        if 30 <= tr < 50 and not np.isnan(X12.at[d, s]):
            G['nonstal-big 12m +30..50'].append((d, s, X6.at[d, s], X12.at[d, s], X24.at[d, s], R12.at[d, s]))
print('data till', a.index[-1].date())
print('\n== LY-01 stalwart after +30-50% (fwd excess vs EW market, %)')
for k, rows in G.items(): summ(k, rows)
T = pd.DataFrame(tgt, columns=['d', 's', 'hit', 'days', 'r24'])
T['era'] = T.d.map(era)
print(f"\nrandom stalwart buy: +30% target hit within 24m {T.hit.mean()*100:.0f}% (median days {T.days.median():.0f}); hold-24m avg {T.r24.mean():+.1f}% median {T.r24.median():+.1f}%")
for e, g in T.groupby('era'): print(f'   {e}: hit {g.hit.mean()*100:.0f}% days {g.days.median():.0f} hold24 {g.r24.mean():+.1f}')
# ---- LY-02
print('\n== LY-02 deep slump (<=50% of 3y high), monthly, one event per stock per 6m')
H = {'CYCLICAL slump<=0.5': [], 'CYCLICAL slump<=0.35': [], 'NONCYC slump<=0.5': [], 'CYC slump<=0.5 & >50DMA': [],
     'PLACEBO cyclical all': [], 'PLACEBO all': []}
ma50 = a.rolling(50).mean()
last = {}
for d in me:
    if d.year < 2005: continue
    t = to.loc[d].dropna(); liq = t[t >= t.quantile(0.3)].index  # skip thinnest 30%
    for s in liq:
        x12 = X12.at[d, s]
        if np.isnan(x12) or np.isnan(dd.at[d, s]): continue
        row = (d, s, X6.at[d, s], x12, X24.at[d, s], R12.at[d, s])
        c = s in cyc
        H['PLACEBO all'].append(row)
        if c: H['PLACEBO cyclical all'].append(row)
        if dd.at[d, s] <= 0.5:
            if s in last and (d - last[s]).days < 182: continue
            last[s] = d
            H['CYCLICAL slump<=0.5' if c else 'NONCYC slump<=0.5'].append(row)
            if c and dd.at[d, s] <= 0.35: H['CYCLICAL slump<=0.35'].append(row)
            if c and a.at[d, s] > ma50.at[d, s]: H['CYC slump<=0.5 & >50DMA'].append(row)
for k, rows in H.items():
    df = summ(k, rows)
    if df is not None and 'slump' in k:
        r2 = df.d >= a.index[-1] - pd.Timedelta(days=730)
        print(f'      last-2y n={r2.sum()} x6={df[r2].x6.mean():+.2f}; median x12={df.x12.median():+.2f}')
print('\n== medians (x12) for comparison')
for k in ['PLACEBO cyclical all', 'PLACEBO all', 'CYCLICAL slump<=0.5', 'CYC slump<=0.5 & >50DMA']:
    df = pd.DataFrame(H[k], columns=['d', 's', 'x6', 'x12', 'x24', 'r12'])
    print(f'{k:30s} median x12 {df.x12.median():+.2f}  median raw r12 {df.r12.median():+.2f}  share x12>0 {(df.x12>0).mean()*100:.0f}%')
d = a.index[-1]
t = to.loc[d].dropna(); liq = t[t >= t.quantile(0.3)].index
now = [s for s in liq if s in cyc and dd.at[d, s] <= 0.5 and a.at[d, s] > ma50.at[d, s]]
print(f'\nWATCH {d.date()} cyclical <=50% of 3y high & above 50DMA ({len(now)}):', ' '.join(sorted(now)))
