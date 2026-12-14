import json
from pathlib import Path
BASE = Path.home() / "KVR-DOCS/04-PRODUCTS/KVRAT.ai"
def _load(f):
    p = BASE / f
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else []
facts = _load("factories.json")
dists = _load("distributors.json")
matches = _load("matches.json")
print("=== لوحة تحكم KVRAT.ai - أوفلاين ===")
print(f"المصانع: {len(facts)}")
for f in facts: print(f" - {f['name']} | {f['city']} | {f['type']}")
print(f"\nالموزعين: {len(dists)}")
for d in dists: print(f" - {d['name']} | {d['city']} | {d.get('specialty','عام')}")
print(f"\nالمطابقات: {len(matches)}")
for m in matches: print(f" - {m['factory']} -> {m['distributor']} | Score {m['score']}")
print(f"\nأول 500: فاضل {500 - len(facts) - len(dists)} مكان مجاني")
print("البوت: شغال بالطريقة القديمة - Gemini: OFFLINE - هيشتغل لوحده لما النت يرجع")
