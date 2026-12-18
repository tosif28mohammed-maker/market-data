"""Kaggle se lamba intraday data (Tosif, 3 Dec 2026). Pehle asli search (Gemini ki list par bharosa nahi),
phir chune datasets download -> sirf NIFTY/BANKNIFTY 1-min, saal-war .csv.gz (har file <90MB) -> data/intraday_long/.
Report: study/ai/kaggle_report.md. Key sirf env se."""
import os, subprocess, glob, zipfile, gzip, shutil, io, datetime, csv
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'data', 'intraday_long'); os.makedirs(OUT, exist_ok=True)
REP = os.path.join(ROOT, 'study', 'ai', 'kaggle_report.md')
TMP = os.environ.get('RUNNER_TEMP', '/tmp') + '/kg'
rep = [f'# Kaggle report {datetime.datetime.utcnow():%Y-%m-%d %H:%M} UTC', '']

def run(cmd):
    r = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    return r.returncode, (r.stdout + r.stderr).strip()

# 1) asli search
rep.append('## Search (asli Kaggle)')
for q in ['nifty minute', 'nifty 1 minute', 'banknifty minute', 'nifty options intraday', 'nse intraday']:
    c, o = run(f'kaggle datasets list -s "{q}" --csv --max-size 3000000000 2>&1 | head -12')
    rep.append(f'### "{q}"'); rep.append('```'); rep.append(o[:2500]); rep.append('```')

# 1b) G-SURV (18 Dec 2026): delisted sahit sab-share NSE/BSE daily bhaav? sirf search + file list (download nahi; Claude licence/size dekhkar chunega)
rep.append('## G-SURV search (delisted sahit daily panel)'); seen = []
for q in ['nse bhavcopy', 'bhavcopy', 'nse delisted', 'bse bhavcopy', 'indian stocks daily all', 'nse stocks historical data', 'nse eod']:
    c, o = run(f'kaggle datasets list -s "{q}" --csv 2>&1 | head -12')
    rep.append(f'### "{q}"'); rep.append('```'); rep.append(o[:2500]); rep.append('```')
    seen += [l.split(',')[0] for l in o.splitlines()[1:6] if '/' in l.split(',')[0]]
for slug in list(dict.fromkeys(seen))[:25]:
    c, o = run(f'kaggle datasets files {slug} --page-size 8 2>&1 | head -11')
    rep.append(f'- files {slug}'); rep.append('```'); rep.append(o[:900]); rep.append('```')

# 2) download candidates
WANT = ['debashis74017/nifty-50-minute-data']
KEEP = {'NIFTY 50_minute.csv': 'NIFTY50', 'NIFTY BANK_minute.csv': 'BANKNIFTY', 'INDIA VIX_minute.csv': 'INDIAVIX', 'NIFTY FIN SERVICE_minute.csv': 'FINNIFTY'}
rep.append('## Download')
for slug in WANT:
    if all(os.path.exists(os.path.join(OUT, v + '_1min_2015_2026.csv.gz')) for v in KEEP.values()): rep.append('pehle se hai -> download chhoda'); continue
    d = os.path.join(TMP, slug.replace('/', '_')); os.makedirs(d, exist_ok=True)
    c, o = run(f'kaggle datasets files {slug} 2>&1 | head -40')
    rep.append(f'### {slug}'); rep.append('```'); rep.append(o[:2000]); rep.append('```')
    if c != 0 or 'Traceback' in o or '403' in o or '404' in o: continue
    c, o = run(f'kaggle datasets download -d {slug} -p "{d}" --unzip 2>&1 | tail -3')
    rep.append(f'download rc={c}: {o[-300:]}')
    files = [f for f in glob.glob(d + '/**/*', recursive=True) if os.path.isfile(f)]
    for f in files:
        name = os.path.basename(f); low = name.lower(); mb = os.path.getsize(f) / 1e6
        keep = name in KEEP   # sirf 4 index (3 Dec: pehli run ne 1GB rakh diya tha)
        rep.append(f'- {name} {mb:.1f} MB -> {"RAKHA" if keep else "chhoda"}')
        if not keep: continue
        dst = os.path.join(OUT, KEEP[name] + '_1min_2015_2026.csv.gz')
        with open(f, 'rb') as a, gzip.open(dst, 'wb', 9) as b: shutil.copyfileobj(a, b)
        z = os.path.getsize(dst) / 1e6
        if z > 90:   # GitHub file limit -> saal-war tod do
            os.remove(dst); by = {}
            with open(f, newline='') as a:
                rd = csv.reader(a); h = next(rd)
                for row in rd:
                    y = row[0][:4]
                    if y not in by:
                        by[y] = gzip.open(os.path.join(OUT, f"{slug.split('/')[1]}__{name[:-4]}_{y}.csv.gz"), 'wt', 9, newline='')
                        csv.writer(by[y]).writerow(h)
                    csv.writer(by[y]).writerow(row)
            for g in by.values(): g.close()
            rep.append(f'  (bada {z:.0f}MB -> saal-war {len(by)} file)')
        else:
            rep.append(f'  saved {z:.1f} MB gz')
rep.append(''); rep.append('Attribution: Kaggle datasets by debashis74017 (licence dataset page par).')
open(REP, 'w').write('\n'.join(rep) + '\n'); print('\n'.join(rep)[-4000:])
