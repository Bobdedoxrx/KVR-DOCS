# KVR-DOCS - المصدر الوحيد للحقيقة

مشروع توثيق موحد لـ KVR. كل الرؤية والمعمارية والحوكمة والذاكرة في مكان واحد.

## الهيكل

| المجلد / الملف | الوصف | السطور |
| --- | --- | --- |
| 00-VISION/VISION.md | الرؤية + الدستور + PITCH + PROFILE | 618 |
| 01-ARCHITECTURE/ARCHITECTURE.md | المعمارية الكاملة | 2018 |
| 02-GOVERNANCE/ | القواعد والحوكمة | - |
| 03-MEMORY/MEMORY.md | فهرس الذاكرة - ابدأ من هنا | 17 |
| 03-MEMORY/WORKING.md | الذاكرة القريبة - كل جلسة | 11 |
| 03-MEMORY/EPISODIC.md | الذاكرة المتوسطة - كل مشروع | 11 |
| 03-MEMORY/LONG-TERM.md | الذاكرة البعيدة - القواعد الثابتة + القرارات D-001 لـ D-014 | 107 |
| 04-CONTEXT/master-context.md | السياق الرئيسي - ممنوع التعديل اليدوي | 7844 |
| 05-OPERATIONS/OPERATIONS.md | التشغيل والصيانة | 25 |
| CHANGELOG.md | سجل التغييرات | - |
| OWNERS.md | مين مسؤول عن ايه | - |

## القواعد الذهبية
1. KVR-DOCS هو المصدر الوحيد للحقيقة.
2. ممنوع تعديل `master-context.md` يدوياً.
3. أي تعديل لازم يتسجل في `CHANGELOG.md`.
4. أي تعديل لازم يعدي على المالك في `OWNERS.md`.
5. VISION + ARCHITECTURE = ملف واحد. MEMORY = 3 طبقات + فهرس.

## ازاي تستخدمه
```bash
# تشوف الرؤية
cat 00-VISION/VISION.md

# تشوف المعمارية
cat 01-ARCHITECTURE/ARCHITECTURE.md

# تشوف الميموري - ابدأ من الفهرس
cat 03-MEMORY/MEMORY.md
