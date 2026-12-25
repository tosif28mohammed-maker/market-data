# Strategy Validation with Dave Bergstrom
स्रोत: transcript: Better System Trader · https://www.youtube.com/watch?v=PCVGzpKA2o8 · Gemini ने पढ़ा 2026-12-25 02:51 UTC

## Point-by-point
- Strategy validation me out-of-sample data ka use karein, jisme out-of-sample period total data ka 50% se zyada hona chahiye.
- Overfitting se bachne ke liye randomized out-of-sample testing karein, yaani continuous chunk ki jagah random data chunks ko out-of-sample ke roop me chunen.
- Random data signals par test karke baseline threshold banayein; agar real trading strategy us random threshold ko beat na kare, toh use turant discard kar dein.
- Trade-to-parameter ratio ko check karein aur aisi strategies ko avoid karein jinke paas proper ratio na ho ya jo excessive parameter optimization par depend karti hon.
- Indicators ke look back parameters (jaise RSI length) ko optimize mat karein, balki standard default setting (jaise 14) ka use karein taaki curve-fitting se bacha ja sake.
- Volume aur volatility ko strategy development me primary factors ya filters ke roop me shamil karein (jaise market regimes identify karne ke liye).
- Edge ratio (ET-ratio) ka use karein: signal ke baad normalized favorable movement ko normalized adverse movement se divide karke ratio nikalein; agar ratio negative ya unfavorable ho toh backtest kitna bhi accha ho, strategy ko throw out kar dein.
- Historical price data me varying amounts me random noise add karke noise test run karein; agar strategy noisy data par bhi tikki rahe toh robustness ki confidence badhti hai.
- Variance testing ke zariye win rate ko lower percentage (jaise 5-7% neeche) par simulate karke future N trades ke possible outcomes ki expectation check karein.
- Strategy portfolio create karne ke liye alag-alag fitness functions (jaise Sharpe ratio) par based uncorrelated strategies ko combine karein.

## Niyam
- [new/yes] Agar out-of-sample data total historical data ka 50% ya usse zyada nahi hai ya randomized chunks me divided nahi hai, toh strategy ko production me deploy mat karo. | entry: number nahi diya | exit: number nahi diya | stop: number nahi diya
- [new/yes] Agar generated trading strategy random data signals par banaye gaye baseline threshold ko beat nahi karti, toh use turant discard kar do. | entry: number nahi diya | exit: number nahi diya | stop: number nahi diya
- [new/yes] Agar strategy ka Edge Ratio (ET-ratio: normalized favorable movement / normalized adverse movement) post-signal negative ya unfavorable hai, toh backtest kitna bhi accha ho, strategy reject kar do. | entry: number nahi diya | exit: number nahi diya | stop: number nahi diya
- [new/yes] Historical price data me random noise add karke strategy ko re-test karein; agar strategy different levels of noise ke bawajood robust performance de tabhi aage badhein. | entry: number nahi diya | exit: number nahi diya | stop: number nahi diya
- [new/yes] Variance testing ke dauran strategy ke win rate ko 5% se 7% lower percentage par simulate karke future outcomes check karein aur tabhi live trading karein jab aap us risk ke sath comfortable hon. | entry: number nahi diya | exit: number nahi diya | stop: number nahi diya
