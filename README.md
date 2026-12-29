Last updated: 2026-12-06

# مكتبة castellan للغة APL

مكتبة castellan للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `castellan`.

## التثبيت

```
عمار مكتبة تحميل castellan
```

أو من داخل مشروعك:

```apl
استورد castellan
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `castellan`، فلازم تكون متسطبة:

```
pip install castellan
```

## الكلمات اللي بتضيفها

**90 عنصراً عربياً** (الدوال: 89، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كاستيلان_خيارات_ضبط_ديفاولتس` | `castellan.options.set_defaults` | دالة |
| `كاستيلان_خيارات_قائمة_وبتس` | `castellan.options.list_opts` | دالة |
| `كاستيلان_خيارات_ينابل_تسجيل` | `castellan.options.enable_logging` | دالة |
| `كاستيلان_كومون_استثناء_اوث_نوع_ينفاليد_خطأ` | `castellan.common.exception.AuthTypeInvalidError` | دالة |
| `كاستيلان_كومون_استثناء_ريديريكت_استثناء` | `castellan.common.exception.RedirectException` | دالة |
| `كاستيلان_كومون_استثناء_فوربيدين` | `castellan.common.exception.Forbidden` | دالة |
| `كاستيلان_كومون_استثناء_كاستيلان_استثناء` | `castellan.common.exception.CastellanException` | دالة |
| `كاستيلان_كومون_استثناء_ماناجيد_وبجيكت_نوت_فاوند_خطأ` | `castellan.common.exception.ManagedObjectNotFoundError` | دالة |
| `كاستيلان_كومون_استثناء_مفتاح_ماناجير_خطأ` | `castellan.common.exception.KeyManagerError` | دالة |
| `كاستيلان_كومون_استثناء_ونكنون_ماناجيد_وبجيكت_نوع_خطأ` | `castellan.common.exception.UnknownManagedObjectTypeError` | دالة |
| `كاستيلان_كومون_استثناء_ينسوفيسينت_كريدينتيال_بيانات_خطأ` | `castellan.common.exception.InsufficientCredentialDataError` | دالة |
| `كاستيلان_كومون_استثناء_ينفاليد_ماناجيد_وبجيكت_قاموس_خطأ` | `castellan.common.exception.InvalidManagedObjectDictError` | دالة |
| `كاستيلان_كومون_كريدينتيالس_باسورد_باسورد` | `castellan.common.credentials.password.Password` | دالة |
| `كاستيلان_كومون_كريدينتيالس_توكين_توكين` | `castellan.common.credentials.token.Token` | دالة |
| `كاستيلان_كومون_كريدينتيالس_كريدينتيال_كريدينتيال` | `castellan.common.credentials.credential.Credential` | دالة |
| `كاستيلان_كومون_كريدينتيالس_كيستون_باسورد_كيستون_باسورد` | `castellan.common.credentials.keystone_password.KeystonePassword` | دالة |
| `كاستيلان_كومون_كريدينتيالس_كيستون_توكين_كيستون_توكين` | `castellan.common.credentials.keystone_token.KeystoneToken` | دالة |
| `كاستيلان_كومون_وبجيكتس_باسفراس_باسفراس` | `castellan.common.objects.passphrase.Passphrase` | دالة |
| `كاستيلان_كومون_وبجيكتس_باسفراس_باسفراس_جلب_ينكوديد` | `castellan.common.objects.passphrase.Passphrase.get_encoded` | دالة |
| `كاستيلان_كومون_وبجيكتس_باسفراس_باسفراس_ماناجيد_نوع` | `castellan.common.objects.passphrase.Passphrase.managed_type` | دالة |
| `كاستيلان_كومون_وبجيكتس_بريفات_مفتاح_بريفات_مفتاح` | `castellan.common.objects.private_key.PrivateKey` | دالة |
| `كاستيلان_كومون_وبجيكتس_بريفات_مفتاح_بريفات_مفتاح_جلب_ينكوديد` | `castellan.common.objects.private_key.PrivateKey.get_encoded` | دالة |
| `كاستيلان_كومون_وبجيكتس_بريفات_مفتاح_بريفات_مفتاح_ماناجيد_نوع` | `castellan.common.objects.private_key.PrivateKey.managed_type` | دالة |
| `كاستيلان_كومون_وبجيكتس_بوبليك_مفتاح_بوبليك_مفتاح` | `castellan.common.objects.public_key.PublicKey` | دالة |
| `كاستيلان_كومون_وبجيكتس_بوبليك_مفتاح_بوبليك_مفتاح_جلب_ينكوديد` | `castellan.common.objects.public_key.PublicKey.get_encoded` | دالة |
| `كاستيلان_كومون_وبجيكتس_بوبليك_مفتاح_بوبليك_مفتاح_ماناجيد_نوع` | `castellan.common.objects.public_key.PublicKey.managed_type` | دالة |
| `كاستيلان_كومون_وبجيكتس_سيرتيفيكات_سيرتيفيكات` | `castellan.common.objects.certificate.Certificate` | دالة |
| `كاستيلان_كومون_وبجيكتس_فروم_قاموس` | `castellan.common.objects.from_dict` | دالة |
| `كاستيلان_كومون_وبجيكتس_كس_509_X509` | `castellan.common.objects.x_509.X509` | دالة |
| `كاستيلان_كومون_وبجيكتس_كس_509_X509_جلب_ينكوديد` | `castellan.common.objects.x_509.X509.get_encoded` | دالة |
| `كاستيلان_كومون_وبجيكتس_كس_509_X509_ماناجيد_نوع` | `castellan.common.objects.x_509.X509.managed_type` | دالة |
| `كاستيلان_كومون_وبجيكتس_ماناجيد_وبجيكت_ماناجيد_وبجيكت` | `castellan.common.objects.managed_object.ManagedObject` | دالة |
| `كاستيلان_كومون_وبجيكتس_ماناجيد_وبجيكت_ماناجيد_وبجيكت_إلى_قاموس` | `castellan.common.objects.managed_object.ManagedObject.to_dict` | دالة |
| `كاستيلان_كومون_وبجيكتس_ماناجيد_وبجيكت_ماناجيد_وبجيكت_جلب_ينكوديد` | `castellan.common.objects.managed_object.ManagedObject.get_encoded` | دالة |
| `كاستيلان_كومون_وبجيكتس_ماناجيد_وبجيكت_ماناجيد_وبجيكت_فروم_قاموس` | `castellan.common.objects.managed_object.ManagedObject.from_dict` | دالة |
| `كاستيلان_كومون_وبجيكتس_ماناجيد_وبجيكت_ماناجيد_وبجيكت_ماناجيد_نوع` | `castellan.common.objects.managed_object.ManagedObject.managed_type` | دالة |
| `كاستيلان_كومون_وبجيكتس_ماناجيد_وبجيكت_ماناجيد_وبجيكت_هل_ميتاداتا_فقط` | `castellan.common.objects.managed_object.ManagedObject.is_metadata_only` | دالة |
| `كاستيلان_كومون_وبجيكتس_متماثل_مفتاح_متماثل_مفتاح` | `castellan.common.objects.symmetric_key.SymmetricKey` | دالة |
| `كاستيلان_كومون_وبجيكتس_متماثل_مفتاح_متماثل_مفتاح_جلب_ينكوديد` | `castellan.common.objects.symmetric_key.SymmetricKey.get_encoded` | دالة |
| `كاستيلان_كومون_وبجيكتس_متماثل_مفتاح_متماثل_مفتاح_ماناجيد_نوع` | `castellan.common.objects.symmetric_key.SymmetricKey.managed_type` | دالة |
| `كاستيلان_كومون_وبجيكتس_مفتاح_مفتاح` | `castellan.common.objects.key.Key` | دالة |
| `كاستيلان_كومون_وبجيكتس_مفتاح_مفتاح_إلى_قاموس` | `castellan.common.objects.key.Key.to_dict` | دالة |
| `كاستيلان_كومون_وبجيكتس_مفتاح_مفتاح_فروم_قاموس` | `castellan.common.objects.key.Key.from_dict` | دالة |
| `كاستيلان_كومون_وبجيكتس_وباكوي_بيانات_وباكوي_بيانات` | `castellan.common.objects.opaque_data.OpaqueData` | دالة |
| `كاستيلان_كومون_وبجيكتس_وباكوي_بيانات_وباكوي_بيانات_جلب_ينكوديد` | `castellan.common.objects.opaque_data.OpaqueData.get_encoded` | دالة |
| `كاستيلان_كومون_وبجيكتس_وباكوي_بيانات_وباكوي_بيانات_ماناجيد_نوع` | `castellan.common.objects.opaque_data.OpaqueData.managed_type` | دالة |
| `كاستيلان_كومون_وتيلس_كريدينتيال_فاكتوري` | `castellan.common.utils.credential_factory` | دالة |
| `كاستيلان_مفتاح_ماناجير_API` | `castellan.key_manager.API` | دالة |
| `كاستيلان_مفتاح_ماناجير_باربيكان_مفتاح_ماناجير_باربيكان_مفتاح_ماناجير` | `castellan.key_manager.barbican_key_manager.BarbicanKeyManager` | دالة |
| `كاستيلان_مفتاح_ماناجير_باربيكان_مفتاح_ماناجير_باربيكان_مفتاح_ماناجير_أضف_كونسومير` | `castellan.key_manager.barbican_key_manager.BarbicanKeyManager.add_consumer` | دالة |
| `كاستيلان_مفتاح_ماناجير_باربيكان_مفتاح_ماناجير_باربيكان_مفتاح_ماناجير_إنشاء_مفتاح` | `castellan.key_manager.barbican_key_manager.BarbicanKeyManager.create_key` | دالة |
| `كاستيلان_مفتاح_ماناجير_باربيكان_مفتاح_ماناجير_باربيكان_مفتاح_ماناجير_إنشاء_مفتاح_زوج` | `castellan.key_manager.barbican_key_manager.BarbicanKeyManager.create_key_pair` | دالة |
| `كاستيلان_مفتاح_ماناجير_باربيكان_مفتاح_ماناجير_باربيكان_مفتاح_ماناجير_احذف` | `castellan.key_manager.barbican_key_manager.BarbicanKeyManager.delete` | دالة |
| `كاستيلان_مفتاح_ماناجير_باربيكان_مفتاح_ماناجير_باربيكان_مفتاح_ماناجير_احذف_كونسومير` | `castellan.key_manager.barbican_key_manager.BarbicanKeyManager.remove_consumer` | دالة |
| `كاستيلان_مفتاح_ماناجير_باربيكان_مفتاح_ماناجير_باربيكان_مفتاح_ماناجير_جلب` | `castellan.key_manager.barbican_key_manager.BarbicanKeyManager.get` | دالة |
| `كاستيلان_مفتاح_ماناجير_باربيكان_مفتاح_ماناجير_باربيكان_مفتاح_ماناجير_ستور` | `castellan.key_manager.barbican_key_manager.BarbicanKeyManager.store` | دالة |
| `كاستيلان_مفتاح_ماناجير_باربيكان_مفتاح_ماناجير_باربيكان_مفتاح_ماناجير_قائمة` | `castellan.key_manager.barbican_key_manager.BarbicanKeyManager.list` | دالة |
| `كاستيلان_مفتاح_ماناجير_باربيكان_مفتاح_ماناجير_باربيكان_مفتاح_ماناجير_قائمة_خيارات_فور_ديسكوفيري` | `castellan.key_manager.barbican_key_manager.BarbicanKeyManager.list_options_for_discovery` | دالة |
| `كاستيلان_مفتاح_ماناجير_فاولت_مفتاح_ماناجير_فاولت_مفتاح_ماناجير` | `castellan.key_manager.vault_key_manager.VaultKeyManager` | دالة |
| `كاستيلان_مفتاح_ماناجير_فاولت_مفتاح_ماناجير_فاولت_مفتاح_ماناجير_أضف_كونسومير` | `castellan.key_manager.vault_key_manager.VaultKeyManager.add_consumer` | دالة |
| `كاستيلان_مفتاح_ماناجير_فاولت_مفتاح_ماناجير_فاولت_مفتاح_ماناجير_إنشاء_مفتاح` | `castellan.key_manager.vault_key_manager.VaultKeyManager.create_key` | دالة |
| `كاستيلان_مفتاح_ماناجير_فاولت_مفتاح_ماناجير_فاولت_مفتاح_ماناجير_إنشاء_مفتاح_زوج` | `castellan.key_manager.vault_key_manager.VaultKeyManager.create_key_pair` | دالة |
| `كاستيلان_مفتاح_ماناجير_فاولت_مفتاح_ماناجير_فاولت_مفتاح_ماناجير_احذف` | `castellan.key_manager.vault_key_manager.VaultKeyManager.delete` | دالة |
| `كاستيلان_مفتاح_ماناجير_فاولت_مفتاح_ماناجير_فاولت_مفتاح_ماناجير_احذف_كونسومير` | `castellan.key_manager.vault_key_manager.VaultKeyManager.remove_consumer` | دالة |
| `كاستيلان_مفتاح_ماناجير_فاولت_مفتاح_ماناجير_فاولت_مفتاح_ماناجير_جلب` | `castellan.key_manager.vault_key_manager.VaultKeyManager.get` | دالة |
| `كاستيلان_مفتاح_ماناجير_فاولت_مفتاح_ماناجير_فاولت_مفتاح_ماناجير_ستور` | `castellan.key_manager.vault_key_manager.VaultKeyManager.store` | دالة |
| `كاستيلان_مفتاح_ماناجير_فاولت_مفتاح_ماناجير_فاولت_مفتاح_ماناجير_قائمة` | `castellan.key_manager.vault_key_manager.VaultKeyManager.list` | دالة |
| `كاستيلان_مفتاح_ماناجير_فاولت_مفتاح_ماناجير_فاولت_مفتاح_ماناجير_قائمة_خيارات_فور_ديسكوفيري` | `castellan.key_manager.vault_key_manager.VaultKeyManager.list_options_for_discovery` | دالة |
| `كاستيلان_مفتاح_ماناجير_مفتاح_ماناجير_مفتاح_ماناجير` | `castellan.key_manager.key_manager.KeyManager` | دالة |
| `كاستيلان_مفتاح_ماناجير_مفتاح_ماناجير_مفتاح_ماناجير_أضف_كونسومير` | `castellan.key_manager.key_manager.KeyManager.add_consumer` | دالة |
| `كاستيلان_مفتاح_ماناجير_مفتاح_ماناجير_مفتاح_ماناجير_إنشاء_مفتاح` | `castellan.key_manager.key_manager.KeyManager.create_key` | دالة |
| `كاستيلان_مفتاح_ماناجير_مفتاح_ماناجير_مفتاح_ماناجير_إنشاء_مفتاح_زوج` | `castellan.key_manager.key_manager.KeyManager.create_key_pair` | دالة |
| `كاستيلان_مفتاح_ماناجير_مفتاح_ماناجير_مفتاح_ماناجير_احذف` | `castellan.key_manager.key_manager.KeyManager.delete` | دالة |
| `كاستيلان_مفتاح_ماناجير_مفتاح_ماناجير_مفتاح_ماناجير_احذف_كونسومير` | `castellan.key_manager.key_manager.KeyManager.remove_consumer` | دالة |
| `كاستيلان_مفتاح_ماناجير_مفتاح_ماناجير_مفتاح_ماناجير_جلب` | `castellan.key_manager.key_manager.KeyManager.get` | دالة |
| `كاستيلان_مفتاح_ماناجير_مفتاح_ماناجير_مفتاح_ماناجير_ستور` | `castellan.key_manager.key_manager.KeyManager.store` | دالة |
| `كاستيلان_مفتاح_ماناجير_مفتاح_ماناجير_مفتاح_ماناجير_قائمة` | `castellan.key_manager.key_manager.KeyManager.list` | دالة |
| `كاستيلان_مفتاح_ماناجير_مفتاح_ماناجير_مفتاح_ماناجير_قائمة_خيارات_فور_ديسكوفيري` | `castellan.key_manager.key_manager.KeyManager.list_options_for_discovery` | دالة |
| `كاستيلان_مفتاح_ماناجير_ميجراتيون_هاندل_ميجراتيون` | `castellan.key_manager.migration.handle_migration` | دالة |
| `كاستيلان_مفتاح_ماناجير_نوت_يمبليمينتيد_مفتاح_ماناجير_نوت_يمبليمينتيد_مفتاح_ماناجير` | `castellan.key_manager.not_implemented_key_manager.NotImplementedKeyManager` | دالة |
| `كاستيلان_مفتاح_ماناجير_نوت_يمبليمينتيد_مفتاح_ماناجير_نوت_يمبليمينتيد_مفتاح_ماناجير_أضف_كونسومير` | `castellan.key_manager.not_implemented_key_manager.NotImplementedKeyManager.add_consumer` | دالة |
| `كاستيلان_مفتاح_ماناجير_نوت_يمبليمينتيد_مفتاح_ماناجير_نوت_يمبليمينتيد_مفتاح_ماناجير_إنشاء_مفتاح` | `castellan.key_manager.not_implemented_key_manager.NotImplementedKeyManager.create_key` | دالة |
| `كاستيلان_مفتاح_ماناجير_نوت_يمبليمينتيد_مفتاح_ماناجير_نوت_يمبليمينتيد_مفتاح_ماناجير_إنشاء_مفتاح_زوج` | `castellan.key_manager.not_implemented_key_manager.NotImplementedKeyManager.create_key_pair` | دالة |
| `كاستيلان_مفتاح_ماناجير_نوت_يمبليمينتيد_مفتاح_ماناجير_نوت_يمبليمينتيد_مفتاح_ماناجير_احذف` | `castellan.key_manager.not_implemented_key_manager.NotImplementedKeyManager.delete` | دالة |
| `كاستيلان_مفتاح_ماناجير_نوت_يمبليمينتيد_مفتاح_ماناجير_نوت_يمبليمينتيد_مفتاح_ماناجير_احذف_كونسومير` | `castellan.key_manager.not_implemented_key_manager.NotImplementedKeyManager.remove_consumer` | دالة |
| `كاستيلان_مفتاح_ماناجير_نوت_يمبليمينتيد_مفتاح_ماناجير_نوت_يمبليمينتيد_مفتاح_ماناجير_انسخ` | `castellan.key_manager.not_implemented_key_manager.NotImplementedKeyManager.copy` | دالة |
| `كاستيلان_مفتاح_ماناجير_نوت_يمبليمينتيد_مفتاح_ماناجير_نوت_يمبليمينتيد_مفتاح_ماناجير_جلب` | `castellan.key_manager.not_implemented_key_manager.NotImplementedKeyManager.get` | دالة |
| `كاستيلان_مفتاح_ماناجير_نوت_يمبليمينتيد_مفتاح_ماناجير_نوت_يمبليمينتيد_مفتاح_ماناجير_ستور` | `castellan.key_manager.not_implemented_key_manager.NotImplementedKeyManager.store` | دالة |
| `كاستيلان_مفتاح_ماناجير_نوت_يمبليمينتيد_مفتاح_ماناجير_نوت_يمبليمينتيد_مفتاح_ماناجير_قائمة` | `castellan.key_manager.not_implemented_key_manager.NotImplementedKeyManager.list` | دالة |
| `كاستيلان_كومون_وتيلس_OPT_GROUP` | `castellan.common.utils.OPT_GROUP` | ثابت |
