import json
from pathlib import Path
from auth import verify_token, can_do

BASE = Path(__file__).parent

def _load_factories():
    return json.loads((BASE / "factories.json").read_text())

def ai_ask(token: str, question: str):
    # 1. التوكن صح؟
    v = verify_token(token)
    if v["status"] != "OK":
        return {"status": "BLOCKED", "reason": v["reason"], "answer": "التوكن غلط أو منتهي، مش هقدر أساعدك."}
    # 2. مسموحله يسأل AI؟
    if not can_do(v["role"], "view_my_matches"):
        return {"status": "BLOCKED", "reason": "ROLE_NOT_ALLOWED", "answer": "دورك مش مسموحله يسأل AI."}

    # 3. الـ AI هنا - بيفهم السؤال بالعربي
    q = question.lower()
    factories = _load_factories()
    results = []

    # كلمات البحث
    for f in factories:
        score = 0
        if "بلاستيك" in q and "بلاستيك" in f.get("type",""):
            score += 3
        if "غذائي" in q or "غذائية" in q or "اكل" in q:
            if "غذائي" in f.get("type",""):
                score += 3
        if f["city"] in q:
            score += 2
        if score > 0:
            results.append((score, f))

    results.sort(key=lambda x: x[0], reverse=True)

    if not results:
        return {"status": "OK", "role": v["role"], "answer": "ملقيتش مصنع مطابق لسؤالك، جرب تغير المدينة أو النوع.", "matches": []}

    # صياغة الرد بالعربي زي AI
    lines = [f"لقيت {len(results)} مصنع مناسب ليك:"]
    for i, (s, f) in enumerate(results[:3], 1):
        lines.append(f"{i}. {f['name']} - {f['type']} - {f['phone']}")
    lines.append("تحب أبعتلك تفاصيل أي واحد فيهم؟")

    return {"status": "OK", "role": v["role"], "answer": "\n".join(lines), "matches": [f for _, f in results[:3]]}

if __name__ == "__main__":
    print("AI Match OK - ai_ask(token, question)")
