"""مولّد تلقائياً — مكتبة python_geoip لـ APL.

مكتبة geoip للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية geoip، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTHON_GEOIP_FUNCS = {
    "جيويب_IP_معلومات": "geoip.IPInfo",
    "جيويب_IP_معلومات_إلى_قاموس": "geoip.IPInfo.to_dict",
    "جيويب_IP_معلومات_جلب_معلومات_قاموس": "geoip.IPInfo.get_info_dict",
    "جيويب_أقصى_ميند_داتاباس": "geoip.MaxMindDatabase",
    "جيويب_أقصى_ميند_داتاباس_أغلق": "geoip.MaxMindDatabase.close",
    "جيويب_أقصى_ميند_داتاباس_جلب_معلومات": "geoip.MaxMindDatabase.get_info",
    "جيويب_أقصى_ميند_داتاباس_جلب_ميتاداتا": "geoip.MaxMindDatabase.get_metadata",
    "جيويب_افتح_داتاباس": "geoip.open_database",
    "جيويب_باك_يب": "geoip.pack_ip",
    "جيويب_باكاجيد_داتاباس": "geoip.PackagedDatabase",
    "جيويب_باكاجيد_داتاباس_أغلق": "geoip.PackagedDatabase.close",
    "جيويب_باكاجيد_داتاباس_جلب_معلومات": "geoip.PackagedDatabase.get_info",
    "جيويب_باكاجيد_داتاباس_جلب_ميتاداتا": "geoip.PackagedDatabase.get_metadata",
    "جيويب_باكاجيد_داتاباس_لوكوب": "geoip.PackagedDatabase.lookup",
    "جيويب_داتاباس": "geoip.Database",
    "جيويب_داتاباس_أغلق": "geoip.Database.close",
    "جيويب_داتاباس_جلب_معلومات": "geoip.Database.get_info",
    "جيويب_داتاباس_جلب_ميتاداتا": "geoip.Database.get_metadata",
    "جيويب_داتاباس_لوكوب": "geoip.Database.lookup",
    "جيويب_داتاباس_لوكوب_مين": "geoip.Database.lookup_mine",
    "جيويب_داتاباس_معلومات": "geoip.DatabaseInfo",
    "جيويب_ماك_ستروكت_بارسير": "geoip.make_struct_parser",
}

PYTHON_GEOIP_CONSTS = {
    "جيويب_MMDB_DATA_سيكتيون_سيباراتور": "geoip.MMDB_DATA_SECTION_SEPARATOR",
    "جيويب_MMDB_ميتاداتا_BLOCK_MAX_SIZE": "geoip.MMDB_METADATA_BLOCK_MAX_SIZE",
    "جيويب_MMDB_ميتاداتا_START": "geoip.MMDB_METADATA_START",
}

IMPORT_MODULES = ['geoip']
IMPORT_CHECK = r"(?<![\w.])(?:geoip)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTHON_GEOIP_HELP = [
    "# python_geoip - مكتبة geoip للغة APL",
]

_PYTHON_GEOIP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _python_geoip_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTHON_GEOIP_CONSTS:
        return PYTHON_GEOIP_CONSTS[word]
    if word in PYTHON_GEOIP_FUNCS:
        return PYTHON_GEOIP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTHON_GEOIP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTHON_GEOIP_TOKEN.sub(_python_geoip_replace, text)
