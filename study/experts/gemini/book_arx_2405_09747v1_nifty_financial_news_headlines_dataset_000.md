# NIFTY Financial News Headlines Dataset and LLM Stock Movement Prediction Framework
स्रोत: book: arx_2405_09747v1_nifty_financial_news_headlines_dataset.txt · arx_2405_09747v1_nifty_financial_news_headlines_dataset.txt · Gemini ने पढ़ा 2026-12-11 09:20 UTC

## Point-by-point
- NIFTY Financial News Headlines dataset 2010 se 2023 tak ke daily financial news headlines, metadata aur market indices ($SPY) ka use karta hai.
- SFT (Supervised Fine-Tuning) aur RLHF (Reinforcement Learning from Human Feedback) ke liye NIFTY-LM aur NIFTY-RL datasets prepare kiye gaye hain.
- Stock movement classification ke liye labels: Percentage change < -0.5% hone par 'Fall', -0.5% se 0.5% ke beech 'Neutral', aur > 0.5% hone par 'Rise' assign kiya jata hai.
- News headlines ko SBERT ('all-MiniLM-L6-v2') model ka use karke non-financial content se filter kiya jata hai jiska similarity score 0.2 se kam na ho.
- Prompt context length manage karne ke liye 3000 words se bade prompts me tf-idf score 0.2 se kam wale words ko remove karke truncate kiya jata hai.
- Market context data me past T (jaise 10) days ke OHLCV metrics, MACD, Bollinger Upper/Lower Bands, 30-Day RSI, 30-Day CCI, 30-Day DX, 30-Day SMA aur 60-Day SMA shamil hain.
- IG-CluPE (Information Gain in Clustered Prompt Embeddings) method ke zariye transformer models ke last hidden layer embeddings ko t-SNE aur HDBSCAN se cluster karke information gain measure kiya jata hai.
- Bade parameter size wale LLMs (jaise GPT2, BERT, T5) zyada rich embeddings aur behtar semantic clustering/information gain dete hain market movement aur classification tasks ke liye.

## Niyam
