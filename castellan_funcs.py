"""مولّد تلقائياً — مكتبة castellan لـ APL.

مكتبة castellan للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية castellan، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CASTELLAN_FUNCS = {
    "كاستيلان_خيارات_ضبط_ديفاولتس": "castellan.options.set_defaults",
    "كاستيلان_خيارات_قائمة_وبتس": "castellan.options.list_opts",
    "كاستيلان_خيارات_ينابل_تسجيل": "castellan.options.enable_logging",
    "كاستيلان_كومون_استثناء_اوث_نوع_ينفاليد_خطأ": "castellan.common.exception.AuthTypeInvalidError",
    "كاستيلان_كومون_استثناء_ريديريكت_استثناء": "castellan.common.exception.RedirectException",
    "كاستيلان_كومون_استثناء_فوربيدين": "castellan.common.exception.Forbidden",
    "كاستيلان_كومون_استثناء_كاستيلان_استثناء": "castellan.common.exception.CastellanException",
    "كاستيلان_كومون_استثناء_ماناجيد_وبجيكت_نوت_فاوند_خطأ": "castellan.common.exception.ManagedObjectNotFoundError",
    "كاستيلان_كومون_استثناء_مفتاح_ماناجير_خطأ": "castellan.common.exception.KeyManagerError",
    "كاستيلان_كومون_استثناء_ونكنون_ماناجيد_وبجيكت_نوع_خطأ": "castellan.common.exception.UnknownManagedObjectTypeError",
    "كاستيلان_كومون_استثناء_ينسوفيسينت_كريدينتيال_بيانات_خطأ": "castellan.common.exception.InsufficientCredentialDataError",
    "كاستيلان_كومون_استثناء_ينفاليد_ماناجيد_وبجيكت_قاموس_خطأ": "castellan.common.exception.InvalidManagedObjectDictError",
    "كاستيلان_كومون_كريدينتيالس_باسورد_باسورد": "castellan.common.credentials.password.Password",
    "كاستيلان_كومون_كريدينتيالس_توكين_توكين": "castellan.common.credentials.token.Token",
    "كاستيلان_كومون_كريدينتيالس_كريدينتيال_كريدينتيال": "castellan.common.credentials.credential.Credential",
    "كاستيلان_كومون_كريدينتيالس_كيستون_باسورد_كيستون_باسورد": "castellan.common.credentials.keystone_password.KeystonePassword",
    "كاستيلان_كومون_كريدينتيالس_كيستون_توكين_كيستون_توكين": "castellan.common.credentials.keystone_token.KeystoneToken",
    "كاستيلان_كومون_وبجيكتس_باسفراس_باسفراس": "castellan.common.objects.passphrase.Passphrase",
    "كاستيلان_كومون_وبجيكتس_باسفراس_باسفراس_جلب_ينكوديد": "castellan.common.objects.passphrase.Passphrase.get_encoded",
    "كاستيلان_كومون_وبجيكتس_باسفراس_باسفراس_ماناجيد_نوع": "castellan.common.objects.passphrase.Passphrase.managed_type",
    "كاستيلان_كومون_وبجيكتس_بريفات_مفتاح_بريفات_مفتاح": "castellan.common.objects.private_key.PrivateKey",
    "كاستيلان_كومون_وبجيكتس_بريفات_مفتاح_بريفات_مفتاح_جلب_ينكوديد": "castellan.common.objects.private_key.PrivateKey.get_encoded",
    "كاستيلان_كومون_وبجيكتس_بريفات_مفتاح_بريفات_مفتاح_ماناجيد_نوع": "castellan.common.objects.private_key.PrivateKey.managed_type",
    "كاستيلان_كومون_وبجيكتس_بوبليك_مفتاح_بوبليك_مفتاح": "castellan.common.objects.public_key.PublicKey",
    "كاستيلان_كومون_وبجيكتس_بوبليك_مفتاح_بوبليك_مفتاح_جلب_ينكوديد": "castellan.common.objects.public_key.PublicKey.get_encoded",
    "كاستيلان_كومون_وبجيكتس_بوبليك_مفتاح_بوبليك_مفتاح_ماناجيد_نوع": "castellan.common.objects.public_key.PublicKey.managed_type",
    "كاستيلان_كومون_وبجيكتس_سيرتيفيكات_سيرتيفيكات": "castellan.common.objects.certificate.Certificate",
    "كاستيلان_كومون_وبجيكتس_فروم_قاموس": "castellan.common.objects.from_dict",
    "كاستيلان_كومون_وبجيكتس_كس_509_X509": "castellan.common.objects.x_509.X509",
    "كاستيلان_كومون_وبجيكتس_كس_509_X509_جلب_ينكوديد": "castellan.common.objects.x_509.X509.get_encoded",
    "كاستيلان_كومون_وبجيكتس_كس_509_X509_ماناجيد_نوع": "castellan.common.objects.x_509.X509.managed_type",
    "كاستيلان_كومون_وبجيكتس_ماناجيد_وبجيكت_ماناجيد_وبجيكت": "castellan.common.objects.managed_object.ManagedObject",
    "كاستيلان_كومون_وبجيكتس_ماناجيد_وبجيكت_ماناجيد_وبجيكت_إلى_قاموس": "castellan.common.objects.managed_object.ManagedObject.to_dict",
    "كاستيلان_كومون_وبجيكتس_ماناجيد_وبجيكت_ماناجيد_وبجيكت_جلب_ينكوديد": "castellan.common.objects.managed_object.ManagedObject.get_encoded",
    "كاستيلان_كومون_وبجيكتس_ماناجيد_وبجيكت_ماناجيد_وبجيكت_فروم_قاموس": "castellan.common.objects.managed_object.ManagedObject.from_dict",
    "كاستيلان_كومون_وبجيكتس_ماناجيد_وبجيكت_ماناجيد_وبجيكت_ماناجيد_نوع": "castellan.common.objects.managed_object.ManagedObject.managed_type",
    "كاستيلان_كومون_وبجيكتس_ماناجيد_وبجيكت_ماناجيد_وبجيكت_هل_ميتاداتا_فقط": "castellan.common.objects.managed_object.ManagedObject.is_metadata_only",
    "كاستيلان_كومون_وبجيكتس_متماثل_مفتاح_متماثل_مفتاح": "castellan.common.objects.symmetric_key.SymmetricKey",
    "كاستيلان_كومون_وبجيكتس_متماثل_مفتاح_متماثل_مفتاح_جلب_ينكوديد": "castellan.common.objects.symmetric_key.SymmetricKey.get_encoded",
    "كاستيلان_كومون_وبجيكتس_متماثل_مفتاح_متماثل_مفتاح_ماناجيد_نوع": "castellan.common.objects.symmetric_key.SymmetricKey.managed_type",
    "كاستيلان_كومون_وبجيكتس_مفتاح_مفتاح": "castellan.common.objects.key.Key",
    "كاستيلان_كومون_وبجيكتس_مفتاح_مفتاح_إلى_قاموس": "castellan.common.objects.key.Key.to_dict",
    "كاستيلان_كومون_وبجيكتس_مفتاح_مفتاح_فروم_قاموس": "castellan.common.objects.key.Key.from_dict",
    "كاستيلان_كومون_وبجيكتس_وباكوي_بيانات_وباكوي_بيانات": "castellan.common.objects.opaque_data.OpaqueData",
    "كاستيلان_كومون_وبجيكتس_وباكوي_بيانات_وباكوي_بيانات_جلب_ينكوديد": "castellan.common.objects.opaque_data.OpaqueData.get_encoded",
    "كاستيلان_كومون_وبجيكتس_وباكوي_بيانات_وباكوي_بيانات_ماناجيد_نوع": "castellan.common.objects.opaque_data.OpaqueData.managed_type",
    "كاستيلان_كومون_وتيلس_كريدينتيال_فاكتوري": "castellan.common.utils.credential_factory",
    "كاستيلان_مفتاح_ماناجير_API": "castellan.key_manager.API",
    "كاستيلان_مفتاح_ماناجير_باربيكان_مفتاح_ماناجير_باربيكان_مفتاح_ماناجير": "castellan.key_manager.barbican_key_manager.BarbicanKeyManager",
    "كاستيلان_مفتاح_ماناجير_باربيكان_مفتاح_ماناجير_باربيكان_مفتاح_ماناجير_أضف_كونسومير": "castellan.key_manager.barbican_key_manager.BarbicanKeyManager.add_consumer",
    "كاستيلان_مفتاح_ماناجير_باربيكان_مفتاح_ماناجير_باربيكان_مفتاح_ماناجير_إنشاء_مفتاح": "castellan.key_manager.barbican_key_manager.BarbicanKeyManager.create_key",
    "كاستيلان_مفتاح_ماناجير_باربيكان_مفتاح_ماناجير_باربيكان_مفتاح_ماناجير_إنشاء_مفتاح_زوج": "castellan.key_manager.barbican_key_manager.BarbicanKeyManager.create_key_pair",
    "كاستيلان_مفتاح_ماناجير_باربيكان_مفتاح_ماناجير_باربيكان_مفتاح_ماناجير_احذف": "castellan.key_manager.barbican_key_manager.BarbicanKeyManager.delete",
    "كاستيلان_مفتاح_ماناجير_باربيكان_مفتاح_ماناجير_باربيكان_مفتاح_ماناجير_احذف_كونسومير": "castellan.key_manager.barbican_key_manager.BarbicanKeyManager.remove_consumer",
    "كاستيلان_مفتاح_ماناجير_باربيكان_مفتاح_ماناجير_باربيكان_مفتاح_ماناجير_جلب": "castellan.key_manager.barbican_key_manager.BarbicanKeyManager.get",
    "كاستيلان_مفتاح_ماناجير_باربيكان_مفتاح_ماناجير_باربيكان_مفتاح_ماناجير_ستور": "castellan.key_manager.barbican_key_manager.BarbicanKeyManager.store",
    "كاستيلان_مفتاح_ماناجير_باربيكان_مفتاح_ماناجير_باربيكان_مفتاح_ماناجير_قائمة": "castellan.key_manager.barbican_key_manager.BarbicanKeyManager.list",
    "كاستيلان_مفتاح_ماناجير_باربيكان_مفتاح_ماناجير_باربيكان_مفتاح_ماناجير_قائمة_خيارات_فور_ديسكوفيري": "castellan.key_manager.barbican_key_manager.BarbicanKeyManager.list_options_for_discovery",
    "كاستيلان_مفتاح_ماناجير_فاولت_مفتاح_ماناجير_فاولت_مفتاح_ماناجير": "castellan.key_manager.vault_key_manager.VaultKeyManager",
    "كاستيلان_مفتاح_ماناجير_فاولت_مفتاح_ماناجير_فاولت_مفتاح_ماناجير_أضف_كونسومير": "castellan.key_manager.vault_key_manager.VaultKeyManager.add_consumer",
    "كاستيلان_مفتاح_ماناجير_فاولت_مفتاح_ماناجير_فاولت_مفتاح_ماناجير_إنشاء_مفتاح": "castellan.key_manager.vault_key_manager.VaultKeyManager.create_key",
    "كاستيلان_مفتاح_ماناجير_فاولت_مفتاح_ماناجير_فاولت_مفتاح_ماناجير_إنشاء_مفتاح_زوج": "castellan.key_manager.vault_key_manager.VaultKeyManager.create_key_pair",
    "كاستيلان_مفتاح_ماناجير_فاولت_مفتاح_ماناجير_فاولت_مفتاح_ماناجير_احذف": "castellan.key_manager.vault_key_manager.VaultKeyManager.delete",
    "كاستيلان_مفتاح_ماناجير_فاولت_مفتاح_ماناجير_فاولت_مفتاح_ماناجير_احذف_كونسومير": "castellan.key_manager.vault_key_manager.VaultKeyManager.remove_consumer",
    "كاستيلان_مفتاح_ماناجير_فاولت_مفتاح_ماناجير_فاولت_مفتاح_ماناجير_جلب": "castellan.key_manager.vault_key_manager.VaultKeyManager.get",
    "كاستيلان_مفتاح_ماناجير_فاولت_مفتاح_ماناجير_فاولت_مفتاح_ماناجير_ستور": "castellan.key_manager.vault_key_manager.VaultKeyManager.store",
    "كاستيلان_مفتاح_ماناجير_فاولت_مفتاح_ماناجير_فاولت_مفتاح_ماناجير_قائمة": "castellan.key_manager.vault_key_manager.VaultKeyManager.list",
    "كاستيلان_مفتاح_ماناجير_فاولت_مفتاح_ماناجير_فاولت_مفتاح_ماناجير_قائمة_خيارات_فور_ديسكوفيري": "castellan.key_manager.vault_key_manager.VaultKeyManager.list_options_for_discovery",
    "كاستيلان_مفتاح_ماناجير_مفتاح_ماناجير_مفتاح_ماناجير": "castellan.key_manager.key_manager.KeyManager",
    "كاستيلان_مفتاح_ماناجير_مفتاح_ماناجير_مفتاح_ماناجير_أضف_كونسومير": "castellan.key_manager.key_manager.KeyManager.add_consumer",
    "كاستيلان_مفتاح_ماناجير_مفتاح_ماناجير_مفتاح_ماناجير_إنشاء_مفتاح": "castellan.key_manager.key_manager.KeyManager.create_key",
    "كاستيلان_مفتاح_ماناجير_مفتاح_ماناجير_مفتاح_ماناجير_إنشاء_مفتاح_زوج": "castellan.key_manager.key_manager.KeyManager.create_key_pair",
    "كاستيلان_مفتاح_ماناجير_مفتاح_ماناجير_مفتاح_ماناجير_احذف": "castellan.key_manager.key_manager.KeyManager.delete",
    "كاستيلان_مفتاح_ماناجير_مفتاح_ماناجير_مفتاح_ماناجير_احذف_كونسومير": "castellan.key_manager.key_manager.KeyManager.remove_consumer",
    "كاستيلان_مفتاح_ماناجير_مفتاح_ماناجير_مفتاح_ماناجير_جلب": "castellan.key_manager.key_manager.KeyManager.get",
    "كاستيلان_مفتاح_ماناجير_مفتاح_ماناجير_مفتاح_ماناجير_ستور": "castellan.key_manager.key_manager.KeyManager.store",
    "كاستيلان_مفتاح_ماناجير_مفتاح_ماناجير_مفتاح_ماناجير_قائمة": "castellan.key_manager.key_manager.KeyManager.list",
    "كاستيلان_مفتاح_ماناجير_مفتاح_ماناجير_مفتاح_ماناجير_قائمة_خيارات_فور_ديسكوفيري": "castellan.key_manager.key_manager.KeyManager.list_options_for_discovery",
    "كاستيلان_مفتاح_ماناجير_ميجراتيون_هاندل_ميجراتيون": "castellan.key_manager.migration.handle_migration",
    "كاستيلان_مفتاح_ماناجير_نوت_يمبليمينتيد_مفتاح_ماناجير_نوت_يمبليمينتيد_مفتاح_ماناجير": "castellan.key_manager.not_implemented_key_manager.NotImplementedKeyManager",
    "كاستيلان_مفتاح_ماناجير_نوت_يمبليمينتيد_مفتاح_ماناجير_نوت_يمبليمينتيد_مفتاح_ماناجير_أضف_كونسومير": "castellan.key_manager.not_implemented_key_manager.NotImplementedKeyManager.add_consumer",
    "كاستيلان_مفتاح_ماناجير_نوت_يمبليمينتيد_مفتاح_ماناجير_نوت_يمبليمينتيد_مفتاح_ماناجير_إنشاء_مفتاح": "castellan.key_manager.not_implemented_key_manager.NotImplementedKeyManager.create_key",
    "كاستيلان_مفتاح_ماناجير_نوت_يمبليمينتيد_مفتاح_ماناجير_نوت_يمبليمينتيد_مفتاح_ماناجير_إنشاء_مفتاح_زوج": "castellan.key_manager.not_implemented_key_manager.NotImplementedKeyManager.create_key_pair",
    "كاستيلان_مفتاح_ماناجير_نوت_يمبليمينتيد_مفتاح_ماناجير_نوت_يمبليمينتيد_مفتاح_ماناجير_احذف": "castellan.key_manager.not_implemented_key_manager.NotImplementedKeyManager.delete",
    "كاستيلان_مفتاح_ماناجير_نوت_يمبليمينتيد_مفتاح_ماناجير_نوت_يمبليمينتيد_مفتاح_ماناجير_احذف_كونسومير": "castellan.key_manager.not_implemented_key_manager.NotImplementedKeyManager.remove_consumer",
    "كاستيلان_مفتاح_ماناجير_نوت_يمبليمينتيد_مفتاح_ماناجير_نوت_يمبليمينتيد_مفتاح_ماناجير_انسخ": "castellan.key_manager.not_implemented_key_manager.NotImplementedKeyManager.copy",
    "كاستيلان_مفتاح_ماناجير_نوت_يمبليمينتيد_مفتاح_ماناجير_نوت_يمبليمينتيد_مفتاح_ماناجير_جلب": "castellan.key_manager.not_implemented_key_manager.NotImplementedKeyManager.get",
    "كاستيلان_مفتاح_ماناجير_نوت_يمبليمينتيد_مفتاح_ماناجير_نوت_يمبليمينتيد_مفتاح_ماناجير_ستور": "castellan.key_manager.not_implemented_key_manager.NotImplementedKeyManager.store",
    "كاستيلان_مفتاح_ماناجير_نوت_يمبليمينتيد_مفتاح_ماناجير_نوت_يمبليمينتيد_مفتاح_ماناجير_قائمة": "castellan.key_manager.not_implemented_key_manager.NotImplementedKeyManager.list",
}

CASTELLAN_CONSTS = {
    "كاستيلان_كومون_وتيلس_OPT_GROUP": "castellan.common.utils.OPT_GROUP",
}

IMPORT_MODULES = ['castellan', 'castellan.common.credentials.credential', 'castellan.common.credentials.keystone_password', 'castellan.common.credentials.keystone_token', 'castellan.common.credentials.password', 'castellan.common.credentials.token', 'castellan.common.exception', 'castellan.common.objects', 'castellan.common.objects.certificate', 'castellan.common.objects.key', 'castellan.common.objects.managed_object', 'castellan.common.objects.opaque_data', 'castellan.common.objects.passphrase', 'castellan.common.objects.private_key', 'castellan.common.objects.public_key', 'castellan.common.objects.symmetric_key', 'castellan.common.objects.x_509', 'castellan.common.utils', 'castellan.key_manager', 'castellan.key_manager.barbican_key_manager', 'castellan.key_manager.key_manager', 'castellan.key_manager.migration', 'castellan.key_manager.not_implemented_key_manager', 'castellan.key_manager.vault_key_manager', 'castellan.options']
IMPORT_CHECK = r"(?<![\w.])(?:castellan)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CASTELLAN_HELP = [
    "# castellan - مكتبة castellan للغة APL",
]

_CASTELLAN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _castellan_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CASTELLAN_CONSTS:
        return CASTELLAN_CONSTS[word]
    if word in CASTELLAN_FUNCS:
        return CASTELLAN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CASTELLAN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CASTELLAN_TOKEN.sub(_castellan_replace, text)
