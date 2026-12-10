# Trading the Multi-Asset Drift Around U.S. Elections
स्रोत: transcript: Quantpedia (article) · https://quantpedia.com/trading-the-multi-asset-drift-around-u-s-elections/ · Gemini ने पढ़ा 2026-12-10 06:23 UTC

## Point-by-point
- U.S. Federal Elections (Presidential aur Midterm dono, har 2 saal me November ke pehle mangalwar ko) ke aas-paas multi-asset calendar anomaly banti hai jo political uncertainty premium ke build-up aur collapse par aadharit hai.
- Election Day (D0) par market neutral se mild positive rehta hai (1.03% p.a., Sharpe 0.19) kyunki uncertainty premium embedded rehta hai, par isme tail risk zyada hota hai isliye ise trade nahi kiya jata.
- Election Day ke agle session (D+1) par jaise hi chunav ke nateeje aate hain, political uncertainty premium tezi se collapse hota hai ('volatility vacuum'), jisse sabhi 7 risk-asset legs me ek sath sell-off aata hai.
- D+1 Short Multi-Asset Basket: D+1 ke pure 1 session ke liye equal-weight short position banayi jati hai: Spreads (XLK - SPY short, EEM - SPY short, IYR - SPY short) aur outright short assets (HYG, GLD, USO, UDN).
- D+1 multi-asset short strategy ka historical performance (2008-2024, 9 election cycles): basket annualised return 1.86%, Sharpe 0.31, Max Drawdown sirf -4.16%, aur har individual leg ne positive return diya (tech +0.13% se lekar emerging markets +1.81% tak).
- Intermediate U.S. Treasuries (IEF) Duration Rotation: Fixed income me iska mirror image banta hai. Term premium expand hone ki wajah se D-4 se D-1 tak IEF me sell-off aata hai, aur uncertainty khatam hone par D0 se D+2 tak IEF rally karta hai.
- IEF Rotation Setup: IEF ko D-4 se lekar D-1 tak Short karein, aur D0 se lekar D+2 tak Long karein. Is rotation ka Sharpe 0.48, annualised return 0.43%, volatility 0.91%, aur Max Drawdown -2.87% raha (2002-2024 cycles).

## Niyam
- [new/yes] U.S. Federal Election ke theek agle din (D+1) par 7-asset multi-asset risk basket ko equal weight me short karein aur session close par exit karein. | entry: Election Day (D0) ke close par ya Election ke agle din (D+1) market open par equal-weight short basket banayein: short XLK-SPY spread, short EEM-SPY spread, short IYR-SPY spread, outright short HYG, outright short GLD, outright short USO, aur outright short UDN | exit: D+1 session ke market close par positions square off karein (holding period sirf 1 din) | stop: number nahi diya (pure 1-day time-based holding)
- [new/yes] U.S. Federal Election se 4 din pehle (D-4 to D-1) IEF Treasuries ko Short karein, aur election day se do din baad tak (D0 to D+2) IEF ko Long karein. | entry: Short entry: D-4 ke open/entry point par IEF short karein. Rotation entry: D0 par short position cover karke IEF me fresh Long position enter karein | exit: Short exit: D0 par short cover karein. Long exit: D+2 ke market close par long position exit karein | stop: number nahi diya (calendar window based holding)
- [new/yes] Election Day (D0) par long risk positions hold na karein kyunki return modest (~1.03% p.a., Sharpe 0.19) hota hai aur tail risk uncompensated rehta hai. | entry: D0 long risk trades avoid karein | exit: N/A | stop: N/A
