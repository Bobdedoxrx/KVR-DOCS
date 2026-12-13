# Job Manager - بيستخدم نفس consume_approval بتاع Kernel
from kernel import consume_approval

def approve_job(path, request):
    """Job Manager بيستدعي Kernel، مش بيعيد اختراع الدالة"""
    return consume_approval(path, request)

if __name__ == "__main__":
    print("Job Manager OK - uses Kernel.consume_approval")
