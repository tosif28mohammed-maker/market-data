"""AI padhne wala robot (Tosif ka laptop / office PC) - 9 Dec 2026. Muft, koi quota nahi.
Kya karta hai:
 1. GitHub se transcripts ki priority list (kaam ke pehle) aur 'pehle se padhe' list leta hai
 2. har transcript ko PC par chal rahe Ollama AI model se padhwata hai (internet ka AI nahi, isliye limit nahi)
 3. nikle niyam/notes GitHub par study/experts/local_ai/<video>.json bhejta hai; cloud robot unhe test_queue me jodta hai
 4. ek video pe pehle 'claim' daalta hai, taaki doosra PC / cloud robot wahi dobara na padhe
Chalana: AI_PADHNE_WALA.bat (ya: python local_reader.py --loop)
"""
import os, re, sys, json, time, base64, ctypes, socket, urllib.request, urllib.error, ssl, csv, io

REPO = "tosif28mohammed-maker/market-data"
RAW = f"https://raw.githubusercontent.com/{REPO}/main/"
API = f"https://api.github.com/repos/{REPO}/contents/"
HERE = os.path.dirname(os.path.abspath(__file__))
TOKEN_FILE = os.path.join(HERE, "github_token.txt")
DONE_LOCAL = os.path.join(HERE, "ai_done.txt")
OLLAMA = "http://localhost:11434/api/chat"
START_RANK = 40          # top 40 cloud robot (Gemini/Groq) ke liye; PC uske neeche se shuru
LOOP = "--loop" in sys.argv
PC = socket.gethostname()[:20]


def _ctx():
    for mod in ("truststore", "pip._vendor.truststore"):
        try:
            m = __import__(mod, fromlist=["SSLContext"]); return m.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
        except Exception: pass
    for mod in ("certifi", "pip._vendor.certifi"):
        try:
            m = __import__(mod, fromlist=["where"]); return ssl.create_default_context(cafile=m.where())
        except Exception: pass
    return ssl.create_default_context()
CTX = _ctx()


def ram_gb():
    try:
        class M(ctypes.Structure):
            _fields_ = [("l", ctypes.c_ulong), ("load", ctypes.c_ulong), ("total", ctypes.c_ulonglong), ("avail", ctypes.c_ulonglong),
                        ("tp", ctypes.c_ulonglong), ("ap", ctypes.c_ulonglong), ("tv", ctypes.c_ulonglong), ("av", ctypes.c_ulonglong), ("x", ctypes.c_ulonglong)]
        m = M(); m.l = ctypes.sizeof(M); ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m))
        return m.total / 2**30
    except Exception:
        return 8.0


def model_name():
    if len(sys.argv) > 1 and sys.argv[-1].startswith("model="): return sys.argv[-1][6:]
    return "qwen2.5:7b" if ram_gb() >= 11 else "qwen2.5:3b"   # 9 Dec: 3b ki quality patli -> 12 GB wale PC par bhi 7b (dheema, par behtar)


def get(url, token="", binary=False):
    hdr = {"User-Agent": "ai-reader", "Accept": "application/vnd.github+json"}
    if token: hdr["Authorization"] = "Bearer " + token
    with urllib.request.urlopen(urllib.request.Request(url, headers=hdr), timeout=60, context=CTX) as r:
        b = r.read(); return b if binary else b.decode("utf-8", "ignore")


def exists(path, token):
    try: get(API + path, token); return True
    except urllib.error.HTTPError as e: return e.code != 404
    except Exception: return False


def put(path, text, token, msg):
    body = {"message": msg, "content": base64.b64encode(text.encode("utf-8")).decode()}
    req = urllib.request.Request(API + path, data=json.dumps(body).encode(), method="PUT",
                                 headers={"Authorization": "Bearer " + token, "User-Agent": "ai-reader", "Accept": "application/vnd.github+json"})
    try:
        with urllib.request.urlopen(req, timeout=60, context=CTX) as r: return r.status in (200, 201)
    except urllib.error.HTTPError as e:
        return False   # 422 = file pehle se (kisi aur ne claim kiya)


