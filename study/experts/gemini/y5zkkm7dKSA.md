# IV Suite on DEXT T3 Walkthrough by Dhan
स्रोत: Dhan (YouTube) · https://www.youtube.com/watch?v=y5zkkm7dKSA · Gemini ने पढ़ा 2026-12-22 19:59 UTC

## Point-by-point
- Dhan platform ke DEXT T3 par IV Suite launch kiya gaya hai jo options traders ke liye Implied Volatility (IV) aur volatility metrics analyze karne me madad karta hai.
- SEBI report (August 2026) ke anusar FY26 me 88% individual F&O traders ko losses hue aur 93% traders sirf options me trade karte hain.
- IV (Implied Volatility) option premium ka ek important component hai. Result ya event se pehle IV badhta hai aur event ke baad sharp collapse karta hai jise 'IV crush' kehte hain.
- DEXT T3 ke widgets section me IV Suite ke andar 9 tabs available hain: IV Chart, Smile, IV Term Structure, IV Table, Volatility Cone, 3D Surface, Expected Move, SD Zones, aur Compare.
- Top metrics strip par 6 values milti hain: IV30 (agle 30 din ki expected implied volatility), IVR (Implied Volatility Rank - past 1 saal ki range me current IV ka comparison), IVP (Implied Volatility Percentile), HV20 (Historical Volatility for 20 trading days / Realized Volatility), HV60 (Historical Volatility for 60 trading days), aur VRP (Volatility Risk Premium = IV30 - HV20).
- IV30 jab increase ho toh options general me mehnge hote hain; jab decrease ho toh options cheap hote hain.
- IVR past 1 saal ke high-low range ke comparison me current IV batata hai, lekin single extreme IV spike se distorts ho sakta hai.
- IVP (Implied Volatility Percentile) batata hai ki kitne percent past days me IV current level se niche thi; ye extreme spikes se kam affect hota hai, isliye IVP ko IVR se zyada importance deni chahiye.
- VRP (Volatility Risk Premium) = IV30 - HV20. Positive VRP ka matlab IV > HV hai jo option sellers ke liye favorable hai; Negative VRP ka matlab IV < HV hai jo option buyers ke liye favorable hai.
- IV Chart tab me purple line IV represent karti hai aur candles price movement dikhati hain. Normal condition me market upar jaane par IV decrease hota hai aur market niche aane par IV increase hota hai (panic ki wajah se). Lekin kabhi-kabhi IV aur market dono upar ya dono niche ja sakte hain.
- Volatility Cone tab me shaded area historical volatility ka distribution dikhata hai aur orange dots different expiries ke current IV represent karte hain. Dots cone ke niche hon toh IV low/cheap hai; cone ke upar hon toh IV high/expensive hai.
- Smile tab me IV vs Strike Price plot hota hai. Reverse skew ka matlab put options ki IV call options se zyada hoti hai (Nifty me normal pattern). 25 Delta Risk Reversal (RR) aur 25 Delta Butterfly (BF) metrics bhi available hain.
- IV Table tab me grid format me multiple expiries aur strikes ka IV data milta hai, jisme Moneyness vs ATM aur 'Verses ATM' color coding (red = overpriced strike) check kar sakte hain.
- IV Term Structure tab me different expiries ki IV ek line par dikhti hai. Contango (dur ki expiry ki IV paas ki expiry se zyada - normal/calm market), Backwardation (paas ki expiry ki IV dur ki expiry se zyada - event/uncertainty fear), aur Flat patterns hote hain.
- 3D Surface tab me different strikes aur expiries ki IV ko 3D landscape me show kiya jata hai jisse unexpected spikes identify kiye ja sakte hain.
- Expected Move tab me 1-sigma, 2-sigma, aur straddle ke through market ki expected range calculate hoti hai jisse 1-sigma (68% probability) aur 2-sigma (95% probability) ranges milti hain.

## Niyam
- [new/yes] Jab IVP high ho aur VRP positive ho, tab option selling strategies (jaise credit spreads) evaluate karein. | entry: Option selling via credit spread | exit: Target or volatility normalization | stop: Defined risk spread structure
- [new/yes] Jab IVP low ho aur VRP negative ho, tab option buying opportunities (jaise debit spreads) consider karein. | entry: Option buying via debit spread | exit: Target or volatility spike | stop: Defined risk spread structure
- [new/yes] Volatility Cone me agar current expiry ka IV dot cone ke lower portion me ho, toh options relatively cheap maane jaate hain. | entry: Option buying or long volatility strategies | exit: Cone mean reversion | stop: Defined risk
- [new/yes] Volatility Cone me agar current expiry ka IV dot cone ke upper portion me ho, toh options relatively expensive maane jaate hain aur hedged selling consider ki ja sakti hai. | entry: Hedged option selling / credit spreads | exit: Cone mean reversion | stop: Defined risk
- [new/yes] IV Term Structure me Backwardation hone par (paas ki expiry ki IV dur ki expiry se zyada) short-term event/uncertainty ka darr hota hai, isliye near-expiry option buying se bachein. | entry: Avoid naked option buying in near expiry | exit: Structure normalization | stop: N/A
