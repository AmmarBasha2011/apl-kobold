# مكتبة kobold للغة APL

مكتبة kobold للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `kobold`.

## التثبيت

```
عمار مكتبة تحميل kobold
```

أو من داخل مشروعك:

```apl
استورد kobold
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `kobold`، فلازم تكون متسطبة:

```
pip install kobold
```

## الكلمات اللي بتضيفها

**119 عنصراً عربياً** (الدوال: 119، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كوبولد_اسيرتيونس_اسيرت_ريسبونس_مطابقات` | `kobold.assertions.assert_response_matches` | دالة |
| `كوبولد_اسيرتيونس_اسيرت_يكوال` | `kobold.assertions.assert_equal` | دالة |
| `كوبولد_اسيرتيونس_ريس_يف_نوت_طابق` | `kobold.assertions.raise_if_not_match` | دالة |
| `كوبولد_بريسينت` | `kobold.Present` | دالة |
| `كوبولد_داوبليس_جلب_ستوب_كلاس` | `kobold.doubles.get_stub_class` | دالة |
| `كوبولد_داوبليس_ديكتيفي_راوتيس` | `kobold.doubles.dictify_routes` | دالة |
| `كوبولد_داوبليس_راوت` | `kobold.doubles.Route` | دالة |
| `كوبولد_داوبليس_راوت_سيليكت` | `kobold.doubles.Route.select` | دالة |
| `كوبولد_داوبليس_راوتابل_ستوب_فونكتيون` | `kobold.doubles.RoutableStubFunction` | دالة |
| `كوبولد_داوبليس_راوتابل_ستوب_فونكتيون_أضف_راوت` | `kobold.doubles.RoutableStubFunction.add_route` | دالة |
| `كوبولد_داوبليس_راوتابل_ستوب_فونكتيون_افتراضي_وريجينال` | `kobold.doubles.RoutableStubFunction.default_original` | دالة |
| `كوبولد_داوبليس_راوتابل_ستوب_فونكتيون_امسح_راوتيس` | `kobold.doubles.RoutableStubFunction.clear_routes` | دالة |
| `كوبولد_داوبليس_راوتابل_ستوب_فونكتيون_جلب_كانديداتيس` | `kobold.doubles.RoutableStubFunction.get_candidates` | دالة |
| `كوبولد_داوبليس_راوتابل_ستوب_فونكتيون_ريسيت` | `kobold.doubles.RoutableStubFunction.reset` | دالة |
| `كوبولد_داوبليس_راوتابل_ستوب_فونكتيون_صفّي_كانديداتيس_فور_بريوريتي` | `kobold.doubles.RoutableStubFunction.filter_candidates_for_priority` | دالة |
| `كوبولد_داوبليس_راوتابل_ستوب_فونكتيون_كالس_فور_باتيرن` | `kobold.doubles.RoutableStubFunction.calls_for_pattern` | دالة |
| `كوبولد_داوبليس_روتاتينج_راوت` | `kobold.doubles.RotatingRoute` | دالة |
| `كوبولد_داوبليس_روتاتينج_راوت_أضف_راوت` | `kobold.doubles.RotatingRoute.add_route` | دالة |
| `كوبولد_داوبليس_روتاتينج_راوت_سيليكت` | `kobold.doubles.RotatingRoute.select` | دالة |
| `كوبولد_داوبليس_سبي_استدعاء` | `kobold.doubles.SpyCall` | دالة |
| `كوبولد_داوبليس_سبي_استدعاء_اس_صف` | `kobold.doubles.SpyCall.as_tuple` | دالة |
| `كوبولد_داوبليس_سبي_استدعاء_اس_قاموس` | `kobold.doubles.SpyCall.as_dict` | دالة |
| `كوبولد_داوبليس_سبي_استدعاء_ينبوت` | `kobold.doubles.SpyCall.input` | دالة |
| `كوبولد_داوبليس_سبي_فونكتيون` | `kobold.doubles.SpyFunction` | دالة |
| `كوبولد_داوبليس_سبي_فونكتيون_ريسيت` | `kobold.doubles.SpyFunction.reset` | دالة |
| `كوبولد_داوبليس_ستوب_راوتينج_استثناء` | `kobold.doubles.StubRoutingException` | دالة |
| `كوبولد_داوبليس_ستوب_فونكتيون` | `kobold.doubles.StubFunction` | دالة |
| `كوبولد_داوبليس_ستوب_فونكتيون_ريتورنس` | `kobold.doubles.StubFunction.returns` | دالة |
| `كوبولد_داوبليس_ستوب_فونكتيون_ريسيس` | `kobold.doubles.StubFunction.raises` | دالة |
| `كوبولد_داوبليس_ستوب_فونكتيون_كالس` | `kobold.doubles.StubFunction.calls` | دالة |
| `كوبولد_داوبليس_شرط` | `kobold.doubles.Condition` | دالة |
| `كوبولد_داوبليس_شرط_حدّث` | `kobold.doubles.Condition.update` | دالة |
| `كوبولد_داوبليس_شرط_كومبار` | `kobold.doubles.Condition.compare` | دالة |
| `كوبولد_داوبليس_وراب_ويث_كوراوتين` | `kobold.doubles.wrap_with_coroutine` | دالة |
| `كوبولد_ريسبونس_بارس_بودي` | `kobold.response.parse_body` | دالة |
| `كوبولد_ريسبونس_ريسبونس_مطابقات` | `kobold.response.response_matches` | دالة |
| `كوبولد_سواب_ساف_سواب` | `kobold.swap.SafeSwap` | دالة |
| `كوبولد_سواب_ساف_سواب_جلب_مفتاح` | `kobold.swap.SafeSwap.get_key` | دالة |
| `كوبولد_سواب_ساف_سواب_رولباك` | `kobold.swap.SafeSwap.rollback` | دالة |
| `كوبولد_سواب_ساف_سواب_سواب` | `kobold.swap.SafeSwap.swap` | دالة |
| `كوبولد_سواب_ساف_سواب_ماك_مزخرف` | `kobold.swap.SafeSwap.make_decorator` | دالة |
| `كوبولد_سواب_ساف_سواب_ونسواب` | `kobold.swap.SafeSwap.unswap` | دالة |
| `كوبولد_سواب_ساف_سواب_ينستال_بروكسي` | `kobold.swap.SafeSwap.install_proxy` | دالة |
| `كوبولد_سواب_ساف_سواب_ينستال_مزخرف` | `kobold.swap.SafeSwap.install_decorator` | دالة |
| `كوبولد_فاليداتيون_خطأ` | `kobold.ValidationError` | دالة |
| `كوبولد_كومبار_أضف_قائمة_كومبار_أنواع` | `kobold.compare.add_list_compare_types` | دالة |
| `كوبولد_كومبار_أضف_هاش_كومبار_أنواع` | `kobold.compare.add_hash_compare_types` | دالة |
| `كوبولد_كومبار_اسيرتيونس_اسيرت_ين` | `kobold.compare.assertions.AssertIn` | دالة |
| `كوبولد_كومبار_اسيرتيونس_اسيرت_ين_كومبار_ويث` | `kobold.compare.assertions.AssertIn.compare_with` | دالة |
| `كوبولد_كومبار_اكتس_ليك_ا_قائمة` | `kobold.compare.acts_like_a_list` | دالة |
| `كوبولد_كومبار_اكتس_ليك_ا_هاش` | `kobold.compare.acts_like_a_hash` | دالة |
| `كوبولد_كومبار_جلب_فورك_كومبار_أنواع` | `kobold.compare.get_force_compare_types` | دالة |
| `كوبولد_كومبار_دونت_كار` | `kobold.compare.DontCare` | دالة |
| `كوبولد_كومبار_دونت_كار_فاليدات` | `kobold.compare.DontCare.validate` | دالة |
| `كوبولد_كومبار_دونت_كار_كومبار_ويث` | `kobold.compare.DontCare.compare_with` | دالة |
| `كوبولد_كومبار_ستروكتوريد_نص` | `kobold.compare.StructuredString` | دالة |
| `كوبولد_كومبار_قائمة_ديف` | `kobold.compare.ListDiff` | دالة |
| `كوبولد_كومبار_قائمة_ديف_ألحق` | `kobold.compare.ListDiff.append` | دالة |
| `كوبولد_كومبار_قائمة_ديف_ألحق_طابق` | `kobold.compare.ListDiff.append_match` | دالة |
| `كوبولد_كومبار_قائمة_ديف_ديسبلي` | `kobold.compare.ListDiff.display` | دالة |
| `كوبولد_كومبار_كومبار` | `kobold.compare.Compare` | دالة |
| `كوبولد_كومبار_كومبار_2` | `kobold.compare.compare` | دالة |
| `كوبولد_كومبار_كومبار_ديسبلي` | `kobold.compare.Compare.display` | دالة |
| `كوبولد_كومبار_كومبار_ديسبلي_قائمة` | `kobold.compare.Compare.display_list` | دالة |
| `كوبولد_كومبار_كومبار_ديسبلي_هاش` | `kobold.compare.Compare.display_hash` | دالة |
| `كوبولد_كومبار_كومبار_ستروكتوريد_نص_كومبار` | `kobold.compare.Compare.structured_string_compare` | دالة |
| `كوبولد_كومبار_كومبار_قائمة_كومبار` | `kobold.compare.Compare.list_compare` | دالة |
| `كوبولد_كومبار_كومبار_كومبار` | `kobold.compare.Compare.compare` | دالة |
| `كوبولد_كومبار_كومبار_هاش_كومبار` | `kobold.compare.Compare.hash_compare` | دالة |
| `كوبولد_كومبار_كومبار_ورديريد_قائمة_كومبار` | `kobold.compare.Compare.ordered_list_compare` | دالة |
| `كوبولد_كومبار_كومبار_ونورديريد_قائمة_كومبار` | `kobold.compare.Compare.unordered_list_compare` | دالة |
| `كوبولد_كومبار_نورماليز_نوع_كومبار` | `kobold.compare.normalize_type_compare` | دالة |
| `كوبولد_كومبار_هينتس_JSON_بارسينج_هينت` | `kobold.compare.hints.JSONParsingHint` | دالة |
| `كوبولد_كومبار_هينتس_JSON_بارسينج_هينت_سوب_بارس` | `kobold.compare.hints.JSONParsingHint.sub_parse` | دالة |
| `كوبولد_كومبار_هينتس_Z_ليب_بارسينج_هينت` | `kobold.compare.hints.ZLibParsingHint` | دالة |
| `كوبولد_كومبار_هينتس_Z_ليب_بارسينج_هينت_سوب_بارس` | `kobold.compare.hints.ZLibParsingHint.sub_parse` | دالة |
| `كوبولد_كومبار_هينتس_أساس_64_هينت` | `kobold.compare.hints.Base64Hint` | دالة |
| `كوبولد_كومبار_هينتس_أساس_64_هينت_سوب_بارس` | `kobold.compare.hints.Base64Hint.sub_parse` | دالة |
| `كوبولد_كومبار_هينتس_بارس_قس` | `kobold.compare.hints.parse_qs` | دالة |
| `كوبولد_كومبار_هينتس_بارسينج_هينت` | `kobold.compare.hints.ParsingHint` | دالة |
| `كوبولد_كومبار_هينتس_بارسينج_هينت_بارس` | `kobold.compare.hints.ParsingHint.parse` | دالة |
| `كوبولد_كومبار_هينتس_بارسينج_هينت_سوب_بارس` | `kobold.compare.hints.ParsingHint.sub_parse` | دالة |
| `كوبولد_كومبار_هينتس_بيكل_بارسينج_هينت` | `kobold.compare.hints.PickleParsingHint` | دالة |
| `كوبولد_كومبار_هينتس_بيكل_بارسينج_هينت_سوب_بارس` | `kobold.compare.hints.PickleParsingHint.sub_parse` | دالة |
| `كوبولد_كومبار_هينتس_مولتي_طابق` | `kobold.compare.hints.MultiMatch` | دالة |
| `كوبولد_كومبار_هينتس_مولتي_طابق_أضف_طابق` | `kobold.compare.hints.MultiMatch.add_match` | دالة |
| `كوبولد_كومبار_هينتس_مولتي_طابق_ماتشيد` | `kobold.compare.hints.MultiMatch.matched` | دالة |
| `كوبولد_كومبار_هينتس_ناميد_صف_هينت` | `kobold.compare.hints.NamedTupleHint` | دالة |
| `كوبولد_كومبار_هينتس_ناميد_صف_هينت_سوب_بارس` | `kobold.compare.hints.NamedTupleHint.sub_parse` | دالة |
| `كوبولد_كومبار_هينتس_نوع_كومبار_هينت` | `kobold.compare.hints.TypeCompareHint` | دالة |
| `كوبولد_كومبار_هينتس_نوع_كومبار_هينت_بارس` | `kobold.compare.hints.TypeCompareHint.parse` | دالة |
| `كوبولد_كومبار_هينتس_هينت` | `kobold.compare.hints.Hint` | دالة |
| `كوبولد_كومبار_هينتس_هينت_بارس_حسب_رول` | `kobold.compare.hints.Hint.parse_by_rule` | دالة |
| `كوبولد_كومبار_هينتس_هينت_سوب_بارس` | `kobold.compare.hints.Hint.sub_parse` | دالة |
| `كوبولد_كومبار_هينتس_وبجيكت_اتر_بارسينج_هينت` | `kobold.compare.hints.ObjectAttrParsingHint` | دالة |
| `كوبولد_كومبار_هينتس_وبجيكت_اتر_بارسينج_هينت_سوب_بارس` | `kobold.compare.hints.ObjectAttrParsingHint.sub_parse` | دالة |
| `كوبولد_كومبار_هينتس_وبجيكت_قاموس_بارسينج_هينت` | `kobold.compare.hints.ObjectDictParsingHint` | دالة |
| `كوبولد_كومبار_هينتس_وبجيكت_قاموس_بارسينج_هينت_سوب_بارس` | `kobold.compare.hints.ObjectDictParsingHint.sub_parse` | دالة |
| `كوبولد_كومبار_هينتس_ورل_بارسينج_هينت` | `kobold.compare.hints.UrlParsingHint` | دالة |
| `كوبولد_كومبار_هينتس_ورل_بارسينج_هينت_سوب_بارس` | `kobold.compare.hints.UrlParsingHint.sub_parse` | دالة |
| `كوبولد_كومبار_هينتس_ورل_ينكوديد_بارسينج_هينت` | `kobold.compare.hints.UrlEncodedParsingHint` | دالة |
| `كوبولد_كومبار_هينتس_ورل_ينكوديد_بارسينج_هينت_سوب_بارس` | `kobold.compare.hints.UrlEncodedParsingHint.sub_parse` | دالة |
| `كوبولد_كومبار_ورديريد_قائمة` | `kobold.compare.OrderedList` | دالة |
| `كوبولد_كومبار_ونورديريد_قائمة` | `kobold.compare.UnorderedList` | دالة |
| `كوبولد_نوت_بريسينت` | `kobold.NotPresent` | دالة |
| `كوبولد_هاش_فونكتيونس_بروجيكت` | `kobold.hash_functions.project` | دالة |
| `كوبولد_هاش_فونكتيونس_جلب_فروم_ارجس_اند_كوارجس` | `kobold.hash_functions.get_from_args_and_kwargs` | دالة |
| `كوبولد_هاش_فونكتيونس_ديب_كومبين` | `kobold.hash_functions.deep_combine` | دالة |
| `كوبولد_هاش_فونكتيونس_كومبين` | `kobold.hash_functions.combine` | دالة |
| `كوبولد_هاش_فونكتيونس_ماك_هاشابل` | `kobold.hash_functions.make_hashable` | دالة |
| `كوبولد_هاش_فونكتيونس_ميرج` | `kobold.hash_functions.merge` | دالة |
| `كوبولد_هاش_فونكتيونس_هاشابل_قائمة` | `kobold.hash_functions.HashableList` | دالة |
| `كوبولد_هاش_فونكتيونس_هاشابل_قائمة_فروم_قائمة` | `kobold.hash_functions.HashableList.from_list` | دالة |
| `كوبولد_هاش_فونكتيونس_هاشابل_قاموس` | `kobold.hash_functions.HashableDict` | دالة |
| `كوبولد_هاش_فونكتيونس_هاشابل_قاموس_فروم_قاموس` | `kobold.hash_functions.HashableDict.from_dict` | دالة |
| `كوبولد_هتمل_اسيرت_نود_مطابقات` | `kobold.html.assert_node_matches` | دالة |
| `كوبولد_هتمل_نود_إلى_قاموس` | `kobold.html.node_to_dict` | دالة |
| `كوبولد_وميتيد` | `kobold.Omitted` | دالة |
| `كوبولد_ينفاليد_طابق` | `kobold.InvalidMatch` | دالة |
