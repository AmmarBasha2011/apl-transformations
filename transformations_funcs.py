"""مولّد تلقائياً — مكتبة transformations لـ APL.

مكتبة transformations للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية transformations، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TRANSFORMATIONS_FUNCS = {
    "ترانسفورماتيونس_ترانسفورماتيونس_اركبال": "transformations.transformations.Arcball",
    "ترانسفورماتيونس_ترانسفورماتيونس_اركبال_التالي": "transformations.transformations.Arcball.next",
    "ترانسفورماتيونس_ترانسفورماتيونس_اركبال_بلاك": "transformations.transformations.Arcball.place",
    "ترانسفورماتيونس_ترانسفورماتيونس_اركبال_دراج": "transformations.transformations.Arcball.drag",
    "ترانسفورماتيونس_ترانسفورماتيونس_اركبال_دون": "transformations.transformations.Arcball.down",
    "ترانسفورماتيونس_ترانسفورماتيونس_اركبال_سيتاكسيس": "transformations.transformations.Arcball.setaxes",
    "ترانسفورماتيونس_ترانسفورماتيونس_اركبال_ماتريكس": "transformations.transformations.Arcball.matrix",
    "ترانسفورماتيونس_ترانسفورماتيونس_اركبال_نيريست_اكسيس": "transformations.transformations.arcball_nearest_axis",
    "ترانسفورماتيونس_ترانسفورماتيونس_افين_ماتريكس_فروم_بوينتس": "transformations.transformations.affine_matrix_from_points",
    "ترانسفورماتيونس_ترانسفورماتيونس_انجل_بيتوين_فيكتورس": "transformations.transformations.angle_between_vectors",
    "ترانسفورماتيونس_ترانسفورماتيونس_بروجيكتيون_فروم_ماتريكس": "transformations.transformations.projection_from_matrix",
    "ترانسفورماتيونس_ترانسفورماتيونس_ترجمة_فروم_ماتريكس": "transformations.transformations.translation_from_matrix",
    "ترانسفورماتيونس_ترانسفورماتيونس_ديكومبوس_ماتريكس": "transformations.transformations.decompose_matrix",
    "ترانسفورماتيونس_ترانسفورماتيونس_روتاتيون_فروم_ماتريكس": "transformations.transformations.rotation_from_matrix",
    "ترانسفورماتيونس_ترانسفورماتيونس_ريفليكتيون_فروم_ماتريكس": "transformations.transformations.reflection_from_matrix",
    "ترانسفورماتيونس_ترانسفورماتيونس_سكال_فروم_ماتريكس": "transformations.transformations.scale_from_matrix",
    "ترانسفورماتيونس_ترانسفورماتيونس_شير_فروم_ماتريكس": "transformations.transformations.shear_from_matrix",
    "ترانسفورماتيونس_ترانسفورماتيونس_فيكتور_ضرب": "transformations.transformations.vector_product",
    "ترانسفورماتيونس_ترانسفورماتيونس_كواتيرنيون_ريل": "transformations.transformations.quaternion_real",
    "ترانسفورماتيونس_ترانسفورماتيونس_كواتيرنيون_يماج": "transformations.transformations.quaternion_imag",
    "ترانسفورماتيونس_ترانسفورماتيونس_كومبوس_ماتريكس": "transformations.transformations.compose_matrix",
    "ترانسفورماتيونس_ترانسفورماتيونس_كونكاتينات_ماتريسيس": "transformations.transformations.concatenate_matrices",
    "ترانسفورماتيونس_ترانسفورماتيونس_هل_سام_كواتيرنيون": "transformations.transformations.is_same_quaternion",
    "ترانسفورماتيونس_ترانسفورماتيونس_يولير_فروم_كواتيرنيون": "transformations.transformations.euler_from_quaternion",
}

TRANSFORMATIONS_CONSTS = {
}

IMPORT_MODULES = ['transformations', 'transformations.transformations']
IMPORT_CHECK = r"(?<![\w.])(?:transformations)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TRANSFORMATIONS_HELP = [
    "# transformations - مكتبة transformations للغة APL",
]

_TRANSFORMATIONS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _transformations_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TRANSFORMATIONS_CONSTS:
        return TRANSFORMATIONS_CONSTS[word]
    if word in TRANSFORMATIONS_FUNCS:
        return TRANSFORMATIONS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TRANSFORMATIONS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TRANSFORMATIONS_TOKEN.sub(_transformations_replace, text)
