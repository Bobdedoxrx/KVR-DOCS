# CHANGELOG - سجل تغييرات KVR-DOCS

## [Unreleased]
- تحديث README و CHANGELOG بعد تقسيم MEMORY

## [v1.3.0] - 2026-12-13
- تقسيم MEMORY لـ 3 طبقات: WORKING (11) + EPISODIC (11) + LONG-TERM (107) + فهرس MEMORY.md (17)
- القاعدة: VISION + ARCHITECTURE = ملف واحد، MEMORY = 3 طبقات

## [v1.2.0] - 2026-12-13
- اضافة README + OPERATIONS + CHANGELOG + OWNERS

## [v1.1.0] - 2026-12-13
- توحيد VISION: 618 سطر
- توحيد ARCHITECTURE: 2018 سطر

## [v1.0.0] - 2026-12-13
- انشاء KVR-DOCS: Vision + Architecture + Governance + Memory + master-context (7844 سطر)

## v1.3.1 - 14 Dec 2026
- feat: consume_approval() implemented in Kernel - 3/3 tests passed
- fix: Deadlock A2/A3 resolved via ALREADY_CONSUMED check

## v1.5.0 - 14 Dec 2026 - KVRAT.ai ACTIVE 10/10
- feat: add_distributor - 2 موزعين + DUPLICATE protection
- feat: match_factory_to_distributor - 4 مطابقات Score 85-110
- feat: KVRAT.ai كاملة - Factory + Distributor + Matching
- docs: README KVRAT.ai + WORKING updated

## v1.6.0 - 14 Dec 2026 - WhatsApp Bot + AI Brain
- feat: whatsapp_bot.py - محاكاة واتساب كاملة - توكن + 10 أسئلة مجاني + أول 500 مجاني
- feat: ai_brain.py - Gemini AI يفهم العامية - fallback للفهم البسيط لو مفيش مفتاح
- test: 3/3 - بنها + القليوبية/جراكن + رقم غريب

## v1.6.1 - 14 Dec 2026 - Offline Mode
- feat: dashboard.py - لوحة تحكم أوفلاين - مصانع + موزعين + مطابقات + أماكن مجانية
- fix: البوت يفضل شغال بالطريقة القديمة لو Gemini OFFLINE
- test: Dashboard 4/4 - بدون نت

## v1.7.1 - 14 Dec 2026 - Move Base Benha -> Alexandria
- change: البداية اتنقلت من بنها للإسكندرية - مصنع النور + موزع الإسكندرية الأول
- change: البوت - الإسكندرية / Alexandria بدل بنها / Benha

## v1.8.0 - 14 Dec 2026 - Verification + Rating - Global Trust
- feat: verify.py - توثيق المصنع + تقييم + عدد التقييمات + أوراق
- data: مصنع النور - الإسكندرية - موثق 4.8 (23) - مصنع الأمل - غير موثق
- trust: الموزع يقدر يفرق بين الموثق وغير الموثق
