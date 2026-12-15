import os, json, urllib.request

def ai_understand(text):
    key = os.getenv("GEMINI_API_KEY", "")
    # لو مفيش مفتاح، استخدم الفهم البسيط
    if not key:
        return None
    try:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent?key={key}"
        prompt = f"استخرج من رسالة الموزع دي JSON فقط: {{\"city\": \"الإسكندرية او القاهرة او الإسكندرية او الجيزة او null\", \"type\": \"بلاستيك او عام او null\"}} الرسالة: {text}"
        data = json.dumps({"contents": [{"parts": [{"text": prompt}]}]}).encode()
        req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=30) as r:
            res = json.loads(r.read())
            txt = res["candidates"][0]["content"]["parts"][0]["text"]
            # شيل أي ```json
            txt = txt.replace("```json","").replace("```","").strip()
            return json.loads(txt)
    except Exception as e:
        print("Gemini fallback:", e)
        return None

if __name__ == "__main__":
    print(ai_understand("عاوز حد بيعمل جراكن في الإسكندرية"))
    print("لو طبع None يبقى مفيش مفتاح وده طبيعي، البوت هيفضل شغال بالطريقة القديمة")
