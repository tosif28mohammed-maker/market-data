# Auto test — saar (2026-12-17 20:12 UTC)

test_queue me waiting: 3302 | AI ne chhaante (specs): 4113 | is run me naye: 112 (test 10)

| nateeja | ginti |
|---|---|
| TEST NAHI HO SAKTA | 1820 |
| DATA: macro_cross | 758 |
| FAIL | 639 |
| DATA: intraday | 403 |
| DATA: options | 320 |
| KAM DATA | 82 |
| WEAK | 37 |
| DATA: fundamentals | 20 |
| PASS | 16 |
| ERROR | 10 |
| DATA: daily_price | 8 |

PASS = sirf umeedwar: Claude jaanch -> forward/paper. WEAK = kuch ishara, pakka nahi. dohraav = pehle jaancha hua niyam dobara aaya.

## PASS / WEAK (edge ke kram me)

| rule | target | entry | hold | trades | net% | win% | edge% | t | robust | nateeja |
|---|---|---|---|---|---|---|---|---|---|---|
| FC-EC14C9 | STOCKS long | `(close <= (hh(20) - 0.618 * (hh(20) - ll(20))))` | 15 | 403 | 0.273 | 51.613 | 0.196 | 5.924 | 1.0 | WEAK |
| AI-8EECAF | STOCKS long | `(rsi(2) < 10) & (close > sma(close, 200))` | 5 | 1097 | 0.197 | 63.719 | 0.325 | 5.691 | 1.0 | PASS |
| AI-29782A | STOCKS long | `(rsi(3) < 22) & (ema(close, 100) > prev(ema(close, 100), 5))` | 10 | 595 | 0.383 | 63.025 | 0.41 | 5.236 | 1.0 | PASS |
| AI-FD5ABF | STOCKS long | `((dow == 0) & (close < prev(close, 1)) & (prev(close, 1) < prev(close,` | 10 | 528 | 0.219 | 61.742 | 0.158 | 5.104 | 1.0 | WEAK |
| AI-2C588A | STOCKS long | `(close <= 44.5)` | 10 | 606 | 1.179 | 58.911 | 0.813 | 4.828 | 1.0 | PASS |
| AI-14EC85 | STOCKS long | `(close > sma(close, 200)) & (rsi(2) < 10)` | 10 | 556 | 0.392 | 65.108 | 0.426 | 4.468 | 1.0 | PASS |
| AI-1672A0 | STOCKS short | `((close < sma(close, 20)) & (sma(close, 20) < prev(sma(close, 20), 5))` | 10 | 599 | -1.021 | 39.733 | 0.316 | 4.158 | 0.833 | WEAK |
| AI-7C920F | STOCKS long | `(close > sma(close, 200)) & (rsi(2) < 5)` | 10 | 545 | 0.254 | 63.119 | 0.451 | 4.108 | 1.0 | PASS |
| AI-45889F | STOCKS long | `(close < ll(5))` | 10 | 605 | 0.284 | 60.0 | 0.252 | 4.06 | 1.0 | WEAK |
| AI-6AD283 | STOCKS long | `((close > sma(close, 200)) & (rsi(2) < 10))` | 10 | 556 | 0.193 | 63.669 | 0.307 | 3.771 | 1.0 | PASS |
| AI-9C84D2 | STOCKS long | `(close > sma(close, 200)) & (rsi(5) < 30) & (rsi(5) < prev(rsi(5), 1))` | 10 | 543 | 0.415 | 65.378 | 0.46 | 3.742 | 1.0 | PASS |
| AI-695C4B | STOCKS long | `(rsi(5) < 30)` | 10 | 606 | 0.255 | 62.541 | 0.169 | 3.551 | 1.0 | WEAK |
| AI-1BEB63 | STOCKS long | `(prev(close, 3) < prev(close, 4)) & (rsi(2) < 20)` | 10 | 604 | 1.168 | 60.762 | 0.284 | 3.478 | 0.625 | WEAK |
| AI-6FDEA5 | FUND long | `(roe >= 20) & (roe <= 21) & (np_g > 30)` | 12 | 29 | 1.659 | 75.862 | 1.07 | 3.473 | 0.375 | WEAK |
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
| AI-547C3F | STOCKS long | `ema(close, 200) > sma(close, 200)` | 10 | 586 | 1.095 | 60.068 | 0.174 | 2.443 | 0.667 | WEAK |
| AI-BAE6E1 | STOCKS long | `(close > ema(close, 21)) & (close > hh(20))` | 60 | 100 | 8.624 | 63.0 | 1.846 | 2.37 | 1.0 | PASS |
| FC-BAA911 | STOCKS long | `(ret(40) > 15) & (ret(40) < 20)` | 60 | 99 | 7.619 | 65.657 | 1.26 | 2.342 | 0.667 | PASS |
| FC-92D03D | STOCKS long | `(close <= ll(20))` | 30 | 201 | 1.557 | 51.244 | 0.737 | 2.197 | 0.75 | PASS |
| FC-010649 | STOCKS short | `crossdown(close, sma(close, 20))` | 20 | 302 | -0.971 | 45.364 | 0.312 | 2.166 | 0.75 | WEAK |
| AI-47E1BB | STOCKS long | `((close - (sma(close, 20) - (2 * atr(20)))) / ((sma(close, 20) + (2 * ` | 10 | 589 | 0.964 | 54.839 | 0.413 | 2.16 | 0.8 | WEAK |
| AI-95FE85 | STOCKS long | `(close > sma(close,150)) & (close > sma(close,200)) & (sma(close,150) ` | 60 | 93 | 8.755 | 73.118 | 1.837 | 2.158 | 0.75 | PASS |
| AI-54A44B | STOCKS long | `(close > sma(close,200))` | 60 | 98 | 1.332 | 88.776 | 0.217 | 1.986 | 0.667 | WEAK |
| AI-1C379D | FUND long | `(pb < 1.5) & (mcap_rank > 100)` | 12 | 41 | 2.335 | 56.098 | 0.552 | 1.957 | 1.0 | WEAK |
| AI-A2B579 | FUND avoid | `(rev_g > 10)` | 12 | 32 | 0.928 | 53.125 | 0.928 | 1.913 | 1.0 | WEAK |
| FC-CD3C43 | NIFTY long | `(ret(252) < 0) & (dom == 1)` | 252 | 23 | 6.347 | 82.609 | 4.05 | 1.911 | 0.667 | WEAK |
| AI-265529 | STOCKS short | `(rsi(5) > 65) & (high > prev(high, 1)) & (close < prev(close, 1))` | 10 | 598 | -0.729 | 42.642 | 0.32 | 1.901 | 0.5 | WEAK |
| FC-F79650 | FUND long | `(np_g >= 10) & (np_g <= 12) & (pe > 0) & (pe < 25)` | 12 | 23 | 3.024 | 73.913 | 1.263 | 1.871 | 0.6 | WEAK |
| AI-02912F | STOCKS long | `(close > hhc(100))` | 60 | 97 | 7.944 | 64.948 | 2.217 | 1.842 | 1.0 | WEAK |
| AI-CC4A9E | STOCKS long | `(close > sma(close, 200)) & (rsi(5) < 30) & (rsi(5) < prev(rsi(5), 1))` | 60 | 95 | 1.165 | 70.526 | 0.662 | 1.826 | 0.455 | WEAK |
