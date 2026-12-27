# Nifty Option Selling Strategy with Smart Adjustments | Works in All Market Scenarios
स्रोत: transcript: Option Seekho Academy [local qwen2.5:7b] · https://www.youtube.com/watch?v=AppIK2e1Xnw · Gemini ने पढ़ा 2026-12-27 15:30 UTC

## Point-by-point
- Video mentions the strategy can be held only for 48 reversals, allowing margin free for the rest of the days.
- Smart adjustments can be made to the trade based on market conditions.

## Niyam
- [/] Hold PUT options weekly expiry one day before expiry, at money, sell PUT options 50 points out of the money, entry: 1 lot PUT at money, exit: 1 lot PUT 50 points out of the money, stop: number nahi diya, conditions: VIX 14-22, testable: yes, data_needed: daily OHLC, new_or_known: new, duplicate_of: '', confidence: medium, kind: 'positional', group: 'options', verified: ''}, { | entry:  | exit:  | stop: 
- [/] If market reverses in first day, book profit 3-5%, exit: 3-5% profit, stop: number nahi diya, conditions: VIX 14-22, testable: yes, data_needed: daily OHLC, new_or_known: new, duplicate_of: '', confidence: medium, kind: 'positional', group: 'options', verified: ''}, { | entry:  | exit:  | stop: 
- [/] If market is sideways or bullish, hold trade till next morning 9:30, exit: 9:30, stop: 2% overall trade above, conditions: VIX 14-22, testable: yes, data_needed: daily OHLC, new_or_known: new, duplicate_of: '', confidence: medium, kind: 'positional', group: 'options', verified: ''}, { | entry:  | exit:  | stop: 
- [/] If market is bullish or sideways, make adjustment by selling 1 lot PUT at 200 points out of the money, then buying 3 lots PUT at 150 points out of the money, stop: 2% overall trade above, conditions: VIX 14-22, testable: yes, data_needed: daily OHLC, new_or_known: new, duplicate_of: '', confidence: medium, kind: 'positional', group: 'options', verified: ''}, { | entry:  | exit:  | stop: 
