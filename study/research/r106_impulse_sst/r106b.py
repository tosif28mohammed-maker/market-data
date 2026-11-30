# ROBOT
# r106b: IP-01 stop/target styles (no golden rule): half-way target, wider stop; + simple placebo
import sys, os, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(__file__))
src = open(os.path.join(os.path.dirname(__file__), 'r106.py')).read().split('# MK-01')[0]
src = src.replace("L1 = l[best]; tgt = np.nanmax(h[best:i + 1]); limit = L1 * lim; stop = L1 * 0.995",
                  "L1 = l[best]; limit = L1 * lim; tgt = limit + TF * (np.nanmax(h[best:i + 1]) - limit); stop = L1 * SF")
src = src.replace("def ip01(thr=10.0, clean=True, lim=1.03, wait=30, maxd=60):", "def ip01(thr=10.0, clean=True, lim=1.03, wait=30, maxd=60, TF=1.0, SF=0.995):")
exec(src)
for nm, kw in [('IP-01 target half-way (TF .5)', dict(TF=0.5)),
               ('IP-01 target half-way, stop L1-3% (SF .97)', dict(TF=0.5, SF=0.97)),
               ('IP-01 full target, stop L1-5%', dict(SF=0.95)),
               ('IP-01 CONTROL not-clean, half-way target', dict(TF=0.5, clean=False))]:
    summarize(ip01(**kw), nm)
