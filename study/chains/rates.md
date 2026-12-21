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

## Fed (US) ब्याज दर → दुनिया का पैसा → India / EM  (जोड़ा 11 Dec 2026, r259)
- कड़ी: Fed कटौती→hike पलटे (pivot) → US yield/dollar ↑ → EM (Korea/Taiwan/EEM) से पैसा निकलना → India?
- सबूत r259 (Fed पहला hike 1994-2022, n4-6; दूसरा hike n4-5): S&P 20 दिन 5/6 बार नीचे (−2.6% vs +0.7, p0.05), EEM 20d 3/3 नीचे, TAIEX 3/4 नीचे.
  पर Sensex 120 दिन बाद 8/8 बार ऊपर (पहला hike +15.7%, दूसरा +17.0% vs आम +6.6%) — India पर pivot का लंबा दबाव इतिहास में नहीं दिखा.
- जिस pivot के बाद dollar (DXY) चढ़ा (2022: 60d +5.9%) वहाँ KOSPI/TAIEX/EEM 120d −11..−22%; Sensex फिर भी +5..+7%.
- 2026 pivot (17 Sep) से 11 Dec: DXY +5.2%, KOSPI −20%, TAIEX −20.5%, EEM −14.6%, S&P −7.3%, Sensex +13.9% — 2022 जैसा dollar-ऊपर हाल, India अलग चला (FII rotation, chain fii-rotation.md).
- Sector tilt (u1000 top-500, 2004/2015/2022): कोई sector तीनों बार chance-band के बाहर नहीं; IT 2022 −15.7 (60d) पर 2004 +9.7 → दिशा पक्की नहीं.
- UNVERIFIED: n बहुत छोटा (4-6) — सिर्फ़ जानकारी, trade नियम नहीं.
Sources: data/macro/fed_changes_approx.csv, data/global/*; Chase Dec 2026 Fed note (event_log 9 Dec).

## PSU bank: विदेशी निवेश सीमा → पूँजी → कर्ज़ (जोड़ा 18 Dec 2026, r323)
- कड़ी: विदेशी सीमा 20% → 49% (REPORTED, सरकार ने 49% पक्का नहीं किया) → index (MSCI/FTSE) में free-float वज़न की गुंजाइश → passive पैसा → सस्ती पूँजी → ज़्यादा loan. Voting 10% पर ही रहने की बात है.
- सबूत r323: PSU Bank एक दिन में Nifty Bank से ≥2.5% आगे → 5 दिन +1.40% (n59, t 2.5), 20 दिन t 1.8, 60 दिन t 1.6; Jul 2024 से 8 घटनाएँ: +0.94 / +0.43 / +0.01. यानी उछाल तुरंत पलटती नहीं, पर लंबी बढ़त पक्की नहीं.
- UNVERIFIED: किस bank में विदेशी हिस्सा सीमा के पास है (headroom) — NSDL data से देखना. Bill Winter Session (21 Dec से) में.
Source: Upstox 18 Dec 2026 (CNBC-TV18 के हवाले से).

## US 10-साल yield → विदेशी पैसा → भारतीय bank (जोड़ा 21 Dec 2026, r367)
- कड़ी: US yield तेज़ चढ़े → विदेशी पैसा EM से लौटे (सबसे बड़ा हिस्सा banks में) + भारतीय bond yield ऊपर → bank के bonds पर MTM घाटा → BankNifty कमज़ोर.
- सबूत r367: yield 20 सत्र में +0.40 अंक चढ़े तो अगले 20 दिन BankNifty 15 में 13 बार नीचे (औसत −6.7%, 2008–Jun 2024). दो सख़्त शर्तें पूरी नहीं हुईं → analysis.
- सिर्फ़ ऊँचाई (3 साल का नया high) की 7 ही घटनाएँ → कुछ कहना संभव नहीं. 18 Dec: 4.98%, 20 दिन का बदलाव −0.07 → संकेत बंद.
- UNVERIFIED: FII बिकवाली सचमुच banks में ज़्यादा होती है या नहीं — NSDL sector data से देखना.
