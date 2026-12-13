from kernel import consume_approval, EVIDENCE_DIR, sign, request_digest
import json, time
req = {"job": "test-1", "action": "run"}
d = request_digest(req)
ev = {"request_digest": d, "authority": "A2", "issued_at": int(time.time()), "expires_at": int(time.time())+60}
ev["signature"] = sign(ev)
p = EVIDENCE_DIR / "test1.json"
p.write_text(json.dumps(ev))
print("1:", consume_approval(p, req))
print("2 - مكرر لازم يرفض:", consume_approval(p, req))
print("3 - طلب غلط لازم يرفض:")
try:
    consume_approval(p, {"job": "other"})
except Exception as e:
    print("   رفض صح:", e)
