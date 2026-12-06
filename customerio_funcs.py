"""مولّد تلقائياً — مكتبة customerio لـ APL.

مكتبة customerio — مكتبة customerio للغة APL للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية customerio، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CUSTOMERIO_FUNCS = {
    "كوستوميريو_اناليتيكس_اربط": "customerio.analytics.join",
    "كوستوميريو_اناليتيكس_الياس": "customerio.analytics.alias",
    "كوستوميريو_اناليتيكس_باج": "customerio.analytics.page",
    "كوستوميريو_اناليتيكس_تراك": "customerio.analytics.track",
    "كوستوميريو_اناليتيكس_جمّع": "customerio.analytics.group",
    "كوستوميريو_اناليتيكس_ريكويست_API_خطأ": "customerio.analytics.request.APIError",
    "كوستوميريو_اناليتيكس_ريكويست_بوست": "customerio.analytics.request.post",
    "كوستوميريو_اناليتيكس_ريكويست_تاريخ_ووقت_سيرياليزير": "customerio.analytics.request.DatetimeSerializer",
    "كوستوميريو_اناليتيكس_ريكويست_تاريخ_ووقت_سيرياليزير_افتراضي": "customerio.analytics.request.DatetimeSerializer.default",
    "كوستوميريو_اناليتيكس_ريكويست_وارن_يف_وثير_ريجيون_هوست": "customerio.analytics.request.warn_if_other_region_host",
    "كوستوميريو_اناليتيكس_سكرين": "customerio.analytics.screen",
    "كوستوميريو_اناليتيكس_شوتدون": "customerio.analytics.shutdown",
    "كوستوميريو_اناليتيكس_فلوش": "customerio.analytics.flush",
    "كوستوميريو_اناليتيكس_كلينت_ريكوير": "customerio.analytics.client.require",
    "كوستوميريو_اناليتيكس_كلينت_سترينجيفي_يد": "customerio.analytics.client.stringify_id",
    "كوستوميريو_اناليتيكس_كلينت_كلينت": "customerio.analytics.client.Client",
    "كوستوميريو_اناليتيكس_كلينت_كلينت_اربط": "customerio.analytics.client.Client.join",
    "كوستوميريو_اناليتيكس_كلينت_كلينت_الياس": "customerio.analytics.client.Client.alias",
    "كوستوميريو_اناليتيكس_كلينت_كلينت_باج": "customerio.analytics.client.Client.page",
    "كوستوميريو_اناليتيكس_كلينت_كلينت_تراك": "customerio.analytics.client.Client.track",
    "كوستوميريو_اناليتيكس_كلينت_كلينت_جمّع": "customerio.analytics.client.Client.group",
    "كوستوميريو_اناليتيكس_كلينت_كلينت_سكرين": "customerio.analytics.client.Client.screen",
    "كوستوميريو_اناليتيكس_كلينت_كلينت_شوتدون": "customerio.analytics.client.Client.shutdown",
    "كوستوميريو_اناليتيكس_كلينت_كلينت_فلوش": "customerio.analytics.client.Client.flush",
    "كوستوميريو_اناليتيكس_كلينت_كلينت_يدينتيفي": "customerio.analytics.client.Client.identify",
    "كوستوميريو_اناليتيكس_كونسومير_كونسومير": "customerio.analytics.consumer.Consumer",
    "كوستوميريو_اناليتيكس_كونسومير_كونسومير_التالي": "customerio.analytics.consumer.Consumer.next",
    "كوستوميريو_اناليتيكس_كونسومير_كونسومير_باوس": "customerio.analytics.consumer.Consumer.pause",
    "كوستوميريو_اناليتيكس_كونسومير_كونسومير_ريكويست": "customerio.analytics.consumer.Consumer.request",
    "كوستوميريو_اناليتيكس_كونسومير_كونسومير_شغّل": "customerio.analytics.consumer.Consumer.run",
    "كوستوميريو_اناليتيكس_كونسومير_كونسومير_وبلود": "customerio.analytics.consumer.Consumer.upload",
    "كوستوميريو_اناليتيكس_وتيلس_إجمالي_ثوانٍ": "customerio.analytics.utils.total_seconds",
    "كوستوميريو_اناليتيكس_وتيلس_احذف_تريلينج_سلاش": "customerio.analytics.utils.remove_trailing_slash",
    "كوستوميريو_اناليتيكس_وتيلس_جويس_تيميزون": "customerio.analytics.utils.guess_timezone",
    "كوستوميريو_اناليتيكس_وتيلس_كلين": "customerio.analytics.utils.clean",
    "كوستوميريو_اناليتيكس_وتيلس_هل_نيف": "customerio.analytics.utils.is_naive",
    "كوستوميريو_اناليتيكس_يدينتيفي": "customerio.analytics.identify",
}

CUSTOMERIO_CONSTS = {
    "كوستوميريو_اناليتيكس_ريكويست_فيرسيون": "customerio.analytics.request.VERSION",
    "كوستوميريو_اناليتيكس_فيرسيون": "customerio.analytics.VERSION",
    "كوستوميريو_اناليتيكس_فيرسيون_فيرسيون": "customerio.analytics.version.VERSION",
    "كوستوميريو_اناليتيكس_كلينت_MAX_MSG_SIZE": "customerio.analytics.client.MAX_MSG_SIZE",
    "كوستوميريو_اناليتيكس_كلينت_فيرسيون": "customerio.analytics.client.VERSION",
    "كوستوميريو_اناليتيكس_كونسومير_BATCH_SIZE_LIMIT": "customerio.analytics.consumer.BATCH_SIZE_LIMIT",
    "كوستوميريو_اناليتيكس_كونسومير_MAX_MSG_SIZE": "customerio.analytics.consumer.MAX_MSG_SIZE",
}

IMPORT_MODULES = ['customerio', 'customerio.analytics', 'customerio.analytics.client', 'customerio.analytics.consumer', 'customerio.analytics.request', 'customerio.analytics.utils', 'customerio.analytics.version']
IMPORT_CHECK = r"(?<![\w.])(?:customerio)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CUSTOMERIO_HELP = [
    "# customerio - مكتبة customerio — مكتبة customerio للغة APL للغة APL",
]

_CUSTOMERIO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _customerio_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CUSTOMERIO_CONSTS:
        return CUSTOMERIO_CONSTS[word]
    if word in CUSTOMERIO_FUNCS:
        return CUSTOMERIO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CUSTOMERIO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CUSTOMERIO_TOKEN.sub(_customerio_replace, text)
