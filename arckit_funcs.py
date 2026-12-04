"""مولّد تلقائياً — مكتبة arckit لـ APL.

مكتبة arckit للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية arckit، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ARCKIT_FUNCS = {
    "اركيت_بيانات_تاسك": "arckit.data.Task",
    "اركيت_بيانات_تاسك_إلى_قاموس": "arckit.data.Task.to_dict",
    "اركيت_بيانات_تاسك_جبت_برومبت": "arckit.data.Task.gpt_prompt",
    "اركيت_بيانات_تاسك_دريمكودير_فورمات": "arckit.data.Task.dreamcoder_format",
    "اركيت_بيانات_تاسك_سكور_A": "arckit.data.Task.scoreA",
    "اركيت_بيانات_تاسك_شو": "arckit.data.Task.show",
    "اركيت_بيانات_تاسك_ضبط": "arckit.data.TaskSet",
    "اركيت_بيانات_تاسك_ضبط_سكور_سوبميسيون": "arckit.data.TaskSet.score_submission",
    "اركيت_بيانات_تاسك_فروم_جسون": "arckit.data.Task.from_json",
    "اركيت_بيانات_جلب_بيانات_جسون": "arckit.data.get_data_json",
    "اركيت_بيانات_حمّل_بيانات": "arckit.data.load_data",
    "اركيت_بيانات_حمّل_سينجل": "arckit.data.load_single",
    "اركيت_بيانات_فمت_جريد": "arckit.data.fmt_grid",
    "اركيت_بيانات_يدكس_2_تشر": "arckit.data.idx2chr",
    "اركيت_فيس_اوتبوت_دراوينج": "arckit.vis.output_drawing",
    "اركيت_فيس_برينت_جريد": "arckit.vis.print_grid",
    "اركيت_فيس_دراو_تاسك": "arckit.vis.draw_task",
    "اركيت_فيس_دراو_جريد": "arckit.vis.draw_grid",
    "اركيت_كلي_تاسكبرينت": "arckit.cli.taskprint",
    "اركيت_كلي_تاسكساف": "arckit.cli.tasksave",
    "اركيت_يمبورتول_كومبار_جسون": "arckit.importtool.compare_json",
    "اركيت_يمبورتول_يمبورت_ارك_اجي_2": "arckit.importtool.import_arc_agi_2",
    "اركيت_يمبورتول_يمبورت_كاجل_2025": "arckit.importtool.import_kaggle_2025",
}

ARCKIT_CONSTS = {
}

IMPORT_MODULES = ['arckit', 'arckit.cli', 'arckit.data', 'arckit.importtool', 'arckit.vis']
IMPORT_CHECK = r"(?<![\w.])(?:arckit)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ARCKIT_HELP = [
    "# arckit - مكتبة arckit للغة APL",
]

_ARCKIT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _arckit_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ARCKIT_CONSTS:
        return ARCKIT_CONSTS[word]
    if word in ARCKIT_FUNCS:
        return ARCKIT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ARCKIT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ARCKIT_TOKEN.sub(_arckit_replace, text)
