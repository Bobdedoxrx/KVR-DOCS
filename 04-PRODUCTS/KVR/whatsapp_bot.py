import json, re
from pathlib import Path

BASE = Path.home() / "KVR-DOCS/04-PRODUCTS/KVRAT.ai"
def _load(f):
    p = BASE / f
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else []

# توكنات الموزعين - أول 500 مجاني
TOKENS = {
    "01222222222": {"name": "موزع القاهرة الكبير", "plan": "FREE", "used_today": 0, "limit": 10, "token": "KVR-CAI-001"},
    "01555555555": {"name": "موزع الإسكندرية الأول", "plan": "FREE", "used_today": 0, "limit": 10, "token": "KVR-ALX-002"},
}

def understand(text):
    text = text.lower()
    city = "الإسكندرية" if "الإسكندرية" in text else "القاهرة" if "القاهرة" in text or "قاهرة" in text else "الإسكندرية" if "قليوبية" in text else None
    typ = "بلاستيك" if "بلاستيك" in text or "جراكن" in text or "جركن" in text else "عام"
    return city, typ

def whatsapp_reply(phone, message):
    user = TOKENS.get(phone)
    if not user:
        return "أهلا بيك في KVRAT.ai 👋\nانت مش مسجل. ابعت اسمك ومدينتك للتسجيل المجاني - أول 500 مجاني."
    if user["used_today"] >= user["limit"]:
        return f"خلصت أسئلتك المجانية النهاردة ({user['limit']}).\nاشترك في الباقة المدفوعة لأسئلة مفتوحة. التوكن: {user['token']}"
    city, typ = understand(message)
    if not city:
        return "عايز مصنع فين؟ اكتب مثلا: عايز مصنع بلاستيك في الإسكندرية"
    facts = _load("factories.json")
    results = [f for f in facts if f["city"] == city or (city=="الإسكندرية" and f["city"]=="الإسكندرية")]
    if typ != "عام":
        results = [f for f in results if f["type"] == typ or f["type"]=="عام"]
    user["used_today"] += 1
    if not results:
        return f"ملقيتش مصنع {typ} في {city} دلوقتي. هبلغك أول ما واحد يتسجل."
    out = f"لقيتلك {len(results)} مصنع في {city}:\n"
    for i, f in enumerate(results, 1):
        out += f"{i}- {f['name']} - {f['type']} - {f['phone']}\n"
    out += f"\nالتوكن: {user['token']} | فاضلك {user['limit']-user['used_today']} أسئلة النهاردة | باقتك: {user['plan']}"
    return out

if __name__ == "__main__":
    print("--- محاكاة واتساب ---")
    print("الموزع:", whatsapp_reply("01555555555", "عايز مصنع بلاستيك في الإسكندرية"))
    print("\nالموزع:", whatsapp_reply("01222222222", "عاوز حد بيعمل جراكن في الإسكندرية"))
    print("\nرقم غريب:", whatsapp_reply("01000000000", "عايز مصنع"))
