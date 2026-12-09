# Auto test — saar (2026-12-09 19:45 UTC)

test_queue me waiting: 1051 | AI ne chhaante (specs): 1055 | is run me naye: 0 (test 0)

| nateeja | ginti |
|---|---|
| TEST NAHI HO SAKTA | 331 |
| DATA: intraday | 169 |
| FAIL | 138 |
| DATA: options | 138 |
| DATA: macro_cross | 129 |
| DATA: fundamentals | 129 |
| KAM DATA | 13 |
| WEAK | 3 |
| DATA: daily_price | 3 |
| ERROR | 2 |

PASS = sirf umeedwar: Claude jaanch -> forward/paper. WEAK = kuch ishara, pakka nahi. dohraav = pehle jaancha hua niyam dobara aaya.

## PASS / WEAK (edge ke kram me)

| rule | target | entry | hold | trades | net% | win% | edge% | t | robust | nateeja |
|---|---|---|---|---|---|---|---|---|---|---|
| AI-E7E7BD | STOCKS short | `crossdown(ema(close,50), ema(close,200))` | 60 | 95 | -3.491 | 38.947 | 3.853 | 2.623 | 0.6 | WEAK |
| AI-F8F5DA | FUND long | `(opm>60)` | 12 | 41 | 2.589 | 58.537 | 0.806 | 1.82 | 0.75 | WEAK |
| AI-AE84E7 | FUND avoid | `(inv_g > (2 * rev_g))` | 12 | 29 | 0.293 | 72.414 | 0.293 | 1.793 | 1.0 | WEAK |
