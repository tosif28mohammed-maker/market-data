# How to Backtest RSI, MACD & Bollinger Bands on 10 Years of Data in Python
स्रोत: transcript: hander quant · https://www.youtube.com/watch?v=Ron5egTChrY · Gemini ने पढ़ा 2026-12-13 05:20 UTC

## Point-by-point
- Y Finance library ka use karke daily SPY aur BTCUSD data 1st January 2015 se 31st December 2024 tak retrieve karein, aur end date 1st January 2025 set karein.
- SPY ke liye adjusted OHLC prices (dividend aur split adjustments ke sath) explicitly request karein aur signals aur returns ke liye same price convention use karein.
- Real data model ke liye signals ko close par generate karein aur next open par execute karein; index open-to-open return ko uske ending date se karein.
- Pandas me close-based target ko 2 rows shift karein ya ek baar shift karke entry date se indexed forward open-to-open returns use karein.
- RSI mean reversion ke liye: price oversold (< 30) par long entry lein aur overbought (> 70) par exit karein; previous target ko events ke beech maintain karein.
- MACD ke liye: fast (12 period EMA) aur slow (26 period EMA) ka difference use karein, signal line 9-period EMA ho, aur crossover ke adhar par long, short ya cash position set karein.
- Bollinger Bands mean reversion ke liye: price lower band ke niche girne par entry lein aur middle band ya uske upar pahunchna/move hone par exit karein.
- Win rate ke sath-sath expectancy calculate karein: Expectancy = (Win Rate * Average Win) - (Loss Rate * Average Loss), jisme costs included honi chahiye.
- Sharpe Ratio calculate karne ke liye mean periodic excess return ko standard deviation se divide karein, aur daily stock sessions ke liye square root of 252 se multiply karein.
- Monte Carlo simulation ke liye 1,000 randomized position paths per strategy banayein, jisme long, short, aur cash exposure ke proportions match hon.
- Wilder smoothing ka use karke 14-period RSI calculate karein: pehle 14 changes ka average gain aur loss lein, phir agle observations ke liye 1/14 weight aur previous average ke liye 13/14 weight dein.
- Bollinger Bands 20-period simple moving average of closing prices plus and minus two rolling population standard deviations par based hone chahiye (pandas me zero degrees of freedom specify karein).
- Average True Range (ATR) 1978 me Wilder dwara introduce kiya gaya tha; yeh high minus low, high aur previous close ka absolute difference, aur low aur previous close ka absolute difference me se sabse bada value leta hai, jisme 14-period Wilder smoothing use hoti hai.

## Niyam
- [known/yes] RSI Mean Reversion Entry and Exit: Enter long when RSI drops below 30, and exit when it climbs above 70, holding the position between thresholds. | entry: RSI drops below 30 (Close to Open execution) | exit: RSI climbs above 70 | stop: number nahi diya
- [new/yes] MACD Crossover Strategy: Go long when MACD line rises above the signal line, and exit or reverse when it crosses below. | entry: MACD crosses above the 9-period signal line | exit: MACD crosses below the signal line | stop: number nahi diya
- [new/yes] Bollinger Bands Mean Reversion: Enter when price falls below the lower band, and exit when it reaches or moves above the middle band. | entry: Price falls below the lower Bollinger Band (20 SMA, 2 standard deviations) | exit: Price reaches or moves above the middle band (20 SMA) | stop: number nahi diya
- [twist/yes] ATR-Based Stop Loss Sizing: Set a stop loss at a multiple of ATR below the entry for a long position, and divide the risk budget by that distance to determine position size. | entry: At strategy entry signal | exit: At ATR-based stop level | stop: Multiple of ATR below entry
