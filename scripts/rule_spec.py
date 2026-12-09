"""Rule -> test spec robot (Tosif 9 Dec 2026: "kaam fast ho"). Free AI (Groq, then Gemini) reads each WAITING rule in
study/experts/test_queue.csv and (a) sorts it by what data it needs, (b) gives a short same-meaning key (to find repeats),
(c) for daily-price rules writes a small machine spec that scripts/auto_tester.py runs on 18+ years of data.
AI only translates the rule - every number comes from the tester's code, never from AI.
Output (append-only, nothing deleted, test_queue.csv untouched): study/experts/auto_test/specs.jsonl
Env: MAX_RULES (default 120 per run), BATCH (10 rules per AI call)."""
import os, sys, csv, json, re, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ai_client as ai

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = os.path.join(ROOT, 'study', 'experts'); OUT = os.path.join(E, 'auto_test'); os.makedirs(OUT, exist_ok=True)
SPECS = os.path.join(OUT, 'specs.jsonl')
MAX, BATCH = int(os.environ.get('MAX_RULES', '120')), int(os.environ.get('BATCH', '10'))

PROMPT = """You convert stock-market trading rules into test specs. For EACH rule below return one item.

category (pick one):
 "daily_price"  - can be tested with DAILY open/high/low/close/volume of Nifty, BankNifty or Indian stocks (+ India VIX, Nifty close)
 "intraday"     - needs minute/hourly candles or a clock time (9:30, 3 PM...)
 "options"      - needs option premiums, option chain, OI, greeks, expiry-day premium
 "fundamentals" - needs PE, ROE, EPS, results, promoter holding, sector data
 "macro_cross"  - needs gold, silver, crude, dollar, FII flows, rates, other countries
 "not_testable" - general advice, opinion, news, margin/broker facts, no clear buy/sell condition

key: 4-10 English words, the rule's core idea, so repeats get the SAME key (e.g. "rsi14 cross above 60 buy", "close above 200 sma buy").

spec (ONLY for daily_price, else null):
 {"target": "NIFTY" | "BANKNIFTY" | "STOCKS",
  "side": "long" | "short",
  "entry": "<expression, true on signal day>",
  "entry_at": "close" | "next_open",
  "hold_days": <int, max trading days to hold; if rule gives none use 10 for swing, 60 for positional, 1 for next-day>,
  "exit": "<expression for early exit at close, or empty string>",
  "stop_pct": <number or null>, "target_pct": <number or null>}
Expression language (pandas, use & | ~ and put EVERY comparison in parentheses):
 series: close open high low volume vix nifty   (vix = India VIX close, nifty = Nifty close)
 sma(x,n) ema(x,n) rsi(n) ret(n) (= % change of close over n days) hh(n) / ll(n) (= highest high / lowest low of the PREVIOUS n days)
 hhc(n) / llc(n) (= highest / lowest close of previous n days) atr(n) avgvol(n) (previous n days avg volume) gap (= % open vs previous close)
 prev(x,k) (= value k days ago) dow (0=Mon..4=Fri) month (1-12) dom (trading day number in month, 1,2..) dom_last (days to month end, 1=last day)
 crossup(x,y) crossdown(x,y)
Examples: "(rsi(14) > 60) & (close > sma(close,50))"   "crossup(ema(close,9), ema(close,21))"   "(close > hh(20)) & (volume > 2*avgvol(20))"
Use only numbers that the rule states; if the rule needs a number it does not give, use the most common default (RSI 14, etc.).
If a daily rule names one stock, use target "STOCKS" (it is tested on all stocks). Support/resistance at a fixed price level -> not_testable.

Return JSON: {"items": [{"rule_id": "...", "category": "...", "key": "...", "spec": {...} or null}]}

RULES:
"""


def done_ids():
    if not os.path.exists(SPECS): return set()
    return {json.loads(l)['rule_id'] for l in open(SPECS, encoding='utf-8') if l.strip()}


def main():
    q = list(csv.DictReader(open(os.path.join(E, 'test_queue.csv'), encoding='utf-8')))
    seen = done_ids()
    todo = [r for r in q if r.get('status') == 'waiting' and r['rule_id'] not in seen][:MAX]
    print(f'waiting & not specced: {len(todo)} this run', flush=True)
    ok = 0
    with open(SPECS, 'a', encoding='utf-8') as out:
        for i in range(0, len(todo), BATCH):
            part = todo[i:i + BATCH]
            body = '\n'.join(f"- rule_id {r['rule_id']}: {r['rule'][:600]} (data: {r.get('data_needed', '')[:120]})" for r in part)
            txt, m = ai.groq(PROMPT + body, json_out=True, max_tokens=4000)
            js = ai.parse_json(txt)
            if not (isinstance(js, dict) and isinstance(js.get('items'), list)):
                txt, m = ai.gemini(PROMPT + body, json_out=True); js = ai.parse_json(txt)
            if not (isinstance(js, dict) and isinstance(js.get('items'), list)):
                print('  AI fail batch', i, str(m)[:80], flush=True)
                if 'quota' in str(m): break
                continue
            ids = {r['rule_id'] for r in part}
            for it in js['items']:
                if not isinstance(it, dict) or it.get('rule_id') not in ids: continue
                it['model'] = m; it['utc'] = time.strftime('%Y-%m-%d %H:%M', time.gmtime())
                out.write(json.dumps(it, ensure_ascii=False) + '\n'); ok += 1
            time.sleep(2)
    print('specced', ok)


if __name__ == '__main__':
    main()
