"""Shared free-AI client for the robot (Tosif, 22 Nov 2026). Claude = manager; Gemini = reading/facts; Groq = fast sorting; Mistral = backup when either fails (3 Dec).
- Model fallback lists, retry with backoff, stops a provider for the run after repeated 429 (free quota used up).
- Keys only from env (GitHub Secrets); never written to any file. Usage counts -> study/ai/usage.csv."""
import json, os, time, datetime, urllib.request, urllib.error, csv, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
USAGE = os.path.join(ROOT, 'study', 'ai', 'usage.csv')
GEMINI_MODELS = ['gemini-3.6-flash', 'gemini-3.8-flash', 'gemini-3.7-flash', 'gemini-3.5-flash', 'gemini-flash-latest', 'gemini-2.5-flash',
                 # 9 Dec: free quota har model ka alag -> flash khatam ho to lite/gemma (keytest me OK) par chalte raho
                 'gemini-3.5-flash-lite', 'gemini-3.1-flash-lite', 'gemini-flash-lite-latest', 'gemini-2.5-flash-lite', 'gemma-4-31b-it', 'gemma-4-26b-a4b-it']
GROQ_MODELS = ['openai/gpt-oss-120b', 'openai/gpt-oss-20b', 'qwen/qwen3-32b', 'meta-llama/llama-4-scout-17b-16e-instruct', 'llama-3.1-8b-instant']  # 9 Dec: alag-alag model = alag free quota   # 3 Dec: llama-3.3-70b HTTP 404 (hata)
MISTRAL_MODELS = ['mistral-small-latest', 'mistral-medium-latest', 'mistral-large-latest']  # 10 Dec: small pehle (large 403, medium 402)
# Cerebras: payment method maangta (3 Dec + 10 Dec) -> key nahi; code bina key ke kuch nahi karta
CEREBRAS_MODELS = ['gpt-oss-120b', 'llama-3.3-70b', 'qwen-3-32b', 'llama3.1-8b']  # 10 Dec: free tier (secret CEREBRAS_KEY)
NVIDIA_MODELS = ['minimaxai/minimax-m3.1-flash', 'z-ai/glm-5.3-flash', 'moonshotai/kimi-k3.1-pro']  # 10 Dec keytest: minimax OK; nemotron khaali jawab  # 10 Dec: build.nvidia.com free (secret NVIDIA_KEY)
OLLAMA_MODELS = ['glm-5.3-flash', 'deepseek-v4.1-flash', 'minimax-m3.1-flash', 'gpt-oss:20b']  # 10 Dec: Ollama Cloud free (secret OLLAMA -> env OLLAMA_API_KEY)
ZAI_MODELS = ['glm-4.7-flash']  # 10 Dec: Z.ai free Flash (secret ZAI_KEY), keytest se pakka karna
GHM_MODELS = ['openai/gpt-4.1-mini', 'meta/Llama-3.3-70B-Instruct']  # 10 Dec: nano hataya (quality)  # 10 Dec: GitHub Models free (GITHUB_TOKEN + permissions models: read)   # free 'Experiment' plan (3 Dec 2026) = backup
_dead = set()   # providers out of quota in this run
_strikes = {}   # 29 Dec: (provider, model) -> timeout/khaali jawab ginti
_dead_models = set()   # 9 Dec: (provider, model) jinka quota is run me khatam - baaki models chalte rahen

def _post(url, body, headers, timeout):
    req = urllib.request.Request(url, data=json.dumps(body).encode(), headers={'Content-Type': 'application/json', **headers})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        raw = r.read().decode('utf-8', 'ignore')
    try:
        return json.loads(raw)
    except ValueError:   # 10 Dec: GitHub Models kabhi seedha text deta (JSON nahi) -> wahi jawab maano
        if 'models.github.ai' in url and raw.strip() and not raw.lstrip().startswith('<'):
            return {'choices': [{'message': {'content': raw.strip()}}]}
        raise RuntimeError(f'non-JSON reply: {raw[:150]!r}')

def _log(provider, model, ok, note=''):
    os.makedirs(os.path.dirname(USAGE), exist_ok=True)
    new = not os.path.exists(USAGE)
    with open(USAGE, 'a', newline='') as f:
        w = csv.writer(f)
        if new: w.writerow(['utc', 'provider', 'model', 'ok', 'note'])
        w.writerow([datetime.datetime.utcnow().strftime('%Y-%m-%d %H:%M'), provider, model, int(ok), note[:120]])

