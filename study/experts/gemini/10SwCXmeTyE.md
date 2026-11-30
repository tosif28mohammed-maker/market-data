# Swing Trading ADVANCE EMA Indicator Strategy For Regular Income | Share Market strategies
स्रोत: transcript: Neeraj joshi · https://www.youtube.com/watch?v=10SwCXmeTyE · Gemini ने पढ़ा 2026-11-30 21:34 UTC

## Point-by-point
- Swing trading ke liye optimal timeframe 4-Hour (4H) ya 1-Day (1D) hai; 4H se chote timeframe par fake signals milte hain aur weekly/monthly par target aane me bahut samay lagta hai.
- Normal candlestick ke bajaye Heikin Ashi candles ka upayog karein taaki market noise khatam ho aur trend ki spashtata mile.
- Entry confirmation ke liye 50-period Exponential Moving Average (50 EMA), RSI (>50 for Buy, <50 for Short) aur Volume Moving Average filter ka upayog kiya jata hai.
- Long (Buy) Entry Setup: Heikin Ashi green candle 50 EMA ko upar break kare, Volume bar Volume Moving Average line ke upar ho, aur RSI > 50 ho. Breakout candle ke high/close ke upar price nikalne par agli candle me entry lein.
- Stop-Loss (Long): 50 EMA breakout candle ke low ke thoda neeche ya nazdeeki swing low ke neeche SL lagayein.
- Target / Exit (Long): Entry ke baad 50 EMA ko hata kar 20 EMA plot karein. Jab koi candle 20 EMA ke neeche close de de ya RSI 50 ke neeche chala jaye, tab full exit karein.
- Short (Sell) Entry Setup: Heikin Ashi red candle 50 EMA ko neeche break kare, Volume > Volume MA ho aur RSI < 50 ho. Breakdown candle ke low ke neeche price nikalne par short position lein.
- Stop-Loss (Short): Breakdown candle ke high ke thoda upar ya nazdeeki swing high ke upar SL rakhein.
- Target / Exit (Short): Jab koi candle 20 EMA ke upar close de de, tab short position exit karein.
- Avoid Entry on Small Breakout Candles: Agar 50 EMA breakout candle bahut choti ho aur volume ka support na ho, to immediate entry na lein kyunki trend reversal ka risk hota hai; volume expansion ka intezaar karein.

## Niyam
- [new/yes] 4-Hour / Daily Heikin Ashi chart par 50 EMA breakout + Volume MA expansion + RSI > 50 hone par long (buy) position lein aur 20 EMA breakdown par exit karein | entry: Jab Heikin Ashi green candle 50 EMA ko upar cross karke close de, Volume Volume MA line ke upar ho aur RSI > 50 ho, tab breakout candle ke high ke upar agli candle me buy karein | exit: Jab koi candle 20 EMA ke neeche close ho jaye ya RSI < 50 chala jaye | stop: 50 EMA breakout candle ke low ke neeche ya paas ke swing low ke neeche
- [new/yes] 4-Hour / Daily Heikin Ashi chart par 50 EMA breakdown + Volume MA expansion + RSI < 50 hone par short position lein aur 20 EMA breakout par exit karein | entry: Jab Heikin Ashi red candle 50 EMA ko neeche cross karke close de, Volume Volume MA line ke upar ho aur RSI < 50 ho, tab breakdown candle ke low ke neeche short karein | exit: Jab koi candle 20 EMA ke upar close de de | stop: 50 EMA breakdown candle ke high ke upar ya paas ke swing high ke upar
- [new/yes] 50 EMA breakout candle agar bahut choti ho aur volume low ho to breakout valid hone par bhi immediate entry lene se bachein jab tak volume expansion na dikhe | entry: Low volume / tiny Heikin Ashi candle breakout par entry avoid karein; high confirmation/volume aane ke baad hi entry lein | exit: Standard strategy trailing exit | stop: Breakout candle low / swing low
