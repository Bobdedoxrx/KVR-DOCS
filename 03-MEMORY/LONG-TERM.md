# K.V.R - Institutional Memory - Central Reference
# Status: A0 READ-ONLY REFERENCE - IMPLEMENTATION BLOCKED - NO A3
# Source: STATUS.md + docs/DECISIONS.md + governance/GOVERNANCE_MINIMUM_CONTRACT.md + Baseline 2026-12-13
# Rule: Build Once, Govern Always, Scale Forever.

## 1. الرؤية والهوية المؤسسية
- K.V.R هو النظام المؤسسي الأب - Institutional Parent System.
- KVRAT.ai هو منتج تابع - Subordinate Product - وليس مشروعًا مستقلًا.
- Backend مركزي مشترك. لا Backend مستقل لكل مشروع افتراضيًا.
- عزل المشروعات بـ: project_id + tenant + ownership + scopes.
- الهدف النهائي: أمر واحد من المحادثة: "K.V.R، أكمل تطوير تطبيق KVRAT.ai، وحدد الأولويات ونفّذ" - فيقوم النظام بالتحليل والتخطيط والتنفيذ المسموح به، ثم يعرض تقريرًا عند العودة.

## 2. المعمارية التقنية - الموجود فعلًا
- KVR Brain: فهم الأوامر والسياق - VALIDATED
- KVR Planner: تحويل الطلبات إلى خطط - PLANNED
- KVR Orchestrator: إدارة المهام - PLANNED
- Governance Kernel: التحكم في الصلاحيات - PLANNED - governance/kernel.py - 357 سطر
- KVR Executor: تنفيذ العمليات - PLANNED - runtime/executor.py - read-only adapter فقط
- KVR Auditor: التحقق والتدقيق - PLANNED
- Integrations: التواصل مع الأدوات - PLANNED
- Approval Service: governance/approval_service.py - 254 سطر - HMAC-SHA256 + TTL 300 + منع إعادة استخدام - سليم لكن يتيم
- Job Manager: runtime/job_manager.py - 364 سطر - ALLOWED_SCOPES server-side - لا يستهلك موافقة
- Gateway MCP: gateway/mcp/server.py - 301 سطر - local stdio - 6 أدوات A0 فقط
- Mobile Bridge: mobile-bridge/ + tools/shizuku/rish - هوية جهاز + Ed25519
- Central Ledger: runtime/event_ledger.py - قفل + سلسلة + idempotency + dual-write
- Background Worker: runtime/background_worker.py - موجود لكن غير مشغل - لا auto-start
- Network transport / ChatGPT connection: NOT IMPLEMENTED / NOT ESTABLISHED

## 3. المنتجات والمشروعات
- KVR-AGENT-CONTROL: المشروع الأب - التنفيذ الحالي
- KVRAT.ai: المنتج التابع - Pilot - أقصى صلاحية A1 - وضع READ_ONLY_WITH_DRAFT_REPORT
    - مسموح: فحص بنية + وثائق + manifests + Git status + تشخيصات غير مدمرة + تقرير مسودة في reports/drafts/
    - ممنوع: تعديل كود / اعتماديات / قاعدة بيانات / أسرار / هوية / صلاحيات / Git commit/push / نشر / تنفيذ خارجي

## 4. الهيكل الإداري والوكلاء - Registry
- KVR-BRAIN: Central Intelligence - A0 - VALIDATED
- KVR-PLANNER: Planning - A0 - PLANNED
- KVR-ORCHESTRATOR: Coordination - A1 - PLANNED
- KVR-GOVERNANCE: Governance - A0 - PLANNED
- KVR-EXECUTOR: Execution - A1 - PLANNED
- KVR-AUDITOR: Independent Audit - A0 - PLANNED
- KVR-INTEGRATIONS: Tool Integration - A1 - PLANNED
- لا يوجد أي وكيل ACTIVE - التفعيل يتطلب A3، و A3 معطلة حاليًا - Deadlock موثق

