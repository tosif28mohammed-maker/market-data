"""r194: Groww claim (QhMyB21Shmg title): 'Nifty 1 saal me +15% upar — ab bhi invest karna der nahi'.
Test: trailing 250d return >=15% (month-end samples) vs baaki -> agle 63/126/250 din. NIFTY (2007+), BANKNIFTY, u500 EW (2003+).
Month-end sampling; overlap hai isliye t nahi, sirf mean/median/% up + eras. Numbers sirf code se."""
import os, sys, numpy as np, pandas as pd
R = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(R, '..', '..', '..')
sys.path.insert(0, os.path.join(ROOT, 'study')); import ni_common as c
ser = {}
for n in ('NIFTY', 'BANKNIFTY'):
    d = pd.read_csv(os.path.join(ROOT, 'data', n + '.csv'), parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index()
    ser[n] = d.close[d.close > 0]
P = c.load(); r1 = P['a'].pct_change(fill_method=None).where(lambda x: x.abs() < .5).mean(axis=1)
ser['EW_u500'] = (1 + r1.fillna(0)).cumprod()
rows = []
for n, s in ser.items():
    tr = s / s.shift(250) - 1
    me = s.groupby(s.index.to_period('M')).tail(1).index
    for h in (63, 126, 250):
        f = s.shift(-h) / s - 1
        df = pd.DataFrame({'tr': tr, 'f': f}).loc[me].dropna()
        for lab, m in [('tr>=15%', df.tr >= .15), ('tr 15-30%', (df.tr >= .15) & (df.tr < .30)), ('tr>=30%', df.tr >= .30), ('tr<15%', df.tr < .15), ('ALL', df.tr > -9)]:
            x = df.f[m] * 100
            for era, a, b in [('ALL', '2000', '2027'), ('2003-12', '2003', '2012-12-31'), ('2013-26', '2013', '2027')]:
                xx = x[(x.index >= a) & (x.index <= b)]
                if len(xx) >= 5:
                    rows.append(dict(index=n, h=h, bucket=lab, era=era, months=len(xx), mean=round(xx.mean(), 1), median=round(xx.median(), 1), up_pct=round((xx > 0).mean() * 100), worst=round(xx.min(), 1)))
T = pd.DataFrame(rows); T.to_csv(os.path.join(R, 'r194_summary.csv'), index=False)
pd.set_option('display.width', 200); print(T[T.era == 'ALL'].to_string(index=False)); print(T[(T.era != 'ALL') & T.bucket.isin(['tr>=15%', 'tr<15%']) & (T.h == 250)].to_string(index=False))
print('aaj trailing 250d:', {n: round((s.iloc[-1] / s.iloc[-251] - 1) * 100, 1) for n, s in ser.items()}, {n: str(s.index[-1].date()) for n, s in ser.items()})
