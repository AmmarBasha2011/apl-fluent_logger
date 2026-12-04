"""مولّد تلقائياً — مكتبة fluent_logger لـ APL.

مكتبة fluent للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fluent، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLUENT_LOGGER_FUNCS = {
    "فلوينت_اسينتشاندلير_فلوينت_هاندلير": "fluent.asynchandler.FluentHandler",
    "فلوينت_اسينتشاندلير_فلوينت_هاندلير_جلب_سيندير_كلاس": "fluent.asynchandler.FluentHandler.getSenderClass",
    "فلوينت_اسينكسيندير_أغلق": "fluent.asyncsender.close",
    "فلوينت_اسينكسيندير_جلب_جلوبال_سيندير": "fluent.asyncsender.get_global_sender",
    "فلوينت_اسينكسيندير_سيتوب": "fluent.asyncsender.setup",
    "فلوينت_اسينكسيندير_فلوينت_سيندير": "fluent.asyncsender.FluentSender",
    "فلوينت_اسينكسيندير_فلوينت_سيندير_أغلق": "fluent.asyncsender.FluentSender.close",
    "فلوينت_سيندير_أغلق": "fluent.sender.close",
    "فلوينت_سيندير_جلب_جلوبال_سيندير": "fluent.sender.get_global_sender",
    "فلوينت_سيندير_سيتوب": "fluent.sender.setup",
    "فلوينت_سيندير_فلوينت_سيندير": "fluent.sender.FluentSender",
    "فلوينت_سيندير_فلوينت_سيندير_أغلق": "fluent.sender.FluentSender.close",
    "فلوينت_سيندير_فلوينت_سيندير_امسح_آخر_خطأ": "fluent.sender.FluentSender.clear_last_error",
    "فلوينت_سيندير_فلوينت_سيندير_يميت": "fluent.sender.FluentSender.emit",
    "فلوينت_سيندير_فلوينت_سيندير_يميت_ويث_وقت": "fluent.sender.FluentSender.emit_with_time",
    "فلوينت_سيندير_يفينت_وقت": "fluent.sender.EventTime",
    "فلوينت_سيندير_يفينت_وقت_فروم_ونيكس_نانو": "fluent.sender.EventTime.from_unix_nano",
    "فلوينت_هاندلير_فلوينت_ريكورد_فورماتير": "fluent.handler.FluentRecordFormatter",
    "فلوينت_هاندلير_فلوينت_ريكورد_فورماتير_فورمات": "fluent.handler.FluentRecordFormatter.format",
    "فلوينت_هاندلير_فلوينت_ريكورد_فورماتير_وسيس_وقت": "fluent.handler.FluentRecordFormatter.usesTime",
    "فلوينت_هاندلير_فلوينت_هاندلير": "fluent.handler.FluentHandler",
    "فلوينت_هاندلير_فلوينت_هاندلير_أغلق": "fluent.handler.FluentHandler.close",
    "فلوينت_هاندلير_فلوينت_هاندلير_جلب_سيندير_كلاس": "fluent.handler.FluentHandler.getSenderClass",
    "فلوينت_هاندلير_فلوينت_هاندلير_جلب_سيندير_ينستانك": "fluent.handler.FluentHandler.getSenderInstance",
    "فلوينت_هاندلير_فلوينت_هاندلير_يميت": "fluent.handler.FluentHandler.emit",
    "فلوينت_يفينت_يفينت": "fluent.event.Event",
}

FLUENT_LOGGER_CONSTS = {
    "فلوينت_اسينكسيندير_افتراضي_QUEUE_أقصى_حجم": "fluent.asyncsender.DEFAULT_QUEUE_MAXSIZE",
    "فلوينت_اسينكسيندير_افتراضي_QUEUE_سيركولار": "fluent.asyncsender.DEFAULT_QUEUE_CIRCULAR",
}

IMPORT_MODULES = ['fluent', 'fluent.asynchandler', 'fluent.asyncsender', 'fluent.event', 'fluent.handler', 'fluent.sender']
IMPORT_CHECK = r"(?<![\w.])(?:fluent)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLUENT_LOGGER_HELP = [
    "# fluent_logger - مكتبة fluent للغة APL",
]

_FLUENT_LOGGER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fluent_logger_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLUENT_LOGGER_CONSTS:
        return FLUENT_LOGGER_CONSTS[word]
    if word in FLUENT_LOGGER_FUNCS:
        return FLUENT_LOGGER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLUENT_LOGGER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLUENT_LOGGER_TOKEN.sub(_fluent_logger_replace, text)
