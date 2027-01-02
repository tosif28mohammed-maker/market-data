# Nifty Option Selling with Donchian Channel and EMA Strategy
स्रोत: transcript: StockShodh · https://www.youtube.com/watch?v=_lBtP3VYH_M · Gemini ने पढ़ा 2027-01-02 02:59 UTC

## Point-by-point
- Directional option selling strategy using 20-period Donchian Channel (upper/lower bands) and 21-period Exponential Moving Average (EMA) on Nifty 1-minute chart.
- Call Option Sell Setup (Short Straddle/Call Leg): When Nifty price touches the Upper Band of the 20-period Donchian Channel (Trigger point), watch the next up to 5 candles. If any of these 5 candles closes below the 21 EMA, sell an ATM Call Option at the close of that candle.
- Put Option Sell Setup (Short Straddle/Put Leg): When Nifty price touches the Lower Band of the 20-period Donchian Channel (Trigger point), watch the next up to 5 candles. If any of these 5 candles closes above the 21 EMA, sell an ATM Put Option at the close of that candle.
- Counter Setup Cancellation / Reset: If a new Donchian Channel band touch (trigger) happens before the 5-candle count is completed, reset the count to the new trigger point.
- Stop-Loss Rule: Fixed stop-loss at 1.5x (50% higher) of the premium received (e.g., if option sold at Rs 100, stop-loss is Rs 150).
- Trade Limit Rule: Maximum 1 trade per side (one call trade and one put trade) per day to avoid overtrading or multiple re-entries after SL hits.

## Niyam
- [new/yes] Nifty 1-min Donchian Channel 20 and 21 EMA ATM Call Option Selling Setup | entry: Sell ATM Call option when Nifty touches the 20-period Donchian Channel upper band, and any of the subsequent 5 candles closes below the 21 EMA. | exit: End of day (15:30) or when stop-loss is hit. | stop: 1.5x of the entry premium (50% above sold price).
- [new/yes] Nifty 1-min Donchian Channel 20 and 21 EMA ATM Put Option Selling Setup | entry: Sell ATM Put option when Nifty touches the 20-period Donchian Channel lower band, and any of the subsequent 5 candles closes above the 21 EMA. | exit: End of day (15:30) or when stop-loss is hit. | stop: 1.5x of the entry premium (50% above sold price).
