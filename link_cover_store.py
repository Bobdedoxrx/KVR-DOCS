# link_cover_store.py - ربط KVR-DOCS بـ COVER-STORE B2B
import os, glob

# مكان ملفات B2B - هنسحبها من الريبو التاني
COVER_STORE_PATH = "../review/cover-store/docs/B2B"

def load_b2b_docs():
    docs = {}
    for f in glob.glob(f"{COVER_STORE_PATH}/*.md"):
        name = os.path.basename(f)
        with open(f, encoding="utf-8") as file:
            docs[name] = file.read()
    return docs

def answer_from_docs(question, docs):
    q = question.lower()
    if "مصنع" in q or "factory" in q:
        return docs.get("01-FACTORY.md", "مفيش بيانات مصنع")
    if "موزع" in q or "distributor" in q:
        return docs.get("02-DISTRIBUTOR.md", "مفيش بيانات موزع")
    if "سعر" in q or "شحن" in q or "pricing" in q:
        return docs.get("03-PRICING-SHIPPING.md", "مفيش بيانات تسعير")
    if "ضمان" in q or "escrow" in q or "فلوس" in q:
        return docs.get("04-ESCROW.md", "مفيش بيانات ضمان")
    return "اسأل عن: مصنع، موزع، سعر/شحن، ضمان/فلوس"

def test():
    docs = load_b2b_docs()
    print(f"Loaded {len(docs)} B2B docs from COVER-STORE")
    for q in ["عايز ابقى مصنع", "عايز ابقى موزع", "كام سعر الشحن؟", "فلوسي مضمونة؟"]:
        print(f"\nQ: {q}")
        print(answer_from_docs(q, docs)[:200] + "...")

if __name__ == "__main__":
    test()
