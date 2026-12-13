# 5 years Backtest of Intraday VWAP combined premium option selling strategy
स्रोत: transcript: Finance With Sai · https://www.youtube.com/watch?v=cdLmAcbcrh4 · Gemini ने पढ़ा 2026-12-13 09:51 UTC

## Point-by-point
- Strategy name: Intraday VWAP Combined Premium Option Selling Strategy on Nifty (originally from Theta Gainers channel).
- Timeframe: 5-minute candles. Indicators used: Combined Straddle Premium chart (CE price + PE price) and VWAP.
- Original Method (Same Strike Whole Week): Determine At-The-Money (ATM) Nifty strike at 9:20 AM on the first day of new expiry (Wednesday). Use this exact strike for the entire week.
- Entry Rule: After 9:20 AM on 5-min timeframe, sell the ATM straddle (short CE + short PE) when the combined premium closes below its 5-min VWAP AND below the previous day's low of the combined straddle premium.
- Exit Rule: Exit/close short positions when the 5-min combined straddle premium candle closes above VWAP, or exit at 3:25 PM mandatory intraday close. Re-entries are allowed if conditions trigger again.
- Backtest Performance (2019-2024, Same Strike): Generated ~4% average annual return with 19% max drawdown without slippage. With 0.5% slippage added, returns dropped to -2% CAGR (unprofitable).
- Variation 1 (Daily ATM Strike Selection): Select a fresh Nifty ATM strike every single day at 9:20 AM based on that day's price, rather than using the same strike for the whole week.
- Backtest Performance (Daily ATM Strike): Improved average annual return to 11-12% with max drawdown of 6% (without slippage). With 0.5% slippage, return dropped to 2% CAGR.
- Variation 2 (Max 3 Trades Per Day): Capping entries to maximum 3 trades per day reduced trade frequency but yielded only ~0.8-1% annual return.
- Key Takeaway for Backtesting: Selecting a daily fresh ATM strike at 9:20 AM consistently outperforms holding a fixed ATM strike across the weekly expiry cycle for intraday option selling setups.

## Niyam
- [new/yes] Nifty 5-min intraday combined straddle premium VWAP selling (Fixed Weekly Strike): On 9:20 AM of new expiry start day (Wednesday), select ATM strike. Sell straddle when 5-min combined premium < VWAP and < previous day low; exit when 5-min close > VWAP or at 3:25 PM. | entry: After 9:20 AM, sell ATM CE + PE when 5-minute combined straddle premium candle closes below VWAP AND below previous day's low of combined straddle premium chart. | exit: Exit position when 5-minute combined premium candle closes above VWAP, or mandatory intraday exit at 3:25 PM. | stop: 5-minute combined straddle premium candle close above VWAP.
- [new/yes] Nifty 5-min intraday combined straddle premium VWAP selling with Daily Fresh ATM Strike: Select fresh ATM strike every day at 9:20 AM. Sell straddle when 5-min combined premium < VWAP and < previous day low; exit when 5-min close > VWAP or at 3:25 PM. | entry: At 9:20 AM daily, pick current Nifty ATM strike. Enter short straddle (sell CE + sell PE) when 5-min combined premium chart drops below VWAP and below previous day's low of combined premium. | exit: Exit short straddle when 5-min combined premium candle closes above VWAP or at 3:25 PM. | stop: 5-min combined premium candle close above VWAP.
- [new/yes] Intraday option straddle selling setups perform significantly better (12% CAGR vs 4% CAGR) when selecting a fresh ATM strike daily at 9:20 AM compared to fixing the ATM strike for the entire weekly expiry. | entry: Select daily fresh 9:20 AM ATM strike for intraday straddle strategies rather than fixed weekly expiry strike. | exit: As per strategy intraday rules (e.g. 3:25 PM or stop trigger). | stop: number nahi diya
