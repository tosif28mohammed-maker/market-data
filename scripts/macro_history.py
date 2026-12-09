"""Macro history downloader (robot): World Bank annual India series + FRED monthly series -> data/macro/*.csv
Run: python scripts/macro_history.py   (no keys needed)"""
import csv, json, os, urllib.request
OUT = os.path.join(os.path.dirname(__file__), '..', 'data', 'macro'); os.makedirs(OUT, exist_ok=True)
WB = {  # World Bank indicator -> column
    'NY.GDP.MKTP.CN': 'gdp_nominal_inr', 'NY.GDP.MKTP.CD': 'gdp_nominal_usd', 'NY.GDP.MKTP.KD.ZG': 'gdp_real_growth_pct',
    'NY.GDP.DEFL.KD.ZG': 'gdp_deflator_pct', 'FP.CPI.TOTL.ZG': 'cpi_inflation_pct', 'CM.MKT.LCAP.GD.ZS': 'mcap_to_gdp_pct',
    'CM.MKT.LCAP.CD': 'mcap_usd', 'FR.INR.LEND': 'lending_rate_pct', 'NE.GDI.TOTL.ZS': 'gross_capital_formation_pct_gdp',
    'BN.CAB.XOKA.GD.ZS': 'current_account_pct_gdp', 'PA.NUS.FCRF': 'usdinr_avg'}
FRED = {'INDIRLTLT01STM': 'india_10y_gsec_pct', 'INDCPIALLMINMEI': 'india_cpi_index', 'DEXINUS': 'usdinr_daily',
        'INDPROINDMISMEI': 'india_iip_index', 'DGS10': 'us_10y_pct', 'NGDPRNSAXDCINQ': 'india_real_gdp_q_inr', 'DFF': 'fed_funds_daily'}
import subprocess
def get(u):
    if 'fred.stlouisfed.org' in u:   # 9 Dec: FRED 'Mozilla' UA ko rokta hai (exit 52/92); curl ka apna UA + http1.1 chalta hai
        return subprocess.run(['curl', '-s', '-f', '-m', '90', '--http1.1', '--retry', '2', u], capture_output=True, text=True, check=True).stdout
    try:
        req = urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'})
        return urllib.request.urlopen(req, timeout=25).read().decode()
    except Exception:
        last = None
        for extra in (['--http1.1'], ['--http1.1', '--retry', '3', '--retry-delay', '5']):   # 9 Dec: runner par FRED HTTP/2 se exit 92 deta tha
            try:
                return subprocess.run(['curl', '-s', '-f', '-m', '60', '-A', 'Mozilla/5.0'] + extra + [u], capture_output=True, text=True, check=True).stdout
            except Exception as e:
                last = e
        raise last
status = {}
rows = {}
for ind, col in WB.items():
    try:
        d = json.loads(get(f'https://api.worldbank.org/v2/country/IND/indicator/{ind}?format=json&per_page=200'))[1] or []
        for x in d:
            if x['value'] is not None: rows.setdefault(int(x['date']), {})[col] = x['value']
        status[col] = len([x for x in d if x['value'] is not None])
    except Exception as e: status[col] = f'fail {e}'
cols = list(WB.values())
with open(f'{OUT}/india_annual_worldbank.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['year'] + cols)
    for y in sorted(rows): w.writerow([y] + [rows[y].get(c, '') for c in cols])
for sid, name in FRED.items():
    try:
        t = get(f'https://fred.stlouisfed.org/graph/fredgraph.csv?id={sid}')
        open(f'{OUT}/{name}.csv', 'w').write(t); status[name] = t.count('\n') - 1
    except Exception as e: status[name] = f'fail {e}'
# 9 Dec 2026: RBI policy (repo) rate daily - BIS central bank policy rates (RBI source), + badlaav ki tareekhein (RBI aur Fed)
try:
    import io, pandas as pd
    b = pd.read_csv(io.StringIO(get('https://stats.bis.org/api/v1/data/WS_CBPOL/D.IN?format=csv')), usecols=['TIME_PERIOD', 'OBS_VALUE'])
    b = b.rename(columns={'TIME_PERIOD': 'date', 'OBS_VALUE': 'rate'}).dropna()
    b = b[b.date >= '2000-01-01']; b.to_csv(f'{OUT}/rbi_policy_rate_daily.csv', index=False); status['rbi_policy_rate_daily'] = len(b)
    for name, path in (('rbi', f'{OUT}/rbi_policy_rate_daily.csv'), ('fed', f'{OUT}/fed_funds_daily.csv')):
        d = pd.read_csv(path); d.columns = ['date', 'rate']; d['rate'] = pd.to_numeric(d['rate'], errors='coerce'); d = d.dropna()
        if name == 'fed':   # DFF roz thoda hilta hai: badlaav = pichhle 5 din ka median vs agle 5 din ka median >= 0.2, pehla din
            pre = d['rate'].rolling(5).median().shift(1); post = d['rate'][::-1].rolling(5).median()[::-1]
            hit = ((post - pre).abs() >= 0.2) & ((d['rate'] - pre).abs() >= 0.15)
            ev = []; last = None
            for i in d.index[hit.fillna(False)]:
                t = pd.Timestamp(d.at[i, 'date'])
                if last is None or (t - last).days > 20:
                    ev.append(dict(date=d.at[i, 'date'], chg=round(post[i] - pre[i], 2))); last = t
            pd.DataFrame(ev).to_csv(f'{OUT}/fed_changes_approx.csv', index=False); status['fed_changes_approx'] = len(ev)
        else:
            d['chg'] = d['rate'].diff(); c = d[d['chg'].abs() > 0][['date', 'rate', 'chg']]
            c.to_csv(f'{OUT}/rbi_repo_changes.csv', index=False); status['rbi_repo_changes'] = len(c)
except Exception as e:
    status['policy_rates'] = f'fail {e}'
json.dump(status, open(f'{OUT}/status.json', 'w'), indent=1)
print(status)
