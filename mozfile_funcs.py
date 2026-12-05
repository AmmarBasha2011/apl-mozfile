"""مولّد تلقائياً — مكتبة mozfile لـ APL.

مكتبة mozfile للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mozfile، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MOZFILE_FUNCS = {
    "موزفيل_جسون_حمّل": "mozfile.json.load",
    "موزفيل_جسون_دومبس": "mozfile.json.dumps",
    "موزفيل_جسون_فرّغ": "mozfile.json.dump",
    "موزفيل_جسون_لودس": "mozfile.json.loads",
    "موزفيل_موزفيل_احذف": "mozfile.mozfile.remove",
    "موزفيل_موزفيل_انسخ_كونتينتس": "mozfile.mozfile.copy_contents",
    "موزفيل_موزفيل_تري": "mozfile.mozfile.tree",
    "موزفيل_موزفيل_تيمبوراري_ديريكتوري": "mozfile.mozfile.TemporaryDirectory",
    "موزفيل_موزفيل_حمّل": "mozfile.mozfile.load",
    "موزفيل_موزفيل_حمّل_ساورك": "mozfile.mozfile.load_source",
    "موزفيل_موزفيل_ديبث": "mozfile.mozfile.depth",
    "موزفيل_موزفيل_رمتري": "mozfile.mozfile.rmtree",
    "موزفيل_موزفيل_طابق": "mozfile.mozfile.match",
    "موزفيل_موزفيل_موف": "mozfile.mozfile.move",
    "موزفيل_موزفيل_ناميد_تيمبوراري_ملف": "mozfile.mozfile.NamedTemporaryFile",
    "موزفيل_موزفيل_هل_ورل": "mozfile.mozfile.is_url",
    "موزفيل_موزفيل_وهيتش": "mozfile.mozfile.which",
    "موزفيل_موزفيل_يكستراكت": "mozfile.mozfile.extract",
    "موزفيل_موزفيل_يكستراكت_اضمم": "mozfile.mozfile.extract_zip",
    "موزفيل_موزفيل_يكستراكت_تاربال": "mozfile.mozfile.extract_tarball",
}

MOZFILE_CONSTS = {
    "موزفيل_جسون_TYPE_تشيكينج": "mozfile.json.TYPE_CHECKING",
}

IMPORT_MODULES = ['mozfile', 'mozfile.json', 'mozfile.mozfile']
IMPORT_CHECK = r"(?<![\w.])(?:mozfile)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MOZFILE_HELP = [
    "# mozfile - مكتبة mozfile للغة APL",
]

_MOZFILE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mozfile_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MOZFILE_CONSTS:
        return MOZFILE_CONSTS[word]
    if word in MOZFILE_FUNCS:
        return MOZFILE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MOZFILE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MOZFILE_TOKEN.sub(_mozfile_replace, text)
