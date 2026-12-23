# Auto test — saar (2026-12-23 12:01 UTC)

test_queue me waiting: 5690 | AI ne chhaante (specs): 6509 | is run me naye: 139 (test 110)

| nateeja | ginti |
|---|---|
| TEST NAHI HO SAKTA | 2742 |
| DATA: macro_cross | 1093 |
| FAIL | 1063 |
| DATA: intraday | 780 |
| DATA: options | 553 |
| KAM DATA | 126 |
| WEAK | 78 |
| PASS | 32 |
| ERROR | 16 |
| DATA: daily_price | 8 |

PASS = sirf umeedwar: Claude jaanch -> forward/paper. WEAK = kuch ishara, pakka nahi. dohraav = pehle jaancha hua niyam dobara aaya.

## PASS / WEAK (edge ke kram me)

| rule | target | entry | hold | trades | net% | win% | edge% | t | robust | nateeja |
|---|---|---|---|---|---|---|---|---|---|---|
| FC-880746 | STOCKS short | `(close < 0.985*((high + low + close)/3))` | 1 | 6043 | 0.303 | 58.117 | 0.359 | 31.017 | 0.6 | PASS |
| FC-1A3061 | STOCKS long | `(rsi(2) < 25)` | 10 | 608 | 0.289 | 63.322 | 0.258 | 7.215 | 1.0 | WEAK |
| FC-279FA9 | STOCKS long | `(rsi(2) < 10)` | 10 | 608 | 0.425 | 63.322 | 0.348 | 6.236 | 1.0 | PASS |
| FC-EC14C9 | STOCKS long | `(close <= (hh(20) - 0.618 * (hh(20) - ll(20))))` | 15 | 403 | 0.273 | 51.613 | 0.196 | 5.924 | 1.0 | WEAK |
| AI-8EECAF | STOCKS long | `(rsi(2) < 10) & (close > sma(close, 200))` | 5 | 1097 | 0.197 | 63.719 | 0.325 | 5.691 | 1.0 | PASS |
| AI-29782A | STOCKS long | `(rsi(3) < 22) & (ema(close, 100) > prev(ema(close, 100), 5))` | 10 | 595 | 0.383 | 63.025 | 0.41 | 5.236 | 1.0 | PASS |
| AI-FD5ABF | STOCKS long | `((dow == 0) & (close < prev(close, 1)) & (prev(close, 1) < prev(close,` | 10 | 528 | 0.219 | 61.742 | 0.158 | 5.104 | 1.0 | WEAK |
| AI-2C588A | STOCKS long | `(close <= 44.5)` | 10 | 606 | 1.179 | 58.911 | 0.813 | 4.828 | 1.0 | PASS |
| AI-3CF4B7 | STOCKS long | `(close <= 40)` | 10 | 607 | 1.22 | 58.649 | 0.358 | 4.718 | 1.0 | PASS |
| AI-42661A | STOCKS long | `(close < sma(close,8)) & (sma(close,8) > sma(close,25))` | 10 | 602 | 0.127 | 63.455 | 0.207 | 4.598 | 1.0 | WEAK |
| AI-14EC85 | STOCKS long | `(close > sma(close, 200)) & (rsi(2) < 10)` | 10 | 556 | 0.392 | 65.108 | 0.426 | 4.468 | 1.0 | PASS |
| FC-5D83FA | STOCKS long | `(rsi(2) < 10)` | 10 | 608 | 0.341 | 62.171 | 0.21 | 4.329 | 1.0 | WEAK |
| AI-1672A0 | STOCKS short | `((close < sma(close, 20)) & (sma(close, 20) < prev(sma(close, 20), 5))` | 10 | 599 | -1.021 | 39.733 | 0.316 | 4.158 | 0.833 | WEAK |
| FC-A6786B | STOCKS long | `(close > ema(close,63))` | 60 | 101 | 3.808 | 59.406 | 1.421 | 4.132 | 1.0 | PASS |
| AI-7C920F | STOCKS long | `(close > sma(close, 200)) & (rsi(2) < 5)` | 10 | 545 | 0.254 | 63.119 | 0.451 | 4.108 | 1.0 | PASS |
| AI-45889F | STOCKS long | `(close < ll(5))` | 10 | 605 | 0.284 | 60.0 | 0.252 | 4.06 | 1.0 | WEAK |
| FC-90DAB6 | STOCKS long | `(close < sma(close,8)) & (sma(close,8) > sma(close,25))` | 10 | 602 | -0.253 | 55.648 | 0.173 | 3.993 | 1.0 | WEAK |
| FC-E44319 | STOCKS long | `(close > sma(close,200)) & (rsi(5) < 35)` | 10 | 558 | 0.278 | 64.875 | 0.328 | 3.879 | 1.0 | PASS |
| AI-6AD283 | STOCKS long | `((close > sma(close, 200)) & (rsi(2) < 10))` | 10 | 556 | 0.193 | 63.669 | 0.307 | 3.771 | 1.0 | PASS |
| AI-0585CE | STOCKS long | `crossdown(rsi(2),10)` | 10 | 607 | 0.36 | 61.285 | 0.258 | 3.764 | 1.0 | WEAK |
| AI-9C84D2 | STOCKS long | `(close > sma(close, 200)) & (rsi(5) < 30) & (rsi(5) < prev(rsi(5), 1))` | 10 | 543 | 0.415 | 65.378 | 0.46 | 3.742 | 1.0 | PASS |
| FC-918272 | STOCKS short | `(rsi(14) >= 30) & (close < 0.95*hhc(20))` | 10 | 605 | -0.947 | 41.653 | 0.153 | 3.716 | 0.9 | WEAK |
| AI-695C4B | STOCKS long | `(rsi(5) < 30)` | 10 | 606 | 0.255 | 62.541 | 0.169 | 3.551 | 1.0 | WEAK |
| FC-D3B7C4 | STOCKS long | `(close > prev(close,1)) & (prev(close,1) > prev(close,2)) & (prev(clos` | 10 | 429 | 3.565 | 52.214 | 2.822 | 3.481 | 0.667 | PASS |
| AI-1BEB63 | STOCKS long | `(prev(close, 3) < prev(close, 4)) & (rsi(2) < 20)` | 10 | 604 | 1.168 | 60.762 | 0.284 | 3.478 | 0.625 | WEAK |
| AI-6FDEA5 | FUND long | `(roe >= 20) & (roe <= 21) & (np_g > 30)` | 12 | 29 | 1.659 | 75.862 | 1.07 | 3.473 | 0.375 | WEAK |
| AI-A80B4F | STOCKS long | `(close>46.5)` | 10 | 606 | 0.631 | 59.901 | 0.342 | 3.458 | 1.0 | PASS |
| AI-3C2CB9 | STOCKS long | `(close > sma(close,50))` | 60 | 101 | 3.771 | 52.475 | 1.481 | 3.451 | 1.0 | PASS |
| AI-287E85 | STOCKS long | `(close > 1.03 * sma(close, 200))` | 60 | 98 | 6.959 | 62.245 | 2.421 | 3.369 | 0.8 | PASS |
| FC-2AE4BD | STOCKS long | `(close > hh(15)) & (prev(close,15) >= 2*prev(llc(40),15)) & (ll(15) >=` | 10 | 243 | 3.877 | 52.263 | 3.076 | 3.216 | 1.0 | WEAK |
| FC-67F282 | STOCKS short | `(close < ema(close,200)) & (close < ema(close,50)) & (close < ema(clos` | 10 | 585 | -0.696 | 44.103 | 0.357 | 3.148 | 1.0 | WEAK |
| FC-CBE54C | STOCKS long | `(close > sma(close, 50))` | 60 | 101 | 3.838 | 57.426 | 1.334 | 3.142 | 1.0 | PASS |
| FC-175C38 | STOCKS long | `(close > sma(close,200)) & (sma(close,50) > sma(close,150)) & (sma(clo` | 21 | 272 | 1.994 | 62.132 | 0.64 | 3.0 | 0.917 | PASS |
| AI-5CF859 | STOCKS long | `low <= (ema(close,20) * 0.97)` | 10 | 606 | -0.155 | 55.776 | 0.192 | 2.997 | 1.0 | WEAK |
| FC-444292 | STOCKS long | `(dow == 4) & (close > sma(close,200)) & (sma(close,200) > prev(sma(clo` | 60 | 92 | 6.747 | 64.13 | 1.99 | 2.978 | 0.818 | PASS |
| AI-BE9CB6 | STOCKS short | `(high > hh(20)) & (close < hhc(20))` | 10 | 595 | -0.887 | 40.84 | 0.403 | 2.967 | 1.0 | WEAK |
| AI-EF5A6A | STOCKS long | `(close > sma(close, 200))` | 60 | 98 | 6.566 | 67.347 | 1.885 | 2.943 | 1.0 | PASS |
| AI-5A0296 | STOCKS long | `(close > sma(close,200)) & (rsi(2) < 10)` | 10 | 556 | 0.392 | 65.108 | 0.285 | 2.806 | 1.0 | WEAK |
| AI-4F3573 | STOCKS short | `((close < sma(close, 200)) & (prev(rsi(2), 1) > 95) & (rsi(2) < 95))` | 10 | 507 | -0.422 | 58.383 | 0.413 | 2.802 | 0.75 | WEAK |
| FC-8A3F89 | STOCKS short | `(hhc(5) > prev(hh(20),5)) & (close < ll(20))` | 10 | 308 | 0.862 | 50.974 | 1.419 | 2.75 | 0.9 | PASS |
