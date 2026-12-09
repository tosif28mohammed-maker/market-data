# Auto test — saar (2026-12-09 18:17 UTC)

test_queue me waiting: 1055 | AI ne chhaante (specs): 1055 | is run me naye: 5 (test 5)

| nateeja | ginti |
|---|---|
| DATA: fundamentals | 319 |
| TEST NAHI HO SAKTA | 239 |
| DATA: intraday | 169 |
| DATA: options | 138 |
| DATA: macro_cross | 129 |
| FAIL | 49 |
| KAM DATA | 6 |
| DATA: daily_price | 3 |
| ERROR | 2 |
| WEAK | 1 |

PASS = sirf umeedwar: Claude jaanch -> forward/paper. WEAK = kuch ishara, pakka nahi. dohraav = pehle jaancha hua niyam dobara aaya.

## PASS / WEAK (edge ke kram me)

| rule | target | entry | hold | trades | net% | win% | edge% | t | robust | nateeja |
|---|---|---|---|---|---|---|---|---|---|---|
| AI-E7E7BD | STOCKS short | `crossdown(ema(close,50), ema(close,200))` | 60 | 95 | -3.491 | 38.947 | 3.853 | 2.623 | 0.6 | WEAK |
