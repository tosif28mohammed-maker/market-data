"""Fresh daily OHLCV (2 years) for every A/B stock in paper/gap_universe.csv -> data/daily_all/{open,high,low,close,volume}.csv.gz (wide tables).
Used by the on-demand scanners (scan.yml). Data: Yahoo via yfinance."""
import os, time, pandas as pd, yfinance as yf
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, 'data', 'daily_all'); os.makedirs(D, exist_ok=True)
syms = list(pd.read_csv(os.path.join(ROOT, 'paper', 'gap_universe.csv')).symbol)
out = {k: {} for k in ['Open', 'High', 'Low', 'Close', 'Volume']}
for i in range(0, len(syms), 100):
    part = syms[i:i + 100]
    for a in range(3):
        try: df = yf.download([f'{s}.NS' for s in part], period='2y', interval='1d', auto_adjust=False, progress=False, threads=True, group_by='ticker'); break
        except Exception as e: print(e); time.sleep(5); df = None
    if df is None: continue
    for s in part:
        try: x = df[f'{s}.NS'].dropna(subset=['Close'])
        except Exception: continue
        x.index = pd.to_datetime(x.index).tz_localize(None).normalize()
        for k in out: out[k][s] = x[k]
    time.sleep(1)
# 29 Dec 2026 fix: Yahoo ki batch download kabhi aakhri din sirf 2-4 share deti hai (28 Dec: 2/1415) -> poori table ka aakhri din
# khaali, decision.csv khaali, aage ke 4 robot fail. (1) jin share ka aakhri din nahi aaya unhe chhote batch me dobara lo,
# (2) phir bhi jo aakhri din(s) aadhe se kam share par hon unhe hata do (agli run me poora aa jaayega).
if out['Close']:
    last = max(x.index.max() for x in out['Close'].values() if len(x))
    miss = [s for s, x in out['Close'].items() if not len(x) or x.index.max() < last]
    if 0 < len(miss) < len(out['Close']):
        print('aakhri din', last.date(), 'nahi aaya', len(miss), 'share -> chhote batch me dobara')
        for i in range(0, len(miss), 20):
            part = miss[i:i + 20]
            try: df = yf.download([f'{s}.NS' for s in part], period='1mo', interval='1d', auto_adjust=False, progress=False, threads=False, group_by='ticker')
            except Exception as e: print(e); continue
            for s in part:
                try: x = df[f'{s}.NS'].dropna(subset=['Close'])
                except Exception: continue
                x.index = pd.to_datetime(x.index).tz_localize(None).normalize()
                for k in out:
                    old = out[k].get(s)
                    out[k][s] = x[k] if old is None or not len(old) else pd.concat([old[old.index < x.index.min()], x[k]])
            time.sleep(1)
tabs = {k: pd.DataFrame(v).sort_index().round(3) for k, v in out.items()}
# 29 Dec (2): Yahoo kabhi pichhli run me poora din deta hai aur agli me nahi -> purani file ki values se khaali jagah bharo
# (nayi value pehle; purani sirf jahan nayi nahi). Taaki ek kharab download achhi table ko na bigaade.
for k in tabs:
    fp = os.path.join(D, f'{k.lower()}.csv.gz')
    if os.path.exists(fp) and len(tabs[k]):
        try:
            old = pd.read_csv(fp, index_col=0, parse_dates=True)
            old = old.loc[old.index >= tabs[k].index.min()]
            tabs[k] = tabs[k].combine_first(old)[list(dict.fromkeys(list(tabs[k].columns) + [c for c in old.columns if c in tabs[k].columns]))]
        except Exception as e: print('purani file', k, e)
if len(tabs['Close']):
    cov = tabs['Close'].notna().sum(axis=1); ref = cov.iloc[:-5].median() if len(cov) > 10 else cov.max()
    while len(cov) and cov.iloc[-1] < 0.5 * ref:
        print('adhoora aakhri din hataya:', cov.index[-1].date(), int(cov.iloc[-1]), 'share /', int(ref)); cov = cov.iloc[:-1]
    tabs = {k: t.loc[t.index <= cov.index[-1]] for k, t in tabs.items()}
for k, t in tabs.items(): t.to_csv(os.path.join(D, f'{k.lower()}.csv.gz'), compression='gzip')
print('stocks', len(out['Close']), 'last day', tabs['Close'].index[-1].date() if len(tabs['Close']) else '-')
