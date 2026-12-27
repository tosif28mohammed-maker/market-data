# Managing Iron Condor Using Butterfly Spreads
स्रोत: transcript: NiftyBN - Nifty BN Channel · https://www.youtube.com/watch?v=0ECJ3SPn9ms · Gemini ने पढ़ा 2026-12-27 22:33 UTC

## Point-by-point
- Iron condor adjustment using butterfly spreads when market moves towards one side and breaches short strikes.
- Identifying the breach side: if underlying price rises towards the call side, the call side becomes the breached side, and vice versa for the put side.
- Execution example for put side breach: Original Iron Condor has short puts, and when market moves down close to or below the short put, execute a Butterfly Spread to hedge negative gamma.
- Butterfly spread setup for put side: Buy 1 lower put, sell 2 middle puts (placed just above the short put strike of the original iron condor or near the prevailing market price), and buy 1 higher put, executed only when the put delta starts spiking (e.g., delta approaching higher values near expiry).
- Alternative adjustment using Christmas Tree Butterfly Spreads: Place the middle short strike options at the prevailing market price and adjust strike distances to create an asymmetric payoff profile.

## Niyam
- [new/yes] Iron condor me ek taraf market move hone par (jaise put side breach hone par), wahan negative gamma ko hedge karne ke liye Butterfly Spread lagayein: 1 lower put kharidein, 2 middle puts (jo original iron condor ke short put ke theek upar ya prevailing market price ke paas ho) bechein, aur 1 higher put kharidein. | entry: Jab original iron condor me spot price short strike (jaise put ya call) ke kareeb pahunch jaye aur delta tezi se badhe | exit: Expiry ya target profit par | stop: number nahi diya
- [new/partly] Iron condor ke adjustment ke liye Christmas Tree Butterfly Spread ka upyog karein jisme middle short strikes ko prevailing market price ke anusaar rakha jata hai aur strikes ke beech ki doori ko asymmetric banaya jata hai. | entry: Iron condor breach hone par Christmas Tree Butterfly execute karein | exit: number nahi diya | stop: number nahi diya
