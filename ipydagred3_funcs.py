"""مولّد تلقائياً — مكتبة ipydagred3 لـ APL.

مكتبة ipydagred3 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ipydagred3، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

IPYDAGRED3_FUNCS = {
    "يبيداجريد_3_جراف_جراف": "ipydagred3.graph.Graph",
    "يبيداجريد_3_جراف_جراف_أضف_جراف": "ipydagred3.graph.Graph.addGraph",
    "يبيداجريد_3_جراف_جراف_أضف_نود": "ipydagred3.graph.Graph.addNode",
    "يبيداجريد_3_جراف_جراف_أضف_يدج": "ipydagred3.graph.Graph.addEdge",
    "يبيداجريد_3_جراف_جراف_إلى_قاموس": "ipydagred3.graph.Graph.to_dict",
    "يبيداجريد_3_جراف_جراف_بوست": "ipydagred3.graph.Graph.post",
    "يبيداجريد_3_جراف_جراف_ضبط_جراف": "ipydagred3.graph.Graph.setGraph",
    "يبيداجريد_3_جراف_جراف_ضبط_نود": "ipydagred3.graph.Graph.setNode",
    "يبيداجريد_3_جراف_جراف_ضبط_يدج": "ipydagred3.graph.Graph.setEdge",
    "يبيداجريد_3_جراف_جراف_نود_عدد": "ipydagred3.graph.Graph.nodeCount",
    "يبيداجريد_3_جراف_جراف_هل_ديريكتيد": "ipydagred3.graph.Graph.isDirected",
    "يبيداجريد_3_جراف_جراف_هل_مولتي_جراف": "ipydagred3.graph.Graph.isMultiGraph",
    "يبيداجريد_3_جراف_جراف_يدج_عدد": "ipydagred3.graph.Graph.edgeCount",
    "يبيداجريد_3_جراف_جراف_يملك_نود": "ipydagred3.graph.Graph.hasNode",
    "يبيداجريد_3_جراف_جراف_يملك_يدج": "ipydagred3.graph.Graph.hasEdge",
    "يبيداجريد_3_نود_نود": "ipydagred3.node.Node",
    "يبيداجريد_3_نود_نود_إلى_قاموس": "ipydagred3.node.Node.to_dict",
    "يبيداجريد_3_ويدجيت_داجر_D_3_ويدجيت": "ipydagred3.widget.DagreD3Widget",
    "يبيداجريد_3_ويدجيت_داجر_D_3_ويدجيت_أضف_جراف": "ipydagred3.widget.DagreD3Widget.addGraph",
    "يبيداجريد_3_ويدجيت_داجر_D_3_ويدجيت_أضف_نود": "ipydagred3.widget.DagreD3Widget.addNode",
    "يبيداجريد_3_ويدجيت_داجر_D_3_ويدجيت_أضف_يدج": "ipydagred3.widget.DagreD3Widget.addEdge",
    "يبيداجريد_3_ويدجيت_داجر_D_3_ويدجيت_بوست": "ipydagred3.widget.DagreD3Widget.post",
    "يبيداجريد_3_ويدجيت_داجر_D_3_ويدجيت_ضبط_جراف": "ipydagred3.widget.DagreD3Widget.setGraph",
    "يبيداجريد_3_ويدجيت_داجر_D_3_ويدجيت_ضبط_نود": "ipydagred3.widget.DagreD3Widget.setNode",
    "يبيداجريد_3_ويدجيت_داجر_D_3_ويدجيت_ضبط_يدج": "ipydagred3.widget.DagreD3Widget.setEdge",
    "يبيداجريد_3_ويدجيت_داجر_D_3_ويدجيت_عند_كليك": "ipydagred3.widget.DagreD3Widget.on_click",
    "يبيداجريد_3_ويدجيت_داجر_D_3_ويدجيت_كليك": "ipydagred3.widget.DagreD3Widget.click",
    "يبيداجريد_3_يدج_يدج": "ipydagred3.edge.Edge",
    "يبيداجريد_3_يدج_يدج_إلى_قاموس": "ipydagred3.edge.Edge.to_dict",
}

IPYDAGRED3_CONSTS = {
}

IMPORT_MODULES = ['ipydagred3', 'ipydagred3.edge', 'ipydagred3.graph', 'ipydagred3.node', 'ipydagred3.widget']
IMPORT_CHECK = r"(?<![\w.])(?:ipydagred3)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

IPYDAGRED3_HELP = [
    "# ipydagred3 - مكتبة ipydagred3 للغة APL",
]

_IPYDAGRED3_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ipydagred3_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in IPYDAGRED3_CONSTS:
        return IPYDAGRED3_CONSTS[word]
    if word in IPYDAGRED3_FUNCS:
        return IPYDAGRED3_FUNCS[word] + (open_paren or "")
    return match.group(0)


def IPYDAGRED3_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _IPYDAGRED3_TOKEN.sub(_ipydagred3_replace, text)
