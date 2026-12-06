# SMA-Based Swing Trading Strategy | Complete Backtest
स्रोत: transcript: joshiQuant [groq] · https://www.youtube.com/watch?v=8XkJ3ZKPQBA · Gemini ने पढ़ा 2026-12-06 00:23 UTC

## Point-by-point
- 1. Strategy uses daily 200‑period SMA as the sole filter – buy when the market closes below the 200 SMA and hold until a 10% gain is achieved.
2. Entry is executed on the close of the day that falls below the 200 SMA; the entry price is the close price.
3. Position size is a fixed amount per trade (user‑defined, e.g., ₹100 or ₹1000) and is applied to each qualifying day.
4. Each position is closed individually when its average price rises 10% above the entry price; no stop‑loss is used.
5. No additional filters (volume, delivery, DMA, VIX, FII, etc.) are applied – the strategy is purely SMA‑based.
6. The strategy is applied to Nifty 50 or Bank Nifty ETFs (e.g., Nifty 50 BeES, Bank Nifty BeES).
- rules
- :
- [{'rule': 'Buy when daily close is below 200 SMA.', 'type': 'swing', 'market': 'Nifty/BankNifty ETF', 'timeframe': 'daily', 'entry': 'Close below 200 SMA', 'exit': '', 'stop': '', 'conditions': '', 'testable': 'yes', 'data_needed': 'daily OHLC', 'new_or_known': 'known', 'duplicate_of': '', 'confidence': 'high', 'kind': 'numerical', 'group': 'swing', 'verified': 'source clear'}, {'rule': 'Exit each position when its average price rises 10% above entry.', 'type': 'swing', 'market': 'Nifty/BankNifty ETF', 'timeframe': 'daily', 'entry': '', 'exit': '10% above average price of that position', 'stop': '', 'conditions': '', 'testable': 'yes', 'data_needed': 'daily OHLC', 'new_or_known': 'known', 'duplicate_of': '', 'confidence': 'high', 'kind': 'numerical', 'group': 'swing', 'verified': 'source clear'}, {'rule': 'Allocate fixed amount per trade (user input, e.g., ₹100 or ₹1000).', 'type': 'investing', 'market': 'Nifty/BankNifty ETF', 'timeframe': 'daily', 'entry': '', 'exit': '', 'stop': '', 'conditions': '', 'testable': 'yes', 'data_needed': 'none', 'new_or_known': 'known', 'duplicate_of': '', 'confidence': 'high', 'kind': 'numerical', 'group': 'other', 'verified': 'source clear'}, {'rule': 'No stop loss; rely solely on 10% target.', 'type': 'swing', 'market': 'Nifty/BankNifty ETF', 'timeframe': 'daily', 'entry': '', 'exit': '', 'stop': 'none', 'conditions': '', 'testable': 'yes', 'data_needed': 'none', 'new_or_known': 'known', 'duplicate_of': '', 'confidence': 'high', 'kind': 'logical', 'group': 'other', 'verified': 'source clear'}, {'rule': 'No additional filters such as volume, delivery, DMA, VIX, FII.', 'type': 'swing', 'market': 'Nifty/BankNifty ETF', 'timeframe': 'daily', 'entry': '', 'exit': '', 'stop': '', 'conditions': 'none', 'testable': 'yes', 'data_needed': 'none', 'new_or_known': 'known', 'duplicate_of': '', 'confidence': 'high', 'kind': 'logical', 'group': 'other', 'verified': 'source clear'}]

## Niyam
