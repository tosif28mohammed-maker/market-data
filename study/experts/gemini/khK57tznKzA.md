# Trading Masterclass #10: Directional Option Buying & Selling | Complete Backtest
स्रोत: transcript: joshiQuant · https://www.youtube.com/watch?v=khK57tznKzA · Gemini ने पढ़ा 2026-12-30 03:09 UTC

## Point-by-point
- Average move between today's market open and next day's market open is approximately 0.75% based on historical data from 2015 onwards.
- Directional Option Selling Strategy (BTST): Enter at 9:20 AM, track options with nearest Rs 100 premium (CE and PE), wait for a premium to drop by 50% (e.g., from 100 to 50), sell it at that point, keep stop loss at 50% above the sold price (e.g., at 75), and exit the next day at 9:20 AM.
- Directional Option Buying Strategy (BTST): Track options with nearest Rs 100 premium, wait for a premium to rise by 50% (e.g., from 100 to 150), buy it at that point, keep stop loss at 50% of the entry price or structured risk, and exit the next day at 9:20 AM.

## Niyam
- [new/yes] Nifty/Indices BTST Directional Option Selling: Track Rs 100 premium options at 9:20 AM, sell whichever side drops 50% first (at Rs 50), keep stop-loss at 50% higher (Rs 75), and exit next day at 9:20 AM. | entry: Sell CE/PE option whose premium drops 50% from the Rs 100 strike baseline | exit: Next day at 9:20 AM or when stop-loss hits | stop: 50% above the option entry sell price
- [new/yes] Nifty/Indices BTST Directional Option Buying: Track Rs 100 premium options at 9:20 AM, buy whichever side rises 50% first, keep 50% stop-loss, and exit next day at 9:20 AM. | entry: Buy CE/PE option whose premium rises 50% from the Rs 100 strike baseline | exit: Next day at 9:20 AM or when stop-loss hits | stop: 50% of entry price
