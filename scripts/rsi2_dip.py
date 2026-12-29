"""RSI2 dip-kharid — roz ki list + paper (29 Dec 2026, r519/r519b ka akela PASS; Tosif: 'andaza behtar karo').
Niyam (r519 BASE, badla nahi jaayega): turnover rank <=500 (120-din median), close > 200 SMA, RSI(2) < 10 -> AGLE din OPEN par kharid;
  zyada share ho to 6-mahine momentum sabse tez 10; nikas: close > 5 SMA ya 10 din (us din close par). Har saude = poonji ka 10%.
Saaf data (2004-2026) par: 19.8% / 41.7% / 35.8% saalana (DEV/VAL/HOLD) vs sab-share-barabar 11.4/13.0/14.2. NAAZUK: kharch +0.3% par edge khatam,
  random chunav par khatam, agle din CLOSE par kharid par khatam -> sirf pre-open/open par kharid, kharch <=0.5% round-trip.
Paper = data/daily_all (aaj ke share, survivor bias) par har din sirf pichhla data le ke dobara gina jaata hai; LIVE hissa 30 Dec 2026 se.
Out: data/rsi2_dip.md (kal subah kya kharidein / kya bechein), paper/rsi2_paper.csv. Asli order nahi."""
import os, numpy as np, pandas as pd
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = f'{ROOT}/data/daily_all'
LIVE = pd.Timestamp('2026-12-30'); COST_BIG, COST = 0.003, 0.005
rd = lambda k: pd.read_csv(f'{D}/{k}.csv.gz', index_col=0, parse_dates=True).sort_index()
C, O, V = rd('close'), rd('open'), rd('volume')
O = O.reindex_like(C); V = V.reindex_like(C)
ok = C.notna() & (C > 0)
turn = (C * V).where(ok).rolling(120, min_periods=60).median(); rk = turn.rank(axis=1, ascending=False)
d = C.diff(); up = d.clip(lower=0).ewm(alpha=.5, adjust=False, min_periods=2).mean(); dn = (-d.clip(upper=0)).ewm(alpha=.5, adjust=False, min_periods=2).mean()
R2 = 100 - 100 / (1 + up / dn.replace(0, np.nan))
S200 = C.rolling(200, min_periods=200).mean(); S5 = C.rolling(5, min_periods=5).mean(); MOM = C / C.shift(126) - 1
SIG = (rk <= 500) & (C > S200) & (R2 < 10) & ok
ix = C.index; cols = C.columns
pos = {}; trades = []; cash = 1.0; curve = []
for i in range(1, len(ix)):
    t = ix[i]
    for j in list(pos):
        c = C.iat[i, j]
        if not np.isfinite(c): continue
        p = pos[j]
        if c > S5.iat[i, j] or i - p['i0'] >= 10:
            cash += p['sh'] * c * (1 - p['cs'] / 2)
            trades.append(dict(share=cols[j], kharid_din=ix[p['i0']].date(), kharid=round(p['e'], 2), bech_din=t.date(), bech=round(c, 2), ret_pct=round((c / p['e'] * (1 - p['cs']) - 1) * 100, 2), live=ix[p['i0']] >= LIVE))
            del pos[j]
    k = 10 - len(pos)
    if k > 0:
        cand = [j for j in np.where(SIG.iloc[i - 1].values)[0] if j not in pos and np.isfinite(O.iat[i, j]) and O.iat[i, j] > 0]
        cand = sorted(cand, key=lambda j: -np.nan_to_num(MOM.iat[i - 1, j], nan=-9))[:k]
        E = cash + sum(p['sh'] * np.nan_to_num(C.iat[i - 1, jj], nan=p['e']) for jj, p in pos.items())
        for j in cand:
            amt = min(E / 10, cash)
            if amt <= 0: break
            cs = COST_BIG if rk.iat[i - 1, j] <= 100 else COST
            pos[j] = dict(sh=amt * (1 - cs / 2) / O.iat[i, j], e=O.iat[i, j], i0=i, cs=cs); cash -= amt
    curve.append((t, cash + sum(p['sh'] * np.nan_to_num(C.iat[i, j], nan=p['e']) for j, p in pos.items())))
T = pd.DataFrame(trades); T.to_csv(f'{ROOT}/paper/rsi2_paper.csv', index=False)
cv = pd.Series(dict(curve)); last = ix[-1]
# kal ke liye: aaj ke signal (kal open par kharid), aaj khule saude aur unka nikas niyam
slots = 10 - len(pos)
today = [j for j in np.where(SIG.iloc[-1].values)[0] if j not in pos]
today = sorted(today, key=lambda j: -np.nan_to_num(MOM.iat[-1, j], nan=-9))
L = [f'# RSI2 dip-kharid — {last.date()} ke close ke baad (PAPER, asli order nahi)', '',
     'Niyam: top-500 liquid, close > 200 DMA, RSI(2) < 10 -> agle din 9:15 open (pre-open) par; nikas close > 5 DMA ya 10 din. Har share = poonji ka 10%, max 10.',
     'Saaf itihaas par achha, par NAAZUK: kul kharch 0.5% se zyada ya der se kharid (open ke baad) par fayda khatam. Pehle 2-3 mahine paper.', '',
     f'## Kal subah kharid umeedwar ({slots} jagah khali)']
L += [f'- {cols[j]}: RSI2 {R2.iat[-1, j]:.1f}, 6-mah {MOM.iat[-1, j] * 100:+.0f}%, close {C.iat[-1, j]:.2f}' for j in today[:slots]] or ['- koi nahi']
L += ['', '## Khule paper saude (aaj close > 5 DMA hua to kal nahi, aaj hi close par becha maana)']
L += [f"- {cols[j]}: kharid {ix[p['i0']].date()} @ {p['e']:.2f}, aaj {C.iat[-1, j]:.2f} ({(C.iat[-1, j] / p['e'] - 1) * 100:+.1f}%), 5 DMA {S5.iat[-1, j]:.2f}" for j, p in pos.items()] or ['- koi nahi']
if len(T):
    lv = T[T.live]; rp = T[~T.live]
    L += ['', '## Hisaab', f"- Replay ({rp.kharid_din.min() if len(rp) else '-'} se, aaj ke share = thoda bias): {len(rp)} saude, jeet {(rp.ret_pct > 0).mean() * 100:.0f}%, ausat {rp.ret_pct.mean():+.2f}%",
          f"- LIVE (30 Dec 2026 se): {len(lv)} saude" + (f", jeet {(lv.ret_pct > 0).mean() * 100:.0f}%, ausat {lv.ret_pct.mean():+.2f}%" if len(lv) else ''),
          f"- Paper poonji (replay shuru = 1.0): {cv.iloc[-1]:.2f}"]
open(f'{ROOT}/data/rsi2_dip.md', 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
