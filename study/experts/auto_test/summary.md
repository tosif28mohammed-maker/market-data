# Auto test — saar (2026-12-11 08:51 UTC)

test_queue me waiting: 1494 | AI ne chhaante (specs): 2178 | is run me naye: 483 (test 109)

| nateeja | ginti |
|---|---|
| TEST NAHI HO SAKTA | 747 |
| FAIL | 407 |
| DATA: macro_cross | 315 |
| DATA: intraday | 298 |
| DATA: options | 270 |
| DATA: fundamentals | 66 |
| WEAK | 29 |
| KAM DATA | 26 |
| PASS | 11 |
| DATA: daily_price | 5 |
| ERROR | 4 |

PASS = sirf umeedwar: Claude jaanch -> forward/paper. WEAK = kuch ishara, pakka nahi. dohraav = pehle jaancha hua niyam dobara aaya.

## PASS / WEAK (edge ke kram me)

| rule | target | entry | hold | trades | net% | win% | edge% | t | robust | nateeja |
|---|---|---|---|---|---|---|---|---|---|---|
| FC-EC14C9 | STOCKS long | `(close <= (hh(20) - 0.618 * (hh(20) - ll(20))))` | 15 | 403 | 0.273 | 51.613 | 0.196 | 5.924 | 1.0 | WEAK |
| AI-8EECAF | STOCKS long | `(rsi(2) < 10) & (close > sma(close, 200))` | 5 | 1097 | 0.197 | 63.719 | 0.325 | 5.691 | 1.0 | PASS |
| AI-FD5ABF | STOCKS long | `((dow == 0) & (close < prev(close, 1)) & (prev(close, 1) < prev(close,` | 10 | 528 | 0.219 | 61.742 | 0.158 | 5.104 | 1.0 | WEAK |
| AI-14EC85 | STOCKS long | `(close > sma(close, 200)) & (rsi(2) < 10)` | 10 | 556 | 0.392 | 65.108 | 0.426 | 4.468 | 1.0 | PASS |
| AI-1672A0 | STOCKS short | `((close < sma(close, 20)) & (sma(close, 20) < prev(sma(close, 20), 5))` | 10 | 599 | -1.021 | 39.733 | 0.316 | 4.158 | 0.833 | WEAK |
| AI-7C920F | STOCKS long | `(close > sma(close, 200)) & (rsi(2) < 5)` | 10 | 545 | 0.254 | 63.119 | 0.451 | 4.108 | 1.0 | PASS |
| AI-45889F | STOCKS long | `(close < ll(5))` | 10 | 605 | 0.284 | 60.0 | 0.252 | 4.06 | 1.0 | WEAK |
| AI-6AD283 | STOCKS long | `((close > sma(close, 200)) & (rsi(2) < 10))` | 10 | 556 | 0.193 | 63.669 | 0.307 | 3.771 | 1.0 | PASS |
| AI-695C4B | STOCKS long | `(rsi(5) < 30)` | 10 | 606 | 0.255 | 62.541 | 0.169 | 3.551 | 1.0 | WEAK |
| AI-1BEB63 | STOCKS long | `(prev(close, 3) < prev(close, 4)) & (rsi(2) < 20)` | 10 | 604 | 1.168 | 60.762 | 0.284 | 3.478 | 0.625 | WEAK |
| AI-A80B4F | STOCKS long | `(close>46.5)` | 10 | 606 | 0.631 | 59.901 | 0.342 | 3.458 | 1.0 | PASS |
| AI-287E85 | STOCKS long | `(close > 1.03 * sma(close, 200))` | 60 | 98 | 6.959 | 62.245 | 2.421 | 3.369 | 0.8 | PASS |
| FC-CBE54C | STOCKS long | `(close > sma(close, 50))` | 60 | 101 | 3.838 | 57.426 | 1.334 | 3.142 | 1.0 | PASS |
| AI-BE9CB6 | STOCKS short | `(high > hh(20)) & (close < hhc(20))` | 10 | 595 | -0.887 | 40.84 | 0.403 | 2.967 | 1.0 | WEAK |
| AI-EF5A6A | STOCKS long | `(close > sma(close, 200))` | 60 | 98 | 6.566 | 67.347 | 1.885 | 2.943 | 1.0 | PASS |
| AI-4F3573 | STOCKS short | `((close < sma(close, 200)) & (prev(rsi(2), 1) > 95) & (rsi(2) < 95))` | 10 | 507 | -0.422 | 58.383 | 0.413 | 2.802 | 0.75 | WEAK |
| AI-E1B118 | STOCKS long | `(close > sma(close,200))` | 20 | 291 | 1.968 | 61.512 | 0.459 | 2.653 | 1.0 | PASS |
| AI-E7E7BD | STOCKS short | `crossdown(ema(close,50), ema(close,200))` | 60 | 95 | -3.491 | 38.947 | 3.853 | 2.623 | 0.6 | WEAK |
| AI-B1B7C3 | FUND long | `(pb >= 1.5) & (pb <= 1.8)` | 12 | 41 | 2.304 | 58.537 | 0.522 | 2.591 | 0.5 | WEAK |
| AI-B92622 | STOCKS long | `(dom_last == 1) & (close > sma(close, 200))` | 30 | 138 | 3.681 | 64.493 | 0.847 | 2.495 | 0.25 | WEAK |
| FC-84CE59 | STOCKS long | `(close>sma(close,21))` | 10 | 603 | 0.349 | 51.078 | 0.174 | 2.48 | 1.0 | WEAK |
| FC-BAA911 | STOCKS long | `(ret(40) > 15) & (ret(40) < 20)` | 60 | 99 | 7.619 | 65.657 | 1.26 | 2.342 | 0.667 | PASS |
| FC-92D03D | STOCKS long | `(close <= ll(20))` | 30 | 201 | 1.557 | 51.244 | 0.737 | 2.197 | 0.75 | PASS |
| FC-010649 | STOCKS short | `crossdown(close, sma(close, 20))` | 20 | 302 | -0.971 | 45.364 | 0.312 | 2.166 | 0.75 | WEAK |
| AI-47E1BB | STOCKS long | `((close - (sma(close, 20) - (2 * atr(20)))) / ((sma(close, 20) + (2 * ` | 10 | 589 | 0.964 | 54.839 | 0.413 | 2.16 | 0.8 | WEAK |
| AI-1C379D | FUND long | `(pb < 1.5) & (mcap_rank > 100)` | 12 | 41 | 2.335 | 56.098 | 0.552 | 1.957 | 1.0 | WEAK |
| AI-A2B579 | FUND avoid | `(rev_g > 10)` | 12 | 32 | 0.928 | 53.125 | 0.928 | 1.913 | 1.0 | WEAK |
| FC-CD3C43 | NIFTY long | `(ret(252) < 0) & (dom == 1)` | 252 | 23 | 6.347 | 82.609 | 4.05 | 1.911 | 0.667 | WEAK |
| AI-265529 | STOCKS short | `(rsi(5) > 65) & (high > prev(high, 1)) & (close < prev(close, 1))` | 10 | 598 | -0.729 | 42.642 | 0.32 | 1.901 | 0.5 | WEAK |
| FC-F79650 | FUND long | `(np_g >= 10) & (np_g <= 12) & (pe > 0) & (pe < 25)` | 12 | 23 | 3.024 | 73.913 | 1.263 | 1.871 | 0.6 | WEAK |
| AI-02912F | STOCKS long | `(close > hhc(100))` | 60 | 97 | 7.944 | 64.948 | 2.217 | 1.842 | 1.0 | WEAK |
| AI-CC4A9E | STOCKS long | `(close > sma(close, 200)) & (rsi(5) < 30) & (rsi(5) < prev(rsi(5), 1))` | 60 | 95 | 1.165 | 70.526 | 0.662 | 1.826 | 0.455 | WEAK |
| AI-F8F5DA | FUND long | `(opm>60)` | 12 | 41 | 2.589 | 58.537 | 0.806 | 1.82 | 0.75 | WEAK |
| AI-E86DBE | STOCKS long | `( (close >= 0.9 * hh(252)) & (nifty > ema(nifty, 100)) )` | 30 | 115 | 3.63 | 71.304 | 0.826 | 1.811 | 0.5 | WEAK |
| AI-AE84E7 | FUND avoid | `(inv_g > (2 * rev_g))` | 12 | 29 | 0.293 | 72.414 | 0.293 | 1.793 | 1.0 | WEAK |
| FC-9FCA5E | STOCKS long | `((close / sma(close, 200)) < 0.7) & (rsi(14) < 30)` | 60 | 82 | 6.334 | 56.098 | 4.568 | 1.708 | 0.778 | WEAK |
| AI-ACBF20 | STOCKS long | `((close > ema(close, 200)) & (crossup(rsi(14), ema(rsi(14), 9))) & (em` | 60 | 98 | 6.807 | 68.367 | 1.376 | 1.692 | 0.667 | WEAK |
| AI-60070B | FUND avoid | `(rec_g < 20)` | 12 | 38 | 0.77 | 50.0 | 0.77 | 1.653 | 1.0 | WEAK |
| FC-B8EC7C | STOCKS short | `(sma(close, 50) < sma(close, 200)) & (close < prev(low, 1))` | 30 | 192 | -3.187 | 43.75 | 0.679 | 1.507 | 0.833 | WEAK |
| AI-7E26C3 | NIFTY long | `((close > sma(close,200)) & (rsi(2) < 10))` | 5 | 164 | 0.247 | 66.463 | 0.198 | 1.507 | 0.667 | WEAK |
