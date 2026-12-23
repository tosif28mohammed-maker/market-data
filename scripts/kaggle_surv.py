"""G-SURV robot (18 Dec 2026): delisted-sahit NSE daily panel -> branch `survfree`.
 - timontunes/nse-india-adjusted-equity-panel (CC BY-NC 4.0, sirf niji study, attribution): prices_2016..26.parquet (adj), price_events, corporate_actions, results_sue, results_financials, participant OI, deals, FPI, insider.
 - mayookhlad/nsecashmarketbhavcopies2001..2015 (CC0): kachcha (bina adjust) bhaav -> raw/<year>.parquet (EQ/BE).
Phir asli option bhaav (pawanmali, licence 'other' -> raw repo me NAHI, sirf nateeje) par study/research/r326b_condor_real/r326b.py.
Dobara chalane par panel tabhi banta hai jab branch na ho ya FORCE=1."""
import subprocess, os, glob, shutil, gzip, sys, pandas as pd
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));TMP=os.environ.get('RUNNER_TEMP','/tmp')+'/ks';os.makedirs(TMP,exist_ok=True)
def run(c,show=True):
    r=subprocess.run(c,shell=True,capture_output=True,text=True);o=(r.stdout+r.stderr).strip()
    if show: print('$',c[:150],'->',r.returncode,o[-1500:],flush=True)
    return r.returncode,o
have=run('git ls-remote --heads origin survfree')[1].strip()
if 'survfree' not in have or os.environ.get('FORCE')=='1':
    B=TMP+'/br';shutil.rmtree(B,ignore_errors=True);os.makedirs(B+'/adj');os.makedirs(B+'/raw')
    d=TMP+'/tt';os.makedirs(d,exist_ok=True)   # poori zip 404 deti hai (18 Dec) -> file-file
    N=['price_events','corporate_actions','results_sue','results_financials','fo_participant_oi','bulk_block_deals','fpi_daily_nsdl','insider_trades']
    for f in [f'prices_{y}.parquet' for y in range(2016,2027)]+[n+'.csv' for n in N]:
        for a in range(3):
            run(f'kaggle datasets download -d timontunes/nse-india-adjusted-equity-panel -f {f} -p {d} 2>&1 | tail -1')
            z=f'{d}/{f}.zip'
            if os.path.exists(z): run(f'cd {d} && unzip -oq {f}.zip && rm {f}.zip')
            if os.path.exists(f'{d}/{f}'): break
    for f in glob.glob(d+'/prices_*.parquet'): shutil.copy(f,B+'/adj/')
    for n in N:
        if not os.path.exists(f'{d}/{n}.csv'): continue
        with open(f'{d}/{n}.csv','rb') as a,gzip.open(f'{B}/adj/{n}.csv.gz','wb',6) as b: shutil.copyfileobj(a,b)
    info=['adj files '+str(len(glob.glob(B+'/adj/*')))]
    if len(glob.glob(B+'/adj/prices_*'))<11: print('ADJ PANEL ADHOORA')
    for f in sorted(glob.glob(d+'/*')):
        if f.endswith('.parquet'):
            x=pd.read_parquet(f);info.append(f"{os.path.basename(f)} {x.shape} {list(x.columns)}") if '2016' in f or '2026' in f else None
    for y in range(2001,2016):
        q=f'{TMP}/m{y}';run(f'kaggle datasets download -d mayookhlad/nsecashmarketbhavcopies{y} -p {q} --unzip | tail -1',False);L=[]
        for f in glob.glob(q+'/**/*.csv',recursive=True):
            try:
                x=pd.read_csv(f);x.columns=[c.strip() for c in x.columns];x=x[x.SERIES.astype(str).str.strip().isin(['EQ','BE'])]
                L.append(x[[c for c in ['SYMBOL','SERIES','OPEN','HIGH','LOW','CLOSE','PREVCLOSE','TOTTRDQTY','TOTTRDVAL','TIMESTAMP','ISIN'] if c in x]])
            except Exception as e: print('bad',f,str(e)[:80])
        if not L: info.append(f'raw {y} KHALI');continue
        x=pd.concat(L)
        for c in ['OPEN','HIGH','LOW','CLOSE','PREVCLOSE','TOTTRDQTY','TOTTRDVAL']: x[c]=pd.to_numeric(x[c],errors='coerce').astype('float32' if c in ('OPEN','HIGH','LOW','CLOSE','PREVCLOSE') else 'float64')
        for c in [c for c in ('SYMBOL','SERIES','ISIN') if c in x]: x[c]=x[c].astype(str).str.strip()
        x['TIMESTAMP']=pd.to_datetime(x.TIMESTAMP,dayfirst=True,errors='coerce');x.columns=[c.lower() for c in x.columns];x=x.rename(columns={'timestamp':'date'}).dropna(subset=['date']).sort_values(['date','symbol'])
        x.to_parquet(f'{B}/raw/{y}.parquet',index=False,compression='zstd');info.append(f'raw {y} {x.shape} din {x.date.nunique()} share {x.symbol.nunique()}')
    run(f'cp {d}/*.md {B}/ 2>/dev/null',False)
    open(B+'/README.md','w').write("# survfree — delisted sahit NSE daily panel (study ke liye, vyavsayik nahi)\nadj/: 'NSE India Stocks 2016-2026: Adjusted Panel' by timontunes (Kaggle), CC BY-NC 4.0; bina badlaav (csv gzip).\nraw/: mayookhlad NSE-Cash.Market-Bhavcopies (Kaggle), CC0; EQ/BE, bhaav split/bonus ke liye ADJUST NAHI.\n\n```\n"+'\n'.join(info)+'\n```\n')
    url=run('git config --get remote.origin.url',False)[1];hdr=run('git config --get http.https://github.com/.extraheader',False)[1]
    run(f'cd {B} && git init -q -b survfree && git config user.name market-data-bot && git config user.email actions@users.noreply.github.com && git add -A && git commit -qm "survfree panel"')
    r=subprocess.run(['git','-C',B]+(['-c',f'http.https://github.com/.extraheader={hdr}'] if hdr else [])+['-c','http.postBuffer=524288000','push','-f',url,'survfree'],capture_output=True,text=True);print('push',r.returncode,r.stderr[-400:])
    open(ROOT+'/study/ai/kaggle_surv_build.md','w').write('\n'.join(info)+f'\npush rc {r.returncode}\n')
