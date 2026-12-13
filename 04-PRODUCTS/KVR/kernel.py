import json, hmac, hashlib, time
from pathlib import Path

EVIDENCE_DIR = Path.home() / "KVR-DOCS/04-PRODUCTS/KVR/evidence"
EVIDENCE_DIR.mkdir(parents=True, exist_ok=True)
CONSUMED_FILE = EVIDENCE_DIR / "_consumed.json"
MAX_TTL = 300  # 5 دقائق
SECRET = "KVR-DEV-SECRET-CHANGE-ME"

def request_digest(request: dict) -> str:
    s = json.dumps(request, sort_keys=True, ensure_ascii=False)
    return hashlib.sha256(s.encode()).hexdigest()

def sign(evidence: dict) -> str:
    s = json.dumps(evidence, sort_keys=True, ensure_ascii=False)
    return hmac.new(SECRET.encode(), s.encode(), hashlib.sha256).hexdigest()

def _load_consumed():
    if not CONSUMED_FILE.exists():
        return set()
    try:
        return set(json.loads(CONSUMED_FILE.read_text()))
    except:
        return set()

def _mark_consumed(digest: str):
    c = _load_consumed()
    c.add(digest)
    CONSUMED_FILE.write_text(json.dumps(list(c)))

def consume_approval(path, request):
    # 1. منع التنفيذ المكرر - دي اللي كانت ناقصة
    digest = request_digest(request)
    if digest in _load_consumed():
        return {"status": "ALREADY_CONSUMED", "digest": digest}

    # 2. التحقق من المسار
    path = Path(path).resolve()
    if path.parent != EVIDENCE_DIR.resolve():
        raise PermissionError("EVIDENCE_PATH_NOT_ALLOWED")

    evidence = json.loads(path.read_text(encoding="utf-8"))
    signature = evidence.pop("signature", None)
    if not isinstance(signature, str):
        raise ValueError("SIGNATURE_MISSING")
    if not hmac.compare_digest(signature, sign(evidence)):
        raise PermissionError("SIGNATURE_INVALID")
    if evidence.get("request_digest") != digest:
        raise PermissionError("REQUEST_BINDING_MISMATCH")
    if evidence.get("authority") not in ("A2", "A3"):
        raise PermissionError("INVALID_AUTHORITY")

    now = int(time.time())
    if now > evidence.get("expires_at", 0):
        raise PermissionError("APPROVAL_EXPIRED")
    if evidence.get("issued_at", 0) > now + 10:
        raise PermissionError("INVALID_ISSUED_AT")
    if evidence.get("expires_at", 0) - evidence.get("issued_at", 0) > MAX_TTL:
        raise PermissionError("TTL_EXCEEDED")

    # 3. علم عليها انها اتنفذت مرة واحدة بس
    _mark_consumed(digest)
    return {"status": "OK", "digest": digest, "authority": evidence.get("authority"), "evidence": evidence}

if __name__ == "__main__":
    print("Kernel OK - consume_approval ready")
