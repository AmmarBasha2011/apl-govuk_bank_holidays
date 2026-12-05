"""مولّد تلقائياً — مكتبة govuk_bank_holidays لـ APL.

مكتبة govuk_bank_holidays للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية govuk_bank_holidays، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GOVUK_BANK_HOLIDAYS_FUNCS = {
    "جوفوك_بانك_هوليديس_بانك_هوليديس_بانك_هوليديس": "govuk_bank_holidays.bank_holidays.BankHolidays",
    "جوفوك_بانك_هوليديس_بانك_هوليديس_بانك_هوليديس_جلب_التالي_هوليدي": "govuk_bank_holidays.bank_holidays.BankHolidays.get_next_holiday",
    "جوفوك_بانك_هوليديس_بانك_هوليديس_بانك_هوليديس_جلب_التالي_ورك_يوم": "govuk_bank_holidays.bank_holidays.BankHolidays.get_next_work_day",
    "جوفوك_بانك_هوليديس_بانك_هوليديس_بانك_هوليديس_جلب_بريف_هوليدي": "govuk_bank_holidays.bank_holidays.BankHolidays.get_prev_holiday",
    "جوفوك_بانك_هوليديس_بانك_هوليديس_بانك_هوليديس_جلب_بريف_ورك_يوم": "govuk_bank_holidays.bank_holidays.BankHolidays.get_prev_work_day",
    "جوفوك_بانك_هوليديس_بانك_هوليديس_بانك_هوليديس_جلب_هوليديس": "govuk_bank_holidays.bank_holidays.BankHolidays.get_holidays",
    "جوفوك_بانك_هوليديس_بانك_هوليديس_بانك_هوليديس_حمّل_باكوب_بيانات": "govuk_bank_holidays.bank_holidays.BankHolidays.load_backup_data",
    "جوفوك_بانك_هوليديس_بانك_هوليديس_بانك_هوليديس_هل_هوليدي": "govuk_bank_holidays.bank_holidays.BankHolidays.is_holiday",
    "جوفوك_بانك_هوليديس_بانك_هوليديس_بانك_هوليديس_هل_ورك_يوم": "govuk_bank_holidays.bank_holidays.BankHolidays.is_work_day",
    "جوفوك_بانك_هوليديس_بانك_هوليديس_بانك_هوليديس_هوليديس_بعد": "govuk_bank_holidays.bank_holidays.BankHolidays.holidays_after",
    "جوفوك_بانك_هوليديس_بانك_هوليديس_بانك_هوليديس_هوليديس_قبل": "govuk_bank_holidays.bank_holidays.BankHolidays.holidays_before",
    "جوفوك_بانك_هوليديس_بانك_هوليديس_بانك_هوليديس_ورك_أيام_بعد": "govuk_bank_holidays.bank_holidays.BankHolidays.work_days_after",
    "جوفوك_بانك_هوليديس_بانك_هوليديس_بانك_هوليديس_ورك_أيام_قبل": "govuk_bank_holidays.bank_holidays.BankHolidays.work_days_before",
}

GOVUK_BANK_HOLIDAYS_CONSTS = {
    "جوفوك_بانك_هوليديس_بانك_هوليديس_بانك_هوليديس_سكوتلاند": "govuk_bank_holidays.bank_holidays.BankHolidays.SCOTLAND",
    "جوفوك_بانك_هوليديس_بانك_هوليديس_بانك_هوليديس_نورثيرن_يريلاند": "govuk_bank_holidays.bank_holidays.BankHolidays.NORTHERN_IRELAND",
    "جوفوك_بانك_هوليديس_بانك_هوليديس_بانك_هوليديس_ينجلاند_AND_WALES": "govuk_bank_holidays.bank_holidays.BankHolidays.ENGLAND_AND_WALES",
}

IMPORT_MODULES = ['govuk_bank_holidays', 'govuk_bank_holidays.bank_holidays']
IMPORT_CHECK = r"(?<![\w.])(?:govuk_bank_holidays)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GOVUK_BANK_HOLIDAYS_HELP = [
    "# govuk_bank_holidays - مكتبة govuk_bank_holidays للغة APL",
]

_GOVUK_BANK_HOLIDAYS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _govuk_bank_holidays_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GOVUK_BANK_HOLIDAYS_CONSTS:
        return GOVUK_BANK_HOLIDAYS_CONSTS[word]
    if word in GOVUK_BANK_HOLIDAYS_FUNCS:
        return GOVUK_BANK_HOLIDAYS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GOVUK_BANK_HOLIDAYS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GOVUK_BANK_HOLIDAYS_TOKEN.sub(_govuk_bank_holidays_replace, text)
