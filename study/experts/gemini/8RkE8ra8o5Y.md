# Session 13: Time Weighted Returns, Equity Analysis and Dealing with Uncertainty
स्रोत: transcript: Aswath Damodaran · https://www.youtube.com/watch?v=8RkE8ra8o5Y · Gemini ने पढ़ा 2026-12-17 20:27 UTC

## Point-by-point
- NPV method: bring all future cash flows back to today using cost of capital, add up present values including initial investment; excess value over cost of capital is generated even if NPV is small.
- Terminal value calculation for long-term projects: assume cash flows continue to grow at the inflation rate forever after a certain year (e.g. year 10), creating a growing perpetuity; terminal value = (Year 11 cash flow) / (discount rate - growth rate).
- Growing annuity terminal value alternative: if a project lasts for a specific finite duration (e.g. 50-60 years instead of forever), use a growing annuity formula for that exact period.
- Internal Rate of Return (IRR): solve for the discount rate that makes net present value zero, then compare IRR to the cost of capital (take project if IRR > cost of capital).
- NPV profile graph: plot NPV at different discount rates from 0% upwards to see where NPV crosses zero (the IRR) and to measure project duration / sensitivity of NPV to discount rate changes.
- Currency consistency rule: cash flows and discount rates must be in the same currency or properly adjusted using inflation differentials (purchasing power parity) so that NPV remains identical regardless of currency chosen.
- Payback period: calculate how many years it takes to recover the initial investment; use as a constraint (e.g. payback < 5 or 7 years) to filter risky projects.
- Monte Carlo simulations: replace point-the-estimate inputs with probability distributions (uniform, triangular, normal) and run numerous iterations (e.g. 100,000 times) to generate a distribution of NPV outcomes and measure the exact probability of a negative NPV (risk assessment).
- Equity perspective valuation (Cash flows to equity): focus only on equity portion of investment, compute Net Income, Return on Equity (ROE), and discount cash flows after interest and principal repayments using the cost of equity.
- Commodity hedging principle: commodity companies should generally not hedge against commodity price risk if investors buy the stock specifically to gain exposure to commodity price movements.

## Niyam
- [known/yes] Calculate project NPV by discounting incremental cash flows at the cost of capital and accept if NPV > 0 | entry: Take project when NPV > 0 | exit: Project completion or salvage | stop: number nahi diya
- [known/yes] Calculate terminal value using perpetual growth rate when project life extends indefinitely beyond forecast horizon | entry: Apply terminal value formula at final forecast year | exit: number nahi diya | stop: number nahi diya
- [known/yes] Compare Internal Rate of Return (IRR) with cost of capital and accept project if IRR exceeds cost of capital | entry: Take project when IRR > cost of capital | exit: number nahi diya | stop: number nahi diya
- [known/yes] Convert cost of capital between currencies by adjusting for differential inflation using compounding | entry: Adjust discount rate by inflation differential | exit: number nahi diya | stop: number nahi diya
- [known/yes] Use payback period as a risk constraint to filter out projects where initial investment recovery takes longer than a specified threshold (e.g. 5 or 7 years) | entry: Accept project only if payback <= threshold years | exit: number nahi diya | stop: number nahi diya
- [known/yes] Run Monte Carlo simulations with input probability distributions to determine the exact probability percentage of a negative NPV outcome | entry: Evaluate project if negative NPV probability is below acceptable risk tolerance (e.g. < 5-10%) | exit: number nahi diya | stop: number nahi diya
- [known/yes] Evaluate equity-level projects by discounting cash flows to equity after interest and principal repayments using the cost of equity | entry: Accept equity investment if equity NPV > 0 or Return on Equity > Cost of Equity | exit: number nahi diya | stop: number nahi diya
- [new/no] Avoid investing in commodity companies that hedge against commodity price risks because hedging undercuts the primary investment rationale for holding commodity exposure | entry: Avoid commodity producers with active commodity price hedging policies | exit: Exit stock if management initiates comprehensive commodity price hedging | stop: number nahi diya
