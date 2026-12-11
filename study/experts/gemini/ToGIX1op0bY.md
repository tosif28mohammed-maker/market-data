# Applied Portfolio Management - Class 7 - Hedge Fund Strategies
स्रोत: transcript: Patrick Boyle · https://www.youtube.com/watch?v=ToGIX1op0bY · Gemini ने पढ़ा 2026-12-11 11:51 UTC

## Point-by-point
- Hedge funds ka mukhya uddeshya stock market beta exposure dena nahi hai, balki market se uncorrelated 'Alpha' (excess return) aur diversification pradan karna hai.
- Alfred Winslow Jones ne 1949 me pehla long/short hedge fund shuru kiya tha jisme jitne stocks long kiye jaate the, utne hi short kiye jaate the taaki market exposure zero rahe.
- Traditional hedge fund fee structure '2 and 20' hota hai (2% Assets Under Management fee aur 20% outperformance/performance fee).
- Portfolio me hedge fund ya alternative asset jodne se overall portfolio volatility aur maximum drawdown kafi hadd tak kam ho jata hai.
- Jensen's Alpha (Michael Jensen, 1968) ke anusar alpha vah abnormal return hai jo market ke expected return se upar hota hai.
- Equity Market Neutral / Long-Short strategy me kuch stocks long aur kuch short kiye jaate hain taaki market direction se kam se kam asar pade.
- Convertible Bond Arbitrage strategy me convertible bonds ko khareed kar uske andar maujud cheap warrant/optionality ko extract kiya jata hai aur saamne listed options ya shares hedge kiye jaate hain.
- Fixed Income Arbitrage me 'On-the-run' (newest, most liquid) bonds ko short karke 'Off-the-run' (older, less liquid) bonds ko long kiya jata hai taaki liquidity premium aur pricing discrepancy ka fayda uthaya ja sake, jisme high leverage ki zarurat padti hai.
- Managed Futures / CTAs zyadatar trend following strategies par kaam karte hain jo derivatives (futures/options/swaps) me multi-asset class (commodities, FX, bonds, indices) trade karte hain.
- Volatility Arbitrage me options ki implied volatility aur realized volatility ke antar ko trade kiya jata hai, jisme delta-neutral portfolio banakar sirf volatility par focus kiya jata hai.
- Capital Structure Arbitrage me company ke debt (bonds) aur equity ko option pricing models (jaise Black-Scholes aur put-call parity) ke zariye compare karke mispricing pakdi jati hai, khaas kar distress ya bankruptcy ke kareeb.

## Niyam
- [known/yes] Long/Short Market Neutral Strategy: Equal value ke stocks long karein aur utni hi value ke underperforming stocks short karein taaki net market exposure zero rahe. | entry: Fundamental ya statistical analysis ke adhaar par strong stocks long aur weak stocks short karein | exit: Jab stocks ki mispricing khatam ho jaye ya target achieve ho | stop: Individual stock risk ke anusaar stop-loss
- [new/partly] Convertible Bond Arbitrage: Newly issued convertible bonds ko discount par kharidein aur unke embedded warrants ke mukable overvalued listed call options ya underlying shares ko short karein. | entry: Jab convertible bond issuance ke dauran embedded warrant underpriced/cheap ho | exit: Prices converge hone par ya bond expiration par | stop: Model deviation limits
- [new/partly] On-the-Run vs Off-the-Run Fixed Income Arbitrage: Newly issued liquid bond (on-the-run) ko short karein aur duration-matched older illiquid bonds (off-the-run) ko long karein. | entry: Jab on-the-run aur off-the-run bonds ke beech liquidity premium ki wajah se abnormal price spread aaye | exit: Spread narrow hone par | stop: Margin call / leverage limit stop
- [new/yes] Volatility Arbitrage Delta-Neutral Strategy: Underlying stock me directional risk ko completely hedge karte hue options ki implied volatility aur expected realized volatility ke antar par trade karein. | entry: Jab options ki implied volatility market forecast se significantly sagi ya mehngi ho (sasti ho toh buy, mehngi ho toh sell) | exit: Volatilities ke converge hone par ya delta rebalance ke baad | stop: Dynamic delta hedging threshold
- [new/partly] Capital Structure Arbitrage: Black-Scholes aur put-call parity model ka upyog karke ek hi company ke bonds (debt) aur equity ko option ki tarah price karein aur mispriced asset ko long/short karein. | entry: Jab model ke mutabiq bonds distressed price dikhayein jabki equity strong perform kar rahi ho ( ya vice versa), toh saste bonds long aur mehngi equity short karein | exit: Dono securities ka valuation wapas line me aane par | stop: Company bankruptcy ya model breakdown par