run(f'kaggle datasets download -d pawanmali/nifty-banknifty-options-eod-2020-2026 -p {TMP}/opt --unzip | tail -1')
for q in ('r326b_condor_real/r326b.py','r353_monthly_opt/r353.py'):   # asli option bhaav wali jaanch; out.txt bhara ho to dobara nahi
    D=f'{ROOT}/study/research/{q.split("/")[0]}'
    if os.path.exists(D+'/out.txt') and os.environ.get('FORCE')!='1': continue
    c,o=run(f'OPT={TMP}/opt python {ROOT}/study/research/{q}');open(D+'/out.txt','w').write(o+'\n')
# 23 Dec 2026 (Wed deep): IPO mainboard 20 saal (rohandeogaonkar, CC BY 4.0) -> study/ai/ipo_kaggle/ (r164 IPO-01 issue-price jaanch ke liye). Ek baar.
IQ=ROOT+'/study/ai/ipo_kaggle'
if not os.path.isdir(IQ) or os.environ.get('FORCE')=='1':
    os.makedirs(IQ,exist_ok=True);c,o=run(f'kaggle datasets download -d rohandeogaonkar/india-mainboard-ipos-20yr -p {TMP}/ipo --unzip | tail -1')
    for f in glob.glob(f'{TMP}/ipo/**/*',recursive=True):
        if os.path.isfile(f) and os.path.getsize(f)<40_000_000:
            n=os.path.basename(f)
            if n.endswith('.csv'):
                with open(f,'rb') as a,gzip.open(f'{IQ}/{n}.gz','wb',6) as b: shutil.copyfileobj(a,b)
            elif n.lower().endswith(('.md','.txt','.json')): shutil.copy(f,IQ)
    open(IQ+'/README.md','a').write(f"\nrohandeogaonkar/india-mainboard-ipos-20yr (Kaggle), CC BY 4.0 — attribution: Rohan Deogaonkar. Download {pd.Timestamp.now().date()} rc {c}\n")
