# Executor - بيستخدم نفس consume_approval بتاع Kernel
from kernel import consume_approval

def execute_with_approval(path, request):
    """Executor مينفذش غير بعد ما Kernel يوافق"""
    result = consume_approval(path, request)
    if result["status"] == "OK":
        return {"status": "EXECUTED", "digest": result["digest"]}
    return {"status": "BLOCKED", "reason": result["status"]}

if __name__ == "__main__":
    print("Executor OK - uses Kernel.consume_approval")
