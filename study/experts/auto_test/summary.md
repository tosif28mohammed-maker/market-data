# Auto test — saar (2026-12-09 14:27 UTC)

test_queue me waiting: 1055 | AI ne chhaante (specs): 1045 | is run me naye: 349 (test 27)

| nateeja | ginti |
|---|---|
| DATA: fundamentals | 311 |
| TEST NAHI HO SAKTA | 228 |
| DATA: intraday | 169 |
| DATA: options | 138 |
| DATA: macro_cross | 129 |
| FAIL | 48 |
| KAM DATA | 6 |
| WEAK | 6 |
| PASS | 5 |
| DATA: daily_price | 3 |
| ERROR | 2 |

PASS = sirf umeedwar: Claude jaanch -> forward/paper. WEAK = kuch ishara, pakka nahi. dohraav = pehle jaancha hua niyam dobara aaya.

## PASS / WEAK (edge ke kram me)

| rule | target | entry | hold | trades | net% | win% | edge% | t | robust | nateeja |
|---|---|---|---|---|---|---|---|---|---|---|
| AI-A0B521 | STOCKS long | `(close > 2330)` | 1 | 5346 | -0.308 | 0.0 | 0.063 | 12.989 | 1.0 | WEAK |
| AI-37AF12 | STOCKS short | `(ret(5) > 0.3) & (close < prev(close, 1))` | 10 | 606 | -0.609 | 34.818 | 0.201 | 4.952 | 1.0 | WEAK |
| AI-8C6A46 | STOCKS long | `(close > hh(260))` | 10 | 505 | 2.035 | 65.347 | 1.004 | 3.126 | 1.0 | PASS |
| AI-B45B7D | STOCKS long | `(close <= 1930)` | 10 | 607 | 0.648 | 66.722 | 0.027 | 2.961 | 1.0 | PASS |
| AI-068BF9 | STOCKS long | `(close <= 1570)` | 10 | 607 | 0.959 | 62.768 | 0.068 | 2.622 | 1.0 | PASS |
| AI-DEC2D6 | STOCKS long | `(gap!=0)` | 10 | 606 | 0.649 | 58.086 | 0.018 | 2.397 | 0.5 | WEAK |
| AI-22E2E8 | STOCKS long | `(close >= 770) & (close <= 830)` | 10 | 551 | 0.339 | 50.091 | 0.454 | 2.184 | 0.5 | WEAK |
| AI-79C49C | STOCKS long | `((close > ema(close, 50)) & (close > prev(close, 1)))` | 10 | 599 | 0.987 | 61.436 | 0.121 | 1.668 | 0.25 | WEAK |
