"""مولّد تلقائياً — مكتبة adix لـ APL.

مكتبة adix للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية adix، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ADIX_FUNCS = {
    "اديكس_بروسيسينج_تابليس_إنشاء_كونتينير_هتمل": "adix.processing.tables.create_container_html",
    "اديكس_بروسيسينج_تابليس_إنشاء_مين_هتمل": "adix.processing.tables.create_main_html",
    "اديكس_بروسيسينج_تابليس_جينيرات_تابل": "adix.processing.tables.generate_table",
    "اديكس_بروسيسينج_تابليس_قيمة_تابل_W": "adix.processing.tables.value_tableW",
    "اديكس_بروسيسينج_تابليس_قيمة_تابل_X": "adix.processing.tables.value_tableX",
    "اديكس_بروسيسينج_يدا": "adix.processing.eda",
    "اديكس_داتاسيتس_حمّل_داتاسيت": "adix.datasets.load_dataset",
    "اديكس_داتاهوب_بيانات_هوب": "adix.datahub.DataHub",
    "اديكس_دتيب_ديتيرمين_فاريابل_نوع": "adix.dtype.determine_variable_type",
    "اديكس_كونفيجس_ثيم": "adix.configs.Theme",
    "اديكس_كونفيجس_كونفيجس": "adix.configs.Configs",
    "اديكس_كونفيجس_كونفيجس_أضف_ثيم": "adix.configs.Configs.add_theme",
    "اديكس_كونفيجس_كونفيجس_جلب_ثيم": "adix.configs.Configs.get_theme",
    "اديكس_كونفيجس_كونفيجس_جلب_دتيبيس": "adix.configs.Configs.get_dtypes",
    "اديكس_كونفيجس_كونفيجس_ريسيت_ذاكرة_مؤقتة": "adix.configs.Configs.reset_cache",
    "اديكس_كونفيجس_كونفيجس_ضبط_ثيم": "adix.configs.Configs.set_theme",
    "اديكس_كونفيجس_كونفيجس_ضبط_دتيبيس": "adix.configs.Configs.set_dtypes",
    "اديكس_ويزرينديرير_بيانات_ماناجير": "adix.wizrenderer.DataManager",
    "اديكس_ويزرينديرير_ويز_رينديرير": "adix.wizrenderer.WizRenderer",
    "اديكس_ويزرينديرير_ويز_رينديرير_شو": "adix.wizrenderer.WizRenderer.show",
}

ADIX_CONSTS = {
}

IMPORT_MODULES = ['adix', 'adix.configs', 'adix.datahub', 'adix.datasets', 'adix.dtype', 'adix.processing', 'adix.processing.calc.operations', 'adix.processing.tables', 'adix.processing.wiz', 'adix.wizrenderer']
IMPORT_CHECK = r"(?<![\w.])(?:adix)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ADIX_HELP = [
    "# adix - مكتبة adix للغة APL",
]

_ADIX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _adix_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ADIX_CONSTS:
        return ADIX_CONSTS[word]
    if word in ADIX_FUNCS:
        return ADIX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ADIX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ADIX_TOKEN.sub(_adix_replace, text)
