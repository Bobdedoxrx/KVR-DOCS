# KVR-DOCS - المصدر الوحيد للحقيقة

مشروع توثيق موحد لـ KVR. كل الرؤية والمعمارية والحوكمة والذاكرة في مكان واحد.

## الهيكل

| المجلد / الملف | الوصف | السطور |
| --- | --- | --- |
| 00-VISION/VISION.md | الرؤية + الدستور + PITCH + PROFILE | 618 |
| 01-ARCHITECTURE/ARCHITECTURE.md | المعمارية الكاملة (System + AI + Backend + DB + Frontend + Runtime) | 2018 |
| 02-GOVERNANCE/ | القواعد والحوكمة | - |
| 03-MEMORY/ | الذاكرة والسياق | - |
| 04-CONTEXT/master-context.md | السياق الرئيسي - ممنوع التعديل اليدوي | 7844 |
| 05-OPERATIONS/OPERATIONS.md | التشغيل والصيانة | 25 |
| CHANGELOG.md | سجل التغييرات | - |
| OWNERS.md | مين مسؤول عن ايه | - |

## القواعد الذهبية
1. KVR-DOCS هو المصدر الوحيد للحقيقة.
2. ممنوع تعديل `master-context.md` يدوياً.
3. أي تعديل لازم يتسجل في `CHANGELOG.md`.
4. أي تعديل لازم يعدي على المالك في `OWNERS.md`.

## ازاي تستخدمه
```bash
# تشوف الرؤية
cat 00-VISION/VISION.md

# تشوف المعمارية
cat 01-ARCHITECTURE/ARCHITECTURE.md

# تشوف اخر تغييرات
cat CHANGELOG.md
