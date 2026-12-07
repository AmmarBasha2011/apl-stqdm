"""مولّد تلقائياً — مكتبة stqdm لـ APL.

مكتبة stqdm للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية stqdm، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

STQDM_FUNCS = {
    "ستقدم_أنواع_STQDM_ارجس": "stqdm.types.STQDMArgs",
    "ستقدم_كونفيجوراتيون_ماناجير_سكوب_ماناجير": "stqdm.configuration_manager.ScopeManager",
    "ستقدم_كونفيجوراتيون_ماناجير_سكوب_ماناجير_جلب_افتراضي_إعداد": "stqdm.configuration_manager.ScopeManager.get_default_config",
    "ستقدم_كونفيجوراتيون_ماناجير_سكوب_ماناجير_جلب_كورينت_سكوب_إعداد": "stqdm.configuration_manager.ScopeManager.get_current_scope_config",
    "ستقدم_كونفيجوراتيون_ماناجير_سكوب_ماناجير_سكوب": "stqdm.configuration_manager.ScopeManager.scope",
    "ستقدم_كونفيجوراتيون_ماناجير_سكوب_ماناجير_ضبط_افتراضي_إعداد": "stqdm.configuration_manager.ScopeManager.set_default_config",
    "ستقدم_كونفيجوراتيون_ماناجير_سكوب_ماناجير_وس_كورينت_افتراضي_يف_إعداد_نوت_بروفيديد": "stqdm.configuration_manager.ScopeManager.use_current_default_if_config_not_provided",
}

STQDM_CONSTS = {
    "ستقدم_أنواع_TYPE_تشيكينج": "stqdm.types.TYPE_CHECKING",
}

IMPORT_MODULES = ['stqdm', 'stqdm.configuration_manager', 'stqdm.stqdm', 'stqdm.types']
IMPORT_CHECK = r"(?<![\w.])(?:stqdm)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

STQDM_HELP = [
    "# stqdm - مكتبة stqdm للغة APL",
]

_STQDM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _stqdm_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in STQDM_CONSTS:
        return STQDM_CONSTS[word]
    if word in STQDM_FUNCS:
        return STQDM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def STQDM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _STQDM_TOKEN.sub(_stqdm_replace, text)
