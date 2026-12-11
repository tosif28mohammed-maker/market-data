# Understanding the Impact of News Articles on the Movement of Market Index: A Case on Nifty 50
स्रोत: book: arx_2412_06794v1_understanding_the_impact_of_news_articles_on_.txt · arx_2412_06794v1_understanding_the_impact_of_news_articles_on_.txt · Gemini ने पढ़ा 2026-12-11 09:20 UTC

## Point-by-point
- Economic Times archive ke news headlines aur articles par VADER aur DistilBERT sentiment analysis ka upyog karke Nifty 50 index ke 1-day ahead movement ki prediction karna.
- DistilBERT model ka use karke headlines ke sentiment scores (probabilities ka log odds ratio nikal kar regression score banana) nikalna, jo VADER se behtar context samajhta hai.
- Ridge regression model me up to 3 lags (lag 1, lag 2, lag 3) ke sentiment scores aur market data ka use karne par sabse achha predictive performance (lowest RMSE 128.74) milta hai.
- Market-related aur politics_and_nation-related news sentiment scores ka Nifty 50 index ki agle din ki movement par sabse zyada positive aur significant impact hota hai.

## Niyam
- [new/yes] Nifty 50 ki agle din ki movement predict karne ke liye Economic Times ki market aur politics news ke DistilBERT sentiment scores par up to 3 lags ke saath Ridge Regression ka upyog karein | entry: Agla trading session open hone par index long/short position banayein model prediction ke adhaar par | exit: 1 trading day ke baad | stop: number nahi diya
