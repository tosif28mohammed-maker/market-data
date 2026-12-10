"""Key test (10 Dec 2026): Ollama Cloud, NVIDIA NIM, GitHub Models, Groq -> study/ai/keytest.txt (sirf ok/fail, key kabhi print nahi)."""
import os, sys, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ai_client as A
P = 'Reply with exactly: OK'
out = [f"keytest {datetime.datetime.now(datetime.timezone.utc):%Y-%m-%d %H:%M} UTC"]
for zu in ('https://api.z.ai/api/paas/v4/chat/completions', 'https://open.bigmodel.cn/api/paas/v4/chat/completions', 'https://api.z.ai/api/coding/paas/v4/chat/completions'):
    os.environ['ZAI_URL'] = zu; A._dead.clear(); A._dead_models.clear()
    t, mm = A.zai(P, models=['glm-4.7-flash'], max_tokens=20)
    out.append(f"zai {zu.split('/')[2]}{'/coding' if 'coding' in zu else ''} glm-4.7-flash {'OK' if t else 'FAIL'} {(t or mm or '')[:60]!r}")
os.environ.pop('ZAI_URL', None)
for name, fn, models in (('nvidia', A.nvidia, A.NVIDIA_MODELS), ('github_models', A.github_models, A.GHM_MODELS)):
    for m in models:
        try:
            A._dead.clear(); A._dead_models.clear(); t, mm = fn(P, models=[m], max_tokens=20)
        except Exception as e:
            t, mm = None, str(e)[:80]
        out.append(f"{name:14s} {m:40s} {'OK' if t else 'FAIL'} {(t or mm or '')[:60]!r}")
import urllib.request, json
for nm, url, env in (('nvidia', 'https://integrate.api.nvidia.com/v1/models', 'NVIDIA_KEY'), ('zai', 'https://api.z.ai/api/paas/v4/models', 'ZAI_KEY')):
    try:
        req = urllib.request.Request(url, headers={'Authorization': 'Bearer ' + os.environ.get(env, '').strip(), 'User-Agent': 'market-data-bot'})
        d = json.load(urllib.request.urlopen(req, timeout=60)); ids = [x.get('id') for x in d.get('data', [])]
        out.append(f"{nm} models ({len(ids)}): " + ', '.join(ids[:200]))
    except Exception as e:
        out.append(f"{nm} models list fail: {str(e)[:100]}")
open('study/ai/keytest.txt', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
# run 1239
# zai1 1405