def _call(provider, models, fn, tries=2):
    """fn(model) -> text. Tries every model, each `tries` times. Returns (text, model) or (None, error).
    9 Dec: 429 ab sirf us MODEL ko is run ke liye band karta hai (free quota per-model hota hai);
    provider tab band jab uske saare models band ho jaayein."""
    if provider in _dead: return None, 'quota used up this run'
    last = ''
    live = [m for m in models if (provider, m) not in _dead_models]
    if not live: _dead.add(provider); return None, 'quota used up this run'
    for m in live:
        n429 = 0
        for a in range(tries):
            t0 = time.time()
            try:
                t = fn(m)
                if t and t.strip():
                    print(f'  [{provider} {m}] OK {time.time()-t0:.0f}s', flush=True)
                    _log(provider, m, True, f'{time.time()-t0:.0f}s'); return t, m
                last = 'empty answer'
            except urllib.error.HTTPError as e:
                last = f'HTTP {e.code}'
                if e.code == 429:
                    n429 += 1
                    if n429 >= 2: _dead_models.add((provider, m)); _log(provider, m, False, 'model quota 429 x2 -> next model'); break
                    try: ra = float(e.headers.get('retry-after') or 0)   # 29 Dec: per-minute limit ho to thoda ruk kar wahi model
                    except Exception: ra = 0
                    if 0 < ra <= 30: time.sleep(ra)
                if e.code in (401, 402, 403): _dead.add(provider); _log(provider, m, False, f'HTTP {e.code} -> stop'); return None, last   # no plan/card -> skip fast
                if e.code == 404: _dead_models.add((provider, m)); break   # model hai hi nahi -> is run me dobara nahi
                if e.code == 400: break                 # is input ke liye nahi (jaise gemma + video) -> next model
                if e.code == 413: break                 # input bada is model ke liye -> next model (chhote/bade TPM)
            except Exception as e:
                last = str(e)[:120]
            print(f'  [{provider} {m}] fail {time.time()-t0:.0f}s: {last}', flush=True)
            # 29 Dec 2026: timeout/khaali jawab par wahi model dobara nahi; 2 baar (kisi bhi call me) aisa ho to is run ke liye band.
            # Pehle NVIDIA ke 3 model har batch me 18 min khaate the -> ai_manager 130 min timeout se cancel, news sort kabhi poora nahi.
            if last == 'empty answer' or 'timed out' in last or 'timeout' in last.lower():
                _strikes[(provider, m)] = _strikes.get((provider, m), 0) + 1
                if _strikes[(provider, m)] >= 2: _dead_models.add((provider, m)); _log(provider, m, False, 'timeout/empty x2 -> band is run')
                break
            time.sleep(4 * (a + 1))
        else:
            _log(provider, m, False, last); continue
        if last != 'HTTP 429': _log(provider, m, False, last)
    if all((provider, m) in _dead_models for m in models): _dead.add(provider)
    return None, ('quota used up this run' if provider in _dead else last)

def gemini(prompt, video_url=None, json_out=False, models=None, timeout=300, search=False):
    key = os.environ.get('GEMINI_API_KEY', '')
    parts = []
    if video_url: parts.append({'fileData': {'fileUri': video_url, 'mimeType': 'video/*'}})
    parts.append({'text': prompt})
    body = {'contents': [{'parts': parts}], 'generationConfig': {'temperature': 0.2}}
    if video_url: body['generationConfig']['mediaResolution'] = 'MEDIA_RESOLUTION_LOW'
    if json_out: body['generationConfig']['responseMimeType'] = 'application/json'
    if search: body['tools'] = [{'google_search': {}}]
    def fn(m):
        r = _post(f'https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent?key={key}', body, {}, timeout)
        return ''.join(p.get('text', '') for p in r['candidates'][0]['content'].get('parts', []))
    t, m = _call('gemini', models or GEMINI_MODELS, fn)
    if t is None and not video_url and os.environ.get('MISTRAL_API_KEY'):   # Gemini quota khatam -> Mistral backup
        print('  gemini fail -> mistral backup', flush=True)
        return mistral(prompt, json_out=json_out)
    return t, m

def groq(prompt, json_out=False, models=None, timeout=120, max_tokens=4000):
    key = os.environ.get('GROQ_API_KEY', '')
    def fn(m):
        body = {'model': m, 'messages': [{'role': 'user', 'content': prompt}], 'temperature': 0.1, 'max_tokens': max_tokens}
        if json_out: body['response_format'] = {'type': 'json_object'}
        r = _post('https://api.groq.com/openai/v1/chat/completions', body,
                  {'Authorization': f'Bearer {key}', 'User-Agent': 'market-data-bot'}, timeout)
        return r['choices'][0]['message']['content']
    t, m = _call('groq', models or GROQ_MODELS, fn)
    for name, fnb, env in (('Cerebras', cerebras, 'CEREBRAS_KEY'), ('NVIDIA', nvidia, 'NVIDIA_KEY'), ('Z.ai', zai, 'ZAI_KEY')):
        if t is None and os.environ.get(env):
            print(f'  groq fail -> {name} backup', flush=True)
            t, m = fnb(prompt, json_out=json_out, max_tokens=max_tokens)
    if t is None and os.environ.get('GITHUB_TOKEN'):
        print('  groq fail -> GitHub Models backup', flush=True)
        t, m = github_models(prompt, json_out=json_out, max_tokens=max_tokens)
    if t is None and os.environ.get('MISTRAL_API_KEY'):
        print('  groq fail -> mistral backup', flush=True)
        return mistral(prompt, json_out=json_out, max_tokens=max_tokens)
    return t, m

