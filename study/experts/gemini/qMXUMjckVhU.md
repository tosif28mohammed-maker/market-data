# Hacking Larry Connors Mean Reversion Trading Strategy
स्रोत: transcript: The Transparent Trader · https://www.youtube.com/watch?v=qMXUMjckVhU · Gemini ने पढ़ा 2026-12-11 11:51 UTC

## Point-by-point
- Daily forex chart (EUR/GBP pair) par indicator-free mean-reversion strategy ka upyog karein.
- Entry ke liye lookback period (X-bar) ke closes ko check karein, jismein 14-bar lookback sabse behtar parinaam deta hai.
- Long entry ke liye dekhein ki kya current bar ka close pichle 14 closes me sabse low (lowest close) hai.
- Short entry ke liye dekhein ki kya current bar ka close pichle 14 closes me sabse high (highest close) hai.
- Exit rule: Jaise hi position profit me aaye, pehle profitable close par trade se exit kar lein (First Profitable Close Exit).
- Stop loss: 250 pips ka fixed stop loss lagayein.
- Volatility Filter: 14-period Average True Range (ATR) ka upyog karein; agar ATR value 120 pips se zyada ho jaye toh market me trade na karein.

## Niyam
- [new/yes] 14-bar lowest close par long entry karein aur pehle profitable close par exit karein, 250 pips stop loss ke sath | entry: Current bar close is the lowest close of the last 14 bars | exit: First profitable close | stop: 250 pips
