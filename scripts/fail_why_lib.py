"""'Kyon fail hua?' — HAR study ka zaroori aakhri kadam (Tosif 29 Dec 2026). Koi bhi study apne saudon ki table de:
    import sys; sys.path.insert(0, 'scripts'); import fail_why_lib as fw
    rep = fw.check(trades, 'mera niyam')     # trades: columns entry_date, exit_date, ret (% net); optional: edge
    print(rep['text'])                       # chhota Hinglish nateeja -> study ke result/summary me chipkao
Ye batata hai: jeet% badi ghatna ke daur (study/fail_why/events_calendar.csv) ke andar vs bahar, haar ka kitna hissa ghatna me (lift),
mahaul tag (VIX>25, Nifty 200 DMA neeche, Nifty high se -10%, S&P 5 din -3%, Brent +15%...) par jeet%, aur 5 sabse bade ghaate kis ghatna me.
Niyam: jeet 52% ho ya 80% — dono taraf dekho (jeet kahan ikatthi, haar kahan). Filter tabhi maano jab pehle daur me chuna, baad ke daur me
bhi chala aur placebo (random din) se behtar ho — poora tareeka scripts/fail_why.py me."""
import os, numpy as np, pandas as pd
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def _ser(p, shift=False):
    d = pd.read_csv(p, parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index()['close']; d = d[d > 0]
    if shift: d.index = d.index + pd.Timedelta(days=1)
    return d
def tags_daily():
    nif = _ser(f'{ROOT}/data/NIFTY.csv'); ix = nif.index
    al = lambda s: s.reindex(s.index.union(ix)).ffill().reindex(ix)
    vix = al(_ser(f'{ROOT}/data/INDIAVIX.csv')); sp = al(_ser(f'{ROOT}/data/global/US_SP500.csv', True)); br = al(_ser(f'{ROOT}/data/global/CMD_BRENT.csv', True))
    return pd.DataFrame({'VIX>25': vix > 25, 'VIX_5din_+20%': vix / vix.shift(5) - 1 > .2, 'Nifty_high_se_-10%': nif / nif.rolling(252, min_periods=60).max() - 1 < -.1,
                         'Nifty_200DMA_neeche': nif < nif.rolling(200, min_periods=150).mean(), 'Nifty_5din_-4%': nif / nif.shift(5) - 1 < -.04,
                         'SP500_5din_-3%': sp / sp.shift(5) - 1 < -.03, 'Brent_20din_+15%': br / br.shift(20) - 1 > .15}, index=ix).fillna(False)
def events():
    e = pd.read_csv(f'{ROOT}/study/fail_why/events_calendar.csv', parse_dates=['start', 'end']); return e[e.direction == 'neg']
def check(trades, name='niyam'):
    t = trades.copy(); t['entry_date'] = pd.to_datetime(t.entry_date); t['exit_date'] = pd.to_datetime(t.exit_date); t['win'] = t.ret > 0
    E = events(); TG = tags_daily()
    # entry se FIXED 14 din (10 kaarobaari din) — saude ki lambai se nahi: lambe saude (zyada tar haare) har tareekh ko zyada chhoote hain (30 Dec placebo se pakda)
    end = t.entry_date + pd.Timedelta(days=14)
    t['ghatna'] = [E[(E.start <= b) & (E.end >= a)].name.str.cat(sep=' + ') for a, b in zip(t.entry_date, end)]
    t['EV'] = t.ghatna != ''
    pg = []   # placebo: calendar 1.5 / 3 saal khiska ke wahi farq — asli farq isse bada ho tabhi ghatna ka asar maano
    for sh in (548, -548, 1096, -1096):
        Es = E.assign(start=E.start + pd.Timedelta(days=sh), end=E.end + pd.Timedelta(days=sh))
        m = pd.Series([((Es.start <= b) & (Es.end >= a)).any() for a, b in zip(t.entry_date, end)], index=t.index)
        if m.sum() >= 5 and (~m).sum() >= 5: pg.append(100 * (t[~m].win.mean() - t[m].win.mean()))
    tg = TG.reindex(TG.index.union(t.entry_date)).ffill().reindex(t.entry_date).fillna(False).reset_index(drop=True)
    w = lambda x: round(100 * x.win.mean(), 1) if len(x) else float('nan')
    rows = [dict(tag='GHATNA daur (saude ke beech)', n_in=int(t.EV.sum()), win_in=w(t[t.EV]), win_out=w(t[~t.EV]),
                 haar_hissa=round(100 * t[~t.win].EV.mean(), 1) if (~t.win).any() else float('nan'))]
    for c in tg.columns:
        m = tg[c].values.astype(bool)
        if m.sum() >= 5: rows.append(dict(tag=c, n_in=int(m.sum()), win_in=w(t[m]), win_out=w(t[~m]), haar_hissa=round(100 * m[~t.win.values].mean(), 1) if (~t.win).any() else float('nan')))
    R = pd.DataFrame(rows); L = t.nsmallest(5, 'ret')
    txt = [f'Kyon fail hua? — {name}: saude {len(t)}, jeet {w(t)}% | placebo calendar ka jeet-farq {np.mean(pg):.1f} point (asli farq isse bada ho tabhi ghatna ka asar)' if pg else f'Kyon fail hua? — {name}: saude {len(t)}, jeet {w(t)}%']
    for r in R.itertuples(): txt.append(f'- {r.tag}: andar jeet {r.win_in}% (n {r.n_in}) vs bahar {r.win_out}% | haar ka {r.haar_hissa}% yahan')
    txt.append('- 5 bade ghaate: ' + '; '.join(f"{d.date()} {x:.1f}% {g or '-'}" for d, x, g in zip(L.entry_date, L.ret, L.ghatna)))
    return dict(table=R, trades=t, text='\n'.join(txt))
