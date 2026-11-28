"""FII/DII/Pro/Client index-futures long/short from NSE participant-wise OI archive (static file, no cookies).
Source: nsearchives.nseindia.com/content/nsccl/fao_participant_oi_DDMMYYYY.csv (28N-P18 dost-Claude).
Only DERIVED numbers are saved (no raw NSE files in this public repo).
Usage: python scripts/fii_participant_oi.py [START YYYY-MM-DD] [END]   (default: last 10 days; resumes)."""
import os, sys, io, time, datetime as dt, requests, pandas as pd
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'data', 'fii', 'participant_index_fut.csv')
H = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124 Safari/537.36', 'Referer': 'https://www.nseindia.com/'}
HOSTS = ['https://nsearchives.nseindia.com', 'https://archives.nseindia.com']
def parse(txt, d):
    lines = txt.splitlines()
    i = next(k for k, l in enumerate(lines) if 'Client Type' in l)
    df = pd.read_csv(io.StringIO('\n'.join(lines[i:])))
    df.columns = [c.strip() for c in df.columns]
    df['Client Type'] = df['Client Type'].astype(str).str.strip().str.upper()
    row = {'date': d.isoformat()}
    for who in ['FII', 'DII', 'PRO', 'CLIENT']:
        r = df[df['Client Type'] == who]
        if r.empty: continue
        r = r.iloc[0]
        for col, key in [('Future Index Long', 'fl'), ('Future Index Short', 'fs'), ('Option Index Call Long', 'cl'), ('Option Index Put Long', 'pl'),
                         ('Option Index Call Short', 'cs'), ('Option Index Put Short', 'ps')]:
            c = next((x for x in df.columns if x.lower().replace('  ', ' ') == col.lower()), None)
            if c is not None: row[f'{who.lower()}_{key}'] = float(str(r[c]).replace(',', ''))
    if 'fii_fl' in row: row['fii_long_pct'] = round(100 * row['fii_fl'] / (row['fii_fl'] + row['fii_fs']), 2)
    return row
def main():
    old = pd.read_csv(OUT) if os.path.exists(OUT) else pd.DataFrame(columns=['date'])
    have = set(old['date'].astype(str))
    end = dt.date.fromisoformat(sys.argv[2]) if len(sys.argv) > 2 else dt.date.today()
    start = dt.date.fromisoformat(sys.argv[1]) if len(sys.argv) > 1 else end - dt.timedelta(days=10)
    s = requests.Session(); s.headers.update(H); rows = []; miss = 0
    d = start
    while d <= end:
        if d.weekday() < 5 and d.isoformat() not in have:
            got = False
            for h in HOSTS:
                try:
                    r = s.get(f'{h}/content/nsccl/fao_participant_oi_{d:%d%m%Y}.csv', timeout=30)
                    if r.status_code == 200 and 'Client Type' in r.text:
                        rows.append(parse(r.text, d)); got = True; break
                except Exception as e: print(d, h, str(e)[:60])
            if not got: miss += 1
            time.sleep(1.2)
            if len(rows) and len(rows) % 100 == 0: print('fetched', len(rows), d)
        d += dt.timedelta(days=1)
    if rows:
        new = pd.concat([old, pd.DataFrame(rows)]).drop_duplicates('date', keep='last').sort_values('date')
        os.makedirs(os.path.dirname(OUT), exist_ok=True); new.to_csv(OUT, index=False)
    print(f'new rows {len(rows)}, missing/holiday {miss}, file {OUT}')
if __name__ == '__main__': main()
