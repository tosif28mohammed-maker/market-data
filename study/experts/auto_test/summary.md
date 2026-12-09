# Auto test — saar (2026-12-09 13:49 UTC)

test_queue me waiting: 1055 | AI ne chhaante (specs): 699 | is run me naye: 499 (test 35)

| nateeja | ginti |
|---|---|
| DATA: fundamentals | 226 |
| TEST NAHI HO SAKTA | 143 |
| DATA: intraday | 111 |
| DATA: options | 94 |
| DATA: macro_cross | 86 |
| FAIL | 30 |
| KAM DATA | 5 |
| PASS | 2 |
| WEAK | 1 |
| ERROR | 1 |

PASS = sirf umeedwar: Claude jaanch -> forward/paper. WEAK = kuch ishara, pakka nahi. dohraav = pehle jaancha hua niyam dobara aaya.

## PASS / WEAK (edge ke kram me)

| rule | target | entry | hold | trades | net% | win% | edge% | t | robust | nateeja |
|---|---|---|---|---|---|---|---|---|---|---|
| AI-7A53BA | STOCKS long | `((close > prev(close,1)) & (high > prev(high,1)) & (low > prev(low,1))` | 10 | 550 | 3.903 | 57.091 | 2.826 | 5.234 | 1.0 | PASS |
| AI-E7E7BD | STOCKS short | `crossdown(ema(close,50), ema(close,200))` | 60 | 95 | -3.491 | 38.947 | 5.294 | 3.352 | 0.6 | WEAK |
| AI-512952 | STOCKS long | `(close > hh(180))` | 60 | 91 | 15.196 | 70.33 | 6.948 | 2.316 | 1.0 | PASS |
