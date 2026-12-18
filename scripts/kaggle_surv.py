"""G-SURV robot (18 Dec 2026): Kaggle ke delisted-sahit NSE daily panel + asli option bhaav. Mode: meta = licence/vivaran/namoona (study/ai/kaggle_surv_meta.md); build = kaggle_surv_build.py."""
import subprocess, os, glob, json, shutil
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));TMP=os.environ.get('RUNNER_TEMP','/tmp')+'/ks';os.makedirs(TMP,exist_ok=True);rep=['# Kaggle G-SURV meta']
def run(c): r=subprocess.run(c,shell=True,capture_output=True,text=True);return (r.stdout+r.stderr).strip()
S=['timontunes/nse-india-adjusted-equity-panel','akshaypawar7/nse-daily-bhavcopy','mayookhlad/nsecashmarketbhavcopies2010','prashanthrv/nse-stock-market-data-20102020','vedsirdeshmukh/nseeoddata','pawanmali/nifty-banknifty-options-eod-2020-2026','npartha/nifty-50-weekly-options-1-minute-ohlcv-oi','financebroski/survivorship-free-indian-equity-data-nsebse','ishan2608/20-years-indian-stock-market-data','rohandeogaonkar/india-mainboard-ipos-20yr']
for s in S:
    d=f"{TMP}/{s.split('/')[1]}";os.makedirs(d,exist_ok=True);run(f'kaggle datasets metadata {s} -p {d}');rep.append(f'\n## {s}')
    try:
        j=json.load(open(d+'/dataset-metadata.json'));j=json.loads(j) if isinstance(j,str) else j;i=j.get('info',j);rep+=['licence: '+str(i.get('licenses')),str(i.get('subtitle')),'```',str(i.get('description'))[:3500],'```']
    except Exception as e: rep.append('meta fail '+str(e)[:200])
    if 'timontunes' in s or 'pawanmali' in s or 'npartha' in s:
        for pg in range(1): rep+=['```',run(f'kaggle datasets files {s} --page-size 60')[:5000],'```']
rep.append('\n## mayookhlad saare saal');rep+=['```',run('kaggle datasets list --user mayookhlad --csv; kaggle datasets list --user mayookhlad --csv -p 2'),'```']
for s in ['akshaypawar7/nse-daily-bhavcopy','prashanthrv/nse-stock-market-data-20102020']:
    d=f'{TMP}/dl';shutil.rmtree(d,ignore_errors=True);run(f'kaggle datasets download -d {s} -p {d} --unzip')
    for f in glob.glob(d+'/*'): rep+=[f'\n### {s} {os.path.basename(f)}','```',run(f'head -3 "{f}"; tail -2 "{f}"; wc -l "{f}"')[:1500],'```']
open(ROOT+'/study/ai/kaggle_surv_meta.md','w').write('\n'.join(rep)+'\n')
