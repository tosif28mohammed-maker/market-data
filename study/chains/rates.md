# Chain: RBI ब्याज दर (repo) → कर्ज़ की लागत → sectors  (शुरू 4 Dec 2026, r170)

## कड़ी (A: input cost = ब्याज)
- Repo ↑ → bank MCLR/EBLR ↑ (EBLR होम लोन तुरंत, 1-3 महीने में) → EMI ↑ → **Realty** (घर की माँग), **Auto** (EMI पर ख़रीद), **Consumer durables**.
- Repo ↑ → **NBFC/HFC** की borrowing cost ↑ (CP/bond दरें तुरंत), lending rate देर से → margin 1-2 तिमाही दबाव. (Bajaj Finance, LIC Housing, PNB Housing, Shriram)
- Repo ↑ → **Banks**: EBLR loans तुरंत reprice, deposits देर से → NIM थोड़े समय फ़ायदा (4 Dec 2026 banks +1.3% इसी कहानी पर) — पर bond portfolio पर MTM घाटा (PSU banks ज़्यादा bonds).
- ज़्यादा कर्ज़ वाली कंपनियाँ (infra, power, realty developers) → ब्याज ख़र्च ↑ → EPS ↓.

## सबूत (हमारे tests)
- r170: surprise hike के अगले दिन Realty+NBFC+PSU basket −0.69% (p 0.0001); Realty 20 दिन −2.38 (पुराने दौर में पक्का). Expected hike पर कोई दबाव नहीं.
- r092: ≥50bp hike दिन BankNifty −1.84 (N7), 20 दिन आम जैसा.  r081: hike cycle शुरू → Sensex 250 दिन पर असर नहीं.
- 4 Dec 2026: banks इतिहास से उल्टे (ऊपर) — i213 में देखना.

## बिना जाँचे (UNVERIFIED)
- EBLR हिस्सेदारी (~60% loans?) और deposit reprice देरी — RBI data से पक्का करना.
- High-debt कंपनियों पर असर: data/fund में Total Debt सिर्फ़ 2023+ → पुराने events पर नहीं जाँच सकते (data gap).

Sources: Outlook Money 4 Dec 2026 (RBI hike sector moves); RBI press releases (data/events_friend/rbi_policy.csv).
