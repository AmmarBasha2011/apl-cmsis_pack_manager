"""مولّد تلقائياً — مكتبة cmsis_pack_manager لـ APL.

مكتبة cmsis_pack_manager للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cmsis_pack_manager، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CMSIS_PACK_MANAGER_FUNCS = {
    "كمسيس_باك_ماناجير_باك_ماناجير_جلب_ارجبارس": "cmsis_pack_manager.pack_manager.get_argparse",
    "كمسيس_باك_ماناجير_باك_ماناجير_سوبكوماند": "cmsis_pack_manager.pack_manager.subcommand",
    "كمسيس_باك_ماناجير_باك_ماناجير_فوزي_جد": "cmsis_pack_manager.pack_manager.fuzzy_find",
    "كمسيس_باك_ماناجير_باك_ماناجير_كوماند_أضف_باكس": "cmsis_pack_manager.pack_manager.command_add_packs",
    "كمسيس_باك_ماناجير_باك_ماناجير_كوماند_برينت_ذاكرة_مؤقتة_دير": "cmsis_pack_manager.pack_manager.command_print_cache_dir",
    "كمسيس_باك_ماناجير_باك_ماناجير_كوماند_جد_جزء": "cmsis_pack_manager.pack_manager.command_find_part",
    "كمسيس_باك_ماناجير_باك_ماناجير_كوماند_ذاكرة_مؤقتة": "cmsis_pack_manager.pack_manager.command_cache",
    "كمسيس_باك_ماناجير_باك_ماناجير_كوماند_فرّغ_أجزاء": "cmsis_pack_manager.pack_manager.command_dump_parts",
    "كمسيس_باك_ماناجير_باك_ماناجير_مين": "cmsis_pack_manager.pack_manager.main",
    "كمسيس_باك_ماناجير_ذاكرة_مؤقتة": "cmsis_pack_manager.Cache",
    "كمسيس_باك_ماناجير_ذاكرة_مؤقتة_أضف_باك_فروم_مسار": "cmsis_pack_manager.Cache.add_pack_from_path",
    "كمسيس_باك_ماناجير_ذاكرة_مؤقتة_باك_فروم_ذاكرة_مؤقتة": "cmsis_pack_manager.Cache.pack_from_cache",
    "كمسيس_باك_ماناجير_ذاكرة_مؤقتة_باكس_فور_ديفيسيس": "cmsis_pack_manager.Cache.packs_for_devices",
    "كمسيس_باك_ماناجير_ذاكرة_مؤقتة_بدسك_فروم_ذاكرة_مؤقتة": "cmsis_pack_manager.Cache.pdsc_from_cache",
    "كمسيس_باك_ماناجير_ذاكرة_مؤقتة_جد_بدسك": "cmsis_pack_manager.Cache.find_pdsc",
    "كمسيس_باك_ماناجير_ذاكرة_مؤقتة_جلب_فلاش_الجوريثم_بيناري": "cmsis_pack_manager.Cache.get_flash_algorithm_binary",
    "كمسيس_باك_ماناجير_ذاكرة_مؤقتة_دونلود_باك_قائمة": "cmsis_pack_manager.Cache.download_pack_list",
    "كمسيس_باك_ماناجير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_ديسكريبتورس": "cmsis_pack_manager.Cache.cache_descriptors",
    "كمسيس_باك_ماناجير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_كلين": "cmsis_pack_manager.Cache.cache_clean",
    "كمسيس_باك_ماناجير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_يفيريثينج": "cmsis_pack_manager.Cache.cache_everything",
    "كمسيس_باك_ماناجير_كمسيس_باك_ريف": "cmsis_pack_manager.CmsisPackRef",
    "كمسيس_باك_ماناجير_كمسيس_باك_ريف_جلب_باك_اسم": "cmsis_pack_manager.CmsisPackRef.get_pack_name",
    "كمسيس_باك_ماناجير_كمسيس_باك_ريف_جلب_بدسك_اسم": "cmsis_pack_manager.CmsisPackRef.get_pdsc_name",
}

CMSIS_PACK_MANAGER_CONSTS = {
    "كمسيس_باك_ماناجير_باك_ماناجير_CACHE_تشويسيس_HELP": "cmsis_pack_manager.pack_manager.CACHE_CHOICES_HELP",
}

IMPORT_MODULES = ['cmsis_pack_manager', 'cmsis_pack_manager.pack_manager']
IMPORT_CHECK = r"(?<![\w.])(?:cmsis_pack_manager)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CMSIS_PACK_MANAGER_HELP = [
    "# cmsis_pack_manager - مكتبة cmsis_pack_manager للغة APL",
]

_CMSIS_PACK_MANAGER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cmsis_pack_manager_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CMSIS_PACK_MANAGER_CONSTS:
        return CMSIS_PACK_MANAGER_CONSTS[word]
    if word in CMSIS_PACK_MANAGER_FUNCS:
        return CMSIS_PACK_MANAGER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CMSIS_PACK_MANAGER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CMSIS_PACK_MANAGER_TOKEN.sub(_cmsis_pack_manager_replace, text)
