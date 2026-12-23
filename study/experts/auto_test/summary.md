# Auto test — saar (2026-12-23 02:27 UTC)

test_queue me waiting: 5662 | AI ne chhaante (specs): 6481 | is run me naye: 210 (test 59)

| nateeja | ginti |
|---|---|
| TEST NAHI HO SAKTA | 2704 |
| DATA: macro_cross | 1093 |
| FAIL | 962 |
| DATA: intraday | 770 |
| DATA: options | 548 |
| KAM DATA | 118 |
| WEAK | 65 |
| DATA: fundamentals | 45 |
| PASS | 23 |
| ERROR | 16 |
| DATA: daily_price | 8 |

PASS = sirf umeedwar: Claude jaanch -> forward/paper. WEAK = kuch ishara, pakka nahi. dohraav = pehle jaancha hua niyam dobara aaya.

## PASS / WEAK (edge ke kram me)

| rule | target | entry | hold | trades | net% | win% | edge% | t | robust | nateeja |
|---|---|---|---|---|---|---|---|---|---|---|
| FC-880746 | STOCKS short | `(close < 0.985*((high + low + close)/3))` | 1 | 6043 | 0.303 | 58.117 | 0.359 | 31.017 | 0.6 | PASS |
| FC-EC14C9 | STOCKS long | `(close <= (hh(20) - 0.618 * (hh(20) - ll(20))))` | 15 | 403 | 0.273 | 51.613 | 0.196 | 5.924 | 1.0 | WEAK |
| AI-8EECAF | STOCKS long | `(rsi(2) < 10) & (close > sma(close, 200))` | 5 | 1097 | 0.197 | 63.719 | 0.325 | 5.691 | 1.0 | PASS |
| AI-29782A | STOCKS long | `(rsi(3) < 22) & (ema(close, 100) > prev(ema(close, 100), 5))` | 10 | 595 | 0.383 | 63.025 | 0.41 | 5.236 | 1.0 | PASS |
| AI-FD5ABF | STOCKS long | `((dow == 0) & (close < prev(close, 1)) & (prev(close, 1) < prev(close,` | 10 | 528 | 0.219 | 61.742 | 0.158 | 5.104 | 1.0 | WEAK |
| AI-2C588A | STOCKS long | `(close <= 44.5)` | 10 | 606 | 1.179 | 58.911 | 0.813 | 4.828 | 1.0 | PASS |
| AI-3CF4B7 | STOCKS long | `(close <= 40)` | 10 | 607 | 1.22 | 58.649 | 0.358 | 4.718 | 1.0 | PASS |
| AI-42661A | STOCKS long | `(close < sma(close,8)) & (sma(close,8) > sma(close,25))` | 10 | 602 | 0.127 | 63.455 | 0.207 | 4.598 | 1.0 | WEAK |
| AI-14EC85 | STOCKS long | `(close > sma(close, 200)) & (rsi(2) < 10)` | 10 | 556 | 0.392 | 65.108 | 0.426 | 4.468 | 1.0 | PASS |
| AI-1672A0 | STOCKS short | `((close < sma(close, 20)) & (sma(close, 20) < prev(sma(close, 20), 5))` | 10 | 599 | -1.021 | 39.733 | 0.316 | 4.158 | 0.833 | WEAK |
| AI-7C920F | STOCKS long | `(close > sma(close, 200)) & (rsi(2) < 5)` | 10 | 545 | 0.254 | 63.119 | 0.451 | 4.108 | 1.0 | PASS |
| AI-45889F | STOCKS long | `(close < ll(5))` | 10 | 605 | 0.284 | 60.0 | 0.252 | 4.06 | 1.0 | WEAK |
| AI-6AD283 | STOCKS long | `((close > sma(close, 200)) & (rsi(2) < 10))` | 10 | 556 | 0.193 | 63.669 | 0.307 | 3.771 | 1.0 | PASS |
| AI-0585CE | STOCKS long | `crossdown(rsi(2),10)` | 10 | 607 | 0.36 | 61.285 | 0.258 | 3.764 | 1.0 | WEAK |
| AI-9C84D2 | STOCKS long | `(close > sma(close, 200)) & (rsi(5) < 30) & (rsi(5) < prev(rsi(5), 1))` | 10 | 543 | 0.415 | 65.378 | 0.46 | 3.742 | 1.0 | PASS |
| FC-918272 | STOCKS short | `(rsi(14) >= 30) & (close < 0.95*hhc(20))` | 10 | 605 | -0.947 | 41.653 | 0.153 | 3.716 | 0.9 | WEAK |
| AI-695C4B | STOCKS long | `(rsi(5) < 30)` | 10 | 606 | 0.255 | 62.541 | 0.169 | 3.551 | 1.0 | WEAK |
| AI-1BEB63 | STOCKS long | `(prev(close, 3) < prev(close, 4)) & (rsi(2) < 20)` | 10 | 604 | 1.168 | 60.762 | 0.284 | 3.478 | 0.625 | WEAK |
| AI-6FDEA5 | FUND long | `(roe >= 20) & (roe <= 21) & (np_g > 30)` | 12 | 29 | 1.659 | 75.862 | 1.07 | 3.473 | 0.375 | WEAK |
| AI-A80B4F | STOCKS long | `(close>46.5)` | 10 | 606 | 0.631 | 59.901 | 0.342 | 3.458 | 1.0 | PASS |
| AI-3C2CB9 | STOCKS long | `(close > sma(close,50))` | 60 | 101 | 3.771 | 52.475 | 1.481 | 3.451 | 1.0 | PASS |
| AI-287E85 | STOCKS long | `(close > 1.03 * sma(close, 200))` | 60 | 98 | 6.959 | 62.245 | 2.421 | 3.369 | 0.8 | PASS |
| FC-2AE4BD | STOCKS long | `(close > hh(15)) & (prev(close,15) >= 2*prev(llc(40),15)) & (ll(15) >=` | 10 | 243 | 3.877 | 52.263 | 3.076 | 3.216 | 1.0 | WEAK |
| FC-CBE54C | STOCKS long | `(close > sma(close, 50))` | 60 | 101 | 3.838 | 57.426 | 1.334 | 3.142 | 1.0 | PASS |
| AI-5CF859 | STOCKS long | `low <= (ema(close,20) * 0.97)` | 10 | 606 | -0.155 | 55.776 | 0.192 | 2.997 | 1.0 | WEAK |
| FC-444292 | STOCKS long | `(dow == 4) & (close > sma(close,200)) & (sma(close,200) > prev(sma(clo` | 60 | 92 | 6.747 | 64.13 | 1.99 | 2.978 | 0.818 | PASS |
| AI-BE9CB6 | STOCKS short | `(high > hh(20)) & (close < hhc(20))` | 10 | 595 | -0.887 | 40.84 | 0.403 | 2.967 | 1.0 | WEAK |
| AI-EF5A6A | STOCKS long | `(close > sma(close, 200))` | 60 | 98 | 6.566 | 67.347 | 1.885 | 2.943 | 1.0 | PASS |
| AI-5A0296 | STOCKS long | `(close > sma(close,200)) & (rsi(2) < 10)` | 10 | 556 | 0.392 | 65.108 | 0.285 | 2.806 | 1.0 | WEAK |
| AI-4F3573 | STOCKS short | `((close < sma(close, 200)) & (prev(rsi(2), 1) > 95) & (rsi(2) < 95))` | 10 | 507 | -0.422 | 58.383 | 0.413 | 2.802 | 0.75 | WEAK |
| AI-8A1699 | STOCKS long | `(close < prev(close, 1)) & (close > sma(close, 200))` | 250 | 98 | 3.584 | 61.224 | 1.352 | 2.72 | 0.75 | PASS |
| AI-E1B118 | STOCKS long | `(close > sma(close,200))` | 20 | 291 | 1.968 | 61.512 | 0.459 | 2.653 | 1.0 | PASS |
| FC-5B7BDB | STOCKS long | `(close < prev(close,1)) & (prev(close,1) < prev(close,2)) & (prev(clos` | 10 | 582 | 1.287 | 56.529 | 0.546 | 2.631 | 0.5 | WEAK |
| AI-E7E7BD | STOCKS short | `crossdown(ema(close,50), ema(close,200))` | 60 | 95 | -3.491 | 38.947 | 3.853 | 2.623 | 0.6 | WEAK |
| AI-B1B7C3 | FUND long | `(pb >= 1.5) & (pb <= 1.8)` | 12 | 41 | 2.304 | 58.537 | 0.522 | 2.591 | 0.5 | WEAK |
| AI-B92622 | STOCKS long | `(dom_last == 1) & (close > sma(close, 200))` | 30 | 138 | 3.681 | 64.493 | 0.847 | 2.495 | 0.25 | WEAK |
| FC-81C27C | NIFTY long | `(close < 0.90*hhc(250)) & (prev(close,1) >= 0.90*prev(hhc(250),1))` | 60 | 24 | 5.555 | 83.333 | 3.246 | 2.49 | 0.556 | WEAK |
| FC-6BB0A7 | NIFTY long | `crossdown(close, 0.9*hhc(250))` | 60 | 24 | 5.555 | 83.333 | 3.246 | 2.49 | 0.4 | WEAK |
| FC-84CE59 | STOCKS long | `(close>sma(close,21))` | 10 | 603 | 0.349 | 51.078 | 0.174 | 2.48 | 1.0 | WEAK |
| AI-547C3F | STOCKS long | `ema(close, 200) > sma(close, 200)` | 10 | 586 | 1.095 | 60.068 | 0.174 | 2.443 | 0.667 | WEAK |
