# Where Backtests and Live Trading Part Ways: Six Defects from One Intraday System
स्रोत: book: arx_2610_21846v1_where_backtests_and_live_trading_part_ways_si.txt · arx_2610_21846v1_where_backtests_and_live_trading_part_ways_si.txt · Gemini ने पढ़ा 2026-12-12 01:44 UTC

## Point-by-point
- Intraday backtest aur live trading ke beech ka farq (parity drift) aksar data, code, clock aur configuration ki galtiyon se hota hai jo summary statistics me nahi dikhta.
- Data Defect 1: Historical data fetch karte waqt default feed (jaise single-exchange IEX) use karne se opening-minute ka volume consolidated tape (SIP) ke mukable 0.1-2% tak hi dikhta hai, jisse opening features galat ho jaate hain.
- Data Defect 2: Historical prices me dividend adjustment ('all' setting) use karne se backtest me adjusted prices aati hain jabki live orders unadjusted (raw) prices par execute hote hain, jisse entry-exit prices galat ho jati hain.
- Code Defect 3: Sizing calculation me agar account buying power ya per-trade ceiling limit ke baad koi aisi step lag jaye jo size ko fir se badha de, toh position limit cross ho sakti hai. Binding size limit hamesha sabse aakhri me ya har sizing step ke baad re-apply karni chahiye.
- Clock Defect 4: Timestamps ko UTC me store karke string slice ya hard-coded offset se compare karne par winter time me market open (9:30 ET) galat samay (jaise 8:30 ET) par read hota hai. Timestamps ko hamesha exchange ki timezone me convert karna chahiye.
- Data Defect 5: Backtest/replay ke liye data request sirf traded stocks ki list se banane ke bajaye live system ki required inputs ki poori list se banani chahiye, taaki koi zaroori input miss hokar silently zero na ho jaye.
- Configuration Defect 6: Config file me setting 'enabled' hone ka matlab yeh nahi hai ki woh execution path se connected hai. Har setting ke liye test hona chahiye ki woh order-placement path me koi observable action change karti hai, aur saare keys code me declare hone chahiye.

## Niyam
- [new/yes] Historical data fetch karte waqt consolidated feed (SIP) aur unadjusted (raw) prices ka parameter hamesha pin karein. | entry: number nahi diya | exit: number nahi diya | stop: number nahi diya
- [new/yes] Position sizing ki chain me buying power ya per-trade ceiling ka binding size limit sabse aakhri step par ya har size-increasing step ke baad dobara apply karein. | entry: number nahi diya | exit: number nahi diya | stop: number nahi diya
- [new/yes] Timestamps ko string slice se compare karne ke bajaye ek shared exchange-time helper function use karein jo winter aur summer (Daylight Saving Time) dono ke liye 9:30 ET ko theek se map kare. | entry: number nahi diya | exit: number nahi diya | stop: number nahi diya
- [new/yes] Backtest ya replay ke liye data request hamesha live system ki required inputs ki complete list se banayein, sirf traded symbols ki list se nahi; missing input par silent default (zero) ki jagah error/warning raise karein. | entry: number nahi diya | exit: number nahi diya | stop: number nahi diya
- [new/yes] Har configuration setting ke liye automated test rakhein jo yeh assert kare ki setting change karne par order-placement path me koi observable action change hota hai. | entry: number nahi diya | exit: number nahi diya | stop: number nahi diya
