# Super Simple Intraday and Position Trading Strategy Using Simple Moving Average
स्रोत: transcript: Rupee Farming · https://www.youtube.com/watch?v=337ijXr9Lgc · Gemini ने पढ़ा 2026-12-04 11:21 UTC

## Point-by-point
- Simple Moving Average (SMA) past periods ke candle closing prices ka average hota hai (jaise 20 SMA = pichhli 20 candles ke close ka average).
- Intraday trading ke liye 5-minute timeframe aur 20-period SMA ka upyog bataya gaya hai.
- Intraday 20 SMA rule: Jab 5-minute candle 20 SMA ke upar close hoti hai to Buy/Long karein, aur jab 20 SMA ke neeche close hoti hai to Sell/Short karein.
- Positional trading ke liye Daily timeframe (1-day candle) par 20 SMA (ya 50/200 SMA) ka upyog karne ka niyam bataya gaya hai.
- Positional rule: Daily candle jab 20 SMA ke upar close ho to Buy positional position lein, aur 20 SMA ke neeche close hote hi exit kar dein.

## Niyam
- [new/yes] 5-Minute chart par 20-period SMA line ke upar candle close hone par Long Entry lein aur 20 SMA ke neeche close hone par Short Entry lein | entry: 5-minute candle 20 SMA ke upar close hone par Buy/Long; 5-minute candle 20 SMA ke neeche close hone par Sell/Short | exit: Opposite side candle close across 20 SMA (Long position exit jab candle 20 SMA ke neeche close ho; Short position exit jab candle 20 SMA ke upar close ho) | stop: Opposite side candle close across 20 SMA line
- [new/yes] Daily timeframe (1-day) chart par price jab 20-day SMA ke upar close ho tab Positional Buy entry lein aur 20-day SMA ke neeche close hone par exit karein | entry: Daily candle ka closing price 20-day Simple Moving Average (SMA) ke upar close hona | exit: Daily candle ka closing price 20-day SMA ke neeche close hona | stop: Daily candle close below 20-day SMA
