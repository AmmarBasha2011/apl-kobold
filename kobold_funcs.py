"""مولّد تلقائياً — مكتبة kobold لـ APL.

مكتبة kobold للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية kobold، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

KOBOLD_FUNCS = {
    "كوبولد_اسيرتيونس_اسيرت_ريسبونس_مطابقات": "kobold.assertions.assert_response_matches",
    "كوبولد_اسيرتيونس_اسيرت_يكوال": "kobold.assertions.assert_equal",
    "كوبولد_اسيرتيونس_ريس_يف_نوت_طابق": "kobold.assertions.raise_if_not_match",
    "كوبولد_بريسينت": "kobold.Present",
    "كوبولد_داوبليس_جلب_ستوب_كلاس": "kobold.doubles.get_stub_class",
    "كوبولد_داوبليس_ديكتيفي_راوتيس": "kobold.doubles.dictify_routes",
    "كوبولد_داوبليس_راوت": "kobold.doubles.Route",
    "كوبولد_داوبليس_راوت_سيليكت": "kobold.doubles.Route.select",
    "كوبولد_داوبليس_راوتابل_ستوب_فونكتيون": "kobold.doubles.RoutableStubFunction",
    "كوبولد_داوبليس_راوتابل_ستوب_فونكتيون_أضف_راوت": "kobold.doubles.RoutableStubFunction.add_route",
    "كوبولد_داوبليس_راوتابل_ستوب_فونكتيون_افتراضي_وريجينال": "kobold.doubles.RoutableStubFunction.default_original",
    "كوبولد_داوبليس_راوتابل_ستوب_فونكتيون_امسح_راوتيس": "kobold.doubles.RoutableStubFunction.clear_routes",
    "كوبولد_داوبليس_راوتابل_ستوب_فونكتيون_جلب_كانديداتيس": "kobold.doubles.RoutableStubFunction.get_candidates",
    "كوبولد_داوبليس_راوتابل_ستوب_فونكتيون_ريسيت": "kobold.doubles.RoutableStubFunction.reset",
    "كوبولد_داوبليس_راوتابل_ستوب_فونكتيون_صفّي_كانديداتيس_فور_بريوريتي": "kobold.doubles.RoutableStubFunction.filter_candidates_for_priority",
    "كوبولد_داوبليس_راوتابل_ستوب_فونكتيون_كالس_فور_باتيرن": "kobold.doubles.RoutableStubFunction.calls_for_pattern",
    "كوبولد_داوبليس_روتاتينج_راوت": "kobold.doubles.RotatingRoute",
    "كوبولد_داوبليس_روتاتينج_راوت_أضف_راوت": "kobold.doubles.RotatingRoute.add_route",
    "كوبولد_داوبليس_روتاتينج_راوت_سيليكت": "kobold.doubles.RotatingRoute.select",
    "كوبولد_داوبليس_سبي_استدعاء": "kobold.doubles.SpyCall",
    "كوبولد_داوبليس_سبي_استدعاء_اس_صف": "kobold.doubles.SpyCall.as_tuple",
    "كوبولد_داوبليس_سبي_استدعاء_اس_قاموس": "kobold.doubles.SpyCall.as_dict",
    "كوبولد_داوبليس_سبي_استدعاء_ينبوت": "kobold.doubles.SpyCall.input",
    "كوبولد_داوبليس_سبي_فونكتيون": "kobold.doubles.SpyFunction",
    "كوبولد_داوبليس_سبي_فونكتيون_ريسيت": "kobold.doubles.SpyFunction.reset",
    "كوبولد_داوبليس_ستوب_راوتينج_استثناء": "kobold.doubles.StubRoutingException",
    "كوبولد_داوبليس_ستوب_فونكتيون": "kobold.doubles.StubFunction",
    "كوبولد_داوبليس_ستوب_فونكتيون_ريتورنس": "kobold.doubles.StubFunction.returns",
    "كوبولد_داوبليس_ستوب_فونكتيون_ريسيس": "kobold.doubles.StubFunction.raises",
    "كوبولد_داوبليس_ستوب_فونكتيون_كالس": "kobold.doubles.StubFunction.calls",
    "كوبولد_داوبليس_شرط": "kobold.doubles.Condition",
    "كوبولد_داوبليس_شرط_حدّث": "kobold.doubles.Condition.update",
    "كوبولد_داوبليس_شرط_كومبار": "kobold.doubles.Condition.compare",
    "كوبولد_داوبليس_وراب_ويث_كوراوتين": "kobold.doubles.wrap_with_coroutine",
    "كوبولد_ريسبونس_بارس_بودي": "kobold.response.parse_body",
    "كوبولد_ريسبونس_ريسبونس_مطابقات": "kobold.response.response_matches",
    "كوبولد_سواب_ساف_سواب": "kobold.swap.SafeSwap",
    "كوبولد_سواب_ساف_سواب_جلب_مفتاح": "kobold.swap.SafeSwap.get_key",
    "كوبولد_سواب_ساف_سواب_رولباك": "kobold.swap.SafeSwap.rollback",
    "كوبولد_سواب_ساف_سواب_سواب": "kobold.swap.SafeSwap.swap",
    "كوبولد_سواب_ساف_سواب_ماك_مزخرف": "kobold.swap.SafeSwap.make_decorator",
    "كوبولد_سواب_ساف_سواب_ونسواب": "kobold.swap.SafeSwap.unswap",
    "كوبولد_سواب_ساف_سواب_ينستال_بروكسي": "kobold.swap.SafeSwap.install_proxy",
    "كوبولد_سواب_ساف_سواب_ينستال_مزخرف": "kobold.swap.SafeSwap.install_decorator",
    "كوبولد_فاليداتيون_خطأ": "kobold.ValidationError",
    "كوبولد_كومبار_أضف_قائمة_كومبار_أنواع": "kobold.compare.add_list_compare_types",
    "كوبولد_كومبار_أضف_هاش_كومبار_أنواع": "kobold.compare.add_hash_compare_types",
    "كوبولد_كومبار_اسيرتيونس_اسيرت_ين": "kobold.compare.assertions.AssertIn",
    "كوبولد_كومبار_اسيرتيونس_اسيرت_ين_كومبار_ويث": "kobold.compare.assertions.AssertIn.compare_with",
    "كوبولد_كومبار_اكتس_ليك_ا_قائمة": "kobold.compare.acts_like_a_list",
    "كوبولد_كومبار_اكتس_ليك_ا_هاش": "kobold.compare.acts_like_a_hash",
    "كوبولد_كومبار_جلب_فورك_كومبار_أنواع": "kobold.compare.get_force_compare_types",
    "كوبولد_كومبار_دونت_كار": "kobold.compare.DontCare",
    "كوبولد_كومبار_دونت_كار_فاليدات": "kobold.compare.DontCare.validate",
    "كوبولد_كومبار_دونت_كار_كومبار_ويث": "kobold.compare.DontCare.compare_with",
    "كوبولد_كومبار_ستروكتوريد_نص": "kobold.compare.StructuredString",
    "كوبولد_كومبار_قائمة_ديف": "kobold.compare.ListDiff",
    "كوبولد_كومبار_قائمة_ديف_ألحق": "kobold.compare.ListDiff.append",
    "كوبولد_كومبار_قائمة_ديف_ألحق_طابق": "kobold.compare.ListDiff.append_match",
    "كوبولد_كومبار_قائمة_ديف_ديسبلي": "kobold.compare.ListDiff.display",
    "كوبولد_كومبار_كومبار": "kobold.compare.Compare",
    "كوبولد_كومبار_كومبار_2": "kobold.compare.compare",
    "كوبولد_كومبار_كومبار_ديسبلي": "kobold.compare.Compare.display",
    "كوبولد_كومبار_كومبار_ديسبلي_قائمة": "kobold.compare.Compare.display_list",
    "كوبولد_كومبار_كومبار_ديسبلي_هاش": "kobold.compare.Compare.display_hash",
    "كوبولد_كومبار_كومبار_ستروكتوريد_نص_كومبار": "kobold.compare.Compare.structured_string_compare",
    "كوبولد_كومبار_كومبار_قائمة_كومبار": "kobold.compare.Compare.list_compare",
    "كوبولد_كومبار_كومبار_كومبار": "kobold.compare.Compare.compare",
    "كوبولد_كومبار_كومبار_هاش_كومبار": "kobold.compare.Compare.hash_compare",
    "كوبولد_كومبار_كومبار_ورديريد_قائمة_كومبار": "kobold.compare.Compare.ordered_list_compare",
    "كوبولد_كومبار_كومبار_ونورديريد_قائمة_كومبار": "kobold.compare.Compare.unordered_list_compare",
    "كوبولد_كومبار_نورماليز_نوع_كومبار": "kobold.compare.normalize_type_compare",
    "كوبولد_كومبار_هينتس_JSON_بارسينج_هينت": "kobold.compare.hints.JSONParsingHint",
    "كوبولد_كومبار_هينتس_JSON_بارسينج_هينت_سوب_بارس": "kobold.compare.hints.JSONParsingHint.sub_parse",
    "كوبولد_كومبار_هينتس_Z_ليب_بارسينج_هينت": "kobold.compare.hints.ZLibParsingHint",
    "كوبولد_كومبار_هينتس_Z_ليب_بارسينج_هينت_سوب_بارس": "kobold.compare.hints.ZLibParsingHint.sub_parse",
    "كوبولد_كومبار_هينتس_أساس_64_هينت": "kobold.compare.hints.Base64Hint",
    "كوبولد_كومبار_هينتس_أساس_64_هينت_سوب_بارس": "kobold.compare.hints.Base64Hint.sub_parse",
    "كوبولد_كومبار_هينتس_بارس_قس": "kobold.compare.hints.parse_qs",
    "كوبولد_كومبار_هينتس_بارسينج_هينت": "kobold.compare.hints.ParsingHint",
    "كوبولد_كومبار_هينتس_بارسينج_هينت_بارس": "kobold.compare.hints.ParsingHint.parse",
    "كوبولد_كومبار_هينتس_بارسينج_هينت_سوب_بارس": "kobold.compare.hints.ParsingHint.sub_parse",
    "كوبولد_كومبار_هينتس_بيكل_بارسينج_هينت": "kobold.compare.hints.PickleParsingHint",
    "كوبولد_كومبار_هينتس_بيكل_بارسينج_هينت_سوب_بارس": "kobold.compare.hints.PickleParsingHint.sub_parse",
    "كوبولد_كومبار_هينتس_مولتي_طابق": "kobold.compare.hints.MultiMatch",
    "كوبولد_كومبار_هينتس_مولتي_طابق_أضف_طابق": "kobold.compare.hints.MultiMatch.add_match",
    "كوبولد_كومبار_هينتس_مولتي_طابق_ماتشيد": "kobold.compare.hints.MultiMatch.matched",
    "كوبولد_كومبار_هينتس_ناميد_صف_هينت": "kobold.compare.hints.NamedTupleHint",
    "كوبولد_كومبار_هينتس_ناميد_صف_هينت_سوب_بارس": "kobold.compare.hints.NamedTupleHint.sub_parse",
    "كوبولد_كومبار_هينتس_نوع_كومبار_هينت": "kobold.compare.hints.TypeCompareHint",
    "كوبولد_كومبار_هينتس_نوع_كومبار_هينت_بارس": "kobold.compare.hints.TypeCompareHint.parse",
    "كوبولد_كومبار_هينتس_هينت": "kobold.compare.hints.Hint",
    "كوبولد_كومبار_هينتس_هينت_بارس_حسب_رول": "kobold.compare.hints.Hint.parse_by_rule",
    "كوبولد_كومبار_هينتس_هينت_سوب_بارس": "kobold.compare.hints.Hint.sub_parse",
    "كوبولد_كومبار_هينتس_وبجيكت_اتر_بارسينج_هينت": "kobold.compare.hints.ObjectAttrParsingHint",
    "كوبولد_كومبار_هينتس_وبجيكت_اتر_بارسينج_هينت_سوب_بارس": "kobold.compare.hints.ObjectAttrParsingHint.sub_parse",
    "كوبولد_كومبار_هينتس_وبجيكت_قاموس_بارسينج_هينت": "kobold.compare.hints.ObjectDictParsingHint",
    "كوبولد_كومبار_هينتس_وبجيكت_قاموس_بارسينج_هينت_سوب_بارس": "kobold.compare.hints.ObjectDictParsingHint.sub_parse",
    "كوبولد_كومبار_هينتس_ورل_بارسينج_هينت": "kobold.compare.hints.UrlParsingHint",
    "كوبولد_كومبار_هينتس_ورل_بارسينج_هينت_سوب_بارس": "kobold.compare.hints.UrlParsingHint.sub_parse",
    "كوبولد_كومبار_هينتس_ورل_ينكوديد_بارسينج_هينت": "kobold.compare.hints.UrlEncodedParsingHint",
    "كوبولد_كومبار_هينتس_ورل_ينكوديد_بارسينج_هينت_سوب_بارس": "kobold.compare.hints.UrlEncodedParsingHint.sub_parse",
    "كوبولد_كومبار_ورديريد_قائمة": "kobold.compare.OrderedList",
    "كوبولد_كومبار_ونورديريد_قائمة": "kobold.compare.UnorderedList",
    "كوبولد_نوت_بريسينت": "kobold.NotPresent",
    "كوبولد_هاش_فونكتيونس_بروجيكت": "kobold.hash_functions.project",
    "كوبولد_هاش_فونكتيونس_جلب_فروم_ارجس_اند_كوارجس": "kobold.hash_functions.get_from_args_and_kwargs",
    "كوبولد_هاش_فونكتيونس_ديب_كومبين": "kobold.hash_functions.deep_combine",
    "كوبولد_هاش_فونكتيونس_كومبين": "kobold.hash_functions.combine",
    "كوبولد_هاش_فونكتيونس_ماك_هاشابل": "kobold.hash_functions.make_hashable",
    "كوبولد_هاش_فونكتيونس_ميرج": "kobold.hash_functions.merge",
    "كوبولد_هاش_فونكتيونس_هاشابل_قائمة": "kobold.hash_functions.HashableList",
    "كوبولد_هاش_فونكتيونس_هاشابل_قائمة_فروم_قائمة": "kobold.hash_functions.HashableList.from_list",
    "كوبولد_هاش_فونكتيونس_هاشابل_قاموس": "kobold.hash_functions.HashableDict",
    "كوبولد_هاش_فونكتيونس_هاشابل_قاموس_فروم_قاموس": "kobold.hash_functions.HashableDict.from_dict",
    "كوبولد_هتمل_اسيرت_نود_مطابقات": "kobold.html.assert_node_matches",
    "كوبولد_هتمل_نود_إلى_قاموس": "kobold.html.node_to_dict",
    "كوبولد_وميتيد": "kobold.Omitted",
    "كوبولد_ينفاليد_طابق": "kobold.InvalidMatch",
}

KOBOLD_CONSTS = {
}

IMPORT_MODULES = ['kobold', 'kobold.assertions', 'kobold.compare', 'kobold.compare.assertions', 'kobold.compare.hints', 'kobold.doubles', 'kobold.hash_functions', 'kobold.html', 'kobold.response', 'kobold.swap']
IMPORT_CHECK = r"(?<![\w.])(?:kobold)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

KOBOLD_HELP = [
    "# kobold - مكتبة kobold للغة APL",
]

_KOBOLD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _kobold_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in KOBOLD_CONSTS:
        return KOBOLD_CONSTS[word]
    if word in KOBOLD_FUNCS:
        return KOBOLD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def KOBOLD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _KOBOLD_TOKEN.sub(_kobold_replace, text)
