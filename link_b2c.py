# link_b2c.py - ربط B2C بالبوت
import glob, os
PATH = "../review/cover-store/docs/B2C"
def load_b2c():
    docs = {}
    for f in glob.glob(f"{PATH}/*.md"):
        docs[os.path.basename(f)] = open(f, encoding="utf-8").read()
    return docs
def answer_b2c(q, docs):
    q = q.lower()
    if "كفر" in q or "منتج" in q or "سعر" in q:
        return docs.get("01-PRODUCTS.md")
    if "مقاس" in q or "اختار" in q:
        return docs.get("02-HOW-TO-CHOOSE.md")
    if "اشتري" in q or "تتبع" in q or "شحنتي" in q:
        return docs.get("03-HOW-TO-BUY.md")
    if "ارجع" in q or "ضمان" in q:
        return docs.get("04-RETURNS.md")
    return "اسأل عن: كفر، مقاس، اشتري، ارجع"
def test():
    docs = load_b2c()
    print(f"Loaded {len(docs)} B2C docs")
    for q in ["عايز كفر موبايل", "اختار مقاسي ازاي؟", "عايز اشتري", "عايز ارجع"]:
        print(f"\nQ: {q}\n{answer_b2c(q, docs)[:150]}...")
if __name__ == "__main__":
    test()
