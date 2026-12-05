"""مولّد تلقائياً — مكتبة blurhash لـ APL.

مكتبة blurhash للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية blurhash، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BLURHASH_FUNCS = {
    "بلورهاش_بلورهاش_أساس_83_ديكود": "blurhash.blurhash.base83_decode",
    "بلورهاش_بلورهاش_أساس_83_ينكود": "blurhash.blurhash.base83_encode",
    "بلورهاش_بلورهاش_بلورهاش_ديكود": "blurhash.blurhash.blurhash_decode",
    "بلورهاش_بلورهاش_بلورهاش_كومبونينتس": "blurhash.blurhash.blurhash_components",
    "بلورهاش_بلورهاش_بلورهاش_ينكود": "blurhash.blurhash.blurhash_encode",
    "بلورهاش_بلورهاش_سرجب_إلى_لينير": "blurhash.blurhash.srgb_to_linear",
    "بلورهاش_بلورهاش_سيجن_بو": "blurhash.blurhash.sign_pow",
    "بلورهاش_بلورهاش_لينير_إلى_سرجب": "blurhash.blurhash.linear_to_srgb",
}

BLURHASH_CONSTS = {
}

IMPORT_MODULES = ['blurhash', 'blurhash.blurhash']
IMPORT_CHECK = r"(?<![\w.])(?:blurhash)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BLURHASH_HELP = [
    "# blurhash - مكتبة blurhash للغة APL",
]

_BLURHASH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _blurhash_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BLURHASH_CONSTS:
        return BLURHASH_CONSTS[word]
    if word in BLURHASH_FUNCS:
        return BLURHASH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BLURHASH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BLURHASH_TOKEN.sub(_blurhash_replace, text)
