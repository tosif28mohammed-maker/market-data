# FII/DII Derivative Net Position Bias Rules
स्रोत: transcript: Updex [groq] · https://www.youtube.com/watch?v=8b9KRv_0jx8 · Gemini ने पढ़ा 2026-12-06 03:36 UTC

## Point-by-point
- Data source: NAK website provides free daily derivative contract counts (buy and sell) for index futures, index options, stock futures and stock options.
- Download must be done after market close, typically by 6:30 AM IST (the video says 6:30 PM IST after market close).
- Process: separate contracts by segment, compute net position = buy contracts – sell contracts for each segment.
- Net positive in index futures + index options is taken as bullish signal for Nifty/BankNifty; net negative is bearish.
- Net positive in stock derivatives, especially in high‑weight stocks (Reliance, HDFC, etc.), adds weight to the bullish/bearish bias because stock weightage influences index movement more than index futures alone.
- Combine cash‑market net positions (buy‑sell) with derivative net positions; overall net positive reinforces bullish bias, overall net negative reinforces bearish bias.
- Apply the bias at market open (≈9:15‑9:30 AM) to decide long or short positions in Nifty futures, index ETFs or related options.
- No explicit price entry/exit levels, stop‑loss or target are given; trader must apply own risk management.
- The presenter claims prediction accuracy can reach 82‑90 % when this methodology is followed, but no independent verification is provided.
- Logical insight: “Stocks with higher weightage drive index moves more than index futures alone” – not directly testable as a numeric rule.

## Niyam
- [known/yes] Download daily derivative contract data (buy & sell) from NAK website by 6:30 PM IST after market close | entry:  | exit:  | stop: 
- [known/yes] Compute net position for each segment: net = buy contracts – sell contracts | entry:  | exit:  | stop: 
- [known/yes] If net position of index futures + index options > 0 then set bullish bias for Nifty/BankNifty for next trading session | entry: Enter long Nifty futures or buy index ETF at market open (≈9:15‑9:30 AM) | exit: Close position intraday or roll to next day as per risk plan | stop: Apply standard stop‑loss (e.g., 0.5‑1 % of entry)
- [known/yes] If net position of index futures + index options < 0 then set bearish bias for Nifty/BankNifty for next trading session | entry: Enter short Nifty futures or sell index ETF at market open (≈9:15‑9:30 AM) | exit: Close position intraday or roll as per risk plan | stop: Apply standard stop‑loss (e.g., 0.5‑1 % of entry)
- [twist/yes] If net position of stock derivatives is positive and high‑weight stocks (e.g., Reliance, HDFC) show net buying, increase bullish bias strength | entry: Add to existing long Nifty position or increase size | exit: Same as primary bias exit | stop: Tighten stop‑loss proportionally
- [twist/yes] If net position of stock derivatives is negative and high‑weight stocks show net selling, increase bearish bias strength | entry: Add to existing short Nifty position or increase size | exit: Same as primary bias exit | stop: Tighten stop‑loss proportionally
- [twist/yes] Combine cash‑market net position (buy‑sell) with derivative net positions; if combined net > 0 set bullish bias, if < 0 set bearish bias | entry: Follow bullish or bearish entry as per combined net sign | exit: Standard intraday exit | stop: Standard intraday stop‑loss
- [new/no] Logical insight: Stocks with higher index weightage drive index movement more than index futures alone; therefore give extra weight to stock‑level net positions when forming bias | entry:  | exit:  | stop: 
