"""مولّد تلقائياً — مكتبة piecewise_regression لـ APL.

مكتبة piecewise_regression للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية piecewise_regression، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PIECEWISE_REGRESSION_FUNCS = {
    "بيسيويس_ريجريسيون_بيانات_فاليداتيون_فاليدات_بوسيتيف_رقم": "piecewise_regression.data_validation.validate_positive_number",
    "بيسيويس_ريجريسيون_بيانات_فاليداتيون_فاليدات_بوسيتيف_ينتيجير": "piecewise_regression.data_validation.validate_positive_integer",
    "بيسيويس_ريجريسيون_بيانات_فاليداتيون_فاليدات_بولين": "piecewise_regression.data_validation.validate_boolean",
    "بيسيويس_ريجريسيون_بيانات_فاليداتيون_فاليدات_قائمة_من_أرقام": "piecewise_regression.data_validation.validate_list_of_numbers",
    "بيسيويس_ريجريسيون_بيانات_فاليداتيون_فاليدات_نون_نيجاتيف_ينتيجير": "piecewise_regression.data_validation.validate_non_negative_integer",
    "بيسيويس_ريجريسيون_دافيس_جلب_تيست_ستاتيستيك_والد": "piecewise_regression.davies.get_test_statistic_wald",
    "بيسيويس_ريجريسيون_دافيس_دافيس_تيست": "piecewise_regression.davies.davies_test",
    "بيسيويس_ريجريسيون_ر_سكواريد_كالك_جلب_ر_سكواريد": "piecewise_regression.r_squared_calc.get_r_squared",
    "بيسيويس_ريجريسيون_موديل_سيليكتيون_موديل_سيليكتيون": "piecewise_regression.model_selection.ModelSelection",
    "بيسيويس_ريجريسيون_موديل_سيليكتيون_موديل_سيليكتيون_سوماري": "piecewise_regression.model_selection.ModelSelection.summary",
    "بيسيويس_ريجريسيون_موديل_سيليكتيون_موديل_سيليكتيون_نو_بريكبوينت_فيت": "piecewise_regression.model_selection.ModelSelection.no_breakpoint_fit",
    "بيسيويس_ريجريسيون_مين_التالي_بريكبوينتس": "piecewise_regression.main.NextBreakpoints",
    "بيسيويس_ريجريسيون_مين_التالي_بريكبوينتس_بريكبوينت_فيت": "piecewise_regression.main.NextBreakpoints.breakpoint_fit",
    "بيسيويس_ريجريسيون_مين_التالي_بريكبوينتس_جلب_الفا_ستاندارد_يرورس": "piecewise_regression.main.NextBreakpoints.get_alpha_standard_errors",
    "بيسيويس_ريجريسيون_مين_التالي_بريكبوينتس_جلب_ب_ستاندارد_يرورس": "piecewise_regression.main.NextBreakpoints.get_bp_standard_errors",
    "بيسيويس_ريجريسيون_مين_التالي_بريكبوينتس_جلب_بريديكتيد_ي": "piecewise_regression.main.NextBreakpoints.get_predicted_yy",
    "بيسيويس_ريجريسيون_مين_التالي_بريكبوينتس_جلب_بيتا_ستاندارد_يرورس": "piecewise_regression.main.NextBreakpoints.get_beta_standard_errors",
    "بيسيويس_ريجريسيون_مين_التالي_بريكبوينتس_جلب_كونست_ستاندارد_خطأ": "piecewise_regression.main.NextBreakpoints.get_const_standard_error",
    "بيسيويس_ريجريسيون_مين_التالي_بريكبوينتس_كالكولات_بيسيان_ينفورماتيون_كريتيريون": "piecewise_regression.main.NextBreakpoints.calculate_bayesian_information_criterion",
    "بيسيويس_ريجريسيون_مين_التالي_بريكبوينتس_كالكولات_ر_سكواريد": "piecewise_regression.main.NextBreakpoints.calculate_r_squared",
    "بيسيويس_ريجريسيون_مين_التالي_بريكبوينتس_كالكولات_كل_ت_إحصاءات": "piecewise_regression.main.NextBreakpoints.calculate_all_t_stats",
    "بيسيويس_ريجريسيون_مين_التالي_بريكبوينتس_كالكولات_كل_ستاندارد_يرورس": "piecewise_regression.main.NextBreakpoints.calculate_all_standard_errors",
    "بيسيويس_ريجريسيون_مين_التالي_بريكبوينتس_كالكولات_كل_كونفيدينك_ينتيرفالس": "piecewise_regression.main.NextBreakpoints.calculate_all_confidence_intervals",
    "بيسيويس_ريجريسيون_مين_التالي_بريكبوينتس_كالكولات_كل_يستيماتيس": "piecewise_regression.main.NextBreakpoints.calculate_all_estimates",
    "بيسيويس_ريجريسيون_مين_فيت": "piecewise_regression.main.Fit",
    "بيسيويس_ريجريسيون_مين_فيت_بريديكت": "piecewise_regression.main.Fit.predict",
    "بيسيويس_ريجريسيون_مين_فيت_بلوت": "piecewise_regression.main.Fit.plot",
    "بيسيويس_ريجريسيون_مين_فيت_بلوت_بريكبوينت_كونفيدينك_ينتيرفالس": "piecewise_regression.main.Fit.plot_breakpoint_confidence_intervals",
    "بيسيويس_ريجريسيون_مين_فيت_بلوت_بريكبوينتس": "piecewise_regression.main.Fit.plot_breakpoints",
    "بيسيويس_ريجريسيون_مين_فيت_بلوت_بوتستراب_ريستارتينج_رس_هيستوري": "piecewise_regression.main.Fit.plot_bootstrap_restarting_rss_history",
    "بيسيويس_ريجريسيون_مين_فيت_بلوت_بوتستراب_ريستارتينج_هيستوري": "piecewise_regression.main.Fit.plot_bootstrap_restarting_history",
    "بيسيويس_ريجريسيون_مين_فيت_بلوت_بيانات": "piecewise_regression.main.Fit.plot_data",
    "بيسيويس_ريجريسيون_مين_فيت_بلوت_بيست_موجيو_بريكبوينت_هيستوري": "piecewise_regression.main.Fit.plot_best_muggeo_breakpoint_history",
    "بيسيويس_ريجريسيون_مين_فيت_بلوت_فيت": "piecewise_regression.main.Fit.plot_fit",
    "بيسيويس_ريجريسيون_مين_فيت_بوتستراب_بيانات": "piecewise_regression.main.Fit.bootstrap_data",
    "بيسيويس_ريجريسيون_مين_فيت_بوتستراب_ريستارتينج": "piecewise_regression.main.Fit.bootstrap_restarting",
    "بيسيويس_ريجريسيون_مين_فيت_جلب_بارامس": "piecewise_regression.main.Fit.get_params",
    "بيسيويس_ريجريسيون_مين_فيت_جلب_ريسولتس": "piecewise_regression.main.Fit.get_results",
    "بيسيويس_ريجريسيون_مين_فيت_سوماري": "piecewise_regression.main.Fit.summary",
    "بيسيويس_ريجريسيون_مين_موجيو": "piecewise_regression.main.Muggeo",
    "بيسيويس_ريجريسيون_مين_موجيو_إيقاف_ور_نوت": "piecewise_regression.main.Muggeo.stop_or_not",
    "بيسيويس_ريجريسيون_مين_موجيو_فيت": "piecewise_regression.main.Muggeo.fit",
}

PIECEWISE_REGRESSION_CONSTS = {
}

IMPORT_MODULES = ['piecewise_regression', 'piecewise_regression.data_validation', 'piecewise_regression.davies', 'piecewise_regression.main', 'piecewise_regression.model_selection', 'piecewise_regression.r_squared_calc']
IMPORT_CHECK = r"(?<![\w.])(?:piecewise_regression)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PIECEWISE_REGRESSION_HELP = [
    "# piecewise_regression - مكتبة piecewise_regression للغة APL",
]

_PIECEWISE_REGRESSION_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _piecewise_regression_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PIECEWISE_REGRESSION_CONSTS:
        return PIECEWISE_REGRESSION_CONSTS[word]
    if word in PIECEWISE_REGRESSION_FUNCS:
        return PIECEWISE_REGRESSION_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PIECEWISE_REGRESSION_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PIECEWISE_REGRESSION_TOKEN.sub(_piecewise_regression_replace, text)
