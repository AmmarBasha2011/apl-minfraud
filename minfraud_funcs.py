"""مولّد تلقائياً — مكتبة minfraud لـ APL.

مكتبة minfraud للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية minfraud، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MINFRAUD_FUNCS = {
    "مينفراود_ريكويست_بريبار_ترانساكتيون": "minfraud.request.prepare_transaction",
    "مينفراود_ريكويست_بريبار_ريبورت": "minfraud.request.prepare_report",
    "مينفراود_ريكويست_كلين_كريديت_كارد": "minfraud.request.clean_credit_card",
    "مينفراود_ريكويست_ميب_هاش_يميل": "minfraud.request.maybe_hash_email",
    "مينفراود_فاليداتيون_فاليدات_ريبورت": "minfraud.validation.validate_report",
    "مينفراود_موديلس_IP_ادريس": "minfraud.models.IPAddress",
    "مينفراود_موديلس_IP_ريسك_ريسون": "minfraud.models.IPRiskReason",
    "مينفراود_موديلس_بيلينج_ادريس": "minfraud.models.BillingAddress",
    "مينفراود_موديلس_جيو_IP_2_لوكاتيون": "minfraud.models.GeoIP2Location",
    "مينفراود_موديلس_ديسبوسيتيون": "minfraud.models.Disposition",
    "مينفراود_موديلس_ديفيك": "minfraud.models.Device",
    "مينفراود_موديلس_ريسك_سكور_ريسون": "minfraud.models.RiskScoreReason",
    "مينفراود_موديلس_ريسون": "minfraud.models.Reason",
    "مينفراود_موديلس_سكور": "minfraud.models.Score",
    "مينفراود_موديلس_سكور_IP_ادريس": "minfraud.models.ScoreIPAddress",
    "مينفراود_موديلس_سوبسكوريس": "minfraud.models.Subscores",
    "مينفراود_موديلس_سيرفيك_وارنينج": "minfraud.models.ServiceWarning",
    "مينفراود_موديلس_شيبينج_ادريس": "minfraud.models.ShippingAddress",
    "مينفراود_موديلس_فاكتورس": "minfraud.models.Factors",
    "مينفراود_موديلس_فون": "minfraud.models.Phone",
    "مينفراود_موديلس_كريديت_كارد": "minfraud.models.CreditCard",
    "مينفراود_موديلس_يسوير": "minfraud.models.Issuer",
    "مينفراود_موديلس_يميل": "minfraud.models.Email",
    "مينفراود_موديلس_يميل_دومين": "minfraud.models.EmailDomain",
    "مينفراود_موديلس_يميل_دومين_فيسيت": "minfraud.models.EmailDomainVisit",
    "مينفراود_موديلس_ينسيغتس": "minfraud.models.Insights",
    "مينفراود_ويبسيرفيك_أساس_كلينت": "minfraud.webservice.BaseClient",
    "مينفراود_ويبسيرفيك_اسينك_كلينت": "minfraud.webservice.AsyncClient",
    "مينفراود_ويبسيرفيك_اسينك_كلينت_أغلق": "minfraud.webservice.AsyncClient.close",
    "مينفراود_ويبسيرفيك_اسينك_كلينت_ريبورت": "minfraud.webservice.AsyncClient.report",
    "مينفراود_ويبسيرفيك_اسينك_كلينت_سكور": "minfraud.webservice.AsyncClient.score",
    "مينفراود_ويبسيرفيك_اسينك_كلينت_فاكتورس": "minfraud.webservice.AsyncClient.factors",
    "مينفراود_ويبسيرفيك_اسينك_كلينت_ينسيغتس": "minfraud.webservice.AsyncClient.insights",
    "مينفراود_ويبسيرفيك_كلينت": "minfraud.webservice.Client",
    "مينفراود_ويبسيرفيك_كلينت_أغلق": "minfraud.webservice.Client.close",
    "مينفراود_ويبسيرفيك_كلينت_ريبورت": "minfraud.webservice.Client.report",
    "مينفراود_ويبسيرفيك_كلينت_سكور": "minfraud.webservice.Client.score",
    "مينفراود_ويبسيرفيك_كلينت_فاكتورس": "minfraud.webservice.Client.factors",
    "مينفراود_ويبسيرفيك_كلينت_ينسيغتس": "minfraud.webservice.Client.insights",
    "مينفراود_يرورس_HTTP_خطأ": "minfraud.errors.HTTPError",
    "مينفراود_يرورس_أدنى_فراود_خطأ": "minfraud.errors.MinFraudError",
    "مينفراود_يرورس_اوثينتيكاتيون_خطأ": "minfraud.errors.AuthenticationError",
    "مينفراود_يرورس_بيرميسيون_ريكويريد_خطأ": "minfraud.errors.PermissionRequiredError",
    "مينفراود_يرورس_ينسوفيسينت_فوندس_خطأ": "minfraud.errors.InsufficientFundsError",
    "مينفراود_يرورس_ينفاليد_ريكويست_خطأ": "minfraud.errors.InvalidRequestError",
}

MINFRAUD_CONSTS = {
    "مينفراود_فاليداتيون_NIL_UUID": "minfraud.validation.NIL_UUID",
    "مينفراود_موديلس_TYPE_تشيكينج": "minfraud.models.TYPE_CHECKING",
    "مينفراود_ويبسيرفيك_TYPE_تشيكينج": "minfraud.webservice.TYPE_CHECKING",
}

IMPORT_MODULES = ['minfraud', 'minfraud.errors', 'minfraud.models', 'minfraud.request', 'minfraud.validation', 'minfraud.webservice']
IMPORT_CHECK = r"(?<![\w.])(?:minfraud)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MINFRAUD_HELP = [
    "# minfraud - مكتبة minfraud للغة APL",
]

_MINFRAUD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _minfraud_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MINFRAUD_CONSTS:
        return MINFRAUD_CONSTS[word]
    if word in MINFRAUD_FUNCS:
        return MINFRAUD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MINFRAUD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MINFRAUD_TOKEN.sub(_minfraud_replace, text)
