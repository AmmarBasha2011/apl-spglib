"""مولّد تلقائياً — مكتبة spglib لـ APL.

مجموعات التماثل البلورية.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية spglib، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SPGLIB_FUNCS = {
    "تماثل_خطأ_جلب_خطأ_ميساج": "spglib.error.get_error_message",
    "تماثل_خطأ_سبجليب_خطأ": "spglib.error.SpglibError",
    "تماثل_ريدوك_ديلاوني_ريدوك": "spglib.reduce.delaunay_reduce",
    "تماثل_ريدوك_نيجلي_ريدوك": "spglib.reduce.niggli_reduce",
    "تماثل_سبج_جلب_سباسيجراوب": "spglib.spg.get_spacegroup",
    "تماثل_سبج_جلب_سباسيجراوب_نوع": "spglib.spg.get_spacegroup_type",
    "تماثل_سبج_جلب_سباسيجراوب_نوع_فروم_سيميتري": "spglib.spg.get_spacegroup_type_from_symmetry",
    "تماثل_سبج_جلب_سيميتري": "spglib.spg.get_symmetry",
    "تماثل_سبج_جلب_سيميتري_داتاسيت": "spglib.spg.get_symmetry_dataset",
    "تماثل_سبج_جلب_سيميتري_فروم_داتاباس": "spglib.spg.get_symmetry_from_database",
    "تماثل_سبج_جلب_هال_رقم_فروم_سيميتري": "spglib.spg.get_hall_number_from_symmetry",
    "تماثل_سبج_سباك_جمّع_نوع": "spglib.spg.SpaceGroupType",
    "تماثل_سبج_سبجليب_داتاسيت": "spglib.spg.SpglibDataset",
    "تماثل_سيل_جد_بريميتيف": "spglib.cell.find_primitive",
    "تماثل_سيل_ريفين_سيل": "spglib.cell.refine_cell",
    "تماثل_سيل_ستاندارديز_سيل": "spglib.cell.standardize_cell",
    "تماثل_كبوينتس_جلب_ير_ريسيبروكال_ميش": "spglib.kpoints.get_ir_reciprocal_mesh",
    "تماثل_مسج_جلب_ماجنيتيك_سباسيجراوب_نوع": "spglib.msg.get_magnetic_spacegroup_type",
    "تماثل_مسج_جلب_ماجنيتيك_سباسيجراوب_نوع_فروم_سيميتري": "spglib.msg.get_magnetic_spacegroup_type_from_symmetry",
    "تماثل_مسج_جلب_ماجنيتيك_سيميتري": "spglib.msg.get_magnetic_symmetry",
    "تماثل_مسج_جلب_ماجنيتيك_سيميتري_داتاسيت": "spglib.msg.get_magnetic_symmetry_dataset",
    "تماثل_مسج_جلب_ماجنيتيك_سيميتري_فروم_داتاباس": "spglib.msg.get_magnetic_symmetry_from_database",
    "تماثل_مسج_سبجليب_ماجنيتيك_داتاسيت": "spglib.msg.SpglibMagneticDataset",
    "تماثل_مسج_ماجنيتيك_سباك_جمّع_نوع": "spglib.msg.MagneticSpaceGroupType",
    "تماثل_وتيلس_جلب_فيرسيون": "spglib.utils.get_version",
    "تماثل_وتيلس_سبج_جلب_فيرسيون": "spglib.utils.spg_get_version",
    "تماثل_وتيلس_سبج_جلب_فيرسيون_فول": "spglib.utils.spg_get_version_full",
    "تماثل_وتيلس_سبج_جلب_كوميت": "spglib.utils.spg_get_commit",
    "تماثل_وتيلس_قاموس_ينتيرفاك": "spglib.utils.DictInterface",
}

SPGLIB_CONSTS = {
    "تماثل_OLD_ERROR_هاندلينج": "spglib.OLD_ERROR_HANDLING",
    "تماثل_خطأ_OLD_ERROR_هاندلينج": "spglib.error.OLD_ERROR_HANDLING",
}

IMPORT_MODULES = ['spglib', 'spglib.cell', 'spglib.error', 'spglib.kpoints', 'spglib.msg', 'spglib.reduce', 'spglib.spg', 'spglib.utils']
IMPORT_CHECK = r"(?<![\w.])(?:spglib)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SPGLIB_HELP = [
    "# spglib - مجموعات التماثل البلورية",
]

_SPGLIB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _spglib_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SPGLIB_CONSTS:
        return SPGLIB_CONSTS[word]
    if word in SPGLIB_FUNCS:
        return SPGLIB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SPGLIB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SPGLIB_TOKEN.sub(_spglib_replace, text)
