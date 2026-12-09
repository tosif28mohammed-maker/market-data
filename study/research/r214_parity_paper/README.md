# r214 — किताब/paper: "Where Backtests and Live Trading Part Ways" (arXiv 2610.21846, Sep 2026) — हमारे system पर लागू जाँच
Paper के 6 defect (एक US intraday system): (1) default data feed में opening-minute volume असली का 0.1-2%; (2) dividend-adjusted इतिहास बनाम unadjusted live भाव (37/98 शेयर −0.7..−1.7% खिसके); (3) sizing step ने live सीमा पार की (20/61 fills, $ ~18% ज़्यादा); (4) UTC बनाम exchange समय (सर्दी के 30% दिन ग़लत/छूटे); (5) live जो data लेता वो replay नहीं लेता — कमी चुपचाप 0 बनी (4 महीने); (6) config में "on" पर order-path में जुड़ा नहीं. 10-point checklist.
## हमारे यहाँ जाँचा (9 Dec रात)
- (4) समय: Kaggle 1-min, intraday_hist h1, data/gapday 5m — सब पहला bar 09:15 (IST) ✔.
- (1)/(open print): h1 और gapday 5m का 9:15 open 266/266 सौदों में बिल्कुल बराबर (एक ही Yahoo स्रोत) — पर **liquidity B शेयरों का open print पहले 5 मिनट में +0.66% उछलता** (r210) → open-भाव वाले backtest B में फूले. नियम: open entry वाले नतीजे सिर्फ़ liquidity A पर मानो; B के लिए 9:20 entry.
- (2) adjusted: research (ni_common) adj OHLC से returns — ठीक; paper engine raw भाव — ठीक. पर dividend वाले दिन adj-high/low से stop जाँच में छोटा फ़र्क़ संभव (कम असर).
- (5)/(8) replay-live फ़र्क़: GAPFADE replay +1.5L बनाम live +3k — r196 ने कारण बाज़ार दौर बताया (एक ही engine/data, तारीख़ अलग); paper के हिसाब से "हर अनसुलझा फ़र्क़ जड़ तक" — किया.
- (3) size: GAPFADE ₹1 लाख/सौदा, max 5 — paper में कोई margin सीमा नहीं; असली में intraday margin (MIS ~20%) काफ़ी, पर short के लिए stock F&O/borrow नहीं चाहिए (MIS short चलता है) ✔.
**फ़ैसला: काम का (process)** — checklist #2 (open volume/भाव alarm) और #4 (हर हफ़्ते एक live सौदा replay से मिलाना) हमारे robot में जोड़ने लायक. todo में डाला.
