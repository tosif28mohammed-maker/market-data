"""Zenodo 10899828: Nifty spot+futures+options 1-MINUTE data 2017-2020 (free, open). G2 data gap (27 Nov 2026).
Robot download -> har option file (strike/CE-PE, mahine ka folder) se har din ki chhoti line:
date, folder, file, strike, cp, o_0915, h, l, c_1515, c_last, rows  -> data/options_hist/nifty_opt_daily_2017_2020.csv.gz
Pehli baar format pata nahi -> data/options_hist/zenodo_structure.txt mein file list + pehli lines likhta hai (Claude dekh kar sudhaare).
"""
import os, re, io, sys, zipfile, urllib.request, pandas as pd
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT = os.path.join(ROOT, 'data', 'options_hist')
URL = 'https://zenodo.org/records/10899828/files/Nifty%20Options%20Data.zip?download=1'
ZP = '/tmp/nifty_opt.zip'
os.makedirs(OUT, exist_ok=True)
if not os.path.exists(ZP):
    print('downloading...', flush=True); urllib.request.urlretrieve(URL, ZP)
def walk(zf, pre=''):
    """Zip ke andar zip (saal-war) bhi kholta hai -> (naam, bytes)."""
    for n in zf.namelist():
        if n.endswith('/'): continue
        b = zf.read(n)
        if n.lower().endswith('.zip'):
            yield from walk(zipfile.ZipFile(io.BytesIO(b)), pre + n + '!')
        else:
            yield pre + n, b
def read(n, b):
    if n.lower().endswith(('.xlsx', '.xls')): return pd.read_excel(io.BytesIO(b))
    if n.lower().endswith('.txt') or re.match(rb'\s*(NIFTY\s*)?(\d{1,2}[A-Za-z]{3}\d{2})?(CE|PE)?\s*\d{4,6}\s*(CE|PE)?\s*[,\t]\s*\d{2,4}[/-]', b[:40], re.I):  # Zenodo: 'CE 10550,2017/11/15,09:26,o,h,l,c,vol' (comma), header nahi
        d = pd.read_csv(io.BytesIO(b), header=None, encoding='latin-1', sep=None, engine='python')
        nm = ['name', 'date', 'time', 'open', 'high', 'low', 'close', 'volume', 'oi']
        d.columns = nm[:d.shape[1]] + [f'x{i}' for i in range(d.shape[1] - len(nm))]
        return d
    for enc in ('utf-8', 'latin-1'):
        try: return pd.read_csv(io.BytesIO(b), encoding=enc)
        except UnicodeDecodeError: continue
    raise ValueError('decode fail')
TK = re.compile(r'(?:(\d{4,6})\s*(CE|PE)|(CE|PE)\s*(\d{4,6}))', re.I)
rows = []; bad = 0; names = []; st = []; badlog = []
def day_rows(d, n, strike_cp):
    cols = {c.lower().strip(): c for c in d.columns}
    g = lambda *k: next((cols[c] for c in cols if any(x in c for x in k)), None)
    dc, tc = g('date'), g('time'); o, h, l, c = g('open'), g('high'), g('low'), g('close')
    if not (dc and o and c): return False
    tk = g('ticker', 'symbol', 'instrument', 'scrip', 'name')
    dt = d[dc].astype(str) + (' ' + d[tc].astype(str) if tc and tc != dc else '')
    ts = pd.to_datetime(dt, errors='coerce', format='%Y/%m/%d %H:%M') if dt.str.match(r'\d{4}/').all() else pd.to_datetime(dt, errors='coerce', dayfirst=True)
    d = d.assign(ts=ts).dropna(subset=['ts']); d['day'] = d.ts.dt.date; d['hm'] = d.ts.dt.strftime('%H:%M')
    if strike_cp: d['_k'] = strike_cp[0]; d['_cp'] = strike_cp[1]
    elif tk:
        m = d[tk].astype(str).str.extract(r'(\d{4,6})\s*(CE|PE)$', flags=re.I)
        d['_k'] = pd.to_numeric(m[0], errors='coerce'); d['_cp'] = m[1].str.upper().str[0]
        d = d.dropna(subset=['_k'])
    else: return False
    for (day, k, cp), x in d.groupby(['day', '_k', '_cp']):
        x = x.sort_values('ts'); a1515 = x[x.hm <= '15:15']
        rows.append(dict(date=str(day), folder=n.rsplit('!', 1)[0] if '!' in n else os.path.dirname(n), file=os.path.basename(n.rsplit('!', 1)[-1]), strike=int(k), cp=cp,
                         o_0915=x[o].iloc[0], h=x[h].max() if h else None, l=x[l].min() if l else None,
                         c_1515=a1515[c].iloc[-1] if len(a1515) else None, c_last=x[c].iloc[-1], rows=len(x)))
    return True
for n, b in walk(zipfile.ZipFile(ZP)):
    names.append(n)
    if len(names) <= 3:
        try: st += ['', f'== {n}', read(n, b).head(5).to_string()]
        except Exception as e: st += [f'== {n} read fail {e}']
    m = TK.search(re.sub(r'\d{1,2}[A-Za-z]{3}\d{2}', ' ', os.path.basename(n)))  # NIFTY25Jun209600PE -> expiry hatao
    sc = ((int(m.group(1)), m.group(2).upper()[0]) if m.group(1) else (int(m.group(4)), m.group(3).upper()[0])) if m else None
    try: d = read(n, b)
    except Exception as e:
        bad += 1; (badlog.append(f'{n} | read: {str(e)[:120]} | {b[:80]!r}') if not badlog or not badlog[-1].startswith(n.rsplit('!', 1)[0]) else None); continue
    try: ok = day_rows(d, n, sc)
    except Exception as e: ok = False; badlog.append(f'{n} | rows: {str(e)[:120]}')
    if not ok:
        bad += 1
        if not badlog or not badlog[-1].startswith(n.rsplit('!', 1)[0]): badlog.append(f'{n} | cols {list(d.columns)[:10]} | {b[:80]!r}')
st = [f'files: {len(names)}', *names[:40], *st, '', f'option-days {len(rows)} bad files {bad}', '', 'bad sample:', *badlog[:25]]
open(os.path.join(OUT, 'zenodo_structure.txt'), 'w').write('\n'.join(st))
MON = re.compile(r'(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\s*(\d{4})', re.I)
out = pd.DataFrame(rows)
if len(out):  # expiry mahina folder se; .txt aur CSV dono me same file ho to ek hi rakho
    def expiry(f):
        a = MON.findall(f)
        if a: return ' '.join(a[-1])
        mm = re.findall(r'!(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.zip', f, re.I); yy = re.findall(r'NiftyOptions (\d{4})', f)
        return f'{mm[-1].title()} {yy[-1]}' if mm and yy else ''
    out.insert(1, 'expiry', out.folder.map(expiry))
    bk = ~out.strike.between(3000, 30000); print('strike out of range dropped', int(bk.sum())); out = out[~bk]
    n0 = len(out); out = out.drop_duplicates(['date', 'expiry', 'strike', 'cp']); print('duplicates dropped', n0 - len(out))
rows = out.to_dict('records')
pd.DataFrame(rows).to_csv(os.path.join(OUT, 'nifty_opt_daily_2017_2020.csv.gz'), index=False)
print('option-days', len(rows), 'bad files', bad)
