"""مولّد تلقائياً — مكتبة shazamio_core لـ APL.

مكتبة shazamio_core للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية shazamio_core، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SHAZAMIO_CORE_FUNCS = {
    "شازاميو_كور_ريكوجنيزير": "shazamio_core.Recognizer",
    "شازاميو_كور_ريكوجنيزير_ريكوجنيز_بايتات": "shazamio_core.Recognizer.recognize_bytes",
    "شازاميو_كور_ريكوجنيزير_ريكوجنيز_مسار": "shazamio_core.Recognizer.recognize_path",
    "شازاميو_كور_سيجناتور": "shazamio_core.Signature",
    "شازاميو_كور_سيجناتور_خطأ": "shazamio_core.SignatureError",
    "شازاميو_كور_سيجناتور_سونج": "shazamio_core.SignatureSong",
    "شازاميو_كور_سيرتش_بارامس": "shazamio_core.SearchParams",
}

SHAZAMIO_CORE_CONSTS = {
}

IMPORT_MODULES = ['shazamio_core']
IMPORT_CHECK = r"(?<![\w.])(?:shazamio_core)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SHAZAMIO_CORE_HELP = [
    "# shazamio_core - مكتبة shazamio_core للغة APL",
]

_SHAZAMIO_CORE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _shazamio_core_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SHAZAMIO_CORE_CONSTS:
        return SHAZAMIO_CORE_CONSTS[word]
    if word in SHAZAMIO_CORE_FUNCS:
        return SHAZAMIO_CORE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SHAZAMIO_CORE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SHAZAMIO_CORE_TOKEN.sub(_shazamio_core_replace, text)
