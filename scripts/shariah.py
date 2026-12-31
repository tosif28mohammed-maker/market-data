"""Shariah (halal) chhanni — Tosif 31 Dec 2026: 'aage se sirf shariah-compliant share sujhao' (HAA).
AAOIFI/NSE-Shariah jaisa andaza (sirf hamare data se; scholar ka fatwa nahi):
 1) Kaam: bank, NBFC/credit, housing finance, insurance, broker/asset mgmt, sharaab, tambaku, jua -> NO.
    Hotel/restaurant/entertainment -> DOUBT (kuch scholar mana karte).
 2) Karz: kul karz / market cap < 33% (karz ~ debt_equity x equity, equity = mcap/PB) -> warna NO.
 3) Data na mile -> UNKNOWN (sujhav me 'pata nahi' likho).
Nateeja data/shariah.csv (symbol, shariah, reason). decision.py NO ko kharid list se hatata, DOUBT/UNKNOWN par nishaan."""
import os, pandas as pd
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NO_IND = ('Banks', 'Credit Services', 'Mortgage Finance', 'Capital Markets', 'Asset Management', 'Insurance', 'Financial Conglomerates',
          'Financial Data', 'Shell Companies', 'Beverages - Wineries', 'Beverages - Brewers', 'Tobacco', 'Gambling', 'Resorts & Casinos')
DOUBT_IND = ('Lodging', 'Restaurants', 'Entertainment', 'Broadcasting', 'Leisure')
def build():
    s = pd.read_csv(os.path.join(R, 'data', 'fund', 'summary.csv'))
    out = []
    for _, r in s.iterrows():
        ind = str(r.get('industry') or ''); sec = str(r.get('sector') or '')
        if any(ind.startswith(k) for k in NO_IND) or sec == 'Financial Services':
            out.append((r.symbol, 'NO', f'kaam: {ind or sec} (byaaj/haram)')); continue
        de, pb = r.get('debt_equity'), r.get('priceToBook')
        if pd.isna(de) and not pd.isna(r.get('debtToEquity')): de = r.debtToEquity / 100
        if pd.isna(de) or pd.isna(pb) or pb <= 0:
            out.append((r.symbol, 'UNKNOWN', 'karz data nahi')); continue
        dm = de / pb
        if dm >= 0.33: out.append((r.symbol, 'NO', f'karz/mcap {dm:.0%} >= 33%')); continue
        if any(ind.startswith(k) for k in DOUBT_IND): out.append((r.symbol, 'DOUBT', f'kaam: {ind} (sandeh)')); continue
        out.append((r.symbol, 'OK', f'karz/mcap {dm:.0%}'))
    d = pd.DataFrame(out, columns=['symbol', 'shariah', 'reason']); d.to_csv(os.path.join(R, 'data', 'shariah.csv'), index=False); return d.set_index('symbol')
if __name__ == '__main__':
    d = build(); print(d.shariah.value_counts().to_string())
