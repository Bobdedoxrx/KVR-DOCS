from auth import issue_token
from ai_match import ai_ask

dt = issue_token("dist-200", "distributor")["api_token"]
ft = issue_token("factory-200", "factory")["api_token"]

print("=== 1. موزع بيسأل صح ===")
r = ai_ask(dt, "عايز مصنع بلاستيك في بنها")
print(r["answer"])
print()

print("=== 2. موزع بيسأل عن غذائي في القاهرة ===")
r = ai_ask(dt, "عايز مصنع مواد غذائية في القاهرة")
print(r["answer"])
print()

print("=== 3. توكن غلط ===")
r = ai_ask("KVR-WRONG", "عايز مصنع بلاستيك في بنها")
print(r["answer"])
print()

print("=== 4. مصنع بيسأل ===")
r = ai_ask(ft, "عايز مصنع بلاستيك في بنها")
print(r["answer"])