## 5. القرارات السابقة - من docs/DECISIONS.md
- D-001: K.V.R هو الأب المؤسسي
- D-002: KVRAT.ai منتج تابع
- D-003: Backend مركزي مشترك
- D-004: عزل بـ project_id / tenant / ownership / scopes
- D-005: موافقة بشرية إلزامية لـ A3
- D-006: ممنوع تصعيد ذاتي أو تعديل ذاتي
- D-007: G0 مكتمل - 39 اختبار - 38 PASS + 1 فشل متوقع
- D-008: allowed_scopes يجب أن يستخدم تحقق نوع صارم ومطابقة دقيقة - أولوية أمنية G1
- D-009: تغييرات G1 معزولة ومختبرة قبل الانتقال
- D-010: STATUS.md مرجع الحالة - DECISIONS.md سجل القرارات - README.md نظرة عامة
- D-011: G1 مكتمل - 42/42 PASS
- D-012: G1 موثق - 43/43 PASS - dual-write + idempotency
- D-013: G1.4/G1.5 مكتمل - 44 اختبار PASS - outbox + replay ذري
- D-014: G2 مكتمل - 54/54 PASS - Kernel + سياسة Authoritative - Adapters / Agents / تنفيذ خارجي / G3 لا تزال محظورة

## 6. سجل الإنجازات والمشكلات
### إنجازات مثبتة
- 118 اختبار PASS في الحالة الحالية
- Dual-write + Central Ledger INTACT + idempotency + pending outbox
- Kernel audit() بقفل + سلسلة + return - سليم
- Gateway: Ed25519 + nonce replay protection
- Approval Service: HMAC + TTL + منع إعادة استخدام - سليم

### مشكلات وفجوات مثبتة - من A0 تكميلي
- Governance: PROPOSED / NOT ACTIVATED
- Phase 08.2b: IMPLEMENTATION BLOCKED - لا A3
- الفجوة الواحدة: تم حلها: consume_approval() موجودة في Kernel - كوميت 72efb9c - 3/3 tests passed
- Kernel:145: DENY: AUTHENTICATED_APPROVAL_NOT_IMPLEMENTED لـ A2/A3
- verify_approval_binding: لا تتحقق من Signature / TTL / Digest / ALREADY_USED
- Executor: يمرر دائمًا approved=False + risk=low / reversible=True مفروضة
- Job Manager: يمرر دائمًا approved=False - لا يمرر approval_ref
- Gateway على الجهاز: بدون Job Tools - أدوات Job أُزيلت عمدًا من MCP لأن mobile:read لا يأذن بكتابة
- state/jobs/: فارغ - لا يوجد jobs.json - لا Job مسجل على الجهاز
- governance/approvals/: فارغ - لا Evidence مصدرة
- Phase 08.2 غير Commit - Working Tree فقط
- Patch LOCAL-INTERACTIVE: مرفوض وموثق كتجاوز - بصمة fbbbb51c... - لم يُطبق

## 7. الخطط المستقبلية - المراحل الثمانية
- المرحلة 1: توحيد الذاكرة - هذا الملف - توثيق فقط - بدون A3 - مكتمل بهذا الملف
- المرحلة 2: استكمال العقل المركزي - ربط المكونات الموجودة - تحتاج Phase 08.2b
- المرحلة 3: ربط ChatGPT بالعقل - Remote Transport مصادق عليه - غير موجود - يحتاج 5 شروط مسبقة من STATUS.md
- المرحلة 4: التنفيذ من الهاتف - استكمال Termux / Shizuku / Mobile Bridge / Gateway
- المرحلة 5: التنفيذ المستقل - Worker + process_jobs + دورة Analyze->Report
- المرحلة 6: الموافقات البشرية - A0/A1/A2/A3 - Phase 08.2b
- المرحلة 7: مركز العمليات - لوحة Jobs / Waiting / Blocked / Audit / موارد / وكلاء
- المرحلة 8: التشغيل المؤسسي - ربط KVRAT.ai / GitHub / Supabase / Vercel / n8n / Drive - بعد إثبات المراحل 2 و 6

## 8. القواعد الملزمة
- Analyze -> Plan -> Approve -> Execute -> Verify -> Document -> Report
- Default DENY - Fail-Closed - منع Replay - منع موافقة ذاتية
- توقيع الجهاز يثبت حيازة المفتاح، لا يثبت موافقة بشرية
- لا نعيد بناء ما أنجزناه، ولا نترك مكونًا موجودًا لمجرد أننا نستطيع إنشاء بديل له
- لا حذف / نشر إنتاجي / تغيير صلاحيات / أسرار دون الموافقات المطلوبة

## 9. ملفات المرجع
- STATUS.md - الحالة الحالية
- docs/DECISIONS.md - سجل القرارات
- governance/GOVERNANCE_MINIMUM_CONTRACT.md - العقد الأدنى
- reports/PHASE_08_2B_APPROVAL_INTEGRATION_PLAN.md - خطة 08.2b
- tests/test_phase082b_approval_integration_contract.py - الاختبار التعاقدي - 2 FAIL مثبتة للفجوة

Build Once, Govern Always, Scale Forever.
