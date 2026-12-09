# Auto test — saar (2026-12-09 14:32 UTC)

test_queue me waiting: 1055 | AI ne chhaante (specs): 1055 | is run me naye: 14 (test 5)

| nateeja | ginti |
|---|---|
| DATA: fundamentals | 319 |
| TEST NAHI HO SAKTA | 239 |
| DATA: intraday | 169 |
| DATA: options | 138 |
| DATA: macro_cross | 129 |
| FAIL | 45 |
| KAM DATA | 6 |
| WEAK | 3 |
| DATA: daily_price | 3 |
| PASS | 2 |
| ERROR | 2 |

PASS = sirf umeedwar: Claude jaanch -> forward/paper. WEAK = kuch ishara, pakka nahi. dohraav = pehle jaancha hua niyam dobara aaya.

## PASS / WEAK (edge ke kram me)

| rule | target | entry | hold | trades | net% | win% | edge% | t | robust | nateeja |
|---|---|---|---|---|---|---|---|---|---|---|
| AI-7A53BA | STOCKS long | `((close > prev(close,1)) & (high > prev(high,1)) & (low > prev(low,1))` | 10 | 550 | 3.903 | 57.273 | 2.968 | 5.491 | 1.0 | PASS |
| AI-37AF12 | STOCKS short | `(ret(5) > 0.3) & (close < prev(close, 1))` | 10 | 606 | -0.609 | 34.818 | 0.201 | 4.952 | 1.0 | WEAK |
| AI-8C6A46 | STOCKS long | `(close > hh(260))` | 10 | 505 | 2.035 | 65.347 | 1.004 | 3.126 | 1.0 | PASS |
| AI-E7E7BD | STOCKS short | `crossdown(ema(close,50), ema(close,200))` | 60 | 95 | -3.491 | 38.947 | 3.853 | 2.623 | 0.6 | WEAK |
| AI-512952 | STOCKS long | `(close > hh(180))` | 60 | 91 | 11.697 | 68.132 | 4.404 | 2.237 | 0.667 | WEAK |
