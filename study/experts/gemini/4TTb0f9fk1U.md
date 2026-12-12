# I Tested Larry Connors' Famous Trading Strategy (Does It Still Work?)
स्रोत: transcript: Unbiased Trading · https://www.youtube.com/watch?v=4TTb0f9fk1U · Gemini ने पढ़ा 2026-12-12 01:44 UTC

## Point-by-point
- Larry Connors Double Seven Strategy rule 1: Instrument must be above its 200-day moving average.
- Larry Connors Double Seven Strategy rule 2: If the instrument closes at a 7-day low, execute a long buy entry.
- Larry Connors Double Seven Strategy rule 3: If a long position is open and the instrument closes at a 7-day high, exit/sell the position.
- There are no stop losses or fixed profit targets used in the basic Double Seven strategy.
- Backtest configuration: Tested on ETFs (SPY, QQQ) and gold over a 5-year period with $100K starting capital, zero commissions, and 5 pips slippage per side.
- Equal Sizing Method: Split total capital equally into independent sleeves per symbol (e.g., $33,333 each for 3 symbols).
- Volatility-Based Sizing Method: Scale trade size by symbol volatility using a fixed dollar risk per trade ($2,000 risk) and a 3 ATR stop loss calculated from a 20-day rolling ATR average.
- Warm-up Data Requirement: Indicators like the 200-day moving average require at least 1.5 years of historical warm-up data before running the backtest on the target 5-year period.
- Live Execution Timing Options: Submit orders just before market close (e.g., 15:58), during after-hours, or at the next day's open bar price.
- Live Algo Reconciliation Rule: Always treat the broker's API position data as the source of truth rather than internal code state upon startup or restart.

## Niyam
- [known/yes] Price 200 DMA ke upar ho aur pichle 7 din ke lowest close par close kare toh long buy karein; exit tab karein jab price pichle 7 din ke highest close par close kare. | entry: Price > 200 SMA AND Close == 7-day lowest close | exit: Close == 7-day highest close | stop: number nahi diya
- [new/yes] Volatility-based position sizing me har trade ka risk $2,000 fix karein aur entry ke waqt 20-day rolling ATR ka 3 times (3 ATR) stop loss use karein. | entry: Risk $2,000 per trade using 3 ATR stop loss | exit: number nahi diya | stop: 3 * 20-day ATR at entry
