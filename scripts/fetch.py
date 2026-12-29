"""Runs on GitHub (free) every trading day after market close: downloads daily OHLCV for Nifty, India VIX and the
Nifty-50 stocks from Yahoo Finance and saves data/<SYMBOL>.csv (full history, updated) + data/latest.csv (last row of each).
Claude reads this repository with git clone."""
import os, time, pandas as pd, yfinance as yf
from fetch_list import TICKERS
os.makedirs('data', exist_ok=True); last=[]; bad=[]
for name, tk in TICKERS.items():
    path=f'data/{name}.csv'; old=pd.read_csv(path, parse_dates=['date']) if os.path.exists(path) else None
    for attempt in range(3):
        try:
            df=yf.download(tk, period='max' if old is None else '1mo', interval='1d', auto_adjust=False, progress=False, threads=False)
            if df is not None and len(df): break
        except Exception as e: print(name, 'retry', e)
        time.sleep(5)
    else:
        bad.append(name); continue
    if isinstance(df.columns, pd.MultiIndex): df.columns=df.columns.get_level_values(0)
    df=df.reset_index().rename(columns={'Date':'date','Open':'open','High':'high','Low':'low','Close':'close','Adj Close':'adj','Volume':'volume'})
    df=df[['date','open','high','low','close','adj','volume']].dropna(subset=['close']); df['date']=pd.to_datetime(df.date).dt.tz_localize(None).dt.normalize()
    _ist=pd.Timestamp.utcnow().tz_convert('Asia/Kolkata')   # 14 Dec fix: market chalu ho to aaj ki adhoori daily row mat rakho
    if _ist.hour*60+_ist.minute < 15*60+45: df=df[df.date < _ist.tz_localize(None).normalize()]
    if old is not None: df=pd.concat([old, df])   # keep every old day; newer download wins on the same date
    df=df.drop_duplicates('date', keep='last').sort_values('date'); df.to_csv(path, index=False, float_format='%.4f')
    r=df.iloc[-1]; last.append(dict(symbol=name, date=r.date.date(), open=r.open, high=r.high, low=r.low, close=r.close, volume=r.volume))
    time.sleep(1)
# 29 Dec 2026: Yahoo ki daily row kabhi ghanton late aati hai (29 Dec: index/50 share 28 Dec par ruke, 5-min data me poora din tha).
# Bazaar band hone ke baad (15:45 IST) agar daily file me aakhri din nahi, to apni hi data/intraday/<NAME>_5m.csv se us din ka bar bana do
# (open = pehla bar, high/low = max/min, close = aakhri bar, volume = jod). Sirf jab 5-min me 15:25 ka bar ho (poora din). Agli Yahoo row aane par wahi jeetegi.
_now = pd.Timestamp.utcnow().tz_convert('Asia/Kolkata').tz_localize(None)
filled = []
for i, r in enumerate(last):
    f5 = f'data/intraday/{r["symbol"]}_5m.csv'
    if not os.path.exists(f5): continue
    try:
        m = pd.read_csv(f5, parse_dates=['time']); m = m[m.time.dt.date > r['date']]
        for dday, g in m.groupby(m.time.dt.date):
            if pd.Timestamp(dday) > _now.normalize() or (pd.Timestamp(dday) == _now.normalize() and _now.hour * 60 + _now.minute < 15 * 60 + 45): continue
            if g.time.dt.strftime('%H:%M').max() < '15:25' or len(g) < 60: continue
            row = dict(date=pd.Timestamp(dday), open=g.open.iloc[0], high=g.high.max(), low=g.low.min(), close=g.close.iloc[-1], adj=g.close.iloc[-1], volume=g.volume.sum())
            path = f'data/{r["symbol"]}.csv'; d = pd.read_csv(path, parse_dates=['date'])
            d = pd.concat([d, pd.DataFrame([row])]).drop_duplicates('date', keep='first').sort_values('date'); d.to_csv(path, index=False, float_format='%.4f')
            last[i] = dict(symbol=r['symbol'], date=dday, open=row['open'], high=row['high'], low=row['low'], close=row['close'], volume=row['volume']); filled.append(f'{r["symbol"]} {dday}')
    except Exception as e: print('5m fill', r['symbol'], e)
if filled: print('Yahoo me nahi tha, 5-min se bhara:', len(filled), filled[:5])
pd.DataFrame(last).to_csv('data/latest.csv', index=False)
open('data/STATUS.txt','w').write(f'updated {pd.Timestamp.utcnow():%Y-%m-%d %H:%M} UTC; ok {len(last)}; failed {bad}\n')
print('ok', len(last), 'failed', bad, '5m-fill', len(filled))
