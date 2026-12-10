# Auto test — saar (2026-12-10 19:52 UTC)

test_queue me waiting: 1404 | AI ne chhaante (specs): 1695 | is run me naye: 500 (test 81)

| nateeja | ginti |
|---|---|
| TEST NAHI HO SAKTA | 577 |
| FAIL | 291 |
| DATA: macro_cross | 248 |
| DATA: intraday | 238 |
| DATA: options | 202 |
| DATA: fundamentals | 98 |
| KAM DATA | 17 |
| WEAK | 15 |
| DATA: daily_price | 4 |
| PASS | 3 |
| ERROR | 2 |

PASS = sirf umeedwar: Claude jaanch -> forward/paper. WEAK = kuch ishara, pakka nahi. dohraav = pehle jaancha hua niyam dobara aaya.

## PASS / WEAK (edge ke kram me)

| rule | target | entry | hold | trades | net% | win% | edge% | t | robust | nateeja |
|---|---|---|---|---|---|---|---|---|---|---|
| AI-8EECAF | STOCKS long | `(rsi(2) < 10) & (close > sma(close, 200))` | 5 | 1097 | 0.197 | 63.719 | 0.325 | 5.691 | 1.0 | PASS |
| AI-1672A0 | STOCKS short | `((close < sma(close, 20)) & (sma(close, 20) < prev(sma(close, 20), 5))` | 10 | 599 | -1.021 | 39.733 | 0.316 | 4.158 | 0.833 | WEAK |
| AI-695C4B | STOCKS long | `(rsi(5) < 30)` | 10 | 606 | 0.255 | 62.541 | 0.169 | 3.551 | 1.0 | WEAK |
| AI-A80B4F | STOCKS long | `(close>46.5)` | 10 | 606 | 0.631 | 59.901 | 0.342 | 3.458 | 1.0 | PASS |
| FC-CBE54C | STOCKS long | `(close > sma(close, 50))` | 60 | 101 | 3.838 | 57.426 | 1.334 | 3.142 | 1.0 | PASS |
| AI-BE9CB6 | STOCKS short | `(high > hh(20)) & (close < hhc(20))` | 10 | 595 | -0.887 | 40.84 | 0.403 | 2.967 | 1.0 | WEAK |
| AI-E7E7BD | STOCKS short | `crossdown(ema(close,50), ema(close,200))` | 60 | 95 | -3.491 | 38.947 | 3.853 | 2.623 | 0.6 | WEAK |
| AI-47E1BB | STOCKS long | `((close - (sma(close, 20) - (2 * atr(20)))) / ((sma(close, 20) + (2 * ` | 10 | 589 | 0.964 | 54.839 | 0.413 | 2.16 | 0.8 | WEAK |
| AI-1C379D | FUND long | `(pb < 1.5) & (mcap_rank > 100)` | 12 | 41 | 2.335 | 56.098 | 0.552 | 1.957 | 1.0 | WEAK |
| AI-A2B579 | FUND avoid | `(rev_g > 10)` | 12 | 32 | 0.928 | 53.125 | 0.928 | 1.913 | 1.0 | WEAK |
| AI-265529 | STOCKS short | `(rsi(5) > 65) & (high > prev(high, 1)) & (close < prev(close, 1))` | 10 | 598 | -0.729 | 42.642 | 0.32 | 1.901 | 0.5 | WEAK |
| AI-02912F | STOCKS long | `(close > hhc(100))` | 60 | 97 | 7.944 | 64.948 | 2.217 | 1.842 | 1.0 | WEAK |
| AI-CC4A9E | STOCKS long | `(close > sma(close, 200)) & (rsi(5) < 30) & (rsi(5) < prev(rsi(5), 1))` | 60 | 95 | 1.165 | 70.526 | 0.662 | 1.826 | 0.455 | WEAK |
| AI-F8F5DA | FUND long | `(opm>60)` | 12 | 41 | 2.589 | 58.537 | 0.806 | 1.82 | 0.75 | WEAK |
| AI-AE84E7 | FUND avoid | `(inv_g > (2 * rev_g))` | 12 | 29 | 0.293 | 72.414 | 0.293 | 1.793 | 1.0 | WEAK |
| FC-9FCA5E | STOCKS long | `((close / sma(close, 200)) < 0.7) & (rsi(14) < 30)` | 60 | 82 | 6.334 | 56.098 | 4.568 | 1.708 | 0.778 | WEAK |
| AI-60070B | FUND avoid | `(rec_g < 20)` | 12 | 38 | 0.77 | 50.0 | 0.77 | 1.653 | 1.0 | WEAK |
| FC-B8EC7C | STOCKS short | `(sma(close, 50) < sma(close, 200)) & (close < prev(low, 1))` | 30 | 192 | -3.187 | 43.75 | 0.679 | 1.507 | 0.833 | WEAK |
