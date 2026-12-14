import json
from pathlib import Path

BASE = Path.home() / "KVR-DOCS/04-PRODUCTS/KVRAT.ai"
def _load(f):
    p = BASE / f
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else []

TOKENS = {
    "01222222222": {"name": "موزع القاهرة الكبير", "plan": "FREE", "used_today": 0, "limit": 10, "token": "KVR-CAI-001"},
    "01555555555": {"name": "موزع الإسكندرية الأول", "plan": "FREE", "used_today": 0, "limit": 10, "token": "KVR-ALX-002"},
    "00966500000000": {"name": "Dubai Distributor", "plan": "FREE", "used_today": 0, "limit": 10, "token": "KVR-DXB-003"},
}

# خريطة المدن - عربي <-> انجليزي
CITIES = {
    "الإسكندرية": "Alexandria", "Alexandria": "الإسكندرية", "alexandria": "الإسكندرية",
    "القاهرة": "Cairo", "Cairo": "القاهرة", "cairo": "القاهرة",
    "الإسكندرية": "Alexandria", "Alexandria": "الإسكندرية", "qalyubia": "الإسكندرية",
    "الجيزة": "Giza", "Giza": "الجيزة", "giza": "الجيزة",
    "دبي": "Dubai", "Dubai": "دبي", "dubai": "دبي",
}
TYPES = {
    "بلاستيك": "Plastic", "Plastic": "بلاستيك", "plastic": "بلاستيك",
    "جراكن": "Plastic", "جركن": "Plastic", "jerrycan": "بلاستيك", "jerrycans": "بلاستيك",
    "عام": "General", "General": "عام", "general": "عام",
    "مواد غذائية": "Food", "Food": "مواد غذائية", "food": "مواد غذائية",
}

def detect_lang(text):
    # لو فيه حروف عربية -> عربي، غير كده انجليزي
    for ch in text:
        if '\u0600' <= ch <= '\u06FF':
            return "ar"
    return "en"

def understand(text):
    lang = detect_lang(text)
    low = text.lower()
    city = None
    typ = "عام"
    for k, v in CITIES.items():
        if k.lower() in low or k in text:
            # رجع الاسم بالعربي اللي في الداتا
            city = v if v in ["الإسكندرية","القاهرة","الإسكندرية","الجيزة","دبي"] else k
            if city in ["Alexandria","Cairo","Alexandria","Giza","Dubai"]:
                # حول للعربي
                for kk, vv in CITIES.items():
                    if vv == city and kk in ["الإسكندرية","القاهرة","الإسكندرية","الجيزة","دبي"]:
                        city = kk
                        break
            break
    for k in TYPES:
        if k.lower() in low:
            typ = TYPES[k] if TYPES[k] in ["بلاستيك","عام","مواد غذائية"] else k
            if typ in ["Plastic","General","Food"]:
                for kk, vv in TYPES.items():
                    if vv == typ and kk in ["بلاستيك","عام","مواد غذائية"]:
                        typ = kk
                        break
            break
    return lang, city, typ

def reply(phone, message):
    lang, city, typ = understand(message)
    user = TOKENS.get(phone)
    if not user:
        if lang == "en":
            return "Welcome to KVRAT.ai 👋\nYou are not registered. Send your name + city for FREE registration - first 500 FREE."
        return "أهلا بيك في KVRAT.ai 👋\nانت مش مسجل. ابعت اسمك ومدينتك للتسجيل المجاني - أول 500 مجاني."
    if user["used_today"] >= user["limit"]:
        if lang == "en":
            return f"You finished your free questions today ({user['limit']}).\nSubscribe for unlimited. Token: {user['token']}"
        return f"خلصت أسئلتك المجانية النهاردة ({user['limit']}).\nاشترك للأسئلة المفتوحة. التوكن: {user['token']}"
    if not city:
        if lang == "en":
            return "Where do you need a factory? Example: I need plastic factory in Alexandria"
        return "عايز مصنع فين؟ اكتب مثلا: عايز مصنع بلاستيك في الإسكندرية"
    facts = _load("factories.json")
    results = [f for f in facts if f["city"] == city or (city=="الإسكندرية" and f["city"]=="الإسكندرية")]
    if typ != "عام":
        results = [f for f in results if f["type"] == typ]
    user["used_today"] += 1
    if not results:
        if lang == "en":
            return f"No {typ} factory in {CITIES.get(city, city)} yet. We will notify you when one registers."
        return f"ملقيتش مصنع {typ} في {city} دلوقتي. هبلغك أول ما واحد يتسجل."
    if lang == "en":
        out = f"Found {len(results)} factory in {CITIES.get(city, city)}:\n"
        for i, f in enumerate(results, 1):
            en_city = CITIES.get(f["city"], f["city"])
            en_type = TYPES.get(f["type"], f["type"])
            out += f"{i}- {f['name']} - {en_type} - {en_city} - {f['phone']}\n"
        out += f"\nToken: {user['token']} | Left: {user['limit']-user['used_today']} today | Plan: {user['plan']}"
    else:
        out = f"لقيتلك {len(results)} مصنع في {city}:\n"
        for i, f in enumerate(results, 1):
            out += f"{i}- {f['name']} - {f['type']} - {f['phone']}\n"
        out += f"\nالتوكن: {user['token']} | فاضلك {user['limit']-user['used_today']} أسئلة النهاردة | باقتك: {user['plan']}"
    return out

if __name__ == "__main__":
    print("--- AR ---")
    print(reply("01555555555", "عايز مصنع بلاستيك في الإسكندرية"))
    print("\n--- EN ---")
    print(reply("00966500000000", "I need plastic factory in Alexandria"))
    print("\n--- EN 2 ---")
    print(reply("00966500000000", "I need food factory in Cairo"))
    print("\n--- AR 2 ---")
    print(reply("01222222222", "عايز مصنع مواد غذائية في القاهرة"))
