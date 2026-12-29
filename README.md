Last updated: 2026-12-06

# مكتبة piecewise_regression للغة APL

مكتبة piecewise_regression للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `piecewise_regression`.

## التثبيت

```
عمار مكتبة تحميل piecewise_regression
```

أو من داخل مشروعك:

```apl
استورد piecewise_regression
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `piecewise_regression`، فلازم تكون متسطبة:

```
pip install piecewise-regression
```

## الكلمات اللي بتضيفها

**42 عنصراً عربياً** (الدوال: 42، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيسيويس_ريجريسيون_بيانات_فاليداتيون_فاليدات_بوسيتيف_رقم` | `piecewise_regression.data_validation.validate_positive_number` | دالة |
| `بيسيويس_ريجريسيون_بيانات_فاليداتيون_فاليدات_بوسيتيف_ينتيجير` | `piecewise_regression.data_validation.validate_positive_integer` | دالة |
| `بيسيويس_ريجريسيون_بيانات_فاليداتيون_فاليدات_بولين` | `piecewise_regression.data_validation.validate_boolean` | دالة |
| `بيسيويس_ريجريسيون_بيانات_فاليداتيون_فاليدات_قائمة_من_أرقام` | `piecewise_regression.data_validation.validate_list_of_numbers` | دالة |
| `بيسيويس_ريجريسيون_بيانات_فاليداتيون_فاليدات_نون_نيجاتيف_ينتيجير` | `piecewise_regression.data_validation.validate_non_negative_integer` | دالة |
| `بيسيويس_ريجريسيون_دافيس_جلب_تيست_ستاتيستيك_والد` | `piecewise_regression.davies.get_test_statistic_wald` | دالة |
| `بيسيويس_ريجريسيون_دافيس_دافيس_تيست` | `piecewise_regression.davies.davies_test` | دالة |
| `بيسيويس_ريجريسيون_ر_سكواريد_كالك_جلب_ر_سكواريد` | `piecewise_regression.r_squared_calc.get_r_squared` | دالة |
| `بيسيويس_ريجريسيون_موديل_سيليكتيون_موديل_سيليكتيون` | `piecewise_regression.model_selection.ModelSelection` | دالة |
| `بيسيويس_ريجريسيون_موديل_سيليكتيون_موديل_سيليكتيون_سوماري` | `piecewise_regression.model_selection.ModelSelection.summary` | دالة |
| `بيسيويس_ريجريسيون_موديل_سيليكتيون_موديل_سيليكتيون_نو_بريكبوينت_فيت` | `piecewise_regression.model_selection.ModelSelection.no_breakpoint_fit` | دالة |
| `بيسيويس_ريجريسيون_مين_التالي_بريكبوينتس` | `piecewise_regression.main.NextBreakpoints` | دالة |
| `بيسيويس_ريجريسيون_مين_التالي_بريكبوينتس_بريكبوينت_فيت` | `piecewise_regression.main.NextBreakpoints.breakpoint_fit` | دالة |
| `بيسيويس_ريجريسيون_مين_التالي_بريكبوينتس_جلب_الفا_ستاندارد_يرورس` | `piecewise_regression.main.NextBreakpoints.get_alpha_standard_errors` | دالة |
| `بيسيويس_ريجريسيون_مين_التالي_بريكبوينتس_جلب_ب_ستاندارد_يرورس` | `piecewise_regression.main.NextBreakpoints.get_bp_standard_errors` | دالة |
| `بيسيويس_ريجريسيون_مين_التالي_بريكبوينتس_جلب_بريديكتيد_ي` | `piecewise_regression.main.NextBreakpoints.get_predicted_yy` | دالة |
| `بيسيويس_ريجريسيون_مين_التالي_بريكبوينتس_جلب_بيتا_ستاندارد_يرورس` | `piecewise_regression.main.NextBreakpoints.get_beta_standard_errors` | دالة |
| `بيسيويس_ريجريسيون_مين_التالي_بريكبوينتس_جلب_كونست_ستاندارد_خطأ` | `piecewise_regression.main.NextBreakpoints.get_const_standard_error` | دالة |
| `بيسيويس_ريجريسيون_مين_التالي_بريكبوينتس_كالكولات_بيسيان_ينفورماتيون_كريتيريون` | `piecewise_regression.main.NextBreakpoints.calculate_bayesian_information_criterion` | دالة |
| `بيسيويس_ريجريسيون_مين_التالي_بريكبوينتس_كالكولات_ر_سكواريد` | `piecewise_regression.main.NextBreakpoints.calculate_r_squared` | دالة |
| `بيسيويس_ريجريسيون_مين_التالي_بريكبوينتس_كالكولات_كل_ت_إحصاءات` | `piecewise_regression.main.NextBreakpoints.calculate_all_t_stats` | دالة |
| `بيسيويس_ريجريسيون_مين_التالي_بريكبوينتس_كالكولات_كل_ستاندارد_يرورس` | `piecewise_regression.main.NextBreakpoints.calculate_all_standard_errors` | دالة |
| `بيسيويس_ريجريسيون_مين_التالي_بريكبوينتس_كالكولات_كل_كونفيدينك_ينتيرفالس` | `piecewise_regression.main.NextBreakpoints.calculate_all_confidence_intervals` | دالة |
| `بيسيويس_ريجريسيون_مين_التالي_بريكبوينتس_كالكولات_كل_يستيماتيس` | `piecewise_regression.main.NextBreakpoints.calculate_all_estimates` | دالة |
| `بيسيويس_ريجريسيون_مين_فيت` | `piecewise_regression.main.Fit` | دالة |
| `بيسيويس_ريجريسيون_مين_فيت_بريديكت` | `piecewise_regression.main.Fit.predict` | دالة |
| `بيسيويس_ريجريسيون_مين_فيت_بلوت` | `piecewise_regression.main.Fit.plot` | دالة |
| `بيسيويس_ريجريسيون_مين_فيت_بلوت_بريكبوينت_كونفيدينك_ينتيرفالس` | `piecewise_regression.main.Fit.plot_breakpoint_confidence_intervals` | دالة |
| `بيسيويس_ريجريسيون_مين_فيت_بلوت_بريكبوينتس` | `piecewise_regression.main.Fit.plot_breakpoints` | دالة |
| `بيسيويس_ريجريسيون_مين_فيت_بلوت_بوتستراب_ريستارتينج_رس_هيستوري` | `piecewise_regression.main.Fit.plot_bootstrap_restarting_rss_history` | دالة |
| `بيسيويس_ريجريسيون_مين_فيت_بلوت_بوتستراب_ريستارتينج_هيستوري` | `piecewise_regression.main.Fit.plot_bootstrap_restarting_history` | دالة |
| `بيسيويس_ريجريسيون_مين_فيت_بلوت_بيانات` | `piecewise_regression.main.Fit.plot_data` | دالة |
| `بيسيويس_ريجريسيون_مين_فيت_بلوت_بيست_موجيو_بريكبوينت_هيستوري` | `piecewise_regression.main.Fit.plot_best_muggeo_breakpoint_history` | دالة |
| `بيسيويس_ريجريسيون_مين_فيت_بلوت_فيت` | `piecewise_regression.main.Fit.plot_fit` | دالة |
| `بيسيويس_ريجريسيون_مين_فيت_بوتستراب_بيانات` | `piecewise_regression.main.Fit.bootstrap_data` | دالة |
| `بيسيويس_ريجريسيون_مين_فيت_بوتستراب_ريستارتينج` | `piecewise_regression.main.Fit.bootstrap_restarting` | دالة |
| `بيسيويس_ريجريسيون_مين_فيت_جلب_بارامس` | `piecewise_regression.main.Fit.get_params` | دالة |
| `بيسيويس_ريجريسيون_مين_فيت_جلب_ريسولتس` | `piecewise_regression.main.Fit.get_results` | دالة |
| `بيسيويس_ريجريسيون_مين_فيت_سوماري` | `piecewise_regression.main.Fit.summary` | دالة |
| `بيسيويس_ريجريسيون_مين_موجيو` | `piecewise_regression.main.Muggeo` | دالة |
| `بيسيويس_ريجريسيون_مين_موجيو_إيقاف_ور_نوت` | `piecewise_regression.main.Muggeo.stop_or_not` | دالة |
| `بيسيويس_ريجريسيون_مين_موجيو_فيت` | `piecewise_regression.main.Muggeo.fit` | دالة |
