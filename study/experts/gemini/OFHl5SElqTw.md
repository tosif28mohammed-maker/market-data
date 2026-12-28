# Arbitrage Trading Strategies for Retail Traders
स्रोत: transcript: Trading Chanakya · https://www.youtube.com/watch?v=OFHl5SElqTw · Gemini ने पढ़ा 2026-12-28 02:30 UTC

## Point-by-point
- Cash and future arbitrage: Buy stock in cash market where cheaper (e.g. BSE) and sell matching futures contract in derivatives market to lock in price difference premium until expiry.
- Synthetic future arbitrage: Create a synthetic future in index options (e.g., Nifty) by selling an ATM/OTM call and buying a matching put of the same expiry, combined with buying a deep ITM option to create a zero-loss hedged pay-off.
- Long-dated option arbitrage: Use long-dated or far-expiry options (e.g., 68 days to year-end or multi-month expiry) to build fixed-return arbitrage structures, acknowledging potential liquidity constraints.
- Cost calculation: Always deduct brokerage, taxes, and transaction charges from the gross arbitrage differential to verify if the net return beats bank FD rates (targeting 8-10%).
- Execution safety: Never use market orders on illiquid far-month or deep ITM contracts; strictly use limit orders based on market depth to avoid execution traps and accidental losses.

## Niyam
- [new/yes] Buy cheaper stock in cash market (e.g., BSE) and simultaneously sell near-month or next-month futures contract to capture the interest premium spread until expiry. | entry: Enter when cash-futures price difference exceeds total transaction and carrying costs | exit: Square off on expiry date when cash and futures prices converge | stop: Hedged position (no directional stop loss required, hold till expiry)
- [new/yes] Create a synthetic short/long future using index options (sell ATM call and buy ATM put for short synthetic future) and hedge by buying a far deep-ITM option for fixed-return arbitrage. | entry: Execute all legs simultaneously using limit orders matching market depth | exit: Hold until cash-settled expiry date | stop: Hedged pay-off (defined risk/zero risk layout)
