Last updated: 2026-12-06

# مكتبة iamdata للغة APL

مكتبة iamdata للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `iamdata`.

## التثبيت

```
عمار مكتبة تحميل iamdata
```

أو من داخل مشروعك:

```apl
استورد iamdata
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `iamdata`، فلازم تكون متسطبة:

```
pip install iamdata
```

## الكلمات اللي بتضيفها

**20 عنصراً عربياً** (الدوال: 20، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يامداتا_IAM_بيانات` | `iamdata.IAMData` | دالة |
| `يامداتا_IAM_بيانات_بيانات_فيرسيون` | `iamdata.IAMData.data_version` | دالة |
| `يامداتا_IAM_بيانات_بيانات_وبداتيد_عند` | `iamdata.IAMData.data_updated_at` | دالة |
| `يامداتا_اكتيونس_اكتيونس` | `iamdata.actions.Actions` | دالة |
| `يامداتا_اكتيونس_اكتيونس_اكتيون_يكسيستس` | `iamdata.actions.Actions.action_exists` | دالة |
| `يامداتا_اكتيونس_اكتيونس_جلب_اكتيون_ديتيلس` | `iamdata.actions.Actions.get_action_details` | دالة |
| `يامداتا_اكتيونس_اكتيونس_جلب_اكتيونس_فور_سيرفيك` | `iamdata.actions.Actions.get_actions_for_service` | دالة |
| `يامداتا_ريساورسيس_ريساورسيس` | `iamdata.resources.Resources` | دالة |
| `يامداتا_ريساورسيس_ريساورسيس_جلب_ريساورك_أنواع_فور_سيرفيك` | `iamdata.resources.Resources.get_resource_types_for_service` | دالة |
| `يامداتا_ريساورسيس_ريساورسيس_جلب_ريساورك_نوع_ديتيلس` | `iamdata.resources.Resources.get_resource_type_details` | دالة |
| `يامداتا_ريساورسيس_ريساورسيس_ريساورك_نوع_يكسيستس` | `iamdata.resources.Resources.resource_type_exists` | دالة |
| `يامداتا_سيرفيسيس_سيرفيسيس` | `iamdata.services.Services` | دالة |
| `يامداتا_سيرفيسيس_سيرفيسيس_جلب_سيرفيك_اسم` | `iamdata.services.Services.get_service_name` | دالة |
| `يامداتا_سيرفيسيس_سيرفيسيس_جلب_سيرفيك_مفاتيح` | `iamdata.services.Services.get_service_keys` | دالة |
| `يامداتا_سيرفيسيس_سيرفيسيس_سيرفيك_يكسيستس` | `iamdata.services.Services.service_exists` | دالة |
| `يامداتا_كونديتيونس_كونديتيونس` | `iamdata.conditions.Conditions` | دالة |
| `يامداتا_كونديتيونس_كونديتيونس_جلب_شرط_مفاتيح_فور_سيرفيك` | `iamdata.conditions.Conditions.get_condition_keys_for_service` | دالة |
| `يامداتا_كونديتيونس_كونديتيونس_جلب_شرط_مفتاح_ديتيلس` | `iamdata.conditions.Conditions.get_condition_key_details` | دالة |
| `يامداتا_كونديتيونس_كونديتيونس_شرط_مفتاح_يكسيستس` | `iamdata.conditions.Conditions.condition_key_exists` | دالة |
| `يامداتا_وتيلس_حمّل_جسون` | `iamdata.utils.load_json` | دالة |
