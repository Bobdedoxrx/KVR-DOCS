import json
from pathlib import Path
from auth import verify_token, can_do

BASE = Path(__file__).parent
FACTORIES_FILE = BASE / "factories.json"

def _load():
    if not FACTORIES_FILE.exists():
        return []
    return json.loads(FACTORIES_FILE.read_text())

def _save(data):
    FACTORIES_FILE.write_text(json.dumps(data, ensure_ascii=False, indent=2))

def add_factory(token: str, factory: dict):
    # 1. التوكن صح؟
    v = verify_token(token)
    if v["status"] != "OK":
        return {"status": "BLOCKED", "reason": v["reason"]}
    # 2. الـ Role يسمحله؟
    if not can_do(v["role"], "add_factory"):
        return {"status": "BLOCKED", "reason": "ROLE_NOT_ALLOWED", "role": v["role"]}
    # 3. منع التكرار
    data = _load()
    for f in data:
        if f["name"] == factory["name"] and f["phone"] == factory["phone"]:
            return {"status": "DUPLICATE", "total": len(data)}
    import time
    factory["added_at"] = int(time.time())
    factory["via"] = "KVR"
    factory["owner_id"] = v["owner_id"]
    data.append(factory)
    _save(data)
    return {"status": "SUCCESS", "factory": factory, "total": len(data)}

def list_factories(token: str):
    v = verify_token(token)
    if v["status"] != "OK":
        return {"status": "BLOCKED", "reason": v["reason"]}
    data = _load()
    # الموزع يشوف بس، والمصنع يشوف بس، والادمن يشوف الكل - دلوقتي بنرجع الكل للتبسيط
    return {"status": "OK", "total": len(data), "factories": data}

if __name__ == "__main__":
    print("Factories API OK - add_factory requires token")
