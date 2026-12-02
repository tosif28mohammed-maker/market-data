"""Knowledge Bank (Tosif 29 Nov Plan C): rules_ai.csv -> study/knowledge/bank_<group>.md, one file per group, duplicates merged,
each rule with its test status/result from test_queue.csv and claims verdict. Robot-safe (no network). Run: python scripts/knowledge_bank.py"""
import os, re, pandas as pd
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
r = pd.read_csv(f'{R}/study/experts/rules_ai.csv', dtype=str).fillna('')
q = pd.read_csv(f'{R}/study/experts/test_queue.csv', dtype=str).fillna('').set_index('rule_id')
def grp(row):
    g = row['group'].split('|')[0].strip()
    if g: return g
    t = (row['type'] + ' ' + row['timeframe'] + ' ' + row['rule']).lower()
    if any(k in t for k in ('option', 'straddle', 'strangle', 'f&o', 'futures', 'expiry')): return 'fno'
    if any(k in t for k in ('intraday', '1-min', '5-min', '15-min', '5 min', '15 min')): return 'intraday'
    if any(k in t for k in ('multibagger', 'small-cap', 'micro')): return 'multibagger'
    if any(k in t for k in ('gold', 'silver', 'fed', 'gdp', 'inflation', 'yield', 'dollar', 'macro')): return 'macro'
    if any(k in t for k in ('swing', 'breakout', 'ema', 'rsi', 'candle', 'daily')): return 'buy_sell'
    return 'long_term'
r['G'] = r.apply(grp, axis=1)
def status(rid):
    if rid in q.index:
        s, res = q.at[rid, 'status'], q.at[rid, 'result']
        lab = {'done': 'जाँचा', 'waiting': 'जाँच बाकी', 'blocked': 'data नहीं', 'pending': 'जाँच बाकी'}.get(s, s)
        v = 'बेकार' if 'बेकार' in res else ('काम का' if 'काम का' in res else ('analysis' if 'analysis' in res else ''))
        return lab, v, res[:180]
    return 'queue में नहीं', '', ''
os.makedirs(f'{R}/study/knowledge', exist_ok=True)
idx = ['# Knowledge Bank — सूची', '', f'स्रोत: rules_ai.csv ({len(r)} नियम), test_queue.csv. हर group की अलग file. (robot script scripts/knowledge_bank.py)', '', '| group | नियम | जाँचे | बेकार | analysis/काम का | बाकी |', '|---|---|---|---|---|---|']
for g, x in sorted(r.groupby('G'), key=lambda t: -len(t[1])):
    x = x[x.duplicate_of.str.strip() == '']  # duplicates merged into their original
    L = [f'# Knowledge Bank: {g}', '', f'{len(x)} नियम (duplicate हटाकर). status = test_queue; verdict = हमारे test का नतीजा. Numbers सिर्फ़ code से (study/research/rNNN).', '']
    cnt = {'जाँचे': 0, 'बेकार': 0, 'ana': 0, 'बाकी': 0}
    for v_order in ('काम का', 'analysis', '', 'बेकार'):
        for _, row in x.iterrows():
            lab, v, res = status(row.rule_id)
            if v != v_order: continue
            if lab == 'जाँचा': cnt['जाँचे'] += 1
            if v == 'बेकार': cnt['बेकार'] += 1
            elif v in ('analysis', 'काम का'): cnt['ana'] += 1
            if lab in ('जाँच बाकी', 'queue में नहीं', 'data नहीं'): cnt['बाकी'] += 1
            title = row.title or row.rule[:80]
            L.append(f"- **{row.rule_id}** [{lab}{' / ' + v if v else ''}] {row.rule[:220]}" + (f"  \n  नतीजा: {res}" if res else '') + (f"  \n  स्रोत: {row.link}" if row.link else ''))
    open(f'{R}/study/knowledge/bank_{g}.md', 'w').write('\n'.join(L) + '\n')
    idx.append(f"| [{g}](bank_{g}.md) | {len(x)} | {cnt['जाँचे']} | {cnt['बेकार']} | {cnt['ana']} | {cnt['बाकी']} |")
open(f'{R}/study/knowledge/README.md', 'w').write('\n'.join(idx) + '\n')
print('\n'.join(idx))
