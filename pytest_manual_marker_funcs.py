"""مولّد تلقائياً — مكتبة pytest_manual_marker لـ APL.

مكتبة pytest_manual_marker للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_manual_marker، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_MANUAL_MARKER_FUNCS = {
    "مكتبة_بيتيست_ادوبتيون": "pytest_manual_marker.pytest_addoption",
    "مكتبة_بيتيست_رونتيست_سيتوب": "pytest_manual_marker.pytest_runtest_setup",
    "مكتبة_بيتيست_رونتيست_ماكيريبورت": "pytest_manual_marker.pytest_runtest_makereport",
    "مكتبة_بيتيست_ريبورت_تيستستاتوس": "pytest_manual_marker.pytest_report_teststatus",
    "مكتبة_بيتيست_كوليكتيون_موديفيتيمس": "pytest_manual_marker.pytest_collection_modifyitems",
    "مكتبة_بيتيست_كونفيجور": "pytest_manual_marker.pytest_configure",
}

PYTEST_MANUAL_MARKER_CONSTS = {
    "مكتبة_مانوال": "pytest_manual_marker.MANUAL",
}

IMPORT_MODULES = ['pytest_manual_marker']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_manual_marker)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_MANUAL_MARKER_HELP = [
    "# pytest_manual_marker - مكتبة pytest_manual_marker للغة APL",
]

_PYTEST_MANUAL_MARKER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_manual_marker_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_MANUAL_MARKER_CONSTS:
        return PYTEST_MANUAL_MARKER_CONSTS[word]
    if word in PYTEST_MANUAL_MARKER_FUNCS:
        return PYTEST_MANUAL_MARKER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_MANUAL_MARKER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_MANUAL_MARKER_TOKEN.sub(_pytest_manual_marker_replace, text)
