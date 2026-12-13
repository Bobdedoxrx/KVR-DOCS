# KVRAT.ai - منظومة ربط المصانع والموزعين
- البداية: بنها - القليوبية - القاهرة - الجيزة
- المحرك: KVR Kernel + consume_approval()
- القاعدة: لا تنفيذ بدون موافقة، لا تكرار، لا مصنع بدون موزع

## البيانات الحية
- factories.json: 2 مصنع
- distributors.json: 2 موزع
- matches.json: 4 مطابقة

## Jobs
- add_factory - first_job.py
- add_distributor - second_job.py
- match_factory_to_distributor - second_job.py

## اختبار كامل
cd ../KVR && python3 first_job.py && python3 second_job.py
