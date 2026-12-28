"""مولّد تلقائياً — مكتبة pydmnrules_mcp لـ APL.

مكتبة pydmnrules_mcp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pydmnrules_mcp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYDMNRULES_MCP_FUNCS = {
    "مكتبة_سيرفير_DMN_موديل": "pydmnrules_mcp.server.DMNModel",
    "مكتبة_سيرفير_DMN_موديل_احذف_رول": "pydmnrules_mcp.server.DMNModel.delete_rule",
    "مكتبة_سيرفير_DMN_موديل_جلب_رول_ستشيما": "pydmnrules_mcp.server.DMNModel.get_rule_schema",
    "مكتبة_سيرفير_DMN_موديل_حمّل_رول": "pydmnrules_mcp.server.DMNModel.load_rule",
    "مكتبة_سيرفير_DMN_موديل_ساف_رول": "pydmnrules_mcp.server.DMNModel.save_rule",
    "مكتبة_سيرفير_DMN_موديل_قائمة_روليس": "pydmnrules_mcp.server.DMNModel.list_rules",
    "مكتبة_سيرفير_DMN_موديل_يفالوات_ديسيسيون": "pydmnrules_mcp.server.DMNModel.evaluate_decision",
    "مكتبة_سيرفير_احذف_رول": "pydmnrules_mcp.server.delete_rule",
    "مكتبة_سيرفير_بي_DM_نروليس_ينجين": "pydmnrules_mcp.server.PyDMNrulesEngine",
    "مكتبة_سيرفير_بي_DM_نروليس_ينجين_جلب_رول_ستشيما": "pydmnrules_mcp.server.PyDMNrulesEngine.get_rule_schema",
    "مكتبة_سيرفير_بي_DM_نروليس_ينجين_حمّل_دمن_كسمل": "pydmnrules_mcp.server.PyDMNrulesEngine.load_dmn_xml",
    "مكتبة_سيرفير_بي_DM_نروليس_ينجين_يكسيكوت_دمن_رول": "pydmnrules_mcp.server.PyDMNrulesEngine.execute_dmn_rule",
    "مكتبة_سيرفير_تشيك_ينجين_ستاتوس": "pydmnrules_mcp.server.check_engine_status",
    "مكتبة_سيرفير_جلب_رول_ستشيما": "pydmnrules_mcp.server.get_rule_schema",
    "مكتبة_سيرفير_حمّل_رول": "pydmnrules_mcp.server.load_rule",
    "مكتبة_سيرفير_ديسيسيون_نتيجة": "pydmnrules_mcp.server.DecisionResult",
    "مكتبة_سيرفير_ساف_رول": "pydmnrules_mcp.server.save_rule",
    "مكتبة_سيرفير_قائمة_روليس": "pydmnrules_mcp.server.list_rules",
    "مكتبة_سيرفير_مين": "pydmnrules_mcp.server.main",
    "مكتبة_سيرفير_ينفير_ديسيسيون": "pydmnrules_mcp.server.infer_decision",
}

PYDMNRULES_MCP_CONSTS = {
    "مكتبة_سيرفير_بيدمنروليس_افيلابل": "pydmnrules_mcp.server.PYDMNRULES_AVAILABLE",
}

IMPORT_MODULES = ['pydmnrules_mcp', 'pydmnrules_mcp.server']
IMPORT_CHECK = r"(?<![\w.])(?:pydmnrules_mcp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYDMNRULES_MCP_HELP = [
    "# pydmnrules_mcp - مكتبة pydmnrules_mcp للغة APL",
]

_PYDMNRULES_MCP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pydmnrules_mcp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYDMNRULES_MCP_CONSTS:
        return PYDMNRULES_MCP_CONSTS[word]
    if word in PYDMNRULES_MCP_FUNCS:
        return PYDMNRULES_MCP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYDMNRULES_MCP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYDMNRULES_MCP_TOKEN.sub(_pydmnrules_mcp_replace, text)
