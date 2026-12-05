"""مولّد تلقائياً — مكتبة xonsh لـ APL.

مكتبة xompletions للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية xompletions، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

XONSH_FUNCS = {
    "كسومبليتيونس_بيب_كسونش_كومبليت": "xompletions.pip.xonsh_complete",
    "كسومبليتيونس_بيثون_كسونش_كومبليت": "xompletions.python.xonsh_complete",
    "كسومبليتيونس_جيت_كسونش_كومبليت": "xompletions.git.xonsh_complete",
    "كسومبليتيونس_رمدير_كسونش_كومبليت": "xompletions.rmdir.xonsh_complete",
    "كسومبليتيونس_سودو_كسونش_كومبليت": "xompletions.sudo.xonsh_complete",
    "كسومبليتيونس_غ_كسونش_كومبليت": "xompletions.gh.xonsh_complete",
    "كسومبليتيونس_كد_كسونش_كومبليت": "xompletions.cd.xonsh_complete",
}

XONSH_CONSTS = {
}

IMPORT_MODULES = ['xompletions', 'xompletions.cd', 'xompletions.gh', 'xompletions.git', 'xompletions.pip', 'xompletions.python', 'xompletions.rmdir', 'xompletions.sudo']
IMPORT_CHECK = r"(?<![\w.])(?:xompletions)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

XONSH_HELP = [
    "# xonsh - مكتبة xompletions للغة APL",
]

_XONSH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _xonsh_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in XONSH_CONSTS:
        return XONSH_CONSTS[word]
    if word in XONSH_FUNCS:
        return XONSH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def XONSH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _XONSH_TOKEN.sub(_xonsh_replace, text)
