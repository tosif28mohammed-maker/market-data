# Opening Range Breakout Strategy Backtested on Nifty | 6+ Years of Data | ORB Part 1
स्रोत: transcript: Trading with Groww · https://www.youtube.com/watch?v=A0PszCOfm5s · Gemini ने पढ़ा 2026-12-08 20:41 UTC

## Point-by-point
- Groww team ne Jan 2020 se Sep 2026 tak Nifty ke 1,668 trading sessions par Opening Range Breakout (ORB) setup ko backtest kiya.
- Bina kisi filter ke initial breakout results: 5-min ORB se -742 points (loss), 15-min se +3290 points, 30-min se +6739 points (win rate 49%), aur 60-min se +8346 points (win rate 51%, Profit Factor 1.16) mile.
- Re-test setup (range se bahar nikalke wapas andar aana aur fir pehli direction me breakout dena): 30-min ORB re-test sabse behtar tha (1381 trades me +7336 points).
- Reversal setup (range ke ek taraf breakout deke fail hona aur fir opposite boundary ko todna): 5-min ORB reversal ne sabse zyada trades aur points diye (883 trades me +4069 points).
- 60-min Initial Breakout filter: Jab range size > 0.5% of open price aur entry subah 12:00 PM se pehle ho, to 648 trades me +7021 points (84% total points) milte hain.
- 30-min Re-test filter: Jab range size <= 0.5% of open price aur re-test entry pehle breakout ke 60 minutes ke andar aaye, to 713 trades me +6487 points (88% total points) milte hain.
- 5-min Reversal filter: Jab reversal entry 12:00 PM se pehle aaye, to trades 883 se ghat kar 599 reh jaate hain par points 4069 se badh kar 5424 ho jaate hain.

## Niyam
- [twist/yes] Nifty 60-minute Opening Range Initial Breakout Strategy with Range & Time Filters | entry: Subah 10:15 AM par 60-min High aur Low mark karein. Jab koi 1-minute candle High ke upar close de to Buy (Long) karein, ya Low ke neeche close de to Short karein. | exit: 3:29 PM par time-based intraday exit (agar stop loss hit na ho). Profit target nahi rakhna hai. | stop: Opposite range boundary (Long trade me 60-min Low, Short trade me 60-min High) par 1-minute candle close hone par stop loss trigger hota hai.
- [twist/yes] Nifty 30-minute Opening Range Retest Strategy with Range Size & Timing Window Filter | entry: Initial breakout ke baad trade mat lo. Jab price wapas 30-min range ke andar 1-min close de aur fir dobara original breakout direction me 1-min candle range boundary ke bahar close de, tab entry lo. | exit: 3:29 PM par intraday square-off. Clear profit target nahi rakha gaya. | stop: Opposite 30-minute range boundary par 1-minute candle close.
- [twist/yes] Nifty 5-minute Opening Range Reversal Strategy with Time Filter | entry: Jab price 5-min range ke ek taraf pehle breakout de (jaise High ke upar), par fail hokar wapas range me aaye aur opposite boundary (Low) ke neeche 1-min candle close kare, tab Bearish Reversal entry lo (vice versa for Bullish Reversal). | exit: 3:29 PM par intraday exit. Target open rakha gaya hai. | stop: Opposite range boundary (Bearish reversal me 5-min High, Bullish reversal me 5-min Low) par 1-min candle close.
