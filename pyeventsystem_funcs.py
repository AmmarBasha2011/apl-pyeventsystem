"""مولّد تلقائياً — مكتبة pyeventsystem لـ APL.

مكتبة pyeventsystem للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyeventsystem، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYEVENTSYSTEM_FUNCS = {
    "بيفينتسيستيم_ميدليوار_أساس_ميدليوار": "pyeventsystem.middleware.BaseMiddleware",
    "بيفينتسيستيم_ميدليوار_أساس_ميدليوار_أضف_هاندليرس": "pyeventsystem.middleware.BaseMiddleware.add_handlers",
    "بيفينتسيستيم_ميدليوار_أساس_ميدليوار_ديسكوفير_هاندليرس": "pyeventsystem.middleware.BaseMiddleware.discover_handlers",
    "بيفينتسيستيم_ميدليوار_أساس_ميدليوار_ونينستال": "pyeventsystem.middleware.BaseMiddleware.uninstall",
    "بيفينتسيستيم_ميدليوار_أساس_ميدليوار_ينستال": "pyeventsystem.middleware.BaseMiddleware.install",
    "بيفينتسيستيم_ميدليوار_اوتو_ديسكوفيريد_ميدليوار": "pyeventsystem.middleware.AutoDiscoveredMiddleware",
    "بيفينتسيستيم_ميدليوار_اوتو_ديسكوفيريد_ميدليوار_ينستال": "pyeventsystem.middleware.AutoDiscoveredMiddleware.install",
    "بيفينتسيستيم_ميدليوار_ديسباتش": "pyeventsystem.middleware.dispatch",
    "بيفينتسيستيم_ميدليوار_سيمبل_ميدليوار_ماناجير": "pyeventsystem.middleware.SimpleMiddlewareManager",
    "بيفينتسيستيم_ميدليوار_سيمبل_ميدليوار_ماناجير_أضف": "pyeventsystem.middleware.SimpleMiddlewareManager.add",
    "بيفينتسيستيم_ميدليوار_سيمبل_ميدليوار_ماناجير_احذف": "pyeventsystem.middleware.SimpleMiddlewareManager.remove",
    "بيفينتسيستيم_ميدليوار_وبسيرف": "pyeventsystem.middleware.observe",
    "بيفينتسيستيم_ميدليوار_يمبليمينت": "pyeventsystem.middleware.implement",
    "بيفينتسيستيم_ميدليوار_ينتيرسيبت": "pyeventsystem.middleware.intercept",
    "بيفينتسيستيم_يفينتس_أساس_يفينت_هاندلير": "pyeventsystem.events.BaseEventHandler",
    "بيفينتسيستيم_يفينتس_أساس_يفينت_هاندلير_ونسوبسكريب": "pyeventsystem.events.BaseEventHandler.unsubscribe",
    "بيفينتسيستيم_يفينتس_بلاك_هولدينج_يفينت_هاندلير": "pyeventsystem.events.PlaceHoldingEventHandler",
    "بيفينتسيستيم_يفينتس_سيمبل_يفينت_ديسباتشير": "pyeventsystem.events.SimpleEventDispatcher",
    "بيفينتسيستيم_يفينتس_سيمبل_يفينت_ديسباتشير_جلب_هاندليرس_فور_يفينت": "pyeventsystem.events.SimpleEventDispatcher.get_handlers_for_event",
    "بيفينتسيستيم_يفينتس_سيمبل_يفينت_ديسباتشير_ديسباتش": "pyeventsystem.events.SimpleEventDispatcher.dispatch",
    "بيفينتسيستيم_يفينتس_سيمبل_يفينت_ديسباتشير_سوبسكريب": "pyeventsystem.events.SimpleEventDispatcher.subscribe",
    "بيفينتسيستيم_يفينتس_سيمبل_يفينت_ديسباتشير_وبسيرف": "pyeventsystem.events.SimpleEventDispatcher.observe",
    "بيفينتسيستيم_يفينتس_سيمبل_يفينت_ديسباتشير_ونسوبسكريب": "pyeventsystem.events.SimpleEventDispatcher.unsubscribe",
    "بيفينتسيستيم_يفينتس_سيمبل_يفينت_ديسباتشير_يمبليمينت": "pyeventsystem.events.SimpleEventDispatcher.implement",
    "بيفينتسيستيم_يفينتس_سيمبل_يفينت_ديسباتشير_ينتيرسيبت": "pyeventsystem.events.SimpleEventDispatcher.intercept",
    "بيفينتسيستيم_يفينتس_وبسيرفينج_يفينت_هاندلير": "pyeventsystem.events.ObservingEventHandler",
    "بيفينتسيستيم_يفينتس_وبسيرفينج_يفينت_هاندلير_ينفوك": "pyeventsystem.events.ObservingEventHandler.invoke",
    "بيفينتسيستيم_يفينتس_يمبليمينتينج_يفينت_هاندلير": "pyeventsystem.events.ImplementingEventHandler",
    "بيفينتسيستيم_يفينتس_يمبليمينتينج_يفينت_هاندلير_ينفوك": "pyeventsystem.events.ImplementingEventHandler.invoke",
    "بيفينتسيستيم_يفينتس_ينتيرسيبتينج_يفينت_هاندلير": "pyeventsystem.events.InterceptingEventHandler",
    "بيفينتسيستيم_يفينتس_ينتيرسيبتينج_يفينت_هاندلير_ينفوك": "pyeventsystem.events.InterceptingEventHandler.invoke",
    "بيفينتسيستيم_ينتيرفاسيس_ميدليوار": "pyeventsystem.interfaces.Middleware",
    "بيفينتسيستيم_ينتيرفاسيس_ميدليوار_ماناجير": "pyeventsystem.interfaces.MiddlewareManager",
    "بيفينتسيستيم_ينتيرفاسيس_ميدليوار_ماناجير_أضف": "pyeventsystem.interfaces.MiddlewareManager.add",
    "بيفينتسيستيم_ينتيرفاسيس_ميدليوار_ماناجير_احذف": "pyeventsystem.interfaces.MiddlewareManager.remove",
    "بيفينتسيستيم_ينتيرفاسيس_ميدليوار_ونينستال": "pyeventsystem.interfaces.Middleware.uninstall",
    "بيفينتسيستيم_ينتيرفاسيس_ميدليوار_ينستال": "pyeventsystem.interfaces.Middleware.install",
    "بيفينتسيستيم_ينتيرفاسيس_هاندلير_استثناء": "pyeventsystem.interfaces.HandlerException",
    "بيفينتسيستيم_ينتيرفاسيس_يفينت_ديسباتشير": "pyeventsystem.interfaces.EventDispatcher",
    "بيفينتسيستيم_ينتيرفاسيس_يفينت_ديسباتشير_جلب_هاندليرس_فور_يفينت": "pyeventsystem.interfaces.EventDispatcher.get_handlers_for_event",
    "بيفينتسيستيم_ينتيرفاسيس_يفينت_ديسباتشير_ديسباتش": "pyeventsystem.interfaces.EventDispatcher.dispatch",
    "بيفينتسيستيم_ينتيرفاسيس_يفينت_ديسباتشير_سوبسكريب": "pyeventsystem.interfaces.EventDispatcher.subscribe",
    "بيفينتسيستيم_ينتيرفاسيس_يفينت_ديسباتشير_وبسيرف": "pyeventsystem.interfaces.EventDispatcher.observe",
    "بيفينتسيستيم_ينتيرفاسيس_يفينت_ديسباتشير_ونسوبسكريب": "pyeventsystem.interfaces.EventDispatcher.unsubscribe",
    "بيفينتسيستيم_ينتيرفاسيس_يفينت_ديسباتشير_ينتيرسيبت": "pyeventsystem.interfaces.EventDispatcher.intercept",
    "بيفينتسيستيم_ينتيرفاسيس_يفينت_هاندلير": "pyeventsystem.interfaces.EventHandler",
    "بيفينتسيستيم_ينتيرفاسيس_يفينت_هاندلير_ونسوبسكريب": "pyeventsystem.interfaces.EventHandler.unsubscribe",
    "بيفينتسيستيم_ينتيرفاسيس_يفينت_هاندلير_ينفوك": "pyeventsystem.interfaces.EventHandler.invoke",
}

PYEVENTSYSTEM_CONSTS = {
}

IMPORT_MODULES = ['pyeventsystem', 'pyeventsystem.events', 'pyeventsystem.interfaces', 'pyeventsystem.middleware']
IMPORT_CHECK = r"(?<![\w.])(?:pyeventsystem)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYEVENTSYSTEM_HELP = [
    "# pyeventsystem - مكتبة pyeventsystem للغة APL",
]

_PYEVENTSYSTEM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyeventsystem_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYEVENTSYSTEM_CONSTS:
        return PYEVENTSYSTEM_CONSTS[word]
    if word in PYEVENTSYSTEM_FUNCS:
        return PYEVENTSYSTEM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYEVENTSYSTEM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYEVENTSYSTEM_TOKEN.sub(_pyeventsystem_replace, text)
