# I built a free tool that shows the true net P&L of adjusted F&O strategies from your Zerodha tradebook
स्रोत: transcript: TradingQnA (article) · https://tradingqna.com/t/i-built-a-free-tool-that-shows-the-true-net-p-l-of-adjusted-f-o-strategies-from-your-zerodha-tradebook-please-try-to-break-it/199913 · Gemini ने पढ़ा 2026-12-13 11:10 UTC

**काम का नहीं:** Yeh video ya discussion ek free web tool ke launch aur uske F&O tradebook parsing/grouping bugs ko theek karne ke baare mein hai. Isme koi bhi trading niyam, entry, exit, stop-loss, setup, ya financial strategy nahi di gayi hai.

## Point-by-point
- Ek tool banaya gaya hai jo Zerodha ke F&O tradebook CSV ko read karke adjusted strangles aur condors ka true net P&L aur charges calculate karta hai.
- Tool browser-local run hota hai, data upload nahi hota, aur current tax/brokerage rates ke hisab se charges (STT, exchange fees, GST, stamp duty) compute karta hai.
- Initial bug ye tha ki frequent re-entries ko tool alag-alag strategies mein split kar deta tha, jise baad mein index + expiry grouping switch add karke resolve kiya gaya.

## Niyam
