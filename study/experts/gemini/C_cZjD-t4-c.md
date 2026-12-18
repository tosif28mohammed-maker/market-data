# Episode 03 – R. Shumaker & J. Kreuser: How to Master Market Bubbles
स्रोत: transcript: Quantbeats · https://www.youtube.com/watch?v=C_cZjD-t4-c · Gemini ने पढ़ा 2026-12-18 22:17 UTC

## Point-by-point
- Detect bubbles using super-exponential price acceleration where price grows faster than exponential, indicating an impending point of instability.
- Apply the Kelly Criterion for bet sizing based on probabilistic bubble outputs: bet more when the model indicates high probability of success/trend continuation, and scale back exposure as instability increases.
- Implement a monthly rebalancing frequency for tactical asset allocation portfolios, with flexibility for intra-month rebalances triggered by major volatility shifts rather than pure regime changes.
- Utilize a dynamic stochastic programming tree structure to model how uncertainty evolves over multiple stages rather than using flat Monte Carlo scenarios.
- Construct multi-asset portfolios by combining alpha/bubble signals with dynamic asset liability management (ALM) frameworks that constrain conditional value-at-risk (CVaR) on the downside across multiple nodes and currencies.

## Niyam
- [new/yes] Jab kisi asset me price acceleration exponential se zyada (super-exponential) ho jaye, toh ise bubble ki instability maane aur position size ko Kelly Criterion ke mutabiq dheere-dheere ghatayein ya throttle back karein. | entry: Jab price momentum strong ho aur probability favor karein, tab asset me exposure badhayein. | exit: Jab model instability ya super-exponential growth detect kare, tab exposure kam karein ya exit karein. | stop: number nahi diya
- [new/yes] Portfolio me multiple assets ya bubbles hone par asset weights ko binary (in/out) rakhne ki bajay probabilistic rakhein, aur Kelly Criterion ka istemal karke favorable probability par bada bet aur kam hone par chhota bet lagayein. | entry: Probability aur model output ke adhar par asset weight allocate karein. | exit: Probability kam hone par weight reduce karein. | stop: number nahi diya
- [new/yes] Global tactical asset allocation (TAA) portfolios me rebalancing standard roop se mahine me ek baar (monthly frequency) karein, aur intra-month rebalance sirf tabhi karein jab regime change ki bajay volatility me bada badlaav aaye. | entry: Monthly rebalance date par target weight execute karein. | exit: Monthly rebalance par overextended weights ko trim karein. | stop: number nahi diya
