# 050: The work of Nelson Freeburg and what we can learn about model development
स्रोत: transcript: Better System Trader · https://www.youtube.com/watch?v=_Q8_ApqWvU0 · Gemini ने पढ़ा 2026-12-27 21:23 UTC

## Point-by-point
- Nelson Freeburg ke Russell Growth versus Value model me Russell 2000 Growth aur Russell 2000 Value ka 5, 15, 25 aur 35 अवधि ka back-look rate of change (ROC) average nikala jata hai.
- Russell Growth vs Value model me entry tab hoti hai jab Growth ka ROC, Value ke ROC se upar do lagataar periods ke liye cross karke close de.
- Russell Growth vs Value model me market me long rehne ke liye do aur filters hain: OEX ko SPX se divide karne par value apne 50-period simple moving average (SMA) se upar honi chahiye, aur Nasdaq ko SPX se divide karne par value apne 50-day SMA se upar honi chahiye.
- Russell Growth vs Value model me cash me jaane (exit) ke liye shart yeh hai ki teeno conditions (Growth/Value ROC cross aur dono relative strength filters) negative ho jayein.
- Trend following systems jo samay ke sath 15% return dete hain, unme kam se kam 50% ka drawdown hota hai.
- Voting system approach ke tahat agar kisi model me 6 alag-alag ghatak (components) hain aur usme se 4 'green' (sकारात्मक) hain, toh model long position le leta hai.

## Niyam
- [new/yes] Russell Growth vs Value relative strength timing model: Enter long when Russell Growth ROC (averaged over 5, 15, 25, 35 periods) crosses above Value ROC for 2 periods, and OEX/SPX > 50 SMA and Nasdaq/SPX > 50 SMA. | entry: Russell 2000 Growth ROC average crosses above Value ROC average for 2 consecutive periods, with OEX/SPX > 50 SMA and Nasdaq/SPX > 50 SMA | exit: All three conditions turn negative / breach below their respective moving averages / conditions fail | stop: Number not given
- [new/yes] Voting system model entry: Take a long position when a majority (e.g. 4 out of 6) of independent sentiment, monetary, or breadth components turn positive (green). | entry: At least 4 out of 6 model components or voting filters turn positive | exit: When majority components turn negative | stop: Number not given
