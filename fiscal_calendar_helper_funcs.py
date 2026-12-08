"""مولّد تلقائياً — مكتبة fiscal_calendar_helper لـ APL.

مكتبة fiscal_calendar_helper للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fiscal_calendar_helper، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FISCAL_CALENDAR_HELPER_FUNCS = {
    "فيسكال_كاليندار_هيلبير_هيلبير_فيسكال_هيلبير": "fiscal_calendar_helper.helper.Fiscal_Helper",
    "فيسكال_كاليندار_هيلبير_هيلبير_فيسكال_هيلبير_التالي": "fiscal_calendar_helper.helper.Fiscal_Helper.next",
    "فيسكال_كاليندار_هيلبير_هيلبير_فيسكال_هيلبير_بريفياوس": "fiscal_calendar_helper.helper.Fiscal_Helper.previous",
    "فيسكال_كاليندار_هيلبير_هيلبير_فيسكال_هيلبير_فيل_إلى": "fiscal_calendar_helper.helper.Fiscal_Helper.fill_to",
    "فيسكال_كاليندار_هيلبير_هيلبير_فيسكال_هيلبير_كونفيرت": "fiscal_calendar_helper.helper.Fiscal_Helper.convert",
    "فيسكال_كاليندار_هيلبير_هيلبير_فيسكال_هيلبير_وفسيت": "fiscal_calendar_helper.helper.Fiscal_Helper.offset",
    "فيسكال_كاليندار_هيلبير_هيلبير_فيسكال_هيلبير_ونباك": "fiscal_calendar_helper.helper.Fiscal_Helper.unpack",
}

FISCAL_CALENDAR_HELPER_CONSTS = {
}

IMPORT_MODULES = ['fiscal_calendar_helper', 'fiscal_calendar_helper.helper']
IMPORT_CHECK = r"(?<![\w.])(?:fiscal_calendar_helper)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FISCAL_CALENDAR_HELPER_HELP = [
    "# fiscal_calendar_helper - مكتبة fiscal_calendar_helper للغة APL",
]

_FISCAL_CALENDAR_HELPER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fiscal_calendar_helper_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FISCAL_CALENDAR_HELPER_CONSTS:
        return FISCAL_CALENDAR_HELPER_CONSTS[word]
    if word in FISCAL_CALENDAR_HELPER_FUNCS:
        return FISCAL_CALENDAR_HELPER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FISCAL_CALENDAR_HELPER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FISCAL_CALENDAR_HELPER_TOKEN.sub(_fiscal_calendar_helper_replace, text)
