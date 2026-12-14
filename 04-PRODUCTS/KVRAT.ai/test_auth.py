from auth import issue_token, verify_token, can_do, revoke_token

# 1. اصدار توكن مصنع
f = issue_token("factory-001", "factory")
print("Factory token:", f["api_token"][:12] + "...")
print("Verify factory:", verify_token(f["api_token"])["status"])

# 2. اصدار توكن موزع
d = issue_token("dist-001", "distributor")
print("Distributor token:", d["api_token"][:12] + "...")
print("Verify dist:", verify_token(d["api_token"])["status"])

# 3. توكن غلط لازم يترفض
print("Wrong token:", verify_token("KVR-WRONG")["status"])

# 4. صلاحيات
print("Factory can add_factory:", can_do("factory", "add_factory"))
print("Distributor can add_factory (لازم False):", can_do("distributor", "add_factory"))
print("Distributor can view_my_matches:", can_do("distributor", "view_my_matches"))

# 5. سحب التوكن
print("Revoke:", revoke_token(f["api_token"])["status"])
print("After revoke (لازم BLOCKED):", verify_token(f["api_token"])["status"])
print("النتيجة الصح: OK + OK + BLOCKED + True + False + True + REVOKED + BLOCKED")
