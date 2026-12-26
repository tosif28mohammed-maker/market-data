# Session 8: Regression Betas and beyond!
स्रोत: transcript: Aswath Damodaran · https://www.youtube.com/watch?v=YsjrO2leLFI · Gemini ने पढ़ा 2026-12-26 15:02 UTC

## Point-by-point
- Regression beta calculate karne ke liye 2 saal ya 5 saal ka data use kar sakte hain; 5 saal ke data ke liye monthly returns aur 2 saal ke data ke liye weekly returns ka upyog karein.
- Stock return calculate karne ke liye price appreciation (current price minus previous price divided by previous price) aur ex-dividend month ke dividend ko jod kar total return nikalte hain.
- Regression line Ordinary Least Squares (OLS) method se nikali jaati hai jisme errors ke squares ka sum minimize kiya jata hai.
- Jensen's Alpha nikalne ka formula: Actual intercept - Expected intercept (jahan Expected intercept = Risk-free rate * (1 - Beta) hota hai). Yeh past performance ka postmortem hai.
- Bloomberg beta regression me dividend ko ignore kiya jata hai aur sirf price appreciation ke adhar par calculation hoti hai, isliye high dividend-paying stocks (jaise banks aur REITs) ka beta thoda galat aa sakta hai.
- Bloomberg ka Adjusted Beta hamesha two-thirds raw beta aur one-third 1 (market average) ke formula par kaam karta hai: Adjusted Beta = (2/3 * Raw Beta) + (1/3 * 1).
- Cost of Equity (Hurdle Rate) calculate karne ka formula: Risk-Free Rate + Beta * Equity Risk Premium (ERP). Yeh ek minimum required return hai jo ek investor ko milna chahiye.
- Company ka beta kam karne ke tarike: (1) Safer business model me jana jaise subscription model adopt karna, (2) Debt chukana taaki earnings volatile na ho, aur (3) Fixed costs ko variable costs me badalna jaise outsourcing ke zariye operating leverage kam karna.

## Niyam
- [new/yes] Calculate Jensen's Alpha using regression intercept, risk-free rate, and beta to evaluate past stock performance relative to risk and market. | entry: Evaluate past performance when historical outperformance is identified via positive Jensen's alpha | exit: number nahi diya | stop: number nahi diya
- [new/yes] Calculate required cost of equity (hurdle rate) using Risk-Free Rate plus product of Beta and Equity Risk Premium. | entry: Use calculated hurdle rate as a benchmark: buy stock if expected return from research exceeds the hurdle rate. | exit: number nahi diya | stop: number nahi diya
