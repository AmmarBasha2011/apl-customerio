# مكتبة customerio للغة APL

مكتبة customerio للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `customerio`.

## التثبيت

```
عمار مكتبة تحميل customerio
```

أو من داخل مشروعك:

```apl
استورد customerio
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `customerio`، فلازم تكون متسطبة:

```
pip install customerio
```

## الكلمات اللي بتضيفها

**89 عنصراً عربياً** (الدوال: 80، الثوابت: 9).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كوستوميريو_ابي_API_كلينت` | `customerio.api.APIClient` | دالة |
| `كوستوميريو_ابي_API_كلينت_إنشاء_يمبورت` | `customerio.api.APIClient.create_import` | دالة |
| `كوستوميريو_ابي_API_كلينت_جلب_برودكاست` | `customerio.api.APIClient.get_broadcast` | دالة |
| `كوستوميريو_ابي_API_كلينت_جلب_برودكاست_اكتيون` | `customerio.api.APIClient.get_broadcast_action` | دالة |
| `كوستوميريو_ابي_API_كلينت_جلب_برودكاست_اكتيون_لانجواج` | `customerio.api.APIClient.get_broadcast_action_language` | دالة |
| `كوستوميريو_ابي_API_كلينت_جلب_برودكاست_اكتيون_ميتريكس` | `customerio.api.APIClient.get_broadcast_action_metrics` | دالة |
| `كوستوميريو_ابي_API_كلينت_جلب_برودكاست_اكتيون_ميتريكس_لينكس` | `customerio.api.APIClient.get_broadcast_action_metrics_links` | دالة |
| `كوستوميريو_ابي_API_كلينت_جلب_برودكاست_اكتيونس` | `customerio.api.APIClient.get_broadcast_actions` | دالة |
| `كوستوميريو_ابي_API_كلينت_جلب_برودكاست_تريجيرس` | `customerio.api.APIClient.get_broadcast_triggers` | دالة |
| `كوستوميريو_ابي_API_كلينت_جلب_برودكاست_ميتريكس` | `customerio.api.APIClient.get_broadcast_metrics` | دالة |
| `كوستوميريو_ابي_API_كلينت_جلب_برودكاست_ميتريكس_لينكس` | `customerio.api.APIClient.get_broadcast_metrics_links` | دالة |
| `كوستوميريو_ابي_API_كلينت_جلب_برودكاست_ميساجيس` | `customerio.api.APIClient.get_broadcast_messages` | دالة |
| `كوستوميريو_ابي_API_كلينت_جلب_ترانساكتيونال_ميساج` | `customerio.api.APIClient.get_transactional_message` | دالة |
| `كوستوميريو_ابي_API_كلينت_جلب_ترانساكتيونال_ميساج_ديليفيريس` | `customerio.api.APIClient.get_transactional_message_deliveries` | دالة |
| `كوستوميريو_ابي_API_كلينت_جلب_ترانساكتيونال_ميساج_كونتينت` | `customerio.api.APIClient.get_transactional_message_content` | دالة |
| `كوستوميريو_ابي_API_كلينت_جلب_ترانساكتيونال_ميساج_كونتينتس` | `customerio.api.APIClient.get_transactional_message_contents` | دالة |
| `كوستوميريو_ابي_API_كلينت_جلب_ترانساكتيونال_ميساج_لانجواج` | `customerio.api.APIClient.get_transactional_message_language` | دالة |
| `كوستوميريو_ابي_API_كلينت_جلب_ترانساكتيونال_ميساج_لينك_ميتريكس` | `customerio.api.APIClient.get_transactional_message_link_metrics` | دالة |
| `كوستوميريو_ابي_API_كلينت_جلب_ترانساكتيونال_ميساج_ميتريكس` | `customerio.api.APIClient.get_transactional_message_metrics` | دالة |
| `كوستوميريو_ابي_API_كلينت_جلب_يمبورت` | `customerio.api.APIClient.get_import` | دالة |
| `كوستوميريو_ابي_API_كلينت_حدّث_برودكاست_اكتيون` | `customerio.api.APIClient.update_broadcast_action` | دالة |
| `كوستوميريو_ابي_API_كلينت_حدّث_برودكاست_اكتيون_لانجواج` | `customerio.api.APIClient.update_broadcast_action_language` | دالة |
| `كوستوميريو_ابي_API_كلينت_حدّث_ترانساكتيونال_ميساج_كونتينت` | `customerio.api.APIClient.update_transactional_message_content` | دالة |
| `كوستوميريو_ابي_API_كلينت_حدّث_ترانساكتيونال_ميساج_لانجواج` | `customerio.api.APIClient.update_transactional_message_language` | دالة |
| `كوستوميريو_ابي_API_كلينت_سيند_بوش` | `customerio.api.APIClient.send_push` | دالة |
| `كوستوميريو_ابي_API_كلينت_سيند_سمس` | `customerio.api.APIClient.send_sms` | دالة |
| `كوستوميريو_ابي_API_كلينت_سيند_وهاتساب` | `customerio.api.APIClient.send_whatsapp` | دالة |
| `كوستوميريو_ابي_API_كلينت_سيند_يميل` | `customerio.api.APIClient.send_email` | دالة |
| `كوستوميريو_ابي_API_كلينت_سيند_ين_اب` | `customerio.api.APIClient.send_in_app` | دالة |
| `كوستوميريو_ابي_API_كلينت_سيند_ينبوكس_ميساج` | `customerio.api.APIClient.send_inbox_message` | دالة |
| `كوستوميريو_ابي_API_كلينت_قائمة_برودكاستس` | `customerio.api.APIClient.list_broadcasts` | دالة |
| `كوستوميريو_ابي_API_كلينت_قائمة_ترانساكتيونال_ميساجيس` | `customerio.api.APIClient.list_transactional_messages` | دالة |
| `كوستوميريو_ابي_سيند_SMS_ريكويست` | `customerio.api.SendSMSRequest` | دالة |
| `كوستوميريو_ابي_سيند_بوش_ريكويست` | `customerio.api.SendPushRequest` | دالة |
| `كوستوميريو_ابي_سيند_وهاتس_اب_ريكويست` | `customerio.api.SendWhatsAppRequest` | دالة |
| `كوستوميريو_ابي_سيند_يميل_ريكويست` | `customerio.api.SendEmailRequest` | دالة |
| `كوستوميريو_ابي_سيند_يميل_ريكويست_اتاتش` | `customerio.api.SendEmailRequest.attach` | دالة |
| `كوستوميريو_ابي_سيند_ين_اب_ريكويست` | `customerio.api.SendInAppRequest` | دالة |
| `كوستوميريو_ابي_سيند_ينبوكس_ميساج_ريكويست` | `customerio.api.SendInboxMessageRequest` | دالة |
| `كوستوميريو_تراك_كوستومير_IO` | `customerio.track.CustomerIO` | دالة |
| `كوستوميريو_تراك_كوستومير_IO_أضف_ديفيك` | `customerio.track.CustomerIO.add_device` | دالة |
| `كوستوميريو_تراك_كوستومير_IO_احذف` | `customerio.track.CustomerIO.delete` | دالة |
| `كوستوميريو_تراك_كوستومير_IO_احذف_ديفيك` | `customerio.track.CustomerIO.delete_device` | دالة |
| `كوستوميريو_تراك_كوستومير_IO_باتش` | `customerio.track.CustomerIO.batch` | دالة |
| `كوستوميريو_تراك_كوستومير_IO_باجيفيو` | `customerio.track.CustomerIO.pageview` | دالة |
| `كوستوميريو_تراك_كوستومير_IO_باكفيل` | `customerio.track.CustomerIO.backfill` | دالة |
| `كوستوميريو_تراك_كوستومير_IO_تراك` | `customerio.track.CustomerIO.track` | دالة |
| `كوستوميريو_تراك_كوستومير_IO_تراك_انونيماوس` | `customerio.track.CustomerIO.track_anonymous` | دالة |
| `كوستوميريو_تراك_كوستومير_IO_جلب_ديفيك_كويري_نص` | `customerio.track.CustomerIO.get_device_query_string` | دالة |
| `كوستوميريو_تراك_كوستومير_IO_جلب_كوستومير_كويري_نص` | `customerio.track.CustomerIO.get_customer_query_string` | دالة |
| `كوستوميريو_تراك_كوستومير_IO_جلب_يفينت_كويري_نص` | `customerio.track.CustomerIO.get_event_query_string` | دالة |
| `كوستوميريو_تراك_كوستومير_IO_جلب_يفينتس_كويري_نص` | `customerio.track.CustomerIO.get_events_query_string` | دالة |
| `كوستوميريو_تراك_كوستومير_IO_سوبريس` | `customerio.track.CustomerIO.suppress` | دالة |
| `كوستوميريو_تراك_كوستومير_IO_سيتوب_أساس_ورل` | `customerio.track.CustomerIO.setup_base_url` | دالة |
| `كوستوميريو_تراك_كوستومير_IO_ميرج_كوستوميرس` | `customerio.track.CustomerIO.merge_customers` | دالة |
| `كوستوميريو_تراك_كوستومير_IO_هل_فاليد_يد_نوع` | `customerio.track.CustomerIO.is_valid_id_type` | دالة |
| `كوستوميريو_تراك_كوستومير_IO_ونسوبريس` | `customerio.track.CustomerIO.unsuppress` | دالة |
| `كوستوميريو_تراك_كوستومير_IO_يدينتيفي` | `customerio.track.CustomerIO.identify` | دالة |
| `كوستوميريو_ريجيونس_ريجيون` | `customerio.regions.Region` | دالة |
| `كوستوميريو_ريجيونس_ريجيونس` | `customerio.regions.Regions` | دالة |
| `كوستوميريو_كلينت_أساس_TCP_كيب_اليف_HTTP_ادابتير` | `customerio.client_base.TCPKeepAliveHTTPAdapter` | دالة |
| `كوستوميريو_كلينت_أساس_TCP_كيب_اليف_HTTP_ادابتير_بروكسي_ماناجير_فور` | `customerio.client_base.TCPKeepAliveHTTPAdapter.proxy_manager_for` | دالة |
| `كوستوميريو_كلينت_أساس_TCP_كيب_اليف_HTTP_ادابتير_ينيت_بولماناجير` | `customerio.client_base.TCPKeepAliveHTTPAdapter.init_poolmanager` | دالة |
| `كوستوميريو_كلينت_أساس_كلينت_أساس` | `customerio.client_base.ClientBase` | دالة |
| `كوستوميريو_كلينت_أساس_كلينت_أساس_أغلق` | `customerio.client_base.ClientBase.close` | دالة |
| `كوستوميريو_كلينت_أساس_كلينت_أساس_سيند_ريكويست` | `customerio.client_base.ClientBase.send_request` | دالة |
| `كوستوميريو_كلينت_أساس_كوستومير_IO_استثناء` | `customerio.client_base.CustomerIOException` | دالة |
| `كوستوميريو_كلينت_أساس_مفتاح_كابابيليتي_خطأ` | `customerio.client_base.KeyCapabilityError` | دالة |
| `كوستوميريو_كلينت_كلينت` | `customerio.client.Client` | دالة |
| `كوستوميريو_كلينت_كلينت_أغلق` | `customerio.client.Client.close` | دالة |
| `كوستوميريو_كلينت_كلينت_باجيفيو` | `customerio.client.Client.pageview` | دالة |
| `كوستوميريو_كلينت_كلينت_تراك` | `customerio.client.Client.track` | دالة |
| `كوستوميريو_كلينت_كلينت_تراك_انونيماوس` | `customerio.client.Client.track_anonymous` | دالة |
| `كوستوميريو_كلينت_كلينت_سيند_بوش` | `customerio.client.Client.send_push` | دالة |
| `كوستوميريو_كلينت_كلينت_سيند_سمس` | `customerio.client.Client.send_sms` | دالة |
| `كوستوميريو_كلينت_كلينت_سيند_وهاتساب` | `customerio.client.Client.send_whatsapp` | دالة |
| `كوستوميريو_كلينت_كلينت_سيند_يميل` | `customerio.client.Client.send_email` | دالة |
| `كوستوميريو_كلينت_كلينت_سيند_ين_اب` | `customerio.client.Client.send_in_app` | دالة |
| `كوستوميريو_كلينت_كلينت_سيند_ينبوكس_ميساج` | `customerio.client.Client.send_inbox_message` | دالة |
| `كوستوميريو_كلينت_كلينت_يدينتيفي` | `customerio.client.Client.identify` | دالة |
| `كوستوميريو_تراك_CIOID` | `customerio.track.CIOID` | ثابت |
| `كوستوميريو_تراك_EMAIL` | `customerio.track.EMAIL` | ثابت |
| `كوستوميريو_تراك_ID` | `customerio.track.ID` | ثابت |
| `كوستوميريو_كلينت_أساس_TCP_كيباليف_IDLE_مهلة` | `customerio.client_base.TCP_KEEPALIVE_IDLE_TIMEOUT` | ثابت |
| `كوستوميريو_كلينت_أساس_TCP_كيباليف_ينتيرفال` | `customerio.client_base.TCP_KEEPALIVE_INTERVAL` | ثابت |
| `كوستوميريو_كلينت_أساس_افتراضي_بولبلوك` | `customerio.client_base.DEFAULT_POOLBLOCK` | ثابت |
| `كوستوميريو_كونستانتس_CIOID` | `customerio.constants.CIOID` | ثابت |
| `كوستوميريو_كونستانتس_EMAIL` | `customerio.constants.EMAIL` | ثابت |
| `كوستوميريو_كونستانتس_ID` | `customerio.constants.ID` | ثابت |
