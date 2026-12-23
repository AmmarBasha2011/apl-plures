"""مولّد تلقائياً — مكتبة plures لـ APL.

مكتبة plures للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية plures، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PLURES_FUNCS = {
    "مكتبة_بلوريس": "plures.Plures",
    "مكتبة_بلوريس_أضف_تاست_رول": "plures.Plures.add_taste_rule",
    "مكتبة_بلوريس_أضف_تاست_يكسامبل": "plures.Plures.add_taste_example",
    "مكتبة_بلوريس_أضف_تشيك": "plures.Plures.add_check",
    "مكتبة_بلوريس_أضف_ستانداردس_رول": "plures.Plures.add_standards_rule",
    "مكتبة_بلوريس_أضف_ستانداردس_يكسامبل": "plures.Plures.add_standards_example",
    "مكتبة_بلوريس_إنشاء_اب": "plures.Plures.create_app",
    "مكتبة_بلوريس_إنشاء_اوديت": "plures.Plures.create_audit",
    "مكتبة_بلوريس_إنشاء_تاسك": "plures.Plures.create_task",
    "مكتبة_بلوريس_إنشاء_روبريك": "plures.Plures.create_rubric",
    "مكتبة_بلوريس_إنشاء_طبّق_مفتاح": "plures.Plures.create_map_key",
    "مكتبة_بلوريس_اب_سيتوب": "plures.Plures.app_setup",
    "مكتبة_بلوريس_اب_يمبروف": "plures.Plures.app_improve",
    "مكتبة_بلوريس_احذف_اب": "plures.Plures.delete_app",
    "مكتبة_بلوريس_احذف_تاست_يكسامبل": "plures.Plures.remove_taste_example",
    "مكتبة_بلوريس_احذف_روبريك": "plures.Plures.delete_rubric",
    "مكتبة_بلوريس_احذف_ستانداردس_يكسامبل": "plures.Plures.remove_standards_example",
    "مكتبة_بلوريس_ارتشيف_اب": "plures.Plures.archive_app",
    "مكتبة_بلوريس_اسك_بولس": "plures.Plures.ask_pulse",
    "مكتبة_بلوريس_امسح_تيست_ميكس": "plures.Plures.clear_test_mix",
    "مكتبة_بلوريس_انتظار_فور": "plures.Plures.wait_for",
    "مكتبة_بلوريس_بالانك": "plures.Plures.balance",
    "مكتبة_بلوريس_بدء_طبّق_شغّل": "plures.Plures.start_map_run",
    "مكتبة_بلوريس_بدء_يكسبيريمينت": "plures.Plures.start_experiment",
    "مكتبة_بلوريس_بيند_ستانداردس": "plures.Plures.bend_standards",
    "مكتبة_بلوريس_تشيك": "plures.Plures.check",
    "مكتبة_بلوريس_تشيك_بر": "plures.Plures.check_pr",
    "مكتبة_بلوريس_تشيك_تاست": "plures.Plures.check_taste",
    "مكتبة_بلوريس_تشيك_ستانداردس": "plures.Plures.check_standards",
    "مكتبة_بلوريس_تورن_عند_جيثوب": "plures.Plures.turn_on_github",
    "مكتبة_بلوريس_تورن_ينسيغتس": "plures.Plures.turn_insights",
    "مكتبة_بلوريس_جد_بريسيدينتس": "plures.Plures.find_precedents",
    "مكتبة_بلوريس_جراد_تورن": "plures.Plures.grade_turn",
    "مكتبة_بلوريس_جلب_اب": "plures.Plures.get_app",
    "مكتبة_بلوريس_جلب_اوديت": "plures.Plures.get_audit",
    "مكتبة_بلوريس_جلب_تاست": "plures.Plures.get_taste",
    "مكتبة_بلوريس_جلب_تاسك": "plures.Plures.get_task",
    "مكتبة_بلوريس_جلب_تيست_ميكس": "plures.Plures.get_test_mix",
    "مكتبة_بلوريس_جلب_راوتينج": "plures.Plures.get_routing",
    "مكتبة_بلوريس_جلب_روبريك": "plures.Plures.get_rubric",
    "مكتبة_بلوريس_جلب_ريليس": "plures.Plures.get_release",
    "مكتبة_بلوريس_جلب_ستانداردس": "plures.Plures.get_standards",
    "مكتبة_بلوريس_جلب_سكوريكارد": "plures.Plures.get_scorecard",
    "مكتبة_بلوريس_جلب_طبّق": "plures.Plures.get_map",
    "مكتبة_بلوريس_جلب_فيدباك": "plures.Plures.get_feedback",
    "مكتبة_بلوريس_جودج": "plures.Plures.judge",
    "مكتبة_بلوريس_جيثوب_ريبوس": "plures.Plures.github_repos",
    "مكتبة_بلوريس_جيثوب_ستاتوس": "plures.Plures.github_status",
    "مكتبة_بلوريس_حدّث_اب": "plures.Plures.update_app",
    "مكتبة_بلوريس_حدّث_روبريك": "plures.Plures.update_rubric",
    "مكتبة_بلوريس_خطأ": "plures.PluresError",
    "مكتبة_بلوريس_ديسكونيكت_جيثوب": "plures.Plures.disconnect_github",
    "مكتبة_بلوريس_رانك_درافتس": "plures.Plures.rank_drafts",
    "مكتبة_بلوريس_روبريك_سوجيستيونس": "plures.Plures.rubric_suggestions",
    "مكتبة_بلوريس_ريتير_تاست_رول": "plures.Plures.retire_taste_rule",
    "مكتبة_بلوريس_ريتير_ستانداردس_رول": "plures.Plures.retire_standards_rule",
    "مكتبة_بلوريس_ريستور_اب": "plures.Plures.restore_app",
    "مكتبة_بلوريس_ريستور_طبّق_فيرسيون": "plures.Plures.restore_map_version",
    "مكتبة_بلوريس_ريفوك_طبّق_مفتاح": "plures.Plures.revoke_map_key",
    "مكتبة_بلوريس_ريكورد_فيدباك": "plures.Plures.record_feedback",
    "مكتبة_بلوريس_سجل_تورن": "plures.Plures.log_turn",
    "مكتبة_بلوريس_سيجنوف": "plures.Plures.signoff",
    "مكتبة_بلوريس_شغّل_جيثوب": "plures.Plures.run_github",
    "مكتبة_بلوريس_ضبط_تشيكبوينت": "plures.Plures.set_checkpoint",
    "مكتبة_بلوريس_ضبط_تيست_ميكس": "plures.Plures.set_test_mix",
    "مكتبة_بلوريس_ضبط_راوتينج": "plures.Plures.set_routing",
    "مكتبة_بلوريس_ضبط_ستانداردس_رول_فيرمنيس": "plures.Plures.set_standards_rule_firmness",
    "مكتبة_بلوريس_طبّق_بروجريس": "plures.Plures.map_progress",
    "مكتبة_بلوريس_طبّق_جويد": "plures.Plures.map_guide",
    "مكتبة_بلوريس_طبّق_فيرسيونس": "plures.Plures.map_versions",
    "مكتبة_بلوريس_طبّق_وركفلو": "plures.Plures.map_workflow",
    "مكتبة_بلوريس_طبّق_يستيمات": "plures.Plures.map_estimate",
    "مكتبة_بلوريس_عينة": "plures.Plures.sample",
    "مكتبة_بلوريس_فيريفي": "plures.Plures.verify",
    "مكتبة_بلوريس_قائمة_ابس": "plures.Plures.list_apps",
    "مكتبة_بلوريس_قائمة_تاست_روليس": "plures.Plures.list_taste_rules",
    "مكتبة_بلوريس_قائمة_تاست_يكسامبليس": "plures.Plures.list_taste_examples",
    "مكتبة_بلوريس_قائمة_تاسكس": "plures.Plures.list_tasks",
    "مكتبة_بلوريس_قائمة_روبريكس": "plures.Plures.list_rubrics",
    "مكتبة_بلوريس_قائمة_ستانداردس_روليس": "plures.Plures.list_standards_rules",
    "مكتبة_بلوريس_قائمة_ستانداردس_يكسامبليس": "plures.Plures.list_standards_examples",
    "مكتبة_بلوريس_قائمة_طبّق_رونس": "plures.Plures.list_map_runs",
    "مكتبة_بلوريس_قائمة_طبّق_مفاتيح": "plures.Plures.list_map_keys",
    "مكتبة_بلوريس_قائمة_يكسبيريمينتس": "plures.Plures.list_experiments",
    "مكتبة_بلوريس_كانسيل_تاسك": "plures.Plures.cancel_task",
    "مكتبة_بلوريس_كومبار": "plures.Plures.compare",
    "مكتبة_بلوريس_كونيكت_جيثوب": "plures.Plures.connect_github",
    "مكتبة_بلوريس_وبلود_طبّق": "plures.Plures.upload_map",
    "مكتبة_بلوريس_يكسبورت_تورنس": "plures.Plures.export_turns",
    "مكتبة_بلوريس_يكسبورت_جراديد": "plures.Plures.export_graded",
    "مكتبة_بيمينت_ريكويريد_خطأ": "plures.PaymentRequiredError",
    "مكتبة_فيريفي_ويبهوك": "plures.verify_webhook",
}

PLURES_CONSTS = {
}

IMPORT_MODULES = ['plures']
IMPORT_CHECK = r"(?<![\w.])(?:plures)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PLURES_HELP = [
    "# plures - مكتبة plures للغة APL",
]

_PLURES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _plures_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PLURES_CONSTS:
        return PLURES_CONSTS[word]
    if word in PLURES_FUNCS:
        return PLURES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PLURES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PLURES_TOKEN.sub(_plures_replace, text)
