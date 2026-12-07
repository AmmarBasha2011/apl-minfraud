# مكتبة minfraud للغة APL

مكتبة minfraud للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `minfraud`.

## التثبيت

```
عمار مكتبة تحميل minfraud
```

أو من داخل مشروعك:

```apl
استورد minfraud
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `minfraud`، فلازم تكون متسطبة:

```
pip install minfraud
```

## الكلمات اللي بتضيفها

**48 عنصراً عربياً** (الدوال: 45، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مينفراود_ريكويست_بريبار_ترانساكتيون` | `minfraud.request.prepare_transaction` | دالة |
| `مينفراود_ريكويست_بريبار_ريبورت` | `minfraud.request.prepare_report` | دالة |
| `مينفراود_ريكويست_كلين_كريديت_كارد` | `minfraud.request.clean_credit_card` | دالة |
| `مينفراود_ريكويست_ميب_هاش_يميل` | `minfraud.request.maybe_hash_email` | دالة |
| `مينفراود_فاليداتيون_فاليدات_ريبورت` | `minfraud.validation.validate_report` | دالة |
| `مينفراود_موديلس_IP_ادريس` | `minfraud.models.IPAddress` | دالة |
| `مينفراود_موديلس_IP_ريسك_ريسون` | `minfraud.models.IPRiskReason` | دالة |
| `مينفراود_موديلس_بيلينج_ادريس` | `minfraud.models.BillingAddress` | دالة |
| `مينفراود_موديلس_جيو_IP_2_لوكاتيون` | `minfraud.models.GeoIP2Location` | دالة |
| `مينفراود_موديلس_ديسبوسيتيون` | `minfraud.models.Disposition` | دالة |
| `مينفراود_موديلس_ديفيك` | `minfraud.models.Device` | دالة |
| `مينفراود_موديلس_ريسك_سكور_ريسون` | `minfraud.models.RiskScoreReason` | دالة |
| `مينفراود_موديلس_ريسون` | `minfraud.models.Reason` | دالة |
| `مينفراود_موديلس_سكور` | `minfraud.models.Score` | دالة |
| `مينفراود_موديلس_سكور_IP_ادريس` | `minfraud.models.ScoreIPAddress` | دالة |
| `مينفراود_موديلس_سوبسكوريس` | `minfraud.models.Subscores` | دالة |
| `مينفراود_موديلس_سيرفيك_وارنينج` | `minfraud.models.ServiceWarning` | دالة |
| `مينفراود_موديلس_شيبينج_ادريس` | `minfraud.models.ShippingAddress` | دالة |
| `مينفراود_موديلس_فاكتورس` | `minfraud.models.Factors` | دالة |
| `مينفراود_موديلس_فون` | `minfraud.models.Phone` | دالة |
| `مينفراود_موديلس_كريديت_كارد` | `minfraud.models.CreditCard` | دالة |
| `مينفراود_موديلس_يسوير` | `minfraud.models.Issuer` | دالة |
| `مينفراود_موديلس_يميل` | `minfraud.models.Email` | دالة |
| `مينفراود_موديلس_يميل_دومين` | `minfraud.models.EmailDomain` | دالة |
| `مينفراود_موديلس_يميل_دومين_فيسيت` | `minfraud.models.EmailDomainVisit` | دالة |
| `مينفراود_موديلس_ينسيغتس` | `minfraud.models.Insights` | دالة |
| `مينفراود_ويبسيرفيك_أساس_كلينت` | `minfraud.webservice.BaseClient` | دالة |
| `مينفراود_ويبسيرفيك_اسينك_كلينت` | `minfraud.webservice.AsyncClient` | دالة |
| `مينفراود_ويبسيرفيك_اسينك_كلينت_أغلق` | `minfraud.webservice.AsyncClient.close` | دالة |
| `مينفراود_ويبسيرفيك_اسينك_كلينت_ريبورت` | `minfraud.webservice.AsyncClient.report` | دالة |
| `مينفراود_ويبسيرفيك_اسينك_كلينت_سكور` | `minfraud.webservice.AsyncClient.score` | دالة |
| `مينفراود_ويبسيرفيك_اسينك_كلينت_فاكتورس` | `minfraud.webservice.AsyncClient.factors` | دالة |
| `مينفراود_ويبسيرفيك_اسينك_كلينت_ينسيغتس` | `minfraud.webservice.AsyncClient.insights` | دالة |
| `مينفراود_ويبسيرفيك_كلينت` | `minfraud.webservice.Client` | دالة |
| `مينفراود_ويبسيرفيك_كلينت_أغلق` | `minfraud.webservice.Client.close` | دالة |
| `مينفراود_ويبسيرفيك_كلينت_ريبورت` | `minfraud.webservice.Client.report` | دالة |
| `مينفراود_ويبسيرفيك_كلينت_سكور` | `minfraud.webservice.Client.score` | دالة |
| `مينفراود_ويبسيرفيك_كلينت_فاكتورس` | `minfraud.webservice.Client.factors` | دالة |
| `مينفراود_ويبسيرفيك_كلينت_ينسيغتس` | `minfraud.webservice.Client.insights` | دالة |
| `مينفراود_يرورس_HTTP_خطأ` | `minfraud.errors.HTTPError` | دالة |
| `مينفراود_يرورس_أدنى_فراود_خطأ` | `minfraud.errors.MinFraudError` | دالة |
| `مينفراود_يرورس_اوثينتيكاتيون_خطأ` | `minfraud.errors.AuthenticationError` | دالة |
| `مينفراود_يرورس_بيرميسيون_ريكويريد_خطأ` | `minfraud.errors.PermissionRequiredError` | دالة |
| `مينفراود_يرورس_ينسوفيسينت_فوندس_خطأ` | `minfraud.errors.InsufficientFundsError` | دالة |
| `مينفراود_يرورس_ينفاليد_ريكويست_خطأ` | `minfraud.errors.InvalidRequestError` | دالة |
| `مينفراود_فاليداتيون_NIL_UUID` | `minfraud.validation.NIL_UUID` | ثابت |
| `مينفراود_موديلس_TYPE_تشيكينج` | `minfraud.models.TYPE_CHECKING` | ثابت |
| `مينفراود_ويبسيرفيك_TYPE_تشيكينج` | `minfraud.webservice.TYPE_CHECKING` | ثابت |
