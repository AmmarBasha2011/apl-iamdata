"""مولّد تلقائياً — مكتبة iamdata لـ APL.

مكتبة iamdata للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية iamdata، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

IAMDATA_FUNCS = {
    "يامداتا_IAM_بيانات": "iamdata.IAMData",
    "يامداتا_IAM_بيانات_بيانات_فيرسيون": "iamdata.IAMData.data_version",
    "يامداتا_IAM_بيانات_بيانات_وبداتيد_عند": "iamdata.IAMData.data_updated_at",
    "يامداتا_اكتيونس_اكتيونس": "iamdata.actions.Actions",
    "يامداتا_اكتيونس_اكتيونس_اكتيون_يكسيستس": "iamdata.actions.Actions.action_exists",
    "يامداتا_اكتيونس_اكتيونس_جلب_اكتيون_ديتيلس": "iamdata.actions.Actions.get_action_details",
    "يامداتا_اكتيونس_اكتيونس_جلب_اكتيونس_فور_سيرفيك": "iamdata.actions.Actions.get_actions_for_service",
    "يامداتا_ريساورسيس_ريساورسيس": "iamdata.resources.Resources",
    "يامداتا_ريساورسيس_ريساورسيس_جلب_ريساورك_أنواع_فور_سيرفيك": "iamdata.resources.Resources.get_resource_types_for_service",
    "يامداتا_ريساورسيس_ريساورسيس_جلب_ريساورك_نوع_ديتيلس": "iamdata.resources.Resources.get_resource_type_details",
    "يامداتا_ريساورسيس_ريساورسيس_ريساورك_نوع_يكسيستس": "iamdata.resources.Resources.resource_type_exists",
    "يامداتا_سيرفيسيس_سيرفيسيس": "iamdata.services.Services",
    "يامداتا_سيرفيسيس_سيرفيسيس_جلب_سيرفيك_اسم": "iamdata.services.Services.get_service_name",
    "يامداتا_سيرفيسيس_سيرفيسيس_جلب_سيرفيك_مفاتيح": "iamdata.services.Services.get_service_keys",
    "يامداتا_سيرفيسيس_سيرفيسيس_سيرفيك_يكسيستس": "iamdata.services.Services.service_exists",
    "يامداتا_كونديتيونس_كونديتيونس": "iamdata.conditions.Conditions",
    "يامداتا_كونديتيونس_كونديتيونس_جلب_شرط_مفاتيح_فور_سيرفيك": "iamdata.conditions.Conditions.get_condition_keys_for_service",
    "يامداتا_كونديتيونس_كونديتيونس_جلب_شرط_مفتاح_ديتيلس": "iamdata.conditions.Conditions.get_condition_key_details",
    "يامداتا_كونديتيونس_كونديتيونس_شرط_مفتاح_يكسيستس": "iamdata.conditions.Conditions.condition_key_exists",
    "يامداتا_وتيلس_حمّل_جسون": "iamdata.utils.load_json",
}

IAMDATA_CONSTS = {
}

IMPORT_MODULES = ['iamdata', 'iamdata.actions', 'iamdata.conditions', 'iamdata.resources', 'iamdata.services', 'iamdata.utils']
IMPORT_CHECK = r"(?<![\w.])(?:iamdata)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

IAMDATA_HELP = [
    "# iamdata - مكتبة iamdata للغة APL",
]

_IAMDATA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _iamdata_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in IAMDATA_CONSTS:
        return IAMDATA_CONSTS[word]
    if word in IAMDATA_FUNCS:
        return IAMDATA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def IAMDATA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _IAMDATA_TOKEN.sub(_iamdata_replace, text)
