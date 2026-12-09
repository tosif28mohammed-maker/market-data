# Auto test — saar (2026-12-09 20:19 UTC)

test_queue me waiting: 1048 | AI ne chhaante (specs): 1063 | is run me naye: 8 (test 1)

| nateeja | ginti |
|---|---|
| TEST NAHI HO SAKTA | 399 |
| FAIL | 199 |
| DATA: intraday | 171 |
| DATA: options | 141 |
| DATA: macro_cross | 129 |
| KAM DATA | 14 |
| WEAK | 5 |
| DATA: daily_price | 3 |
| ERROR | 2 |

PASS = sirf umeedwar: Claude jaanch -> forward/paper. WEAK = kuch ishara, pakka nahi. dohraav = pehle jaancha hua niyam dobara aaya.

## PASS / WEAK (edge ke kram me)

| rule | target | entry | hold | trades | net% | win% | edge% | t | robust | nateeja |
|---|---|---|---|---|---|---|---|---|---|---|
| AI-E7E7BD | STOCKS short | `crossdown(ema(close,50), ema(close,200))` | 60 | 95 | -3.491 | 38.947 | 3.853 | 2.623 | 0.6 | WEAK |
| AI-A2B579 | FUND avoid | `(rev_g > 10)` | 12 | 32 | 0.928 | 53.125 | 0.928 | 1.913 | 1.0 | WEAK |
| AI-F8F5DA | FUND long | `(opm>60)` | 12 | 41 | 2.589 | 58.537 | 0.806 | 1.82 | 0.75 | WEAK |
| AI-AE84E7 | FUND avoid | `(inv_g > (2 * rev_g))` | 12 | 29 | 0.293 | 72.414 | 0.293 | 1.793 | 1.0 | WEAK |
| AI-60070B | FUND avoid | `(rec_g < 20)` | 12 | 38 | 0.77 | 50.0 | 0.77 | 1.653 | 1.0 | WEAK |