def _oai(provider, url, key, models, prompt, json_out, max_tokens, timeout, extra=None):
    def fn(m):
        body = {'model': m, 'messages': [{'role': 'user', 'content': prompt}], 'temperature': 0.1, 'max_tokens': max_tokens, **(extra or {})}
        if json_out: body['response_format'] = {'type': 'json_object'}
        r = _post(url, body, {'Authorization': f'Bearer {key}', 'Content-Type': 'application/json', 'User-Agent': 'market-data-bot'}, timeout)
        return r['choices'][0]['message']['content']
    return _call(provider, models, fn)

def cerebras(prompt, json_out=False, models=None, timeout=180, max_tokens=4000):
    key = os.environ.get('CEREBRAS_KEY', '')
    if not key: return None, 'no CEREBRAS_KEY'
    return _oai('cerebras', 'https://api.cerebras.ai/v1/chat/completions', key, models or CEREBRAS_MODELS, prompt, json_out, max_tokens, timeout)

# Ollama Cloud API: 10 Dec keytest me har model HTTP 402 (payment) -> chain se bahar
def ollama_cloud(prompt, json_out=False, models=None, timeout=240, max_tokens=4000):
    key = os.environ.get('OLLAMA_API_KEY', '').strip()
    if not key: return None, 'no OLLAMA_API_KEY'
    return _oai('ollama', 'https://ollama.com/v1/chat/completions', key, models or OLLAMA_MODELS, prompt, json_out, max_tokens, timeout)

def zai(prompt, json_out=False, models=None, timeout=120, max_tokens=4000):
    key = os.environ.get('ZAI_KEY', '').strip()
    if not key: return None, 'no ZAI_KEY'
    url = os.environ.get('ZAI_URL', 'https://api.z.ai/api/paas/v4/chat/completions')   # China key ho to ZAI_URL = open.bigmodel.cn
    # 10 Dec: GLM flash 'thinking' model - chhote max_tokens par khaali jawab -> thinking band
    return _oai('zai', url, key, models or ZAI_MODELS, prompt, json_out, max(max_tokens, 1000), timeout, extra={'thinking': {'type': 'disabled'}})

def nvidia(prompt, json_out=False, models=None, timeout=180, max_tokens=4000):
    key = os.environ.get('NVIDIA_KEY', '').strip()
    if not key: return None, 'no NVIDIA_KEY'
    return _oai('nvidia', 'https://integrate.api.nvidia.com/v1/chat/completions', key, models or NVIDIA_MODELS, prompt, json_out, max_tokens, timeout)

def github_models(prompt, json_out=False, models=None, timeout=180, max_tokens=4000):
    """Free backup: GitHub Models (Actions GITHUB_TOKEN, workflow permission models: read). Text only."""
    key = os.environ.get('GITHUB_TOKEN', '').strip()
    if not key: return None, 'no GITHUB_TOKEN'
    def fn(m):
        body = {'model': m, 'messages': [{'role': 'user', 'content': prompt}], 'temperature': 0.1, 'max_tokens': max_tokens}
        if json_out: body['response_format'] = {'type': 'json_object'}
        r = _post('https://models.github.ai/inference/chat/completions', body,
                  {'Authorization': f'Bearer {key}', 'Accept': 'application/json', 'Content-Type': 'application/json', 'X-GitHub-Api-Version': '2022-11-28'}, timeout)
        return r['choices'][0]['message']['content']
    return _call('ghmodels', models or GHM_MODELS, fn)

def mistral(prompt, json_out=False, models=None, timeout=180, max_tokens=4000):
    """Free backup (Mistral La Plateforme, Experiment plan). Text only - no video."""
    if os.environ.get('MISTRAL_ON') != '1':   # 10 Dec 2026 Tosif: Mistral band (3 Dec se har baar 403/402); wapas chalu = env MISTRAL_ON=1
        return None, 'mistral off'
    key = os.environ.get('MISTRAL_API_KEY', '')
    if not key: return None, 'no MISTRAL_API_KEY'
    def fn(m):
        body = {'model': m, 'messages': [{'role': 'user', 'content': prompt}], 'temperature': 0.1, 'max_tokens': max_tokens}
        if json_out: body['response_format'] = {'type': 'json_object'}
        r = _post('https://api.mistral.ai/v1/chat/completions', body, {'Authorization': f'Bearer {key}'}, timeout)
        return r['choices'][0]['message']['content']
    return _call('mistral', models or MISTRAL_MODELS, fn)

def parse_json(txt):
    """Tolerant JSON parse (strips ``` fences)."""
    if not txt: return None
    t = re.sub(r'^```(?:json)?|```$', '', txt.strip(), flags=re.M).strip()
    try: return _one(json.loads(t))
    except Exception:
        m = re.search(r'(\{.*\}|\[.*\])', t, re.S)
        try: return _one(json.loads(m.group(1))) if m else None
        except Exception: return None

def _one(x):
    """Gemini sometimes wraps the object in a list -> take the first dict."""
    if isinstance(x, list) and x and isinstance(x[0], dict) and 'items' not in x[0] and len(x) == 1: return x[0]
    return x
