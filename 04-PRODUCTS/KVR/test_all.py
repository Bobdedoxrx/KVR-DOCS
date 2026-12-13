from kernel import consume_approval, EVIDENCE_DIR, sign, request_digest
from job_manager import approve_job
from executor import execute_with_approval
import json, time

# امسح القديم عشان نختبر من جديد
import pathlib
for f in EVIDENCE_DIR.glob("*.json"):
    if f.name != "_consumed.json":
        f.unlink()
(EVIDENCE_DIR / "_consumed.json").unlink(missing_ok=True)

req = {"job": "job-100", "action": "deploy"}
d = request_digest(req)
ev = {"request_digest": d, "authority": "A3", "issued_at": int(time.time()), "expires_at": int(time.time())+60}
ev["signature"] = sign(ev)
p = EVIDENCE_DIR / "job100.json"
p.write_text(json.dumps(ev))

print("Kernel:", consume_approval(p, req)["status"])
print("Job Manager - لازم يرفض مكرر:", approve_job(p, req)["status"])
print("Executor - لازم يرفض مكرر:", execute_with_approval(p, req)["status"])
print("النتيجة الصح: OK + ALREADY_CONSUMED + BLOCKED")
