"""مولّد تلقائياً — مكتبة dumbyaml لـ APL.

مكتبة dumbyaml للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dumbyaml، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DUMBYAML_FUNCS = {
    "دومبيامل_حمّل": "dumbyaml.load",
    "دومبيامل_دومبلودير_دومب_لودير": "dumbyaml.dumbloader.DumbLoader",
    "دومبيامل_فرّغ": "dumbyaml.dump",
    "دومبيامل_ونيتيستس_تيست_دومبيامل_تيست_تاج_توكين_ديسالويد": "dumbyaml.unittests.test_dumbyaml.test_tag_token_disallowed",
    "دومبيامل_ونيتيستس_تيست_دومبيامل_تيست_فلو_ستيل_ديسالويد": "dumbyaml.unittests.test_dumbyaml.test_flow_style_disallowed",
    "دومبيامل_ونيتيستس_تيست_دومبيامل_تيست_نو_يمبليسيت_أرقام": "dumbyaml.unittests.test_dumbyaml.test_no_implicit_numbers",
    "دومبيامل_ونيتيستس_تيست_دومبيامل_تيست_نو_يمبليسيت_بولس": "dumbyaml.unittests.test_dumbyaml.test_no_implicit_bools",
    "دومبيامل_ونيتيستس_تيست_دومبيامل_تيست_نو_يمبليسيت_نولس": "dumbyaml.unittests.test_dumbyaml.test_no_implicit_nulls",
    "دومبيامل_ونيتيستس_تيست_دومبيامل_تيست_نود_انتشورس_اند_ريفيرينسيس_ديسالويد": "dumbyaml.unittests.test_dumbyaml.test_node_anchors_and_references_disallowed",
    "دومبيامل_ياملنود_YAML_نود": "dumbyaml.yamlnode.YAMLNode",
    "دومبيامل_ياملنود_YAML_نود_التالي": "dumbyaml.yamlnode.YAMLNode.next",
    "دومبيامل_ياملنود_YAML_نود_جلب": "dumbyaml.yamlnode.YAMLNode.get",
    "دومبيامل_ياملنود_YAML_نود_عناصر": "dumbyaml.yamlnode.YAMLNode.items",
    "دومبيامل_ياملنود_YAML_نود_مفاتيح": "dumbyaml.yamlnode.YAMLNode.keys",
    "دومبيامل_يكسيبتيونس_انتشور_توكين_ديسالويد": "dumbyaml.exceptions.AnchorTokenDisallowed",
    "دومبيامل_يكسيبتيونس_تاج_توكين_ديسالويد": "dumbyaml.exceptions.TagTokenDisallowed",
    "دومبيامل_يكسيبتيونس_ديسالويد_توكين": "dumbyaml.exceptions.DisallowedToken",
    "دومبيامل_يكسيبتيونس_فلو_مابينج_ديسالويد": "dumbyaml.exceptions.FlowMappingDisallowed",
    "دومبيامل_يكسيبتيونس_ينفاليد_YAML_نوع_كومباريسون": "dumbyaml.exceptions.InvalidYAMLTypeComparison",
    "دومبيامل_يكسيبتيونس_ينفاليد_YAML_نوع_كونفيرسيون": "dumbyaml.exceptions.InvalidYAMLTypeConversion",
}

DUMBYAML_CONSTS = {
}

IMPORT_MODULES = ['dumbyaml', 'dumbyaml.dumbloader', 'dumbyaml.exceptions', 'dumbyaml.unittests.test_dumbyaml', 'dumbyaml.yamlnode']
IMPORT_CHECK = r"(?<![\w.])(?:dumbyaml)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DUMBYAML_HELP = [
    "# dumbyaml - مكتبة dumbyaml للغة APL",
]

_DUMBYAML_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dumbyaml_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DUMBYAML_CONSTS:
        return DUMBYAML_CONSTS[word]
    if word in DUMBYAML_FUNCS:
        return DUMBYAML_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DUMBYAML_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DUMBYAML_TOKEN.sub(_dumbyaml_replace, text)
