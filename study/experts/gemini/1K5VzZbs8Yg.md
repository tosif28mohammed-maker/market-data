# Master Options Chain Analysis Using Open Interest (Beginner Friendly)
स्रोत: transcript: The Trading School [groq] · https://www.youtube.com/watch?v=1K5VzZbs8Yg · Gemini ने पढ़ा 2026-12-02 11:56 UTC

## Point-by-point
- Video explains how Open Interest (OI) reflects market participants' views and can be used to identify support (high put OI) and resistance (high call OI) levels on index options.
- For option sellers, focus on OTM strikes where OI is largest; these levels act as strong barriers and generate theta decay while the market stays within them.
- For option buyers, the presenter advises NOT to use OI; instead trade ATM strikes based on other signals and avoid overnight holds.
- Change in OI (daily add‑on or exit) is a dynamic filter – a rising OI at a strike signals strengthening support/resistance and validates the level before selling.
- ITM OI data is ignored; only ATM and OTM OI are considered for both support/resistance identification and trade entry.
- A visual platform (referred to as “Sahi”) displays OI as colored bars (red for call OI, blue for put OI) making the strongest levels instantly visible.
- Specific numeric examples from the video: Nifty around 20,569; support level 25,700 (high put OI ~155k); resistance level 26,000 (high call OI ~193k); additional OI changes such as 38k positions added at 25,700 during the day.

## Niyam
- [known/yes] Sell a call option at the first OTM strike above the strongest call‑side OI level (resistance) when call OI quantity >100,000 contracts and daily OI change is positive for 2 consecutive days; exit if price breaches the resistance or at expiry to capture theta decay; stop‑loss if price moves 100 points above the resistance or OI drops sharply | entry: sell call OTM strike > resistance level | exit: close at expiry or if price > resistance+100 pts | stop: price > resistance+100 pts or OI change turns negative
- [known/yes] Sell a put option at the first OTM strike below the strongest put‑side OI level (support) when put OI quantity >100,000 contracts and daily OI change is positive for 2 consecutive days; exit if price falls below the support or at expiry; stop‑loss if price moves 100 points below the support or OI drops sharply | entry: sell put OTM strike < support level | exit: close at expiry or if price < support-100 pts | stop: price < support-100 pts or OI change turns negative
- [known/partly] Do NOT use Open Interest as a primary signal for option buying; trade ATM strikes based on other technical or fundamental signals and avoid overnight holding of bought options | entry: buy ATM call/put based on non‑OI signals | exit: as per chosen strategy | stop: standard risk management
- [new/yes] Use the daily 'Change in OI' metric: when a strike shows a net addition of >30,000 contracts over the day, treat that strike as a strengthening support (put) or resistance (call) and only enter an option‑sell trade after this confirmation | entry: enter sell trade after positive OI change threshold met | exit: close if OI change turns negative or price breaches level | stop: price breach of level
- [known/yes] Filter OI data to exclude ITM strikes; only consider ATM and OTM strikes when identifying support/resistance for option‑selling decisions | entry: apply filter before analysis | exit: n/a | stop: n/a
- [known/no] Use a visual OI bar platform (e.g., Sahi) that colors call OI red (resistance) and put OI blue (support) to instantly spot the strongest levels without reading raw numbers | entry: n/a | exit: n/a | stop: n/a
