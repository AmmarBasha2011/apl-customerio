"""مولّد تلقائياً — مكتبة customerio لـ APL.

مكتبة customerio للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية customerio، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CUSTOMERIO_FUNCS = {
    "كوستوميريو_ابي_API_كلينت": "customerio.api.APIClient",
    "كوستوميريو_ابي_API_كلينت_إنشاء_يمبورت": "customerio.api.APIClient.create_import",
    "كوستوميريو_ابي_API_كلينت_جلب_برودكاست": "customerio.api.APIClient.get_broadcast",
    "كوستوميريو_ابي_API_كلينت_جلب_برودكاست_اكتيون": "customerio.api.APIClient.get_broadcast_action",
    "كوستوميريو_ابي_API_كلينت_جلب_برودكاست_اكتيون_لانجواج": "customerio.api.APIClient.get_broadcast_action_language",
    "كوستوميريو_ابي_API_كلينت_جلب_برودكاست_اكتيون_ميتريكس": "customerio.api.APIClient.get_broadcast_action_metrics",
    "كوستوميريو_ابي_API_كلينت_جلب_برودكاست_اكتيون_ميتريكس_لينكس": "customerio.api.APIClient.get_broadcast_action_metrics_links",
    "كوستوميريو_ابي_API_كلينت_جلب_برودكاست_اكتيونس": "customerio.api.APIClient.get_broadcast_actions",
    "كوستوميريو_ابي_API_كلينت_جلب_برودكاست_تريجيرس": "customerio.api.APIClient.get_broadcast_triggers",
    "كوستوميريو_ابي_API_كلينت_جلب_برودكاست_ميتريكس": "customerio.api.APIClient.get_broadcast_metrics",
    "كوستوميريو_ابي_API_كلينت_جلب_برودكاست_ميتريكس_لينكس": "customerio.api.APIClient.get_broadcast_metrics_links",
    "كوستوميريو_ابي_API_كلينت_جلب_برودكاست_ميساجيس": "customerio.api.APIClient.get_broadcast_messages",
    "كوستوميريو_ابي_API_كلينت_جلب_ترانساكتيونال_ميساج": "customerio.api.APIClient.get_transactional_message",
    "كوستوميريو_ابي_API_كلينت_جلب_ترانساكتيونال_ميساج_ديليفيريس": "customerio.api.APIClient.get_transactional_message_deliveries",
    "كوستوميريو_ابي_API_كلينت_جلب_ترانساكتيونال_ميساج_كونتينت": "customerio.api.APIClient.get_transactional_message_content",
    "كوستوميريو_ابي_API_كلينت_جلب_ترانساكتيونال_ميساج_كونتينتس": "customerio.api.APIClient.get_transactional_message_contents",
    "كوستوميريو_ابي_API_كلينت_جلب_ترانساكتيونال_ميساج_لانجواج": "customerio.api.APIClient.get_transactional_message_language",
    "كوستوميريو_ابي_API_كلينت_جلب_ترانساكتيونال_ميساج_لينك_ميتريكس": "customerio.api.APIClient.get_transactional_message_link_metrics",
    "كوستوميريو_ابي_API_كلينت_جلب_ترانساكتيونال_ميساج_ميتريكس": "customerio.api.APIClient.get_transactional_message_metrics",
    "كوستوميريو_ابي_API_كلينت_جلب_يمبورت": "customerio.api.APIClient.get_import",
    "كوستوميريو_ابي_API_كلينت_حدّث_برودكاست_اكتيون": "customerio.api.APIClient.update_broadcast_action",
    "كوستوميريو_ابي_API_كلينت_حدّث_برودكاست_اكتيون_لانجواج": "customerio.api.APIClient.update_broadcast_action_language",
    "كوستوميريو_ابي_API_كلينت_حدّث_ترانساكتيونال_ميساج_كونتينت": "customerio.api.APIClient.update_transactional_message_content",
    "كوستوميريو_ابي_API_كلينت_حدّث_ترانساكتيونال_ميساج_لانجواج": "customerio.api.APIClient.update_transactional_message_language",
    "كوستوميريو_ابي_API_كلينت_سيند_بوش": "customerio.api.APIClient.send_push",
    "كوستوميريو_ابي_API_كلينت_سيند_سمس": "customerio.api.APIClient.send_sms",
    "كوستوميريو_ابي_API_كلينت_سيند_وهاتساب": "customerio.api.APIClient.send_whatsapp",
    "كوستوميريو_ابي_API_كلينت_سيند_يميل": "customerio.api.APIClient.send_email",
    "كوستوميريو_ابي_API_كلينت_سيند_ين_اب": "customerio.api.APIClient.send_in_app",
    "كوستوميريو_ابي_API_كلينت_سيند_ينبوكس_ميساج": "customerio.api.APIClient.send_inbox_message",
    "كوستوميريو_ابي_API_كلينت_قائمة_برودكاستس": "customerio.api.APIClient.list_broadcasts",
    "كوستوميريو_ابي_API_كلينت_قائمة_ترانساكتيونال_ميساجيس": "customerio.api.APIClient.list_transactional_messages",
    "كوستوميريو_ابي_سيند_SMS_ريكويست": "customerio.api.SendSMSRequest",
    "كوستوميريو_ابي_سيند_بوش_ريكويست": "customerio.api.SendPushRequest",
    "كوستوميريو_ابي_سيند_وهاتس_اب_ريكويست": "customerio.api.SendWhatsAppRequest",
    "كوستوميريو_ابي_سيند_يميل_ريكويست": "customerio.api.SendEmailRequest",
    "كوستوميريو_ابي_سيند_يميل_ريكويست_اتاتش": "customerio.api.SendEmailRequest.attach",
    "كوستوميريو_ابي_سيند_ين_اب_ريكويست": "customerio.api.SendInAppRequest",
    "كوستوميريو_ابي_سيند_ينبوكس_ميساج_ريكويست": "customerio.api.SendInboxMessageRequest",
    "كوستوميريو_تراك_كوستومير_IO": "customerio.track.CustomerIO",
    "كوستوميريو_تراك_كوستومير_IO_أضف_ديفيك": "customerio.track.CustomerIO.add_device",
    "كوستوميريو_تراك_كوستومير_IO_احذف": "customerio.track.CustomerIO.delete",
    "كوستوميريو_تراك_كوستومير_IO_احذف_ديفيك": "customerio.track.CustomerIO.delete_device",
    "كوستوميريو_تراك_كوستومير_IO_باتش": "customerio.track.CustomerIO.batch",
    "كوستوميريو_تراك_كوستومير_IO_باجيفيو": "customerio.track.CustomerIO.pageview",
    "كوستوميريو_تراك_كوستومير_IO_باكفيل": "customerio.track.CustomerIO.backfill",
    "كوستوميريو_تراك_كوستومير_IO_تراك": "customerio.track.CustomerIO.track",
    "كوستوميريو_تراك_كوستومير_IO_تراك_انونيماوس": "customerio.track.CustomerIO.track_anonymous",
    "كوستوميريو_تراك_كوستومير_IO_جلب_ديفيك_كويري_نص": "customerio.track.CustomerIO.get_device_query_string",
    "كوستوميريو_تراك_كوستومير_IO_جلب_كوستومير_كويري_نص": "customerio.track.CustomerIO.get_customer_query_string",
    "كوستوميريو_تراك_كوستومير_IO_جلب_يفينت_كويري_نص": "customerio.track.CustomerIO.get_event_query_string",
    "كوستوميريو_تراك_كوستومير_IO_جلب_يفينتس_كويري_نص": "customerio.track.CustomerIO.get_events_query_string",
    "كوستوميريو_تراك_كوستومير_IO_سوبريس": "customerio.track.CustomerIO.suppress",
    "كوستوميريو_تراك_كوستومير_IO_سيتوب_أساس_ورل": "customerio.track.CustomerIO.setup_base_url",
    "كوستوميريو_تراك_كوستومير_IO_ميرج_كوستوميرس": "customerio.track.CustomerIO.merge_customers",
    "كوستوميريو_تراك_كوستومير_IO_هل_فاليد_يد_نوع": "customerio.track.CustomerIO.is_valid_id_type",
    "كوستوميريو_تراك_كوستومير_IO_ونسوبريس": "customerio.track.CustomerIO.unsuppress",
    "كوستوميريو_تراك_كوستومير_IO_يدينتيفي": "customerio.track.CustomerIO.identify",
    "كوستوميريو_ريجيونس_ريجيون": "customerio.regions.Region",
    "كوستوميريو_ريجيونس_ريجيونس": "customerio.regions.Regions",
    "كوستوميريو_كلينت_أساس_TCP_كيب_اليف_HTTP_ادابتير": "customerio.client_base.TCPKeepAliveHTTPAdapter",
    "كوستوميريو_كلينت_أساس_TCP_كيب_اليف_HTTP_ادابتير_بروكسي_ماناجير_فور": "customerio.client_base.TCPKeepAliveHTTPAdapter.proxy_manager_for",
    "كوستوميريو_كلينت_أساس_TCP_كيب_اليف_HTTP_ادابتير_ينيت_بولماناجير": "customerio.client_base.TCPKeepAliveHTTPAdapter.init_poolmanager",
    "كوستوميريو_كلينت_أساس_كلينت_أساس": "customerio.client_base.ClientBase",
    "كوستوميريو_كلينت_أساس_كلينت_أساس_أغلق": "customerio.client_base.ClientBase.close",
    "كوستوميريو_كلينت_أساس_كلينت_أساس_سيند_ريكويست": "customerio.client_base.ClientBase.send_request",
    "كوستوميريو_كلينت_أساس_كوستومير_IO_استثناء": "customerio.client_base.CustomerIOException",
    "كوستوميريو_كلينت_أساس_مفتاح_كابابيليتي_خطأ": "customerio.client_base.KeyCapabilityError",
    "كوستوميريو_كلينت_كلينت": "customerio.client.Client",
    "كوستوميريو_كلينت_كلينت_أغلق": "customerio.client.Client.close",
    "كوستوميريو_كلينت_كلينت_باجيفيو": "customerio.client.Client.pageview",
    "كوستوميريو_كلينت_كلينت_تراك": "customerio.client.Client.track",
    "كوستوميريو_كلينت_كلينت_تراك_انونيماوس": "customerio.client.Client.track_anonymous",
    "كوستوميريو_كلينت_كلينت_سيند_بوش": "customerio.client.Client.send_push",
    "كوستوميريو_كلينت_كلينت_سيند_سمس": "customerio.client.Client.send_sms",
    "كوستوميريو_كلينت_كلينت_سيند_وهاتساب": "customerio.client.Client.send_whatsapp",
    "كوستوميريو_كلينت_كلينت_سيند_يميل": "customerio.client.Client.send_email",
    "كوستوميريو_كلينت_كلينت_سيند_ين_اب": "customerio.client.Client.send_in_app",
    "كوستوميريو_كلينت_كلينت_سيند_ينبوكس_ميساج": "customerio.client.Client.send_inbox_message",
    "كوستوميريو_كلينت_كلينت_يدينتيفي": "customerio.client.Client.identify",
}

CUSTOMERIO_CONSTS = {
    "كوستوميريو_تراك_CIOID": "customerio.track.CIOID",
    "كوستوميريو_تراك_EMAIL": "customerio.track.EMAIL",
    "كوستوميريو_تراك_ID": "customerio.track.ID",
    "كوستوميريو_كلينت_أساس_TCP_كيباليف_IDLE_مهلة": "customerio.client_base.TCP_KEEPALIVE_IDLE_TIMEOUT",
    "كوستوميريو_كلينت_أساس_TCP_كيباليف_ينتيرفال": "customerio.client_base.TCP_KEEPALIVE_INTERVAL",
    "كوستوميريو_كلينت_أساس_افتراضي_بولبلوك": "customerio.client_base.DEFAULT_POOLBLOCK",
    "كوستوميريو_كونستانتس_CIOID": "customerio.constants.CIOID",
    "كوستوميريو_كونستانتس_EMAIL": "customerio.constants.EMAIL",
    "كوستوميريو_كونستانتس_ID": "customerio.constants.ID",
}

IMPORT_MODULES = ['customerio', 'customerio.api', 'customerio.client', 'customerio.client_base', 'customerio.constants', 'customerio.regions', 'customerio.track']
IMPORT_CHECK = r"(?<![\w.])(?:customerio)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CUSTOMERIO_HELP = [
    "# customerio - مكتبة customerio للغة APL",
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
