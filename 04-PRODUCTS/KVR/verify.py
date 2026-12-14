import json
from pathlib import Path
BASE = Path.home() / "KVR-DOCS/04-PRODUCTS/KVRAT.ai"
def _load(f):
    p = BASE / f
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else []
def _save(f, d):
    (BASE / f).write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")

facts = _load("factories.json")
# أضف توثيق وتقييم
for f in facts:
    if f["name"] == "مصنع النور - الإسكندرية":
        f["verified"] = True
        f["rating"] = 4.8
        f["reviews"] = 23
        f["docs"] = ["سجل تجاري", "بطاقة ضريبية", "فيديو المصنع"]
    else:
        f["verified"] = False
        f["rating"] = 0
        f["reviews"] = 0
        f["docs"] = []
_save("factories.json", facts)
print("تم التوثيق:")
for f in facts:
    v = "✅ موثق" if f.get("verified") else "⏳ غير موثق"
    print(f"{v} - {f['name']} - ⭐ {f.get('rating',0)} ({f.get('reviews',0)} تقييم)")
