# مكتبة ansys_units للغة APL

مكتبة ansys للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ansys`.

## التثبيت

```
عمار مكتبة تحميل ansys_units
```

أو من داخل مشروعك:

```apl
استورد ansys
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ansys`، فلازم تكون متسطبة:

```
pip install ansys-units
```

## الكلمات اللي بتضيفها

**96 عنصراً عربياً** (الدوال: 82، الثوابت: 14).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `انسيس_ونيتس_أساس_ديمينسيونس_أساس_ديمينسيونس` | `ansys.units.base_dimensions.BaseDimensions` | دالة |
| `انسيس_ونيتس_بريفيريد_ونيتس_بريفيريد_ونيت_الريدي_ريجيستيريد` | `ansys.units.preferred_units.PreferredUnitAlreadyRegistered` | دالة |
| `انسيس_ونيتس_بريفيريد_ونيتس_بريفيريد_ونيتس` | `ansys.units.preferred_units.PreferredUnits` | دالة |
| `انسيس_ونيتس_بريفيريد_ونيتس_بريفيريد_ونيتس_ونيت_فور` | `ansys.units.preferred_units.PreferredUnits.unit_for` | دالة |
| `انسيس_ونيتس_بريفيريد_ونيتس_بريفيريد_ونيتس_ويث_ونيتس` | `ansys.units.preferred_units.PreferredUnits.with_units` | دالة |
| `انسيس_ونيتس_بريفيريد_ونيتس_ديمينسيونس_مفتاح` | `ansys.units.preferred_units.DimensionsKey` | دالة |
| `انسيس_ونيتس_بريفيريد_ونيتس_ونكونفيجوريد_بريفيريد_ونيت` | `ansys.units.preferred_units.UnconfiguredPreferredUnit` | دالة |
| `انسيس_ونيتس_بريفيريد_ونيتس_ونيت_ليك` | `ansys.units.preferred_units.UnitLike` | دالة |
| `انسيس_ونيتس_ديمينسيونس_ديمينسيونس` | `ansys.units.dimensions.Dimensions` | دالة |
| `انسيس_ونيتس_ديمينسيونس_ينكوريكت_ديمينسيونس` | `ansys.units.dimensions.IncorrectDimensions` | دالة |
| `انسيس_ونيتس_سيستيمس_نوت_أساس_ونيت` | `ansys.units.systems.NotBaseUnit` | دالة |
| `انسيس_ونيتس_سيستيمس_ونيت_سيستيم` | `ansys.units.systems.UnitSystem` | دالة |
| `انسيس_ونيتس_سيستيمس_ونيت_سيستيم_الريدي_ريجيستيريد` | `ansys.units.systems.UnitSystemAlreadyRegistered` | دالة |
| `انسيس_ونيتس_سيستيمس_ونيت_سيستيم_حدّث` | `ansys.units.systems.UnitSystem.update` | دالة |
| `انسيس_ونيتس_سيستيمس_ونيت_سيستيم_ريجيستير_سيستيم` | `ansys.units.systems.UnitSystem.register_system` | دالة |
| `انسيس_ونيتس_سيستيمس_ينفاليد_ونيت_سيستيم` | `ansys.units.systems.InvalidUnitSystem` | دالة |
| `انسيس_ونيتس_سيستيمس_ينكوريكت_ونيت_نوع` | `ansys.units.systems.IncorrectUnitType` | دالة |
| `انسيس_ونيتس_سيستيمس_ينكومبليت_ونيت_سيستيم` | `ansys.units.systems.IncompleteUnitSystem` | دالة |
| `انسيس_ونيتس_فاريابل_ديسكريبتور_ستراتيجي_كونفيرسيون_ستراتيجي` | `ansys.units.variable_descriptor.strategy.ConversionStrategy` | دالة |
| `انسيس_ونيتس_فاريابل_ديسكريبتور_ستراتيجي_كونفيرسيون_ستراتيجي_إلى_فاريابل_ديسكريبتور` | `ansys.units.variable_descriptor.strategy.ConversionStrategy.to_variable_descriptor` | دالة |
| `انسيس_ونيتس_فاريابل_ديسكريبتور_ستراتيجي_كونفيرسيون_ستراتيجي_إلى_نص` | `ansys.units.variable_descriptor.strategy.ConversionStrategy.to_string` | دالة |
| `انسيس_ونيتس_فاريابل_ديسكريبتور_ستراتيجي_كونفيرسيون_ستراتيجي_سوبورتس` | `ansys.units.variable_descriptor.strategy.ConversionStrategy.supports` | دالة |
| `انسيس_ونيتس_فاريابل_ديسكريبتور_ستراتيجي_مابينج_كونفيرسيون_ستراتيجي` | `ansys.units.variable_descriptor.strategy.MappingConversionStrategy` | دالة |
| `انسيس_ونيتس_فاريابل_ديسكريبتور_ستراتيجي_مابينج_كونفيرسيون_ستراتيجي_إلى_فاريابل_ديسكريبتور` | `ansys.units.variable_descriptor.strategy.MappingConversionStrategy.to_variable_descriptor` | دالة |
| `انسيس_ونيتس_فاريابل_ديسكريبتور_ستراتيجي_مابينج_كونفيرسيون_ستراتيجي_إلى_نص` | `ansys.units.variable_descriptor.strategy.MappingConversionStrategy.to_string` | دالة |
| `انسيس_ونيتس_فاريابل_ديسكريبتور_ستراتيجي_مابينج_كونفيرسيون_ستراتيجي_سوبورتس` | `ansys.units.variable_descriptor.strategy.MappingConversionStrategy.supports` | دالة |
| `انسيس_ونيتس_فاريابل_ديسكريبتور_فاريابل_ديسكريبتور_سكالار_فاريابل_ديسكريبتور` | `ansys.units.variable_descriptor.variable_descriptor.ScalarVariableDescriptor` | دالة |
| `انسيس_ونيتس_فاريابل_ديسكريبتور_فاريابل_ديسكريبتور_فاريابل_ديسكريبتور` | `ansys.units.variable_descriptor.variable_descriptor.VariableDescriptor` | دالة |
| `انسيس_ونيتس_فاريابل_ديسكريبتور_فاريابل_ديسكريبتور_فاريابل_كاتالوج_أساس` | `ansys.units.variable_descriptor.variable_descriptor.VariableCatalogBase` | دالة |
| `انسيس_ونيتس_فاريابل_ديسكريبتور_فاريابل_ديسكريبتور_فاريابل_كاتالوج_أساس_أضف` | `ansys.units.variable_descriptor.variable_descriptor.VariableCatalogBase.add` | دالة |
| `انسيس_ونيتس_فاريابل_ديسكريبتور_فاريابل_ديسكريبتور_فاريابل_كاتالوج_أساس_كل` | `ansys.units.variable_descriptor.variable_descriptor.VariableCatalogBase.all` | دالة |
| `انسيس_ونيتس_فاريابل_ديسكريبتور_فاريابل_ديسكريبتور_فيكتور_فاريابل_ديسكريبتور` | `ansys.units.variable_descriptor.variable_descriptor.VectorVariableDescriptor` | دالة |
| `انسيس_ونيتس_فاريابل_ديسكريبتور_فاريابل_ديسكريبتور_كوانتيتي_كيند` | `ansys.units.variable_descriptor.variable_descriptor.QuantityKind` | دالة |
| `انسيس_ونيتس_كوانتيتي_بيدانتيك_ريكويريد` | `ansys.units.quantity.PydanticRequired` | دالة |
| `انسيس_ونيتس_كوانتيتي_جلب_سي_قيمة` | `ansys.units.quantity.get_si_value` | دالة |
| `انسيس_ونيتس_كوانتيتي_ديمينسيونس_كوانتيتي_ديمينسيونس` | `ansys.units.quantity_dimensions.QuantityDimensions` | دالة |
| `انسيس_ونيتس_كوانتيتي_ريكويريس_فريد_ديمينسيونس` | `ansys.units.quantity.RequiresUniqueDimensions` | دالة |
| `انسيس_ونيتس_كوانتيتي_كوانتيتي` | `ansys.units.quantity.Quantity` | دالة |
| `انسيس_ونيتس_كوانتيتي_كوانتيتي_إلى` | `ansys.units.quantity.Quantity.to` | دالة |
| `انسيس_ونيتس_كوانتيتي_كوانتيتي_بريفيريد_ونيتس` | `ansys.units.quantity.Quantity.preferred_units` | دالة |
| `انسيس_ونيتس_كوانتيتي_كوانتيتي_فاليدات_ماتشينج_ديمينسيونس` | `ansys.units.quantity.Quantity.validate_matching_dimensions` | دالة |
| `انسيس_ونيتس_كوانتيتي_كوانتيتي_كومباتيبل_ونيتس` | `ansys.units.quantity.Quantity.compatible_units` | دالة |
| `انسيس_ونيتس_كوانتيتي_كوانتيتي_كونفيرت` | `ansys.units.quantity.Quantity.convert` | دالة |
| `انسيس_ونيتس_كوانتيتي_كوانتيتي_كونفيرتير` | `ansys.units.quantity.QuantityConverter` | دالة |
| `انسيس_ونيتس_كوانتيتي_كوانتيتي_كونفيرتير_افتراضي_ونيتس` | `ansys.units.quantity.QuantityConverter.default_units` | دالة |
| `انسيس_ونيتس_كوانتيتي_كوانتيتي_كونفيرتير_اكسيسينفو` | `ansys.units.quantity.QuantityConverter.axisinfo` | دالة |
| `انسيس_ونيتس_كوانتيتي_كوانتيتي_كونفيرتير_كونفيرت` | `ansys.units.quantity.QuantityConverter.convert` | دالة |
| `انسيس_ونيتس_كوانتيتي_نوم_بي_ريكويريد` | `ansys.units.quantity.NumPyRequired` | دالة |
| `انسيس_ونيتس_كوانتيتي_يكسيسيف_باراميتيرس` | `ansys.units.quantity.ExcessiveParameters` | دالة |
| `انسيس_ونيتس_كوانتيتي_ينسوفيسينت_ارجومينتس` | `ansys.units.quantity.InsufficientArguments` | دالة |
| `انسيس_ونيتس_كوانتيتي_ينفاليد_عشري_وساج` | `ansys.units.quantity.InvalidFloatUsage` | دالة |
| `انسيس_ونيتس_كوانتيتي_ينكومباتيبل_ديمينسيونس` | `ansys.units.quantity.IncompatibleDimensions` | دالة |
| `انسيس_ونيتس_كوانتيتي_ينكومباتيبل_قيمة` | `ansys.units.quantity.IncompatibleValue` | دالة |
| `انسيس_ونيتس_كوانتيتي_ينكومباتيبل_كوانتيتيس` | `ansys.units.quantity.IncompatibleQuantities` | دالة |
| `انسيس_ونيتس_ونيت_بروهيبيتيد_تيمبيراتور_وبيراتيون` | `ansys.units.unit.ProhibitedTemperatureOperation` | دالة |
| `انسيس_ونيتس_ونيت_ريجيستري_الياس_الريدي_ريجيستيريد` | `ansys.units.unit_registry.AliasAlreadyRegistered` | دالة |
| `انسيس_ونيتس_ونيت_ريجيستري_ونيت_اسم_الريدي_ريجيستيريد` | `ansys.units.unit_registry.UnitNameAlreadyRegistered` | دالة |
| `انسيس_ونيتس_ونيت_ريجيستري_ونيت_ريجيستري` | `ansys.units.unit_registry.UnitRegistry` | دالة |
| `انسيس_ونيتس_ونيت_ريجيستري_ونيت_ريجيستري_جلب_ونيت` | `ansys.units.unit_registry.UnitRegistry.get_unit` | دالة |
| `انسيس_ونيتس_ونيت_ريجيستري_ونيت_ريجيستري_ريجيستير_الياس` | `ansys.units.unit_registry.UnitRegistry.register_alias` | دالة |
| `انسيس_ونيتس_ونيت_ريجيستري_ونيت_ريجيستري_ريجيستير_ونيت` | `ansys.units.unit_registry.UnitRegistry.register_unit` | دالة |
| `انسيس_ونيتس_ونيت_ريجيستري_ونيت_ريجيستري_كوانتيتي` | `ansys.units.unit_registry.UnitRegistry.Quantity` | دالة |
| `انسيس_ونيتس_ونيت_ونكنون_تابل_عنصر` | `ansys.units.unit.UnknownTableItem` | دالة |
| `انسيس_ونيتس_ونيت_ونيت` | `ansys.units.unit.Unit` | دالة |
| `انسيس_ونيتس_ونيت_ونيت_كومباتيبل_ونيتس` | `ansys.units.unit.Unit.compatible_units` | دالة |
| `انسيس_ونيتس_ونيت_ونيت_كونفيرت` | `ansys.units.unit.Unit.convert` | دالة |
| `انسيس_ونيتس_ونيت_ينكوريكت_ونيتس` | `ansys.units.unit.IncorrectUnits` | دالة |
| `انسيس_ونيتس_ونيت_ينكونسيستينت_ديمينسيونس` | `ansys.units.unit.InconsistentDimensions` | دالة |
| `انسيس_ونيتس_يكستينسيونس_بانداس_يكستينسيون_كوانتيتي_اري` | `ansys.units.extensions.pandas_extension.QuantityArray` | دالة |
| `انسيس_ونيتس_يكستينسيونس_بانداس_يكستينسيون_كوانتيتي_اري_إلى` | `ansys.units.extensions.pandas_extension.QuantityArray.to` | دالة |
| `انسيس_ونيتس_يكستينسيونس_بانداس_يكستينسيون_كوانتيتي_اري_استيب` | `ansys.units.extensions.pandas_extension.QuantityArray.astype` | دالة |
| `انسيس_ونيتس_يكستينسيونس_بانداس_يكستينسيون_كوانتيتي_اري_انسخ` | `ansys.units.extensions.pandas_extension.QuantityArray.copy` | دالة |
| `انسيس_ونيتس_يكستينسيونس_بانداس_يكستينسيون_كوانتيتي_اري_خذ` | `ansys.units.extensions.pandas_extension.QuantityArray.take` | دالة |
| `انسيس_ونيتس_يكستينسيونس_بانداس_يكستينسيون_كوانتيتي_اري_يسنا` | `ansys.units.extensions.pandas_extension.QuantityArray.isna` | دالة |
| `انسيس_ونيتس_يكستينسيونس_بانداس_يكستينسيون_كوانتيتي_دتيب` | `ansys.units.extensions.pandas_extension.QuantityDtype` | دالة |
| `انسيس_ونيتس_يكستينسيونس_بانداس_يكستينسيون_كوانتيتي_دتيب_كونستروكت_اري_نوع` | `ansys.units.extensions.pandas_extension.QuantityDtype.construct_array_type` | دالة |
| `انسيس_ونيتس_يكستينسيونس_بانداس_يكستينسيون_كوانتيتي_دتيب_كونستروكت_فروم_نص` | `ansys.units.extensions.pandas_extension.QuantityDtype.construct_from_string` | دالة |
| `انسيس_ونيتس_يكستينسيونس_بانداس_يكستينسيون_ونيتس_بيانات_فرام_اكسيسور` | `ansys.units.extensions.pandas_extension.UnitsDataFrameAccessor` | دالة |
| `انسيس_ونيتس_يكستينسيونس_بانداس_يكستينسيون_ونيتس_بيانات_فرام_اكسيسور_إلى` | `ansys.units.extensions.pandas_extension.UnitsDataFrameAccessor.to` | دالة |
| `انسيس_ونيتس_يكستينسيونس_بانداس_يكستينسيون_ونيتس_بيانات_فرام_اكسيسور_سوماري` | `ansys.units.extensions.pandas_extension.UnitsDataFrameAccessor.summary` | دالة |
| `انسيس_ونيتس_يكستينسيونس_بانداس_يكستينسيون_ونيتس_سيريس_اكسيسور` | `ansys.units.extensions.pandas_extension.UnitsSeriesAccessor` | دالة |
| `انسيس_ونيتس_يكستينسيونس_بانداس_يكستينسيون_ونيتس_سيريس_اكسيسور_إلى` | `ansys.units.extensions.pandas_extension.UnitsSeriesAccessor.to` | دالة |
| `انسيس_ونيتس_أساس_ديمينسيونس_أساس_ديمينسيونس_ANGLE` | `ansys.units.base_dimensions.BaseDimensions.ANGLE` | ثابت |
| `انسيس_ونيتس_أساس_ديمينسيونس_أساس_ديمينسيونس_LIGHT` | `ansys.units.base_dimensions.BaseDimensions.LIGHT` | ثابت |
| `انسيس_ونيتس_أساس_ديمينسيونس_أساس_ديمينسيونس_MASS` | `ansys.units.base_dimensions.BaseDimensions.MASS` | ثابت |
| `انسيس_ونيتس_أساس_ديمينسيونس_أساس_ديمينسيونس_SOLID_ANGLE` | `ansys.units.base_dimensions.BaseDimensions.SOLID_ANGLE` | ثابت |
| `انسيس_ونيتس_أساس_ديمينسيونس_أساس_ديمينسيونس_TIME` | `ansys.units.base_dimensions.BaseDimensions.TIME` | ثابت |
| `انسيس_ونيتس_أساس_ديمينسيونس_أساس_ديمينسيونس_تشيميكال_اماونت` | `ansys.units.base_dimensions.BaseDimensions.CHEMICAL_AMOUNT` | ثابت |
| `انسيس_ونيتس_أساس_ديمينسيونس_أساس_ديمينسيونس_تيمبيراتور` | `ansys.units.base_dimensions.BaseDimensions.TEMPERATURE` | ثابت |
| `انسيس_ونيتس_أساس_ديمينسيونس_أساس_ديمينسيونس_تيمبيراتور_فرق` | `ansys.units.base_dimensions.BaseDimensions.TEMPERATURE_DIFFERENCE` | ثابت |
| `انسيس_ونيتس_أساس_ديمينسيونس_أساس_ديمينسيونس_طول` | `ansys.units.base_dimensions.BaseDimensions.LENGTH` | ثابت |
| `انسيس_ونيتس_أساس_ديمينسيونس_أساس_ديمينسيونس_كورينت` | `ansys.units.base_dimensions.BaseDimensions.CURRENT` | ثابت |
| `انسيس_ونيتس_كوانتيتي_TYPE_تشيكينج` | `ansys.units.quantity.TYPE_CHECKING` | ثابت |
| `انسيس_ونيتس_ونيت_TYPE_تشيكينج` | `ansys.units.unit.TYPE_CHECKING` | ثابت |
| `انسيس_ونيتس_ونيت_ريجيستري_TYPE_تشيكينج` | `ansys.units.unit_registry.TYPE_CHECKING` | ثابت |
| `انسيس_ونيتس_يكستينسيونس_بانداس_يكستينسيون_افتراضي_سوبدتيب` | `ansys.units.extensions.pandas_extension.DEFAULT_SUBDTYPE` | ثابت |
