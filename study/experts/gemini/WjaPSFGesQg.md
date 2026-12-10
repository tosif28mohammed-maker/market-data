# This ETF Momentum Strategy Feels Like Cheating (+39% CAGR Backtest)
स्रोत: transcript: Quantinuous · https://www.youtube.com/watch?v=WjaPSFGesQg · Gemini ने पढ़ा 2026-12-10 10:57 UTC

## Point-by-point
- Yeh video Quantinuous channel ka hai jisme 10 liquid sector aur asset-backed ETFs par आधारित ek monthly rebalanced momentum trading strategy batayi gayi hai.
- Strategy ne Nov 2022 se Oct 2026 ke test period me 5 lakh ko 18.39 lakh banaya (39% CAGR for top 2 ETFs), jabki Nifty Bees ne sirf 7.5% CAGR diya.
- Strategy Rules: Every month top 2 sector ETFs me 50-50% allocation (ya top 3 ETFs me 33.3% allocation) rebalance kiya jata hai.
- ETF Scoring Formula: Score = (50% * 3-month return) + (30% * 6-month return) + (20% * 12-month return).
- Macro Risk Filter: Mahine ke pehle trading day par check karein ki kya Nifty 50 index apne 200-day moving average (200 DMA) ke upar hai. Agar Nifty 200 DMA ke upar hai to full investment, agar Nifty 200 DMA ke neeche hai to saare ETFs bech kar 100% Cash ya Liquid Bees me shift ho jayein.
- Drawdown and Win-rate: Top 2 portfolio ka max drawdown -29% tha aur win rate 52% tha, lekin winning trades ka avg profit +32% aur losing trades ka avg loss sirf -3% tha. Strategy 48 me se 14 mahine poori tarah cash me rahi.

## Niyam
- [new/yes] Monthly Sector ETF Momentum Strategy: Allocate capital into top 2 liquid sector ETFs (50% each) ranked by weighted returns (50% 3M + 30% 6M + 20% 12M) provided Nifty 50 is above 200 DMA; if Nifty < 200 DMA, move 100% to Cash/Liquid Bees. | entry: Har mahine ke pehle trading day par top 2 (ya top 3) highest scored ETFs me equal allocation (50% each for top 2, 33.3% each for top 3) karke khareedein. | exit: Agle mahine ke pehle trading day par rank change hone par out-of-top-ranked ETF se exit karein ya jab Nifty 50 apne 200 DMA ke neeche close ho jaye toh sabhi ETFs bech kar cash me shift ho jayein. | stop: Nifty 50 trading below 200 DMA on the 1st trading day of the month.
