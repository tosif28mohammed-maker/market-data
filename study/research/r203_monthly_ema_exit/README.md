# r203 — Monthly 20EMA two-step exit बनाम simple close exit (test_queue, u500 2004-26, 4104 सौदे)
Entry: महीने का close 20-month EMA के ऊपर (ताज़ा), turnover ≥₹5 cr. Exit A: पहला monthly close EMA के नीचे. Exit B (two-step): close नीचे (alert) + बाद में alert-महीने का low टूटे.
| | avg % | median % | जीत % | महीने | excess vs EW |
|---|---|---|---|---|---|
| A simple | 20.8 | −5.9 | 31 | 8.4 | −3.1 |
| B two-step | 34.3 | −7.1 | 37 | 13.0 | −3.6 |
B सिर्फ़ 34% सौदों में A से बेहतर; median और excess दोनों बुरे; बड़ा avg सिर्फ़ लंबा रुकने (तेज़ी में) से. तीनों दौर में excess लगभग बराबर/बुरा (2021-26 B +3.3 बनाम +0.7 अकेला अपवाद).
**बेकार** (two-step से कोई टिकाऊ फ़ायदा नहीं). Note: EW benchmark survivorship वाला (excess कम दिखता).
