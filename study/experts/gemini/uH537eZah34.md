# How to Read Nifty Option Chain From Scratch | OI Formation & Price Structure by Satish Kumar
स्रोत: transcript: Satish Kumar · https://www.youtube.com/watch?v=uH537eZah34 · Gemini ने पढ़ा 2026-12-19 01:47 UTC

## Point-by-point
- Option chain data contains Strike Price, LTP (Last Traded Price), Volume, Open Interest (OI), and Change in Open Interest (OI Change) for both Put and Call sides.
- Put side data helps identify support levels, where put writers (sellers) expect the market to remain bullish above that level, provided Implied Volatility (IV) is stable or dropping.
- Call side data helps identify resistance levels, where call writers (sellers) expect the market to be bearish.
- Open Interest (OI) represents total open positions (buyers and sellers combined) across the week, whereas Change in Open Interest (OI Change) resets daily at 9:15 AM to track fresh intraday capital inflow.
- Volume reflects total transactions executed at a particular strike price throughout the day and acts as a robust intraday filter to avoid traps present in pure OI data.
- Sellers deploy substantially larger capital (~Rs 2 Lakhs per lot for selling options) compared to buyers (~Rs 10,000-30,000), making the option chain interpretation more reliable from a writer's/seller's perspective.
- When the highest OI and volume are concentrated at a specific strike price, monitor price action near that level; if OI drops significantly as price approaches, the support/resistance is breaking and positions should be squared off.

## Niyam
- [new/yes] Identify support in Nifty/indices by locating the highest Open Interest (OI) and highest Volume on the Put side, and anticipate a reversal or base formation within 30-100 points of that strike price on 15-minute charts | entry: Go long/buy calls near the identified support zone when price holds | exit: Exit when price breaks the support strike and OI numbers drop significantly | stop: Below the validated support swing low or when OI drains out
- [new/yes] Identify resistance in Nifty/indices by locating the highest Open Interest (OI) and highest Volume on the Call side, marking it as the ceiling where the market is expected to face selling pressure | entry: Go short/buy puts near the identified resistance zone when price stalls | exit: Exit when price breaks above the resistance strike with expanding OI | stop: Above the validated resistance swing high
- [new/yes] Track Change in Open Interest (OI Change) data starting from market open (9:15 AM) to gauge intraday capital flow and confirm whether market participants are actively building positions at the day's high or low | entry: Take trades only when intraday OI Change supports the direction of the main OI base | exit: Exit intraday positions if OI Change reverses or turns negative at the support/resistance strike | stop: Strict stop loss based on underlying index breakdown/breakout of the strike range
