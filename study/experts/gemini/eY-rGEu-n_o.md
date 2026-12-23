# VWAP Trend Trading Strategy Research Explained
स्रोत: transcript: Pranam Ghagare · https://www.youtube.com/watch?v=eY-rGEu-n_o · Gemini ने पढ़ा 2026-12-23 15:55 UTC

## Point-by-point
- Carlos Zaratini aur Andrew Aziz ke research paper (November 2023) ke anusar, 1-minute candles par VWAP ke upar price rehne par buying pressure aur neeche rehne par selling pressure continue hoti hai.
- QQQ ETF par Jan 2018 se Sept 2023 ke data par test kiya gaya jisme US market open ke baad VWAP trend trading strategy ke rules laagu kiye gaye.
- Strategy rules: 1. US open ke baad pehli 1-minute candle ke close ka wait karein. 2. Agar VWAP ke upar close ho toh buy karein, agar neeche ho toh short karein. 3. Stop-loss aur reverse tab karein jab koi 1-minute candle VWAP ke doosri taraf close ho (long se short ya short se long). 4. Shaam ko 4:00 PM close par sabhi positions square-off karke flat ho jayein, overnight kuch nahi rakhna.

## Niyam
- [new/yes] US market open ke baad pehli 1-minute candle ke VWAP ke upar ya neeche close hone par trade lein aur jab bhi agli candle VWAP ke doosri taraf close ho tab position reverse karein | entry: US open ke baad pehli 1-minute candle ke close par (VWAP ke upar toh Buy, neeche toh Short) | exit: 4:00 PM market close par sabhi positions square-off (flat) | stop: Pehli 1-minute candle jo VWAP ke doosri taraf close ho (ispar position reverse karein)
