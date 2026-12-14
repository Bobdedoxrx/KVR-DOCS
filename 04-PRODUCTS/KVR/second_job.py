import json, time, uuid
from pathlib import Path
from kernel import EVIDENCE_DIR, sign, request_digest
from executor import execute_with_approval

BASE = Path.home() / "KVR-DOCS/04-PRODUCTS/KVRAT.ai"
DIST_FILE = BASE / "distributors.json"
FACT_FILE = BASE / "factories.json"
MATCH_FILE = BASE / "matches.json"

def _load(f):
    if not f.exists(): return []
    return json.loads(f.read_text(encoding="utf-8"))

def _save(f, data):
    f.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

def add_distributor(dist):
    dists = _load(DIST_FILE)
    for d in dists:
        if d["name"] == dist["name"]:
            return {"status": "DUPLICATE", "total": len(dists)}
    req = {"job": "add_distributor", "job_id": str(uuid.uuid4()), "dist": dist}
    digest = request_digest(req)
    ev = {"request_digest": digest, "authority": "A2", "issued_at": int(time.time()), "expires_at": int(time.time())+300}
    ev["signature"] = sign(ev)
    p = EVIDENCE_DIR / f"dist_{uuid.uuid4().hex[:8]}.json"
    p.write_text(json.dumps(ev, ensure_ascii=False))
    res = execute_with_approval(p, req)
    if res["status"] != "EXECUTED":
        return {"status": "BLOCKED", "reason": res}
    dists.append({**dist, "added_at": int(time.time()), "via": "KVR"})
    _save(DIST_FILE, dists)
    return {"status": "SUCCESS", "dist": dist, "total": len(dists)}

def match_factory_to_distributor():
    facts = _load(FACT_FILE)
    dists = _load(DIST_FILE)
    matches = []
    # قاعدة الربط: نفس المدينة أو القاهرة تخدم الإسكندرية والعكس
    for f in facts:
        for d in dists:
            score = 0
            if f["city"] == d["city"]: score = 100
            elif {f["city"], d["city"]} <= {"الإسكندرية", "القاهرة"}: score = 85
            else: score = 60
            # لو نوع المصنع مناسب للموزع
            if d.get("specialty") in [f["type"], "عام"]:
                score += 10
            if score >= 85:
                matches.append({"factory": f["name"], "factory_city": f["city"], "factory_type": f["type"], "distributor": d["name"], "dist_city": d["city"], "score": score, "status": "MATCHED", "matched_at": int(time.time())})
    _save(MATCH_FILE, matches)
    return matches

if __name__ == "__main__":
    d1 = {"name": "موزع القاهرة الكبير", "city": "القاهرة", "specialty": "عام", "phone": "01222222222"}
    d2 = {"name": "موزع الإسكندرية الأول", "city": "الإسكندرية", "specialty": "بلاستيك", "phone": "01555555555"}
    print("Dist 1:", add_distributor(d1))
    print("Dist 2:", add_distributor(d2))
    print("Dist 3 - مكرر:", add_distributor(d1))
    print("\nالمطابقات:")
    for m in match_factory_to_distributor():
        print(f"✅ {m['factory']} ({m['factory_city']}) -> {m['distributor']} ({m['dist_city']}) Score: {m['score']}")
