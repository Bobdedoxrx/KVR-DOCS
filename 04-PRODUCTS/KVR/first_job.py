import json, time, uuid
from pathlib import Path
from kernel import consume_approval, EVIDENCE_DIR, sign, request_digest
from executor import execute_with_approval

DB_FILE = Path.home() / "KVR-DOCS/04-PRODUCTS/KVRAT.ai/factories.json"

def add_factory(factory):
    # 1. امنع التكرار من قاعدة البيانات الأول - مش من الـ digest
    factories = []
    if DB_FILE.exists():
        factories = json.loads(DB_FILE.read_text(encoding="utf-8"))
    for f in factories:
        if f["name"] == factory["name"]:
            return {"status": "DUPLICATE", "reason": "المصنع موجود بالفعل", "total": len(factories)}

    # 2. كل Job ليه ID فريد - عشان الـ digest ميكونش هو هو
    request = {"job": "add_factory", "job_id": str(uuid.uuid4()), "factory": factory}
    digest = request_digest(request)
    ev = {"request_digest": digest, "authority": "A2", "issued_at": int(time.time()), "expires_at": int(time.time())+300}
    ev["signature"] = sign(ev)
    p = EVIDENCE_DIR / f"add_factory_{uuid.uuid4().hex[:8]}.json"
    p.write_text(json.dumps(ev, ensure_ascii=False))
    
    result = execute_with_approval(p, request)
    if result["status"] != "EXECUTED":
        return {"status": "BLOCKED", "reason": result}
    
    factories.append({**factory, "added_at": int(time.time()), "via": "KVR"})
    DB_FILE.write_text(json.dumps(factories, ensure_ascii=False, indent=2))
    return {"status": "SUCCESS", "factory": factory, "total": len(factories)}

if __name__ == "__main__":
    # امسح القديم عشان نختبر نضيف
    DB_FILE.write_text("[]", encoding="utf-8")
    (EVIDENCE_DIR / "_consumed.json").unlink(missing_ok=True)
    f1 = {"name": "مصنع النور - الإسكندرية", "city": "الإسكندرية", "type": "بلاستيك", "phone": "01000000000"}
    f2 = {"name": "مصنع الأمل - القاهرة", "city": "القاهرة", "type": "مواد غذائية", "phone": "01111111111"}
    print("Job 1 - مصنع جديد:", add_factory(f1))
    print("Job 2 - مصنع تاني جديد:", add_factory(f2))
    print("Job 3 - نفس الأول تاني، لازم DUPLICATE:", add_factory(f1))
    print("\nالنهائي:", DB_FILE.read_text(encoding="utf-8"))
