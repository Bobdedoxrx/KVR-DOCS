import json, hashlib, secrets, time
from pathlib import Path

BASE = Path(__file__).parent
TOKENS_FILE = BASE / "tokens.json"

def _load():
    if not TOKENS_FILE.exists():
        return {}
    try:
        return json.loads(TOKENS_FILE.read_text())
    except:
        return {}

def _save(data):
    TOKENS_FILE.write_text(json.dumps(data, ensure_ascii=False, indent=2))

def _hash(token: str) -> str:
    return hashlib.sha256(token.encode()).hexdigest()

def issue_token(owner_id: str, role: str, days: int = 90):
    """اصدار توكن جديد لمصنع او موزع"""
    if role not in ("factory", "distributor", "admin"):
        raise ValueError("INVALID_ROLE")
    raw = "KVR-" + secrets.token_urlsafe(24)
    data = _load()
    data[_hash(raw)] = {
        "owner_id": owner_id,
        "role": role,
        "created_at": int(time.time()),
        "expires_at": int(time.time()) + days*86400,
        "active": True
    }
    _save(data)
    # بنرجع التوكن الحقيقي مرة واحدة بس، بعد كده بنحفظ الهاش بس
    return {"owner_id": owner_id, "role": role, "api_token": raw}

def verify_token(token: str):
    """التحقق من التوكن"""
    if not token or not isinstance(token, str):
        return {"status": "BLOCKED", "reason": "TOKEN_MISSING"}
    data = _load()
    rec = data.get(_hash(token))
    if not rec:
        return {"status": "BLOCKED", "reason": "TOKEN_INVALID"}
    if not rec.get("active"):
        return {"status": "BLOCKED", "reason": "TOKEN_REVOKED"}
    if int(time.time()) > rec.get("expires_at", 0):
        return {"status": "BLOCKED", "reason": "TOKEN_EXPIRED"}
    return {"status": "OK", "owner_id": rec["owner_id"], "role": rec["role"]}

def revoke_token(token: str):
    data = _load()
    h = _hash(token)
    if h in data:
        data[h]["active"] = False
        _save(data)
        return {"status": "REVOKED"}
    return {"status": "NOT_FOUND"}

def can_do(role: str, action: str) -> bool:
    perms = {
        "factory": ["add_factory", "view_my_matches"],
        "distributor": ["view_my_matches"],
        "admin": ["add_factory", "view_my_matches", "view_all", "revoke"]
    }
    return action in perms.get(role, [])

if __name__ == "__main__":
    print("Auth OK - issue_token + verify_token ready")
