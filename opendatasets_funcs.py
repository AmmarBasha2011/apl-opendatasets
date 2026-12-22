"""مولّد تلقائياً — مكتبة opendatasets لـ APL.

مكتبة opendatasets للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية opendatasets، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OPENDATASETS_FUNCS = {
    "باي_موجة_ثالثة_داتاسيتس_حالة_من_جافاسكريبت_2016_دونلود": "opendatasets.datasets.state-of-javascript-2016.download",
    "باي_موجة_ثالثة_داتاسيتس_حالة_من_جافاسكريبت_2017_دونلود": "opendatasets.datasets.state-of-javascript-2017.download",
    "باي_موجة_ثالثة_داتاسيتس_حالة_من_جافاسكريبت_2018_دونلود": "opendatasets.datasets.state-of-javascript-2018.download",
    "باي_موجة_ثالثة_داتاسيتس_حالة_من_جافاسكريبت_2019_دونلود": "opendatasets.datasets.state-of-javascript-2019.download",
    "باي_موجة_ثالثة_داتاسيتس_ستاكوفيرفلو_ديفيلوبير_سورفي_2020_دونلود": "opendatasets.datasets.stackoverflow-developer-survey-2020.download",
    "باي_موجة_ثالثة_داتاسيتس_كاونتريس_لانجواجيس_سبوكين_دونلود": "opendatasets.datasets.countries-languages-spoken.download",
    "باي_موجة_ثالثة_داتاسيتس_ويد_كوفيد_19_لاتيست_دونلود": "opendatasets.datasets.owid-covid-19-latest.download",
    "باي_موجة_ثالثة_دونلود": "opendatasets.download",
    "باي_موجة_ثالثة_فيرسيون": "opendatasets.version",
    "باي_موجة_ثالثة_وتيلس_ارتشيف_يكستراكت_ارتشيف": "opendatasets.utils.archive.extract_archive",
    "باي_موجة_ثالثة_وتيلس_جوجليدريف_دونلود_جوجل_دريف": "opendatasets.utils.googledrive.download_google_drive",
    "باي_موجة_ثالثة_وتيلس_جوجليدريف_دونلود_ملف_فروم_جوجل_دريف": "opendatasets.utils.googledrive.download_file_from_google_drive",
    "باي_موجة_ثالثة_وتيلس_جوجليدريف_هل_جوجل_دريف_ورل": "opendatasets.utils.googledrive.is_google_drive_url",
    "باي_موجة_ثالثة_وتيلس_دونلود_راو_فيليس": "opendatasets.utils.download_raw_files",
    "باي_موجة_ثالثة_وتيلس_كاجل_ابي_اقرأ_كاجل_كريدس": "opendatasets.utils.kaggle_api.read_kaggle_creds",
    "باي_موجة_ثالثة_وتيلس_كاجل_ابي_دونلود_كاجل_داتاسيت": "opendatasets.utils.kaggle_api.download_kaggle_dataset",
    "باي_موجة_ثالثة_وتيلس_كاجل_ديريكت_جلب_كاجل_داتاسيت_يد": "opendatasets.utils.kaggle_direct.get_kaggle_dataset_id",
    "باي_موجة_ثالثة_وتيلس_كاجل_ديريكت_جلب_كاجل_دونلود_هاش": "opendatasets.utils.kaggle_direct.get_kaggle_download_hash",
    "باي_موجة_ثالثة_وتيلس_كاجل_ديريكت_دونلود_كاجل_داتاسيت": "opendatasets.utils.kaggle_direct.download_kaggle_dataset",
    "باي_موجة_ثالثة_وتيلس_كاجل_ديريكت_هل_كاجل_ورل": "opendatasets.utils.kaggle_direct.is_kaggle_url",
    "باي_موجة_ثالثة_وتيلس_مد_5_تشيك_مد_5": "opendatasets.utils.md5.check_md5",
    "باي_موجة_ثالثة_وتيلس_مد_5_تشيك_ينتيجريتي": "opendatasets.utils.md5.check_integrity",
    "باي_موجة_ثالثة_وتيلس_مد_5_كالكولات_مد_5": "opendatasets.utils.md5.calculate_md5",
    "باي_موجة_ثالثة_وتيلس_نيتورك_جلب_فيلينام_كد": "opendatasets.utils.network.get_filename_cd",
    "باي_موجة_ثالثة_وتيلس_نيتورك_جين_بار_وبداتير": "opendatasets.utils.network.gen_bar_updater",
    "باي_موجة_ثالثة_وتيلس_نيتورك_دونلود_ورل": "opendatasets.utils.network.download_url",
    "باي_موجة_ثالثة_وتيلس_نيتورك_هل_ورل": "opendatasets.utils.network.is_url",
}

OPENDATASETS_CONSTS = {
    "باي_موجة_ثالثة_وتيلس_جيثوب_RAW_BASE_URL": "opendatasets.utils.GITHUB_RAW_BASE_URL",
}

IMPORT_MODULES = ['opendatasets', 'opendatasets.datasets.countries-languages-spoken', 'opendatasets.datasets.owid-covid-19-latest', 'opendatasets.datasets.stackoverflow-developer-survey-2020', 'opendatasets.datasets.state-of-javascript-2016', 'opendatasets.datasets.state-of-javascript-2017', 'opendatasets.datasets.state-of-javascript-2018', 'opendatasets.datasets.state-of-javascript-2019', 'opendatasets.utils', 'opendatasets.utils.archive', 'opendatasets.utils.googledrive', 'opendatasets.utils.kaggle_api', 'opendatasets.utils.kaggle_direct', 'opendatasets.utils.md5', 'opendatasets.utils.network']
IMPORT_CHECK = r"(?<![\w.])(?:opendatasets)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OPENDATASETS_HELP = [
    "# opendatasets - مكتبة opendatasets للغة APL",
]

_OPENDATASETS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _opendatasets_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OPENDATASETS_CONSTS:
        return OPENDATASETS_CONSTS[word]
    if word in OPENDATASETS_FUNCS:
        return OPENDATASETS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OPENDATASETS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OPENDATASETS_TOKEN.sub(_opendatasets_replace, text)
