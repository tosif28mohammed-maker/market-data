# Session 15: PE Ratios
स्रोत: transcript: Aswath Damodaran · https://www.youtube.com/watch?v=42iyR6Geqiw · Gemini ने पढ़ा 2026-12-27 16:43 UTC

## Point-by-point
- PE ratio ke do hisse hote hain: Numerator (Current Share Price) aur Denominator (Earnings per Share - EPS). EPS ke kai roop ho sakte hain jaise current FY, trailing 4 quarters, forward 4 quarters, ya dur-bhavishya ke estimates (jaise 2022).
- Jab do log PE ratio par baat karein, toh pehle ye pakka kar lein ki dono ka PE calculate karne ka tarika aur definition ek hi hai.
- PE ratios ka distribution asymmetric hota hai (peak left par aur tail right par hoti hai). Isliye averages (mean) outliers ki wajah se skewed ho jaate hain, isiliye hamesha median (jaise US stocks ka median lagbhag 16.5) ko jyada mahatvapurna maanna chahiye.
- Jin companies ka EPS negative hota hai, unka PE ratio available nahi hota aur wo sample se nikal jaati hain, jisse sample me bias aa jata hai. Forward PE me wahi companies rehti hain jinhe analysts track karte hain.
- Stable growth dividend discount model (Gordon Growth Model) ke mutabik, PE ratio ko chalane wale 3 mukhya variables hain: Payout Ratio (ya potential payout / FCFE), Cost of Equity (Risk), aur Expected Growth Rate.
- Anye sabhi cheezein saman rehne par (Ceteris Paribus): (1) Jitni jyada expected growth rate hogi, utna hi uncha PE ratio hoga. (2) Jitna jyada risk hoga, utna hi kam PE ratio hoga. (3) Jitna uncha payout ratio ya Return on Equity (ROE) hoga, utna hi uncha PE ratio hoga.
- Stock screening karte waqt aisi 'mismatches' wali companies khojiye jinka PE ratio low ho, lekin growth unchi ho, risk kam ho, aur ROE uncha ho. Aam taur par low PE wali companies ka risk uncha ya growth kam hoti hai.
- Relative valuation ya screening me sirf low PE dekh kar khareedna galat hai; pehle ye check karna chahiye ki kya low PE wali company ka low growth ya uncha risk use 'deserve' karta hai ya nahi.
- Aap growth aur risk (jaise emerging market dummy variable) ke saath multiple regression chala kar kisi stock ka 'predicted PE' nikal sakte hain. Agar actual PE predicted PE se kam ho aur fundamentals theek hon, tabhi wo asli me sasta (cheap) maana jayega.

## Niyam
- [new/yes] Low PE stock screening: Screen for stocks with low PE ratios, but filter them to ensure they possess high expected growth, low risk, and high Return on Equity (ROE) to find genuine value mismatches. | entry: Buy stocks that have low PE ratios combined with high growth, low risk, and high ROE. | exit: Not specified | stop: number nahi diya
- [new/yes] Avoid using statistical averages for multiples like PE ratio due to asymmetric distribution skewing outliers; use median PE instead as a meaningful benchmark. | entry: Not applicable | exit: Not applicable | stop: number nahi diya
- [new/yes] Multiple regression PE validation: Run a multiple regression of PE ratios against expected growth rates and risk dummy variables to compute a 'predicted PE', and invest only if the actual PE is lower than the predicted PE after controlling for fundamentals. | entry: Buy when actual PE is lower than the regression-predicted PE after adjusting for growth and risk. | exit: Exit when valuation mismatch corrects or fundamentals deteriorate. | stop: number nahi diya