def dense(body, n=9000):
    if len(body) <= n: return body
    head = body[:n // 3]
    key = re.compile(r"(\d|%|stop|target|rsi|dma|ema|sma|fii|dii|backtest|win|loss|entry|exit|breakout|volume|support|resistance|gap|expiry|crore|lakh)", re.I)
    out, size = [], len(head)
    for s in re.split(r"(?<=[.?!।])\s+|\n", body[n // 3:]):
        if key.search(s) and size + len(s) < n: out.append(s.strip()); size += len(s) + 1
    return head + "\n...\n" + " ".join(out)


PROMPT = """Tum share-market research assistant ho. Neeche ek YouTube video ki transcript (auto-caption) hai. Ise dhyan se padho.
Video me jitne ALAG niyam/setup hain SAB nikalo (aksar 2-6). Har niyam POORA likho - setup, samay, entry, exit, stop-loss, target, share/index, filters (volume, DMA, RSI, VIX, FII) - numbers ke saath, ek hi line me poori baat.
Sirf wahi niyam jo computer purane data par TEST kar sake ya trading me seedhe kaam aaye.
MAT LIKHO: bolne wale ki life story, kamaai, course/telegram prachar, aam salah (discipline, emotions, 1:2 risk-reward, diversify, long term).
Number nahi diya to 'number nahi diya' likho, andaza mat lagao. Koi khaas soch (logical) ho jo test na ho sake to kind='logical', testable='no'.
Pehle se jaanche niyam (dobara mat likho):
{known}

Sirf JSON do:
{{"title": "...", "useful": true, "why_not_useful": "", "detailed_notes": ["kaam ki baat 1", "..."],
  "rules": [{{"rule": "ek line me poora niyam", "type": "swing|intraday|options|positional|investing|macro|other", "market": "...", "timeframe": "...",
             "entry": "...", "exit": "...", "stop": "...", "conditions": "...", "testable": "yes|partly|no", "data_needed": "daily OHLC / 5-min / options chain / fundamentals / news",
             "new_or_known": "new|twist|known", "duplicate_of": "", "confidence": "high|medium|low", "kind": "numerical|logical",
             "group": "long_term|buy_sell|multibagger|fno|intraday|futures|gold|macro|other", "verified": ""}}]}}

---- TRANSCRIPT ----
{text}"""


def ask(model, prompt):
    body = {"model": model, "messages": [{"role": "user", "content": prompt}], "stream": False, "format": "json",
            "options": {"num_ctx": 8192, "temperature": 0.1, "num_predict": 1500}}
    req = urllib.request.Request(OLLAMA, data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=1800) as r:
        return json.load(r)["message"]["content"]


def one_round(token, model):
    pr = list(csv.DictReader(io.StringIO(get(RAW + "study/experts/gemini/transcript_priority.csv"))))
    done = set(get(RAW + "study/experts/gemini/transcripts_done.txt").split())
    mine = set(open(DONE_LOCAL).read().split()) if os.path.exists(DONE_LOCAL) else set()
    known = get(RAW + "study/ai/known_rules.txt")[:2500]
    known = "\n".join("- " + l.split(":", 1)[-1].strip() for l in known.splitlines() if l.strip() and not l.startswith("#"))[:2000]
    try:
        prompt = get(RAW + "study/ai/local_prompt.txt")    # 9 Dec: prompt GitHub se - aage sudhaar ke liye PC par file badalni nahi padegi
        prompt.format(known="", text="")
    except Exception:
        prompt = PROMPT
    todo = [r for r in pr if int(r["rank"]) > START_RANK and r["video_id"] not in done and r["video_id"] not in mine]
    print(f"[{time.strftime('%H:%M')}] baaki (rank {START_RANK}+ se): {len(todo)} | model {model}", flush=True)
    n = 0
    for r in todo[:30]:                           # 30 ke baad list dobara (nayi priority/done) GitHub se lo
        vid = r["video_id"]
        if exists(f"study/experts/local_ai/{vid}.json", token): mine.add(vid); continue
        if not put(f"study/experts/local_ai/claims/{vid}.txt", f"{PC} {time.strftime('%Y-%m-%d %H:%M')}\n", token, f"claim {vid} ({PC})"):
            try: owner = get(RAW + f"study/experts/local_ai/claims/{vid}.txt").split()[0]
            except Exception: owner = ""
            if owner != PC: continue              # kisi aur PC ne le liya; apna adhoora (band karne se) dobara padho
        try:
            body = get(RAW + f"study/experts/transcripts/{vid}.txt")
        except Exception as e:
            print("  transcript nahi mili", vid, str(e)[:60]); continue
        head = dict(l.split(": ", 1) for l in body.splitlines()[:3] if ": " in l)
        t0 = time.time()
        try:
            txt = ask(model, prompt.format(known=known, text=dense(body)))
            js = json.loads(txt)
        except urllib.error.URLError as e:
            print("Ollama nahi chal raha? (taskbar me Ollama icon dekhiye)", str(e)[:80]); time.sleep(120); continue
        except Exception as e:
            print("  AI jawab theek nahi:", vid, str(e)[:60]); js = None
        if isinstance(js, dict):
            out = {"video_id": vid, "url": head.get("video", f"https://www.youtube.com/watch?v={vid}"), "title": head.get("title", r.get("title", "")),
                   "channel": head.get("channel", r.get("channel", "")), "model": model, "pc": PC, "read_utc": time.strftime("%Y-%m-%d %H:%M", time.gmtime()), "result": js}
            ok = put(f"study/experts/local_ai/{vid}.json", json.dumps(out, ensure_ascii=False, indent=1), token, f"local AI read {vid} ({PC})")
            print(f"  {'OK ' if ok else 'upload fail'} {vid} {len(js.get('rules') or [])} niyam, {time.time()-t0:.0f}s | {out['title'][:60]}", flush=True)
        open(DONE_LOCAL, "a").write(vid + "\n"); mine.add(vid); n += 1
    return n


def main():
    if not os.path.exists(TOKEN_FILE):
        print("github_token.txt nahi mili (YouTube robot wali file isi folder me copy kijiye)."); return
    token = open(TOKEN_FILE).read().strip()
    model = model_name()
    print(f"PC: {PC} | RAM ~{ram_gb():.0f} GB | AI model: {model}")
    while True:
        try:
            n = one_round(token, model)
        except Exception as e:
            print("Internet/GitHub dikkat:", str(e)[:80]); n = 0
        if not LOOP: break
        if n == 0: time.sleep(1800)               # kuch nahi mila -> 30 min baad dobara


if __name__ == "__main__":
    main()
