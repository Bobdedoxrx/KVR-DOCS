from auth import issue_token
from factories_api import add_factory, list_factories

# توكن مصنع - مسموح يضيف
ft = issue_token("factory-100", "factory")["api_token"]
# توكن موزع - مش مسموح يضيف
dt = issue_token("dist-100", "distributor")["api_token"]

print("1. مصنع بيضيف (لازم SUCCESS):", add_factory(ft, {"name": "مصنع الاختبار - طنطا", "city": "طنطا", "type": "بلاستيك", "phone": "01222222222"})["status"])
print("2. نفس المصنع تاني (لازم DUPLICATE):", add_factory(ft, {"name": "مصنع الاختبار - طنطا", "city": "طنطا", "type": "بلاستيك", "phone": "01222222222"})["status"])
print("3. موزع بيحاول يضيف (لازم BLOCKED):", add_factory(dt, {"name": "مصنع ممنوع", "city": "القاهرة", "type": "غذائي", "phone": "01333333333"})["status"])
print("4. من غير توكن (لازم BLOCKED):", add_factory("", {"name": "مصنع ممنوع", "city": "القاهرة", "type": "غذائي", "phone": "01333333333"})["status"])
print("5. توكن غلط (لازم BLOCKED):", add_factory("KVR-WRONG", {"name": "مصنع ممنوع", "city": "القاهرة", "type": "غذائي", "phone": "01333333333"})["status"])
print("6. موزع بيشوف المصانع (لازم OK):", list_factories(dt)["status"])
print("النتيجة الصح: SUCCESS + DUPLICATE + BLOCKED + BLOCKED + BLOCKED + OK")
