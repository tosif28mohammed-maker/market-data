"""Fill gold_d0, gold_d5, dxy_d0, us2y_d0_bp in C_fomc_surprises_2004_2026.csv.

Run on your own computer (needs internet):
    pip install yfinance pandas
    python fill_partC_prices.py C_fomc_surprises_2004_2026.csv

Gold  = COMEX front-month futures (GC=F) close-to-close.
DXY   = ICE dollar index (DX-Y.NYB) close-to-close.
US 2y = FRED DGS2 (daily constant-maturity yield), change in bp.
d0 = close on FOMC day vs prior close; d5 = close 5 trading days after vs prior close.
Note: FOMC statements land at 14:00 ET, so d0 captures the reaction for US closes.
For surprise_bp, replace my estimates with the FRBSF USMPD / Bauer-Swanson series:
https://www.frbsf.org/research-and-insights/data-and-indicators/us-monetary-policy-event-study-database/
"""
import sys
import pandas as pd
import yfinance as yf

path = sys.argv[1]
df = pd.read_csv(path)
dates = pd.to_datetime(df["date"])
start, end = dates.min() - pd.Timedelta(days=10), dates.max() + pd.Timedelta(days=15)

gold = yf.download("GC=F", start=start, end=end, progress=False)["Close"].squeeze()
dxy = yf.download("DX-Y.NYB", start=start, end=end, progress=False)["Close"].squeeze()
us2y = pd.read_csv(
    "https://fred.stlouisfed.org/graph/fredgraph.csv?id=DGS2",
    parse_dates=[0], index_col=0, na_values=".",
).squeeze().dropna()


def pct(series, d, ahead):
    s = series.dropna()
    pos = s.index.searchsorted(d)
    if pos == 0 or pos + ahead >= len(s) or s.index[pos] != d:
        return None
    return round((s.iloc[pos + ahead] / s.iloc[pos - 1] - 1) * 100, 2)


def bp(series, d):
    pos = series.index.searchsorted(d)
    if pos == 0 or pos >= len(series) or series.index[pos] != d:
        return None
    return round((series.iloc[pos] - series.iloc[pos - 1]) * 100, 1)


for i, d in enumerate(dates):
    for col, val in [
        ("gold_d0", pct(gold, d, 0)),
        ("gold_d5", pct(gold, d, 5)),
        ("dxy_d0", pct(dxy, d, 0)),
        ("us2y_d0_bp", bp(us2y, d)),
    ]:
        if val is not None and str(df.at[i, col]) in ("NA", "nan"):
            df.at[i, col] = val

out = path.replace(".csv", "_filled.csv")
df.to_csv(out, index=False)
print("wrote", out)
