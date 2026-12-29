Last updated: 2026-12-06

# مكتبة python_geoip للغة APL

مكتبة geoip للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `geoip`.

## التثبيت

```
عمار مكتبة تحميل python_geoip
```

أو من داخل مشروعك:

```apl
استورد geoip
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `geoip`، فلازم تكون متسطبة:

```
pip install python-geoip
```

## الكلمات اللي بتضيفها

**25 عنصراً عربياً** (الدوال: 22، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جيويب_IP_معلومات` | `geoip.IPInfo` | دالة |
| `جيويب_IP_معلومات_إلى_قاموس` | `geoip.IPInfo.to_dict` | دالة |
| `جيويب_IP_معلومات_جلب_معلومات_قاموس` | `geoip.IPInfo.get_info_dict` | دالة |
| `جيويب_أقصى_ميند_داتاباس` | `geoip.MaxMindDatabase` | دالة |
| `جيويب_أقصى_ميند_داتاباس_أغلق` | `geoip.MaxMindDatabase.close` | دالة |
| `جيويب_أقصى_ميند_داتاباس_جلب_معلومات` | `geoip.MaxMindDatabase.get_info` | دالة |
| `جيويب_أقصى_ميند_داتاباس_جلب_ميتاداتا` | `geoip.MaxMindDatabase.get_metadata` | دالة |
| `جيويب_افتح_داتاباس` | `geoip.open_database` | دالة |
| `جيويب_باك_يب` | `geoip.pack_ip` | دالة |
| `جيويب_باكاجيد_داتاباس` | `geoip.PackagedDatabase` | دالة |
| `جيويب_باكاجيد_داتاباس_أغلق` | `geoip.PackagedDatabase.close` | دالة |
| `جيويب_باكاجيد_داتاباس_جلب_معلومات` | `geoip.PackagedDatabase.get_info` | دالة |
| `جيويب_باكاجيد_داتاباس_جلب_ميتاداتا` | `geoip.PackagedDatabase.get_metadata` | دالة |
| `جيويب_باكاجيد_داتاباس_لوكوب` | `geoip.PackagedDatabase.lookup` | دالة |
| `جيويب_داتاباس` | `geoip.Database` | دالة |
| `جيويب_داتاباس_أغلق` | `geoip.Database.close` | دالة |
| `جيويب_داتاباس_جلب_معلومات` | `geoip.Database.get_info` | دالة |
| `جيويب_داتاباس_جلب_ميتاداتا` | `geoip.Database.get_metadata` | دالة |
| `جيويب_داتاباس_لوكوب` | `geoip.Database.lookup` | دالة |
| `جيويب_داتاباس_لوكوب_مين` | `geoip.Database.lookup_mine` | دالة |
| `جيويب_داتاباس_معلومات` | `geoip.DatabaseInfo` | دالة |
| `جيويب_ماك_ستروكت_بارسير` | `geoip.make_struct_parser` | دالة |
| `جيويب_MMDB_DATA_سيكتيون_سيباراتور` | `geoip.MMDB_DATA_SECTION_SEPARATOR` | ثابت |
| `جيويب_MMDB_ميتاداتا_BLOCK_MAX_SIZE` | `geoip.MMDB_METADATA_BLOCK_MAX_SIZE` | ثابت |
| `جيويب_MMDB_ميتاداتا_START` | `geoip.MMDB_METADATA_START` | ثابت |
