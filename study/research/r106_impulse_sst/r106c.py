# ROBOT
# r106c: placebo for best IP-01 variant (TF .5, SF .97): same stock, random other day, same % stop/target, entry at close
import sys, os, numpy as np, pandas as pd, random
src = open(os.path.join(os.path.dirname(__file__), 'r106.py')).read().split('# MK-01')[0]
src = src.replace("L1 = l[best]; tgt = np.nanmax(h[best:i + 1]); limit = L1 * lim; stop = L1 * 0.995",
                  "L1 = l[best]; limit = L1 * lim; tgt = limit + TF * (np.nanmax(h[best:i + 1]) - limit); stop = L1 * SF")
src = src.replace("def ip01(thr=10.0, clean=True, lim=1.03, wait=30, maxd=60):", "def ip01(thr=10.0, clean=True, lim=1.03, wait=30, maxd=60, TF=1.0, SF=0.995):")
src = src.replace("rr=(tgt / px - 1) / (1 - stop / px), exm=exm))", "rr=(tgt / px - 1) / (1 - stop / px), exm=exm, sp=1 - stop / px, tp=tgt / px - 1))")
exec(src)
tr = ip01(TF=0.5, SF=0.97)
random.seed(7); pl = []
for t in tr:
    s = t['s']; o, h, l, c = O[s].values, H[s].values, L[s].values, C[s].values
    ok = np.flatnonzero(~np.isnan(c[:-70]))
    if len(ok) < 300: continue
    for _ in range(2):
        i = int(random.choice(ok)); px = c[i]
        ke, pe, why = run_exit(0, i, px, px * (1 - t['sp']), px * (1 + t['tp']), 60, o, h, l, c)
        if why == 'O': continue
        pl.append(dict(s=s, d0=idx[i], era=era(idx[i]), ret=(pe / px - 1) * 100, why=why, days=ke - i,
                       exm=(pe / px - 1) * 100 - np.expm1(cm[ke] - cm[i]) * 100))
summarize(tr, 'IP-01 TF.5 SF.97 (again)')
summarize(pl, 'PLACEBO same stock random day, same %stop/%target, entry at close')
t = pd.DataFrame(tr); print('\navg stop dist %.1f%%, avg target dist %.1f%%' % (100 * t.sp.mean(), 100 * t.tp.mean()))
# current open setups (last 30 days impulses) for forward watch: list trades started in last 10 days
print(t[t.d0 >= idx[-1] - pd.Timedelta(days=14)][['s', 'd0', 'why', 'ret']].tail(20).to_string())
