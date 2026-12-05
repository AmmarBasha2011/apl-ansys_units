"""مولّد تلقائياً — مكتبة ansys_units لـ APL.

مكتبة ansys للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ansys، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ANSYS_UNITS_FUNCS = {
    "انسيس_ونيتس_أساس_ديمينسيونس_أساس_ديمينسيونس": "ansys.units.base_dimensions.BaseDimensions",
    "انسيس_ونيتس_بريفيريد_ونيتس_بريفيريد_ونيت_الريدي_ريجيستيريد": "ansys.units.preferred_units.PreferredUnitAlreadyRegistered",
    "انسيس_ونيتس_بريفيريد_ونيتس_بريفيريد_ونيتس": "ansys.units.preferred_units.PreferredUnits",
    "انسيس_ونيتس_بريفيريد_ونيتس_بريفيريد_ونيتس_ونيت_فور": "ansys.units.preferred_units.PreferredUnits.unit_for",
    "انسيس_ونيتس_بريفيريد_ونيتس_بريفيريد_ونيتس_ويث_ونيتس": "ansys.units.preferred_units.PreferredUnits.with_units",
    "انسيس_ونيتس_بريفيريد_ونيتس_ديمينسيونس_مفتاح": "ansys.units.preferred_units.DimensionsKey",
    "انسيس_ونيتس_بريفيريد_ونيتس_ونكونفيجوريد_بريفيريد_ونيت": "ansys.units.preferred_units.UnconfiguredPreferredUnit",
    "انسيس_ونيتس_بريفيريد_ونيتس_ونيت_ليك": "ansys.units.preferred_units.UnitLike",
    "انسيس_ونيتس_ديمينسيونس_ديمينسيونس": "ansys.units.dimensions.Dimensions",
    "انسيس_ونيتس_ديمينسيونس_ينكوريكت_ديمينسيونس": "ansys.units.dimensions.IncorrectDimensions",
    "انسيس_ونيتس_سيستيمس_نوت_أساس_ونيت": "ansys.units.systems.NotBaseUnit",
    "انسيس_ونيتس_سيستيمس_ونيت_سيستيم": "ansys.units.systems.UnitSystem",
    "انسيس_ونيتس_سيستيمس_ونيت_سيستيم_الريدي_ريجيستيريد": "ansys.units.systems.UnitSystemAlreadyRegistered",
    "انسيس_ونيتس_سيستيمس_ونيت_سيستيم_حدّث": "ansys.units.systems.UnitSystem.update",
    "انسيس_ونيتس_سيستيمس_ونيت_سيستيم_ريجيستير_سيستيم": "ansys.units.systems.UnitSystem.register_system",
    "انسيس_ونيتس_سيستيمس_ينفاليد_ونيت_سيستيم": "ansys.units.systems.InvalidUnitSystem",
    "انسيس_ونيتس_سيستيمس_ينكوريكت_ونيت_نوع": "ansys.units.systems.IncorrectUnitType",
    "انسيس_ونيتس_سيستيمس_ينكومبليت_ونيت_سيستيم": "ansys.units.systems.IncompleteUnitSystem",
    "انسيس_ونيتس_فاريابل_ديسكريبتور_ستراتيجي_كونفيرسيون_ستراتيجي": "ansys.units.variable_descriptor.strategy.ConversionStrategy",
    "انسيس_ونيتس_فاريابل_ديسكريبتور_ستراتيجي_كونفيرسيون_ستراتيجي_إلى_فاريابل_ديسكريبتور": "ansys.units.variable_descriptor.strategy.ConversionStrategy.to_variable_descriptor",
    "انسيس_ونيتس_فاريابل_ديسكريبتور_ستراتيجي_كونفيرسيون_ستراتيجي_إلى_نص": "ansys.units.variable_descriptor.strategy.ConversionStrategy.to_string",
    "انسيس_ونيتس_فاريابل_ديسكريبتور_ستراتيجي_كونفيرسيون_ستراتيجي_سوبورتس": "ansys.units.variable_descriptor.strategy.ConversionStrategy.supports",
    "انسيس_ونيتس_فاريابل_ديسكريبتور_ستراتيجي_مابينج_كونفيرسيون_ستراتيجي": "ansys.units.variable_descriptor.strategy.MappingConversionStrategy",
    "انسيس_ونيتس_فاريابل_ديسكريبتور_ستراتيجي_مابينج_كونفيرسيون_ستراتيجي_إلى_فاريابل_ديسكريبتور": "ansys.units.variable_descriptor.strategy.MappingConversionStrategy.to_variable_descriptor",
    "انسيس_ونيتس_فاريابل_ديسكريبتور_ستراتيجي_مابينج_كونفيرسيون_ستراتيجي_إلى_نص": "ansys.units.variable_descriptor.strategy.MappingConversionStrategy.to_string",
    "انسيس_ونيتس_فاريابل_ديسكريبتور_ستراتيجي_مابينج_كونفيرسيون_ستراتيجي_سوبورتس": "ansys.units.variable_descriptor.strategy.MappingConversionStrategy.supports",
    "انسيس_ونيتس_فاريابل_ديسكريبتور_فاريابل_ديسكريبتور_سكالار_فاريابل_ديسكريبتور": "ansys.units.variable_descriptor.variable_descriptor.ScalarVariableDescriptor",
    "انسيس_ونيتس_فاريابل_ديسكريبتور_فاريابل_ديسكريبتور_فاريابل_ديسكريبتور": "ansys.units.variable_descriptor.variable_descriptor.VariableDescriptor",
    "انسيس_ونيتس_فاريابل_ديسكريبتور_فاريابل_ديسكريبتور_فاريابل_كاتالوج_أساس": "ansys.units.variable_descriptor.variable_descriptor.VariableCatalogBase",
    "انسيس_ونيتس_فاريابل_ديسكريبتور_فاريابل_ديسكريبتور_فاريابل_كاتالوج_أساس_أضف": "ansys.units.variable_descriptor.variable_descriptor.VariableCatalogBase.add",
    "انسيس_ونيتس_فاريابل_ديسكريبتور_فاريابل_ديسكريبتور_فاريابل_كاتالوج_أساس_كل": "ansys.units.variable_descriptor.variable_descriptor.VariableCatalogBase.all",
    "انسيس_ونيتس_فاريابل_ديسكريبتور_فاريابل_ديسكريبتور_فيكتور_فاريابل_ديسكريبتور": "ansys.units.variable_descriptor.variable_descriptor.VectorVariableDescriptor",
    "انسيس_ونيتس_فاريابل_ديسكريبتور_فاريابل_ديسكريبتور_كوانتيتي_كيند": "ansys.units.variable_descriptor.variable_descriptor.QuantityKind",
    "انسيس_ونيتس_كوانتيتي_بيدانتيك_ريكويريد": "ansys.units.quantity.PydanticRequired",
    "انسيس_ونيتس_كوانتيتي_جلب_سي_قيمة": "ansys.units.quantity.get_si_value",
    "انسيس_ونيتس_كوانتيتي_ديمينسيونس_كوانتيتي_ديمينسيونس": "ansys.units.quantity_dimensions.QuantityDimensions",
    "انسيس_ونيتس_كوانتيتي_ريكويريس_فريد_ديمينسيونس": "ansys.units.quantity.RequiresUniqueDimensions",
    "انسيس_ونيتس_كوانتيتي_كوانتيتي": "ansys.units.quantity.Quantity",
    "انسيس_ونيتس_كوانتيتي_كوانتيتي_إلى": "ansys.units.quantity.Quantity.to",
    "انسيس_ونيتس_كوانتيتي_كوانتيتي_بريفيريد_ونيتس": "ansys.units.quantity.Quantity.preferred_units",
    "انسيس_ونيتس_كوانتيتي_كوانتيتي_فاليدات_ماتشينج_ديمينسيونس": "ansys.units.quantity.Quantity.validate_matching_dimensions",
    "انسيس_ونيتس_كوانتيتي_كوانتيتي_كومباتيبل_ونيتس": "ansys.units.quantity.Quantity.compatible_units",
    "انسيس_ونيتس_كوانتيتي_كوانتيتي_كونفيرت": "ansys.units.quantity.Quantity.convert",
    "انسيس_ونيتس_كوانتيتي_كوانتيتي_كونفيرتير": "ansys.units.quantity.QuantityConverter",
    "انسيس_ونيتس_كوانتيتي_كوانتيتي_كونفيرتير_افتراضي_ونيتس": "ansys.units.quantity.QuantityConverter.default_units",
    "انسيس_ونيتس_كوانتيتي_كوانتيتي_كونفيرتير_اكسيسينفو": "ansys.units.quantity.QuantityConverter.axisinfo",
    "انسيس_ونيتس_كوانتيتي_كوانتيتي_كونفيرتير_كونفيرت": "ansys.units.quantity.QuantityConverter.convert",
    "انسيس_ونيتس_كوانتيتي_نوم_بي_ريكويريد": "ansys.units.quantity.NumPyRequired",
    "انسيس_ونيتس_كوانتيتي_يكسيسيف_باراميتيرس": "ansys.units.quantity.ExcessiveParameters",
    "انسيس_ونيتس_كوانتيتي_ينسوفيسينت_ارجومينتس": "ansys.units.quantity.InsufficientArguments",
    "انسيس_ونيتس_كوانتيتي_ينفاليد_عشري_وساج": "ansys.units.quantity.InvalidFloatUsage",
    "انسيس_ونيتس_كوانتيتي_ينكومباتيبل_ديمينسيونس": "ansys.units.quantity.IncompatibleDimensions",
    "انسيس_ونيتس_كوانتيتي_ينكومباتيبل_قيمة": "ansys.units.quantity.IncompatibleValue",
    "انسيس_ونيتس_كوانتيتي_ينكومباتيبل_كوانتيتيس": "ansys.units.quantity.IncompatibleQuantities",
    "انسيس_ونيتس_ونيت_بروهيبيتيد_تيمبيراتور_وبيراتيون": "ansys.units.unit.ProhibitedTemperatureOperation",
    "انسيس_ونيتس_ونيت_ريجيستري_الياس_الريدي_ريجيستيريد": "ansys.units.unit_registry.AliasAlreadyRegistered",
    "انسيس_ونيتس_ونيت_ريجيستري_ونيت_اسم_الريدي_ريجيستيريد": "ansys.units.unit_registry.UnitNameAlreadyRegistered",
    "انسيس_ونيتس_ونيت_ريجيستري_ونيت_ريجيستري": "ansys.units.unit_registry.UnitRegistry",
    "انسيس_ونيتس_ونيت_ريجيستري_ونيت_ريجيستري_جلب_ونيت": "ansys.units.unit_registry.UnitRegistry.get_unit",
    "انسيس_ونيتس_ونيت_ريجيستري_ونيت_ريجيستري_ريجيستير_الياس": "ansys.units.unit_registry.UnitRegistry.register_alias",
    "انسيس_ونيتس_ونيت_ريجيستري_ونيت_ريجيستري_ريجيستير_ونيت": "ansys.units.unit_registry.UnitRegistry.register_unit",
    "انسيس_ونيتس_ونيت_ريجيستري_ونيت_ريجيستري_كوانتيتي": "ansys.units.unit_registry.UnitRegistry.Quantity",
    "انسيس_ونيتس_ونيت_ونكنون_تابل_عنصر": "ansys.units.unit.UnknownTableItem",
    "انسيس_ونيتس_ونيت_ونيت": "ansys.units.unit.Unit",
    "انسيس_ونيتس_ونيت_ونيت_كومباتيبل_ونيتس": "ansys.units.unit.Unit.compatible_units",
    "انسيس_ونيتس_ونيت_ونيت_كونفيرت": "ansys.units.unit.Unit.convert",
    "انسيس_ونيتس_ونيت_ينكوريكت_ونيتس": "ansys.units.unit.IncorrectUnits",
    "انسيس_ونيتس_ونيت_ينكونسيستينت_ديمينسيونس": "ansys.units.unit.InconsistentDimensions",
    "انسيس_ونيتس_يكستينسيونس_بانداس_يكستينسيون_كوانتيتي_اري": "ansys.units.extensions.pandas_extension.QuantityArray",
    "انسيس_ونيتس_يكستينسيونس_بانداس_يكستينسيون_كوانتيتي_اري_إلى": "ansys.units.extensions.pandas_extension.QuantityArray.to",
    "انسيس_ونيتس_يكستينسيونس_بانداس_يكستينسيون_كوانتيتي_اري_استيب": "ansys.units.extensions.pandas_extension.QuantityArray.astype",
    "انسيس_ونيتس_يكستينسيونس_بانداس_يكستينسيون_كوانتيتي_اري_انسخ": "ansys.units.extensions.pandas_extension.QuantityArray.copy",
    "انسيس_ونيتس_يكستينسيونس_بانداس_يكستينسيون_كوانتيتي_اري_خذ": "ansys.units.extensions.pandas_extension.QuantityArray.take",
    "انسيس_ونيتس_يكستينسيونس_بانداس_يكستينسيون_كوانتيتي_اري_يسنا": "ansys.units.extensions.pandas_extension.QuantityArray.isna",
    "انسيس_ونيتس_يكستينسيونس_بانداس_يكستينسيون_كوانتيتي_دتيب": "ansys.units.extensions.pandas_extension.QuantityDtype",
    "انسيس_ونيتس_يكستينسيونس_بانداس_يكستينسيون_كوانتيتي_دتيب_كونستروكت_اري_نوع": "ansys.units.extensions.pandas_extension.QuantityDtype.construct_array_type",
    "انسيس_ونيتس_يكستينسيونس_بانداس_يكستينسيون_كوانتيتي_دتيب_كونستروكت_فروم_نص": "ansys.units.extensions.pandas_extension.QuantityDtype.construct_from_string",
    "انسيس_ونيتس_يكستينسيونس_بانداس_يكستينسيون_ونيتس_بيانات_فرام_اكسيسور": "ansys.units.extensions.pandas_extension.UnitsDataFrameAccessor",
    "انسيس_ونيتس_يكستينسيونس_بانداس_يكستينسيون_ونيتس_بيانات_فرام_اكسيسور_إلى": "ansys.units.extensions.pandas_extension.UnitsDataFrameAccessor.to",
    "انسيس_ونيتس_يكستينسيونس_بانداس_يكستينسيون_ونيتس_بيانات_فرام_اكسيسور_سوماري": "ansys.units.extensions.pandas_extension.UnitsDataFrameAccessor.summary",
    "انسيس_ونيتس_يكستينسيونس_بانداس_يكستينسيون_ونيتس_سيريس_اكسيسور": "ansys.units.extensions.pandas_extension.UnitsSeriesAccessor",
    "انسيس_ونيتس_يكستينسيونس_بانداس_يكستينسيون_ونيتس_سيريس_اكسيسور_إلى": "ansys.units.extensions.pandas_extension.UnitsSeriesAccessor.to",
}

ANSYS_UNITS_CONSTS = {
    "انسيس_ونيتس_أساس_ديمينسيونس_أساس_ديمينسيونس_ANGLE": "ansys.units.base_dimensions.BaseDimensions.ANGLE",
    "انسيس_ونيتس_أساس_ديمينسيونس_أساس_ديمينسيونس_LIGHT": "ansys.units.base_dimensions.BaseDimensions.LIGHT",
    "انسيس_ونيتس_أساس_ديمينسيونس_أساس_ديمينسيونس_MASS": "ansys.units.base_dimensions.BaseDimensions.MASS",
    "انسيس_ونيتس_أساس_ديمينسيونس_أساس_ديمينسيونس_SOLID_ANGLE": "ansys.units.base_dimensions.BaseDimensions.SOLID_ANGLE",
    "انسيس_ونيتس_أساس_ديمينسيونس_أساس_ديمينسيونس_TIME": "ansys.units.base_dimensions.BaseDimensions.TIME",
    "انسيس_ونيتس_أساس_ديمينسيونس_أساس_ديمينسيونس_تشيميكال_اماونت": "ansys.units.base_dimensions.BaseDimensions.CHEMICAL_AMOUNT",
    "انسيس_ونيتس_أساس_ديمينسيونس_أساس_ديمينسيونس_تيمبيراتور": "ansys.units.base_dimensions.BaseDimensions.TEMPERATURE",
    "انسيس_ونيتس_أساس_ديمينسيونس_أساس_ديمينسيونس_تيمبيراتور_فرق": "ansys.units.base_dimensions.BaseDimensions.TEMPERATURE_DIFFERENCE",
    "انسيس_ونيتس_أساس_ديمينسيونس_أساس_ديمينسيونس_طول": "ansys.units.base_dimensions.BaseDimensions.LENGTH",
    "انسيس_ونيتس_أساس_ديمينسيونس_أساس_ديمينسيونس_كورينت": "ansys.units.base_dimensions.BaseDimensions.CURRENT",
    "انسيس_ونيتس_كوانتيتي_TYPE_تشيكينج": "ansys.units.quantity.TYPE_CHECKING",
    "انسيس_ونيتس_ونيت_TYPE_تشيكينج": "ansys.units.unit.TYPE_CHECKING",
    "انسيس_ونيتس_ونيت_ريجيستري_TYPE_تشيكينج": "ansys.units.unit_registry.TYPE_CHECKING",
    "انسيس_ونيتس_يكستينسيونس_بانداس_يكستينسيون_افتراضي_سوبدتيب": "ansys.units.extensions.pandas_extension.DEFAULT_SUBDTYPE",
}

IMPORT_MODULES = ['ansys', 'ansys.units.base_dimensions', 'ansys.units.dimensions', 'ansys.units.extensions.pandas_extension', 'ansys.units.preferred_units', 'ansys.units.quantity', 'ansys.units.quantity_dimensions', 'ansys.units.systems', 'ansys.units.unit', 'ansys.units.unit_registry', 'ansys.units.variable_descriptor.strategy', 'ansys.units.variable_descriptor.variable_descriptor']
IMPORT_CHECK = r"(?<![\w.])(?:ansys)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ANSYS_UNITS_HELP = [
    "# ansys_units - مكتبة ansys للغة APL",
]

_ANSYS_UNITS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ansys_units_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ANSYS_UNITS_CONSTS:
        return ANSYS_UNITS_CONSTS[word]
    if word in ANSYS_UNITS_FUNCS:
        return ANSYS_UNITS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ANSYS_UNITS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ANSYS_UNITS_TOKEN.sub(_ansys_units_replace, text)
